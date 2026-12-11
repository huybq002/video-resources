"""English narration for the trending style packs (edge-tts), with a content rule for the voice.

    python3 scripts/trending/voice_en.py --cues CUES.json --out DIR [--voice en-US-GuyNeural] [--sample-voices N]

CUES.json: {"duration": 47, "cues": [{"at": 0.2, "text": "..."}, ...]}   (cue starts at `at` seconds)
The voice is chosen by tiktok/voices_en.json: keyword score over all cue text -> profile -> first candidate.
Each cue must end before the next one starts; a long cue is re-read faster (up to +25%) and reported if it still overflows.
Writes DIR/narration.wav (44.1 kHz mono, full timeline) and DIR/timing.json.
"""
import argparse, asyncio, json, os, re, ssl, subprocess, tempfile, time, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SR = 44100


def pick_profile(text, cfg=None):
    cfg = cfg or json.loads((ROOT / 'tiktok' / 'voices_en.json').read_text(encoding='utf-8'))
    words = re.findall(r"[a-z']+", text.lower())
    scores = {n: sum(w.startswith(k) for k in p['keywords'] for w in words) for n, p in cfg['profiles'].items()}
    best = max(scores, key=lambda n: (scores[n], n == cfg['default_profile']))
    return (best if scores[best] > 0 else cfg['default_profile']), scores, cfg


def pick_voice(text, requested=None):
    name, scores, cfg = pick_profile(text)
    cand = cfg['profiles'][name]['candidates'] or cfg['profiles'][cfg['default_profile']]['candidates']
    if requested:
        if requested in cfg.get('blacklist', []):
            raise SystemExit(f'voice {requested!r} is blacklisted (tiktok/voices_en.json)')
        allowed = {v for p in cfg['profiles'].values() for v in p['candidates']}
        if requested not in allowed:
            raise SystemExit(f'voice {requested!r} not in tiktok/voices_en.json')
        return requested, name, scores
    return cand[0], name, scores


async def _edge(text, voice, rate, path):
    import edge_tts, edge_tts.communicate as c
    ca = os.environ.get('SSL_CERT_FILE') or '/root/.ccr/ca-bundle.crt'
    if os.path.exists(ca):
        c.SSL_CTX = ssl.create_default_context(cafile=ca)
    await edge_tts.Communicate(text, voice, rate=f'{rate:+d}%', proxy=os.environ.get('HTTPS_PROXY')).save(str(path))


def tts(text, voice, rate=0):
    with tempfile.TemporaryDirectory() as d:
        mp3 = Path(d) / 'a.mp3'
        for attempt in range(5):   # the service drops a connection now and then (1006 / rate limit): back off and retry
            try:
                asyncio.run(_edge(text, voice, rate, mp3)); break
            except Exception:
                if attempt == 4:
                    raise
                time.sleep(2 * (attempt + 1))
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(mp3), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


_VIENEU = None


def tts_vi(text, voice, rate=0):
    """Vietnamese cue via local VieNeu v3turbo (rate is applied as an atempo speed-up), returned at 44.1 kHz"""
    global _VIENEU
    if _VIENEU is None:
        from vieneu import Vieneu
        _VIENEU = Vieneu(mode='v3turbo')
    a = np.asarray(_VIENEU.infer(text, voice=voice), np.float32).reshape(-1)
    sr = int(getattr(_VIENEU, 'sample_rate', 48000))
    flt = ['-af', f'atempo={1 + rate / 100:.2f}'] if rate else []
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', *flt, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         input=a.tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def render(cues, duration, voice, speak=None):
    speak = speak or tts
    sig = np.zeros(int(duration * SR), np.float32)
    lines = []
    for i, c in enumerate(cues):
        end = cues[i + 1]['at'] if i + 1 < len(cues) else duration
        rate, a = 0, speak(c['text'], voice, 0)
        while len(a) / SR > end - c['at'] - .1 and rate < 25:
            rate += 5; a = speak(c['text'], voice, rate)
        s = int(c['at'] * SR)
        sig[s:s + len(a)] += a[:len(sig) - s]
        lines.append({'at': c['at'], 'speech': round(len(a) / SR, 2), 'window': round(end - c['at'], 2), 'rate': rate,
                      'fits': len(a) / SR <= end - c['at'], 'text': c['text']})
    return sig, lines


def trim(a, pad=.04, thr=.012):
    """cut the silence the TTS puts before and after a sentence, so clips can be placed back to back"""
    m = float(np.max(np.abs(a))) or 1.0
    idx = np.where(np.abs(a) > thr * m)[0]
    if len(idx) == 0:
        return a
    return a[max(0, idx[0] - int(pad * SR)):idx[-1] + int(pad * SR)]


def sequence(texts, voice, speak=None, gap=.12, lead=.25, tail=1.2):
    """Narration-driven timeline: the sentences are spoken back to back (a short natural gap between them) and the PICTURE follows the voice.
    Returns (signal, [(start, end)] per text, total duration). Replaces fixed cue times, which left the narrator waiting for the picture."""
    speak = speak or tts
    parts, spans, pos = [], [], lead
    for i, s in enumerate(texts):
        a = trim(speak(s, voice, 0))
        n = len(a) / SR
        spans.append((round(pos, 3), round(pos + n, 3)))
        parts.append((pos, a))
        pos += n + gap + (.10 if s.rstrip()[-1:] in '.!?' else 0)
    dur = round(spans[-1][1] + tail, 2)
    sig = np.zeros(int(dur * SR), np.float32)
    for st, a in parts:
        s0 = int(st * SR)
        sig[s0:s0 + len(a)] += a[:len(sig) - s0]
    return sig, spans, dur


def write(path, sig):
    pcm = (sig / max(float(np.max(np.abs(sig))), 1.0) * .92 * 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cues', type=Path, required=True); ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--voice'); ap.add_argument('--sample-voices', type=int, default=0, help='also write a short audition mp3 per other candidate')
    a = ap.parse_args()
    spec = json.loads(a.cues.read_text(encoding='utf-8'))
    voice, profile, scores = pick_voice(' '.join(c['text'] for c in spec['cues']), a.voice)
    a.out.mkdir(parents=True, exist_ok=True)
    sig, lines = render(spec['cues'], spec['duration'], voice)
    write(a.out / 'narration.wav', sig)
    (a.out / 'timing.json').write_text(json.dumps({'voice': voice, 'profile': profile, 'scores': scores, 'duration': spec['duration'], 'lines': lines}, indent=1))
    if a.sample_voices:
        cfg = json.loads((ROOT / 'tiktok' / 'voices_en.json').read_text(encoding='utf-8'))
        sample = ' '.join(c['text'] for c in spec['cues'][:2])
        for v in cfg['profiles'][profile]['candidates'][:a.sample_voices]:
            write(a.out / f'audition-{v}.wav', tts(sample, v))
    print(json.dumps({'voice': voice, 'profile': profile, 'overflow': [l['text'] for l in lines if not l['fits']]}))
