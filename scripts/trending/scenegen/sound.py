"""Original music beds and sound effects for the generated videos (pure numpy synthesis: no samples, no licence questions).

    music(dur, profile, sr)            -> float32 mono, a looping beat + bass + chords/pluck, peak ~0.5
    sfx(name, rng, sr)                 -> one effect: pop coin sparkle whoosh thud tick rise blip chime
    mix(dur, voice, events, profile)   -> final mono signal (voice, ducked music, effects), loudness-normalised by the caller

What the four reference channels do (measured from their audio, see data/ref-findings-v2.md):
  moneyinmono  no voice at all: a bass-heavy beat carries the video and every coin / hit on screen has its own sound
  nolledge     voice over a bright, bouncy, very hot-mastered bed, a sound on every pop of the picture
  bee          voice over a driving bed (bass + beat), softer effects
  taichinh     voice only (no bed), so a very quiet bed and almost no effects
Each profile below sets tempo, key, pattern and how loud the bed and effects are against the voice.
"""
import numpy as np

SR = 44100


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _t(n, sr):
    return np.arange(n, dtype=np.float64) / sr


def _lp(x, k):
    """moving-average low-pass (k samples)"""
    return np.convolve(x, np.ones(k) / k, 'same')


def _bp_noise(rng, n, lo, hi, sr):
    x = rng.standard_normal(n)
    return _lp(x, max(1, int(sr / hi))) - _lp(x, max(2, int(sr / lo)))


# ----------------------------------------------------------------- drums and notes
def kick(sr=SR, depth=1.0):
    n = int(.34 * sr); t = _t(n, sr)
    f = 48 + 120 * np.exp(-t * 32)
    ph = 2 * np.pi * np.cumsum(f) / sr
    return (np.sin(ph) * np.exp(-t * 9) * depth + .25 * np.exp(-t * 400) * np.sin(2 * np.pi * 1800 * t)).astype(np.float32)


def clap(rng, sr=SR):
    n = int(.22 * sr); t = _t(n, sr)
    x = _bp_noise(rng, n, 900, 5000, sr)
    e = sum(np.exp(-np.maximum(t - d, 0) * 60) * (t >= d) for d in (0, .012, .026)) * .5 + np.exp(-t * 18) * .4
    return (x * e * 1.6).astype(np.float32)


def hat(rng, sr=SR, open_=False):
    n = int((.16 if open_ else .05) * sr); t = _t(n, sr)
    x = rng.standard_normal(n); x = x - _lp(x, 6)
    return (x * np.exp(-t * (22 if open_ else 90)) * .35).astype(np.float32)


def bass(f, ln, sr=SR):
    n = int(ln * sr); t = _t(n, sr)
    e = np.minimum(1, t / .008) * np.exp(-t * 2.4) * np.minimum(1, (ln - t) / .03)
    return ((np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t) + .12 * np.sin(2 * np.pi * 3 * f * t)) * e * .8).astype(np.float32)


def pluck(f, ln=.5, sr=SR, bright=1.0):
    """marimba/kalimba-like: a few fast-decaying partials"""
    n = int(ln * sr); t = _t(n, sr)
    y = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .45 * bright * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 22) + .2 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 11)
    return (y * np.minimum(1, t / .003)).astype(np.float32)


def stab(chord, ln=.28, sr=SR):
    n = int(ln * sr); t = _t(n, sr)
    y = sum(np.sin(2 * np.pi * hz(m) * t) + .5 * np.sin(2 * np.pi * 2 * hz(m) * t) + .25 * np.sin(2 * np.pi * 3 * hz(m) * t) for m in chord)
    return (y * np.exp(-t * 9) * np.minimum(1, t / .004) * .22).astype(np.float32)


def pad(chord, ln, sr=SR):
    n = int(ln * sr); t = _t(n, sr)
    y = sum(np.sin(2 * np.pi * hz(m) * t) + .5 * np.sin(2 * np.pi * hz(m) * 1.004 * t) + .3 * np.sin(2 * np.pi * 2 * hz(m) * t) for m in chord)
    return (y * np.minimum(1, t / .5) * np.minimum(1, (ln - t) / .5) * .09).astype(np.float32)


# --------------------------------------------------------------------- profiles
# steps: 16 per bar; kick/clap/hat/bass patterns; prog = chord roots (midi) and quality
PROFILES = {
    # moneyinmono: no voice, so the bed IS the video: heavy 4-on-the-floor, driving sub bass, short stabs
    'dio': dict(bpm=124, root=45, prog=[0, 0, 5, 7], minor=True, kick=[1, 0, 0, 0] * 4, clap=[0, 0, 0, 0, 1, 0, 0, 0] * 2, hat=[0, 0, 1, 0] * 4,
                bass=[1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0], stab=[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0], arp=None, pad=.7,
                bed=1.0, fx=1.0, duck=.0, form=True, lead=[0, 2, 4, 7, 4, 2, 0, -3], sub=True, pump=.55, riser=True, echo=.28,
                fxmap={'whoosh': ['whoosh', 'thud'], 'coin': ['coin', 'cash']}),
    # nolledge: bright, bouncy, a pluck melody on top of a light kick/shaker
    'nol': dict(bpm=116, root=48, prog=[0, 7, 9, 5], minor=False, kick=[1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0], clap=[0, 0, 0, 0, 1, 0, 0, 0] * 2,
                hat=[1, 0, 1, 0] * 4, bass=[1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0], stab=None, arp=[0, 2, 4, 2, 5, 4, 2, 4], pad=.5,
                bed=.55, fx=.85, duck=.55),
    # bee: driving pop bed, a little brighter than nolledge
    'bee': dict(bpm=122, root=47, prog=[0, 5, 7, 5], minor=False, kick=[1, 0, 0, 0] * 4, clap=[0, 0, 0, 0, 1, 0, 0, 0] * 2, hat=[0, 0, 1, 0] * 4,
                bass=[1, 0, 1, 0, 0, 1, 0, 0] * 2, stab=None, arp=[0, 4, 2, 4, 5, 4, 2, 0], pad=.4, bed=.62, fx=.85, duck=.6,
                form=True, lead=[4, 2, 4, 5, 7, 5, 4, 2], sub=False, pump=.4, riser=True, echo=.3, fxmap={'whoosh': ['whoosh', 'swish'], 'pop': ['pop', 'tick']}),
    # taichinh: the reference is voice only; a barely-there pad and tiny effects
    'taichinh': dict(bpm=84, root=50, prog=[0, 5, 7, 3], minor=True, kick=[1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0], clap=None, hat=[0, 0, 1, 0, 0, 0, 1, 0] * 2, bass=[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0], stab=None, arp=[0, 2, 4, 2, 4, 2, 0, 2], pad=1.0,
                     bed=.42, fx=.6, duck=.6, form=True, soft=True, lead=[0, 4, 2, 0, -1, 2, 0, None], sub=True, pump=.3, riser=False, echo=.35,
                     fxmap={'whoosh': ['swish'], 'pop': ['blip'], 'coin': ['coin']}),
}
MAJOR, MINOR = [0, 4, 7], [0, 3, 7]
SCALE_MAJ, SCALE_MIN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]


def _add(sig, note, at, sr, g=1.0):
    a = int(at * sr)
    if a >= len(sig) or a < 0:
        return
    k = min(len(note), len(sig) - a)
    sig[a:a + k] += note[:k] * g


def _echo(x, sr, t=.375, fb=.35, mix=.3):
    d = int(t * sr); y = x.copy()
    for k in (1, 2, 3):
        if k * d < len(x):
            y[k * d:] += x[:len(x) - k * d] * (mix * fb ** (k - 1))
    return y


def _sidechain(x, hits, sr, depth, rel=.16):
    g = np.ones(len(x), np.float32)
    n = int(rel * sr); env = 1 - depth * np.exp(-np.arange(n) / (rel * sr / 3))
    for t in hits:
        a = int(t * sr)
        if a < len(g):
            k = min(n, len(g) - a); g[a:a + k] = np.minimum(g[a:a + k], env[:k])
    return x * g


def riser(ln, sr=SR):
    n = int(ln * sr); t = _t(n, sr); rng = np.random.default_rng(2)
    x = rng.standard_normal(n); k = (sr / (300 + 5000 * (t / t[-1]) ** 2)).astype(int)
    y = np.zeros(n)
    for a in range(0, n, 2048):
        kk = max(2, int(k[min(a, n - 1)])); y[a:a + 2048] = (_lp(x, kk) * np.sqrt(kk))[a:a + 2048]
    return (y * (t / t[-1]) ** 2 * .35).astype(np.float32)


def music2(dur, profile, sr=SR, seed=11):
    """phrased bed for dio / bee / taichinh: 4-bar phrases, an intro that builds, fills + a riser before each new phrase,
    a lead melody with echo, sidechain pump of bass/pad on every kick (the nolledge bed stays as it is)"""
    P = PROFILES[profile]
    rng = np.random.default_rng(seed)
    n = int(dur * sr)
    drums, harm, lead = (np.zeros(n, np.float32) for _ in range(3))
    spb = 60.0 / P['bpm']; step = spb / 4; bar = spb * 4
    tri = MINOR if P['minor'] else MAJOR
    scale = SCALE_MIN if P['minor'] else SCALE_MAJ
    kk, cl, ht, oh = kick(sr), clap(rng, sr), hat(rng, sr), hat(rng, sr, True)
    khits = []
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ph = b % 4; first = b == 0
        root = P['root'] + P['prog'][b % len(P['prog'])]
        chord = [root + 12 + x for x in tri]
        _add(harm, pad(chord, bar + .3, sr), t0, sr, P['pad'])
        for s_ in range(16):
            ts = t0 + s_ * step
            if P['kick'] and P['kick'][s_] and not first:
                _add(drums, kk, ts, sr, .8 if P.get('soft') else .95); khits.append(ts)
            if P['clap'] and P['clap'][s_] and not first:
                _add(drums, cl, ts, sr, .42)
            if P['hat'] and P['hat'][s_]:
                _add(drums, oh if s_ % 8 == 6 and ph == 3 else ht, ts, sr, .45 if first else .5)
            if P['bass'] and P['bass'][s_] and not first:
                _add(harm, bass(hz(root - 12), step * 1.8, sr), ts, sr, .8)
            if P['stab'] and P['stab'][s_] and not first:
                _add(harm, stab(chord, .28, sr), ts, sr, .7)
        if P.get('sub') and not first:
            _add(harm, bass(hz(root - 24), bar * .95, sr), t0, sr, .5)
        if ph == 3 and not first:                      # fill: rising hat roll + two claps, so every 4 bars has a turn
            for j in range(8):
                _add(drums, ht, t0 + bar - (8 - j) * step * .5, sr, .25 + .06 * j)
            _add(drums, cl, t0 + 14 * step, sr, .5); _add(drums, cl, t0 + 15 * step, sr, .6)
            if P.get('riser'):
                _add(harm, riser(bar * .9, sr), t0 + bar * .1, sr, .5)
        if P['arp'] and (ph in (0, 2) or P.get('soft')):
            for i, d in enumerate(P['arp']):
                deg = d % len(scale)
                _add(harm, pluck(hz(root + 24 + scale[deg] + 12 * (d // len(scale))), .45, sr), t0 + i * step * 2, sr, .4)
        if P.get('lead') and ph >= 1 and not first:   # lead motif enters from the 2nd bar of each phrase
            for i, d in enumerate(P['lead']):
                if d is None or (ph == 1 and i % 2):
                    continue
                m = root + 12 + scale[d % len(scale)] + 12 * (d // len(scale)) + 12
                _add(lead, pluck(hz(m), .6, sr, 1.3), t0 + i * step * 2, sr, .5)
    if P.get('echo'):
        lead = _echo(lead, sr, spb * .75, .4, P['echo'])
    harm = _sidechain(harm, khits, sr, P.get('pump', .4))
    sig = drums + harm + lead
    fade = int(1.2 * sr)
    sig[:int(.3 * sr)] *= np.linspace(0, 1, int(.3 * sr))
    sig[-fade:] *= np.linspace(1, 0, fade)
    return sig / (np.abs(sig).max() + 1e-9) * .5


def music(dur, profile='nol', sr=SR, seed=11):
    P = PROFILES[profile]
    if P.get('form'):
        return music2(dur, profile, sr, seed)
    rng = np.random.default_rng(seed)
    n = int(dur * sr)
    sig = np.zeros(n, np.float32)
    spb = 60.0 / P['bpm']; step = spb / 4; bar = spb * 4
    tri = MINOR if P['minor'] else MAJOR
    scale = SCALE_MIN if P['minor'] else SCALE_MAJ
    kk, cl, ht = kick(sr), clap(rng, sr), hat(rng, sr)
    for b in range(int(dur / bar) + 2):
        t0 = b * bar
        root = P['root'] + P['prog'][b % len(P['prog'])]
        chord = [root + 12 + x for x in tri]
        _add(sig, pad(chord, bar + .3, sr), t0, sr, P['pad'])
        for s in range(16):
            ts = t0 + s * step
            if P['kick'] and P['kick'][s]:
                _add(sig, kk, ts, sr, .9)
            if P['clap'] and P['clap'][s]:
                _add(sig, cl, ts, sr, .45)
            if P['hat'] and P['hat'][s]:
                _add(sig, ht, ts, sr, .5)
            if P['bass'] and P['bass'][s]:
                _add(sig, bass(hz(root - 12), step * 1.8, sr), ts, sr, .8)
            if P['stab'] and P['stab'][s]:
                _add(sig, stab(chord, .28, sr), ts, sr, .8)
        if P['arp']:
            for i, d in enumerate(P['arp']):
                deg = d % len(scale)
                m = root + 24 + scale[deg] + 12 * (d // len(scale))
                _add(sig, pluck(hz(m), .45, sr), t0 + i * step * 2, sr, .55)
    fade = int(1.2 * sr)
    sig[:int(.3 * sr)] *= np.linspace(0, 1, int(.3 * sr))
    sig[-fade:] *= np.linspace(1, 0, fade)
    return sig / (np.abs(sig).max() + 1e-9) * .5


# ------------------------------------------------------------------------- effects
def sfx(name, rng, sr=SR):
    if name == 'pop':
        n = int(.11 * sr); t = _t(n, sr); f = 420 + 700 * (1 - np.exp(-t * 40))
        return (np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 38) * .8).astype(np.float32)
    if name == 'coin':
        n = int(.42 * sr); t = _t(n, sr)
        y = np.sin(2 * np.pi * 1318 * t) * np.exp(-t * 14) + .8 * np.sin(2 * np.pi * 1760 * np.maximum(t - .06, 0)) * (t > .06) * np.exp(-np.maximum(t - .06, 0) * 9) + .25 * np.sin(2 * np.pi * 3520 * t) * np.exp(-t * 30)
        return (y * np.minimum(1, t / .002) * .6).astype(np.float32)
    if name == 'sparkle':
        n = int(.7 * sr); y = np.zeros(n, np.float32)
        for i, m in enumerate((84, 88, 91, 96, 100)):
            nn = int(.35 * sr); t = _t(nn, sr)
            note = (np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 12) * .35).astype(np.float32)
            a = int(i * .055 * sr); y[a:a + nn] += note[:n - a]
        return y
    if name == 'whoosh':
        n = int(.34 * sr); x = rng.standard_normal(n)
        t = _t(n, sr); k = (np.maximum(2, (sr / (250 + 3200 * (t / t[-1]) ** 2)).astype(int)))
        y = np.zeros(n)
        for lo, hi in ((0, n // 3), (n // 3, 2 * n // 3), (2 * n // 3, n)):
            kk = int(k[(lo + hi) // 2]); y[lo:hi] = (_lp(x, kk) * np.sqrt(kk))[lo:hi]
        return (y * np.sin(np.pi * t / t[-1]) ** 1.5 * .5).astype(np.float32)
    if name == 'thud':
        n = int(.3 * sr); t = _t(n, sr); f = 55 + 70 * np.exp(-t * 40)
        return ((np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 14) + .3 * rng.standard_normal(n) * np.exp(-t * 200)) * .9).astype(np.float32)
    if name == 'tick':
        n = int(.03 * sr); t = _t(n, sr)
        return (np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 200) * .6).astype(np.float32)
    if name == 'rise':
        n = int(.4 * sr); t = _t(n, sr); f = 300 + 700 * (t / t[-1]) ** 1.6
        return (np.sin(2 * np.pi * np.cumsum(f) / sr) * np.sin(np.pi * t / t[-1]) * .45).astype(np.float32)
    if name == 'blip':
        n = int(.09 * sr); t = _t(n, sr)
        return (np.sin(2 * np.pi * 880 * t) * np.exp(-t * 45) * .5).astype(np.float32)
    if name == 'cash':                                          # register ka-ching: noise click + two bright bells
        n = int(.7 * sr); t = _t(n, sr); y = rng.standard_normal(n) * np.exp(-t * 120) * .3
        for f, d, r in ((2093, 0, 6), (3136, .07, 5), (4186, .07, 9)):
            tt = np.maximum(t - d, 0); y += np.sin(2 * np.pi * f * tt) * np.exp(-tt * r) * (t >= d) * .4
        return (y * np.minimum(1, t / .002) * .8).astype(np.float32)
    if name == 'swish':
        n = int(.2 * sr); t = _t(n, sr); x = rng.standard_normal(n)
        y = (x - _lp(x, 8)) * np.sin(np.pi * t / t[-1]) ** 2
        return (y * .25).astype(np.float32)
    if name == 'chime':
        n = int(1.4 * sr); t = _t(n, sr)
        y = sum(np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * r) for m, r in ((79, 3), (83, 3.4), (86, 3.8), (91, 4.4)))
        return (y * .22).astype(np.float32)
    raise ValueError(name)


GAP = {'cash': .5, 'swish': .12, 'pop': .07, 'coin': .06, 'sparkle': .3, 'whoosh': .15, 'thud': .12, 'tick': .03, 'rise': .2, 'blip': .08, 'chime': .5}
GAIN = {'cash': .55, 'swish': .5, 'pop': .5, 'coin': .5, 'sparkle': .5, 'whoosh': .5, 'thud': .7, 'tick': .35, 'rise': .45, 'blip': .35, 'chime': .6}


def effects(dur, events, profile, sr=SR, seed=5):
    """events: [(time_s, name)]; each name keeps a minimum gap so a burst of events does not smear into noise"""
    rng = np.random.default_rng(seed)
    n = int(dur * sr)
    sig = np.zeros(n, np.float32)
    last = {}
    bank = {k: sfx(k, rng, sr) for k in GAIN}
    fm = PROFILES[profile].get('fxmap', {})
    ev = []
    for t, name in sorted(events):
        for j, nm in enumerate(fm.get(name, [name])):
            if nm == 'cash' and int(t * 10) % 2:               # every other coin is a register, the rest stay plain coins
                nm = 'coin'
            ev.append((t + j * .004, nm))
    for t, name in sorted(ev):
        if name not in bank or t - last.get(name, -9) < GAP[name]:
            continue
        last[name] = t
        a = int(t * sr)
        if a >= n:
            continue
        s = bank[name]
        if name in ('pop', 'coin', 'tick', 'blip'):                       # slight pitch variety so repeats do not sound machine-gunned
            r = 1 + (rng.random() - .5) * .12
            s = np.interp(np.arange(0, len(s) - 1, r), np.arange(len(s)), s).astype(np.float32)
        k = min(len(s), n - a)
        sig[a:a + k] += s[:k] * GAIN[name] * PROFILES[profile]['fx']
    return sig


def duck(bed, voice, sr, depth):
    """lower the bed while the voice speaks (smoothed envelope of the voice)"""
    if depth <= 0 or voice is None:
        return bed
    k = int(.05 * sr)
    env = np.sqrt(_lp(voice.astype(np.float64) ** 2, k))
    env = _lp(env, int(.25 * sr))
    g = 1 - depth * np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
    return (bed * g).astype(np.float32)


def mix(dur, voice, events, profile='nol', sr=SR):
    P = PROFILES[profile]
    n = int(dur * sr)
    bed = music(dur, profile, sr)[:n]
    if len(bed) < n:
        bed = np.pad(bed, (0, n - len(bed)))
    bed = duck(bed, voice, sr, P['duck']) * P['bed']
    fx = effects(dur, events, profile, sr)
    out = bed + fx
    if voice is not None:
        out = out + voice * 1.0
    return out.astype(np.float32)
