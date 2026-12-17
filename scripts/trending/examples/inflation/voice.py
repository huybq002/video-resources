"""Vietnamese narration for the inflation trial: VieNeu v3turbo, one voice, measured timing.

    python3 scripts/trending/examples/inflation/voice.py --out outputs/inflation-vi/voice [--voice "Ngọc Linh"]

Writes narration.wav (mono, 16-bit) and timing.json (per-beat start/end/speech seconds including the script's
pause_after_ms). author.py --timing reads timing.json so the picture follows the voice instead of an estimate.
"""
import argparse
import json
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / 'tools' / 'code2video'))
LEAD = .35


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--voice', default=None, help='default: summary-vi.json voice')
    args = ap.parse_args()
    summary = json.loads((HERE / 'summary-vi.json').read_text(encoding='utf-8'))
    voice = args.voice or summary['voice']
    allowed = json.loads((ROOT / 'tiktok' / 'voices.json').read_text(encoding='utf-8'))
    pool = {name for p in allowed['profiles'].values() for name in p['candidates']}
    if voice not in pool:
        raise SystemExit(f'Voice {voice!r} is not in tiktok/voices.json; pick one of {sorted(pool)}')
    from vieneu import Vieneu
    engine = Vieneu(mode='v3turbo')
    rate = int(getattr(engine, 'sample_rate', 48000))
    chunks, lines, t = [np.zeros(int(LEAD * rate), dtype=np.float32)], [], LEAD
    for i, beat in enumerate(summary['beats']):
        audio = np.asarray(engine.infer(beat['narration'], voice=voice), dtype=np.float32).reshape(-1)
        pause = np.zeros(int(beat.get('pause_after_ms', 0) / 1000 * rate), dtype=np.float32)
        if i == len(summary['beats']) - 1:
            pause = np.zeros(int(summary['retention']['tail_ms'] / 1000 * rate), dtype=np.float32)
        speech = len(audio) / rate
        lines.append({'beat': i, 'start': round(t, 3), 'speech': round(speech, 3), 'end': round(t + speech + len(pause) / rate, 3)})
        chunks += [audio, pause]
        t += speech + len(pause) / rate
        print(f'beat {i}: {speech:.2f}s speech', flush=True)
    wave_data = np.concatenate(chunks)
    peak = float(np.max(np.abs(wave_data))) or 1.0
    pcm = (wave_data / max(peak, 1.0) * .92 * 32767).astype('<i2')
    args.out.mkdir(parents=True, exist_ok=True)
    with wave.open(str(args.out / 'narration.wav'), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm.tobytes())
    (args.out / 'timing.json').write_text(json.dumps(
        {'voice': voice, 'engine': 'VieNeu v3turbo', 'sample_rate': rate, 'lead': LEAD, 'duration': round(t, 3), 'lines': lines},
        ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'voice': voice, 'duration': round(t, 2)}))


if __name__ == '__main__':
    main()
