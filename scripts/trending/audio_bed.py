"""Soft synthesized music bed shared by the style packs (no samples, no licence questions).

    bed(seconds, sr, style='warm', level=.10) -> float32 mono array in [-1, 1]
    duck(bed, voice, sr, depth=.6)           -> bed lowered while the voice speaks

Style 'warm': slow Am-F-C-G pad with a gentle pentatonic pluck on every beat.
Style 'bright': faster, major key. The point is a pulse under the picture, not a song.
"""
import numpy as np

CHORDS = {'warm': [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)],
          'bright': [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]}
BPM = {'warm': 84, 'bright': 108}


def _f(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def bed(seconds, sr=44100, style='warm', level=.10, seed=1):
    n = int(seconds * sr)
    t = np.arange(n) / sr
    spb = 60.0 / BPM[style]
    out = np.zeros(n, np.float32)
    bar = spb * 4
    rng = np.random.default_rng(seed)
    for b in range(int(seconds / bar) + 1):
        chord = CHORDS[style][b % 4]
        a, e = int(b * bar * sr), min(n, int((b + 1) * bar * sr))
        if a >= n:
            break
        tt = t[a:e] - t[a]
        env = np.minimum(1, tt / .4) * np.minimum(1, (bar - tt) / .5)
        for m in chord:
            out[a:e] += (.16 * env * (np.sin(2 * np.pi * _f(m) * tt) + .3 * np.sin(2 * np.pi * _f(m) * 2 * tt))).astype(np.float32)
        out[a:e] += (.20 * env * np.sin(2 * np.pi * _f(chord[0] - 12) * tt)).astype(np.float32)
        scale = [chord[0] + 12 + k for k in (0, 3, 5, 7, 10)] if style == 'warm' else [chord[0] + 12 + k for k in (0, 2, 4, 7, 9)]
        for k in range(8):                       # eighth-note pluck pattern
            st = a + int((k * spb / 2) * sr)
            if st >= n or rng.random() < .25:
                continue
            m = scale[(b + k * 3) % len(scale)]
            kk = np.arange(int(.35 * sr))[: n - st]
            out[st:st + len(kk)] += (.10 * np.sin(2 * np.pi * _f(m) * kk / sr) * np.exp(-kk / (.09 * sr))).astype(np.float32)
    peak = float(np.max(np.abs(out))) or 1.0
    return (out / peak * level).astype(np.float32)


def duck(b, voice, sr=44100, depth=.6, win=.08):
    n = min(len(b), len(voice))
    w = max(1, int(win * sr))
    env = np.sqrt(np.convolve(voice[:n] ** 2, np.ones(w) / w, 'same'))
    g = 1 - depth * np.clip(env / .08, 0, 1)
    g = np.convolve(g, np.ones(int(.15 * sr)) / int(.15 * sr), 'same')
    out = b.copy()
    out[:n] *= g.astype(np.float32)
    return out
