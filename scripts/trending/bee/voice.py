"""Vietnamese narration for a bee-style script: VieNeu v3turbo, one voice, measured timing.

    python3 scripts/trending/bee/voice.py --script SCRIPT.json --out OUT_DIR
Writes OUT_DIR/narration.wav and timing.json (per-beat start/end/speech seconds).
"""
import argparse, json, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools' / 'code2video'))
LEAD = .35


TREND = json.loads((ROOT / 'tiktok' / 'voices_vi_trending.json').read_text(encoding='utf-8'))


def pick_auto(script, pack=None):
    """Content rule: keyword score over title + narration picks the profile, else the pack default; first candidate wins."""
    text = (script.get('title', '') + ' ' + ' '.join(b.get('narration', '') for b in script['beats'])).lower()
    scores = {n: sum(text.count(k) for k in p['keywords']) for n, p in TREND['profiles'].items()}
    base = TREND['pack_defaults'].get(pack or '', TREND['default_profile'])
    scores[base] += 2   # the pack's own style leads unless the content clearly points elsewhere
    best = max(scores, key=scores.get)
    for name in (best, TREND.get('fallback', {}).get(best), TREND['default_profile']):   # a profile with every voice blacklisted falls back
        if name and TREND['profiles'][name]['candidates']:
            return TREND['profiles'][name]['candidates'][0]
    raise SystemExit('no allowed Vietnamese voice left in tiktok/voices_vi_trending.json')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--script', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--voice', help='override script voice (owner-requested audition)')
    ap.add_argument('--pack', choices=sorted(TREND['pack_defaults']), help='style pack, sets the default voice profile for the content rule')
    ap.add_argument('--trial', action='store_true', help='skip the voices.json pool check for an owner-requested audition; output stays out of production')
    a = ap.parse_args()
    script = json.loads(a.script.read_text(encoding='utf-8'))
    voice = a.voice or script.get('voice') or pick_auto(script, a.pack)
    allowed = json.loads((ROOT / 'tiktok' / 'voices.json').read_text(encoding='utf-8'))
    pool = {n for p in allowed['profiles'].values() for n in p['candidates']} | {n for p in TREND['profiles'].values() for n in p['candidates']}
    if voice in TREND['blacklist'] or (not a.trial and voice not in pool):
        raise SystemExit(f'voice {voice!r} not allowed (tiktok/voices.json, tiktok/voices_vi_trending.json)')
    print('voice:', voice, flush=True)
    from vieneu import Vieneu
    eng = Vieneu(mode='v3turbo')
    rate = int(getattr(eng, 'sample_rate', 48000))
    chunks, lines, t = [np.zeros(int(LEAD * rate), np.float32)], [], LEAD
    for i, b in enumerate(script['beats']):
        audio = np.asarray(eng.infer(b['narration'], voice=voice), np.float32).reshape(-1)
        pause = np.zeros(int(b.get('pause_ms', 200) / 1000 * rate), np.float32)
        sp = len(audio) / rate
        lines.append({'beat': i, 'start': round(t, 3), 'speech': round(sp, 3), 'end': round(t + sp + len(pause) / rate, 3)})
        chunks += [audio, pause]
        t += sp + len(pause) / rate
        print(f'beat {i}: {sp:.2f}s', flush=True)
    w = np.concatenate(chunks)
    pcm = (w / max(float(np.max(np.abs(w))), 1.0) * .92 * 32767).astype('<i2')
    a.out.mkdir(parents=True, exist_ok=True)
    with wave.open(str(a.out / 'narration.wav'), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(rate); f.writeframes(pcm.tobytes())
    (a.out / 'timing.json').write_text(json.dumps({'voice': voice, 'sample_rate': rate, 'duration': round(t, 3), 'lines': lines}, ensure_ascii=False, indent=1))
    print(json.dumps({'voice': voice, 'duration': round(t, 2)}))


if __name__ == '__main__':
    main()
