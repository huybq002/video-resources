"""Hand-drawn diagram explainer (style study: cream paper, navy title top-left, a diagram that builds
step by step, one karaoke word at the bottom). Original artwork and script.

    python3 scripts/trending/bee/bee_pack.py --script SCRIPT.json --timing voice/timing.json \
        --voice-wav voice/narration.wav --out OUT --gsap gsap.min.js
Render: scripts/trending/examples/inflation/render.py --site OUT --audio OUT/mix.wav --out OUT/v.mp4
Scenes are functions keyed by the beat's "scene"; the picture follows the measured voice timing.
"""
import argparse, json, random, re, shutil, sys, wave
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import audio_bed

W, H = 1080, 1920
PAPER, NAVY, ORANGE, RED, YELLOW, GREEN, CARD, GREY = '#f4ecd8', '#222a78', '#e8621a', '#d63a2f', '#ffd84a', '#2e9e6b', '#fffaf0', '#8a8473'
FONT = "font-family='Inter,Arial,sans-serif' font-weight='800'"
CX = 540


class S:
    def __init__(self):
        self.svg, self.js, self.n, self.hits = [], [], 0, []

    def id(self, p='e'):
        self.n += 1
        return f'{p}{self.n}'

    def tl(self, c):
        self.js.append(c)

    def add(self, x):
        self.svg.append(x)

    def text(self, x, y, s, size, fill=NAVY, anchor='middle', weight=800, extra=''):
        i = self.id('t')
        self.add(f"<text id='{i}' x='{x}' y='{y}' text-anchor='{anchor}' font-size='{size}' fill='{fill}' opacity='0' font-family='Inter,Arial,sans-serif' font-weight='{weight}' {extra}>{s}</text>")
        return i

    def box(self, x, y, w, h, r=28, fill=CARD, stroke=NAVY, sw=5, extra=''):
        i = self.id('b')
        self.add(f"<rect id='{i}' x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' opacity='0' {extra}/>")
        return i

    def raw(self, svg_inner, ident=None):
        i = ident or self.id('g')
        self.add(f"<g id='{i}' opacity='0'>{svg_inner}</g>")
        return i

    def path(self, d, col=NAVY, sw=6, fill='none'):
        i = self.id('p')
        self.add(f"<path id='{i}' d='{d}' pathLength='1' stroke='{col}' stroke-width='{sw}' fill='{fill}' stroke-linecap='round' stroke-linejoin='round' stroke-dasharray='1' stroke-dashoffset='1' opacity='0'/>")
        return i

    # ---- timeline verbs ----
    def pop(self, i, t, dur=.28, frm=.6, hit=True):
        self.tl(f"tl.set('#{i}',{{opacity:1}},{t:.3f}).fromTo('#{i}',{{scale:{frm},transformOrigin:'50% 50%'}},{{scale:1,duration:{dur},ease:'back.out(2.2)'}},{t:.3f});")
        if hit:
            self.hits.append(t)

    def fade(self, i, t, dur=.25):
        self.tl(f"tl.fromTo('#{i}',{{opacity:0}},{{opacity:1,duration:{dur}}},{t:.3f});")

    def draw(self, i, t, dur=.5):
        self.tl(f"tl.set('#{i}',{{opacity:1}},{t:.3f}).to('#{i}',{{strokeDashoffset:0,duration:{dur},ease:'power2.out'}},{t:.3f});")

    def slam(self, i, t):
        self.tl(f"tl.set('#{i}',{{opacity:1}},{t:.3f}).fromTo('#{i}',{{scale:2.4,transformOrigin:'50% 50%'}},{{scale:1,duration:.18,ease:'power3.in'}},{t:.3f});")
        self.hits.append(t + .18)

    def hide(self, i, t):
        self.tl(f"tl.set('#{i}',{{opacity:0}},{t:.3f});")

    def bob(self, i, amp, per, t0, t1):
        self.tl(f"tl.fromTo('#{i}',{{y:0}},{{y:{-amp},duration:{per},yoyo:true,repeat:{int((t1-t0)/per)},ease:'sine.inOut'}},{t0:.3f});")


def stamp(s, x, y, text, rot=-8, size=60, col=RED):
    w = len(text) * size * .62 + 70
    return s.raw(f"<g transform='translate({x} {y}) rotate({rot})'><rect x='{-w/2}' y='{-size*.85}' width='{w}' height='{size*1.45}' rx='14' fill='{PAPER}' fill-opacity='.9' stroke='{col}' stroke-width='7'/>"
                 f"<text x='0' y='{size*.28}' text-anchor='middle' font-size='{size}' fill='{col}' {FONT}>{text}</text></g>")


def coin(cx, cy, r=34):
    return f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{YELLOW}' stroke='{NAVY}' stroke-width='5'/><circle cx='{cx}' cy='{cy}' r='{r*.62:.0f}' fill='none' stroke='{NAVY}' stroke-width='3'/>"


# ------------------------------------------------------------------ scenes
def scene_phone_tag(s, b, t0, t1):
    ph = s.raw(f"<rect x='330' y='430' width='420' height='780' rx='64' fill='{NAVY}'/><rect x='356' y='470' width='368' height='700' rx='40' fill='{CARD}'/>"
               f"<rect x='480' y='446' width='120' height='12' rx='6' fill='{CARD}'/>"
               + ''.join(f"<rect x='{390+(k%3)*104}' y='{510+(k//3)*104}' width='84' height='84' rx='22' fill='{c}' stroke='{NAVY}' stroke-width='4'/>"
                         for k, c in enumerate((ORANGE, YELLOW, GREEN, '#6aa6e8', RED, ORANGE, '#b88be0', GREEN, YELLOW))))
    s.pop(ph, t0 + .1, .35)
    s.bob(ph, 10, .9, t0 + .5, t1)
    tag = s.raw(f"<g><path d='M610 500 L560 420' stroke='{NAVY}' stroke-width='4' fill='none'/><g transform='translate(610 500) rotate(-12)'><path d='M0 0 L40 -50 H300 V50 H40Z' fill='{YELLOW}' stroke='{NAVY}' stroke-width='6'/><circle cx='34' cy='0' r='9' fill='{PAPER}' stroke='{NAVY}' stroke-width='4'/>"
                f"<text x='178' y='15' text-anchor='middle' font-size='36' fill='{NAVY}' {FONT}>{b['price']}</text></g></g>")
    s.tl(f"tl.set('#{tag}',{{opacity:1}},{t0+.9:.3f}).fromTo('#{tag}',{{scale:.3,svgOrigin:'610 500'}},{{scale:1,duration:.35,ease:'back.out(2.2)'}},{t0+.9:.3f});"); s.hits.append(t0 + .9)
    s.tl(f"tl.fromTo('#{tag}',{{rotation:-6,svgOrigin:'610 500'}},{{rotation:6,duration:.7,yoyo:true,repeat:{int((t1-t0-1)/.7)},ease:'sine.inOut'}},{t0+1.2:.3f});")
    st = stamp(s, CX, 1330, b['stamp'], -8, 78)
    s.slam(st, t0 + min(2.6, (t1 - t0) * .45))
    for k in range(6):  # sparkles keep the corners alive
        sp = s.raw(f"<path d='M0 -22 V22 M-22 0 H22' stroke='{ORANGE}' stroke-width='6' stroke-linecap='round'/>")
        x, y = [(140, 560), (940, 700), (170, 980), (920, 1090), (250, 430), (860, 450)][k]
        s.tl(f"tl.set('#{sp}',{{x:{x},y:{y}}},0);tl.set('#{sp}',{{opacity:1}},{t0+.3+k*.35:.3f}).fromTo('#{sp}',{{scale:.2,transformOrigin:'50% 50%'}},{{scale:1.2,duration:.5,yoyo:true,repeat:5,ease:'sine.inOut'}},{t0+.3+k*.35:.3f});")
    return [ph, tag, st]


def scene_slots(s, b, t0, t1):
    n = b['months']; span = (t1 - t0) - .5
    cols, w, h, gx, gy, x0, y0, f = (2, 450, 340, 480, 370, 75, 400, 1.95) if n <= 4 else (4, 230, 210, 250, 250, 50, 560, 1.0)
    items = []
    for i in range(n):
        c, r = i % cols, i // cols
        x, y = x0 + c * gx, y0 + r * gy
        g = s.raw(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{int(28*f)}' fill='{CARD}' stroke='{NAVY}' stroke-width='5'/>{coin(x+int(70*f),y+int(88*f),int(42*f))}"
                  f"<text x='{x+int(152*f)}' y='{y+int(104*f)}' text-anchor='middle' font-size='{int(54*f)}' fill='{NAVY}' {FONT}>1tr</text>"
                  f"<text x='{x+w//2}' y='{y+h-int(30*f)}' text-anchor='middle' font-size='{int(34*f)}' fill='{GREY}' {FONT}>tháng {i+1}</text>")
        s.pop(g, t0 + .04 + i * span / n, .22, .5)
        items.append(g)
        tot = s.text(CX, 1180 if n > 4 else 1230, f'Đã trả: {i+1} triệu', 92 if n > 4 else 76, ORANGE if i < n - 1 else RED)
        s.tl(f"tl.set('#{tot}',{{opacity:1}},{t0+.04+i*span/n:.3f});" + (f"tl.set('#{tot}',{{opacity:0}},{t0+.04+(i+1)*span/n:.3f});" if i < n - 1 else ''))
        items.append(tot)
    return items


def scene_equation(s, b, t0, t1):
    d = t1 - t0
    l = s.text(CX, 700, b['left'], 90, NAVY); s.pop(l, t0 + .2)
    e = s.text(CX, 850, '=', 120, ORANGE); s.pop(e, t0 + d * .3)
    mk = s.raw(f"<rect x='90' y='990' width='900' height='120' rx='18' fill='{YELLOW}'/>")
    s.tl(f"tl.set('#{mk}',{{opacity:.9}},{t0+d*.45:.3f}).fromTo('#{mk}',{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1,duration:.5,ease:'power2.out'}},{t0+d*.45:.3f});")
    r = s.text(CX, 1080, b['right'], 100, NAVY); s.pop(r, t0 + d * .45)
    items = []
    for k in range(12):
        cn = s.raw(coin(130 + k * 74, 1270, 30))
        s.pop(cn, t0 + .4 + k * (d * .5) / 12, .2, .3)
        items.append(cn)
    s.bob(r, 8, .7, t0 + d * .5, t1)
    return [l, e, mk, r] + items


def scene_discount(s, b, t0, t1):
    d = t1 - t0
    bd = s.raw(f"<circle cx='{CX}' cy='640' r='190' fill='{ORANGE}' stroke='{NAVY}' stroke-width='8'/><circle cx='{CX}' cy='640' r='158' fill='none' stroke='{CARD}' stroke-width='5' stroke-dasharray='14 12'/>"
               f"<text x='{CX}' y='690' text-anchor='middle' font-size='150' fill='{CARD}' {FONT}>{b['badge']}</text>")
    s.pop(bd, t0 + .3, .4, .3)
    s.tl(f"tl.fromTo('#{bd}',{{rotation:-5,svgOrigin:'{CX} 640'}},{{rotation:5,duration:.8,yoyo:true,repeat:{int(d/.8)},ease:'sine.inOut'}},{t0+.7:.3f});")
    old = s.raw(f"<rect x='140' y='930' width='800' height='150' rx='24' fill='{CARD}' stroke='{NAVY}' stroke-width='5'/><text x='{CX}' y='1030' text-anchor='middle' font-size='84' fill='{NAVY}' {FONT}>{b['old']}</text>")
    s.pop(old, t0 + d * .3)
    strike = s.path(f"M170 1005 L910 1005", RED, 12)
    s.draw(strike, t0 + d * .5, .35); s.hits.append(t0 + d * .5)
    nw = s.raw(f"<rect x='140' y='1130' width='800' height='170' rx='24' fill='{GREEN}' stroke='{NAVY}' stroke-width='5'/><text x='{CX}' y='1245' text-anchor='middle' font-size='96' fill='{CARD}' {FONT}>{b['new']}</text>")
    s.pop(nw, t0 + d * .7, .35, .4)
    s.bob(nw, 8, .6, t0 + d * .75, t1)
    return [bd, old, strike, nw]


def scene_scale(s, b, t0, t1):
    d = t1 - t0
    post = s.path(f"M{CX} 1280 V560 M360 1280 H720", NAVY, 14)
    s.draw(post, t0 + .1, .5)
    beam = s.raw(f"<path d='M180 560 H900' stroke='{NAVY}' stroke-width='14' stroke-linecap='round'/><circle cx='{CX}' cy='560' r='20' fill='{ORANGE}' stroke='{NAVY}' stroke-width='5'/>")
    s.pop(beam, t0 + .4, .3, .9, hit=False)

    def pan(x, label, col, name):
        return s.raw(f"<path d='M{x} 560 L{x-120} 800 M{x} 560 L{x+120} 800' stroke='{NAVY}' stroke-width='4' fill='none'/><path d='M{x-150} 800 H{x+150} Q{x+140} 880 {x} 890 Q{x-140} 880 {x-150} 800Z' fill='{col}' stroke='{NAVY}' stroke-width='6'/>"
                      f"<text x='{x}' y='960' text-anchor='middle' font-size='46' fill='{NAVY}' {FONT}>{label}</text>", name)
    pl = pan(250, b['left'], '#f7c6c0', 'panL'); pr = pan(830, b['right'], '#bfe3cf', 'panR')
    ta = t0 + d * .3
    s.pop(pl, t0 + .6, .3, .8, hit=False); s.pop(pr, t0 + .75, .3, .8, hit=False)
    # beam tilts (left heavier); pans follow the beam ends and stay level via counter-rotation
    s.tl(f"tl.fromTo(['#{beam}'],{{rotation:0,svgOrigin:'{CX} 560'}},{{rotation:-7,duration:.7,ease:'elastic.out(1,.5)'}},{ta:.3f});")
    # beam end moves: left end goes DOWN by about 360*sin(7deg)=44px, right end UP
    s.tl(f"tl.fromTo('#{pl}',{{y:0}},{{y:35,duration:.7,ease:'elastic.out(1,.5)'}},{ta:.3f});tl.fromTo('#{pr}',{{y:0}},{{y:-35,duration:.7,ease:'elastic.out(1,.5)'}},{ta:.3f});")
    s.hits.append(ta)
    # gentle sway: the beam rocks between -5.5 and -8.5 degrees and the pans ride its ends (290*sin)
    s.tl(f"tl.fromTo('#{beam}',{{rotation:-7,svgOrigin:'{CX} 560'}},{{rotation:-8.5,duration:.9,yoyo:true,repeat:{int(d/.9)},ease:'sine.inOut'}},{ta+.8:.3f});")
    s.tl(f"tl.fromTo('#{pl}',{{y:35}},{{y:43,duration:.9,yoyo:true,repeat:{int(d/.9)},ease:'sine.inOut'}},{ta+.8:.3f});tl.fromTo('#{pr}',{{y:-35}},{{y:-43,duration:.9,yoyo:true,repeat:{int(d/.9)},ease:'sine.inOut'}},{ta+.8:.3f});")
    st = stamp(s, CX, 1180, b['stamp'], -6, 66)
    s.slam(st, t0 + d * .62)
    return [post, beam, pl, pr, st]


def scene_checklist(s, b, t0, t1):
    d = t1 - t0
    card = s.box(70, 440, 940, 800, 36)
    s.pop(card, t0 + .1, .3, .9, hit=False)
    items = [card]
    n = len(b['items'])
    for k, it in enumerate(b['items']):
        y = 600 + k * 220
        t = t0 + d * (.18 + .27 * k)
        row = s.raw(f"<circle cx='170' cy='{y}' r='58' fill='{ORANGE}' stroke='{NAVY}' stroke-width='5'/><text x='170' y='{y+22}' text-anchor='middle' font-size='64' fill='{CARD}' {FONT}>{k+1}</text>"
                    f"<text x='260' y='{y+20}' font-size='{min(54, int(620 / (len(it) * .55)))}' fill='{NAVY}' {FONT}>{it}</text>")
        s.pop(row, t, .3, .8)
        tick = s.path(f"M{915} {y} l30 34 l60 -80", GREEN, 16)
        s.draw(tick, t + .45, .35)
        items += [row, tick]
    return items


def scene_outro(s, b, t0, t1):
    d = t1 - t0
    mk = s.raw(f"<rect x='70' y='640' width='940' height='110' rx='16' fill='{YELLOW}'/>")
    s.tl(f"tl.set('#{mk}',{{opacity:.95}},{t0+.5:.3f}).fromTo('#{mk}',{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1,duration:.5}},{t0+.5:.3f});")
    h = s.text(CX, 722, b['headline'], min(62, int(880 / (len(b['headline']) * .56))), NAVY); s.pop(h, t0 + .2)
    ph = s.raw(f"<rect x='400' y='820' width='280' height='420' rx='44' fill='{NAVY}'/><rect x='420' y='850' width='240' height='360' rx='28' fill='{CARD}'/>")
    s.pop(ph, t0 + d * .25, .3)
    ck = s.path("M470 1030 l50 56 l90 -110", GREEN, 20)
    s.draw(ck, t0 + d * .4, .4)
    bw = min(940, max(480, len(b['cta']) * 36 + 100)); bx = (W - bw) // 2; fs = 62 if len(b['cta']) < 12 else 52
    btn = s.raw(f"<rect x='{bx}' y='1260' width='{bw}' height='130' rx='65' fill='{ORANGE}' stroke='{NAVY}' stroke-width='6'/><text x='{CX}' y='{1345 if fs == 62 else 1340}' text-anchor='middle' font-size='{fs}' fill='{CARD}' {FONT}>{b['cta']}</text>")
    if b.get('foot'):
        ft = s.text(CX, 1440, b['foot'], 36, GREY); s.pop(ft, t0 + d * .6, .3, .6, hit=False)
    s.pop(btn, t0 + d * .55, .3, .5)
    cur = s.raw(f"<path d='M0 0 L0 70 L20 54 L36 90 L54 82 L38 48 L64 46Z' fill='{CARD}' stroke='{NAVY}' stroke-width='5'/>")
    s.tl(f"tl.set('#{cur}',{{opacity:1,x:760,y:1480}},{t0+d*.6:.3f}).to('#{cur}',{{x:560,y:1330,duration:.7,ease:'power2.inOut'}},{t0+d*.6:.3f}).to('#{cur}',{{scale:.85,duration:.1,yoyo:true,repeat:1,transformOrigin:'0 0'}},{t0+d*.6+.8:.3f});")
    s.hits.append(t0 + d * .6 + .85)
    s.bob(btn, 8, .6, t0 + d * .7, t1)
    return [mk, h, ph, ck, btn, cur]


SCENES = {k[6:]: v for k, v in globals().items() if k.startswith('scene_')}


# ------------------------------------------------------------------ assembly
def read_wav(path):
    with wave.open(str(path), 'rb') as w:
        sr, n = w.getframerate(), w.getnframes()
        return np.frombuffer(w.readframes(n), '<i2').astype(np.float32) / 32768, sr


def words_timing(text, t0, sp, voice=None, sr=None):
    """Per-word times. Phrase boundaries (, . ? !) are snapped to the pauses actually found in the voice;
    words inside a phrase share its voiced span by length. Falls back to plain proportions."""
    words = text.split()
    wts = [len(w) + 1.5 for w in words]
    phrases = [p.split() for p in re.split(r'(?<=[,.?!])\s+', text.strip()) if p.strip()]
    spans = None
    if voice is not None and len(phrases) > 1:
        a, e = int(t0 * sr), int((t0 + sp) * sr)
        seg = voice[a:e]
        hop = int(.01 * sr)
        env = np.array([np.sqrt(np.mean(seg[i:i + hop] ** 2)) for i in range(0, len(seg) - hop, hop)])
        if len(env) > 20 and env.max() > 0:
            voiced = env > .03 * env.max()
            idx = np.where(voiced)[0]
            lo, hi = idx[0], idx[-1] + 1
            pauses, i = [], lo
            while i < hi:
                if not voiced[i]:
                    j = i
                    while j < hi and not voiced[j]:
                        j += 1
                    if j - i >= 6:
                        pauses.append((i, j))
                    i = j
                else:
                    i += 1
            # each phrase boundary snaps to the pause nearest its length-proportional position
            tot = sum(wts)
            cum, bounds, used = 0.0, [], set()
            for k in range(len(phrases) - 1):
                cum += sum(len(w) + 1.5 for w in phrases[k])
                e = lo + (hi - lo) * cum / tot
                cand = [(abs((pa + pb) / 2 - e), n, pa, pb) for n, (pa, pb) in enumerate(pauses) if n not in used]
                best = min(cand) if cand else None
                if best and best[0] < (hi - lo) * .12:
                    used.add(best[1]); bounds.append((best[2], best[3]))
                else:
                    bounds.append((int(e), int(e)))
            bounds.sort()
            edges, cur = [], lo
            for (pa, pb) in bounds:
                edges.append((cur, max(cur + 1, pa))); cur = max(pb, pa)
            edges.append((cur, hi))
            spans = [(t0 + x * .01, t0 + y * .01) for x, y in edges]
    if spans is None:
        spans = [(t0 + .02 + (sp - .04) * sum(len(w) + 1.5 for ph in phrases[:k] for w in ph) / sum(wts),
                  t0 + .02 + (sp - .04) * sum(len(w) + 1.5 for ph in phrases[:k + 1] for w in ph) / sum(wts)) for k in range(len(phrases))]
    out = []
    for ph, (a0, a1) in zip(phrases, spans):
        w = [len(x) + 1.5 for x in ph]
        tot, t = sum(w), a0
        for x, wt in zip(ph, w):
            dt = (a1 - a0) * wt / tot
            out.append((x, t, t + dt)); t += dt
    return out


def build(script, timing, voice_wav, out, gsap):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(gsap, out / 'gsap.min.js')
    vdata, vsr = read_wav(voice_wav)
    s = S()
    rnd = random.Random(2)
    DUR = timing['duration'] + .6
    s.add(f"<defs><filter id='grain'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='4'/><feColorMatrix values='0 0 0 0 .35  0 0 0 0 .3  0 0 0 0 .2  0 0 0 .08 0'/></filter></defs>"
          f"<rect width='{W}' height='{H}' fill='{PAPER}'/><rect width='{W}' height='{H}' filter='url(#grain)'/>")
    s.add(f"<circle cx='62' cy='66' r='16' fill='none' stroke='{NAVY}' stroke-width='4'/><path d='M62 50 v32 M46 66 h32' stroke='{NAVY}' stroke-width='3'/>")
    for k in range(30):   # drifting paper specks
        x, y = rnd.randint(0, W), rnd.randint(0, H)
        s.add(f"<circle class='sp' cx='{x}' cy='{y}' r='{rnd.choice((2, 3, 4))}' fill='{GREY}' opacity='.25'/>")
    s.tl(f"tl.fromTo('.sp',{{y:0,opacity:.1}},{{y:-60,opacity:.4,duration:2.4,yoyo:true,repeat:{int(DUR/2.4)},ease:'sine.inOut',stagger:.09}},0);")
    s.add("<g class='stage'>")
    beats = script['beats']
    PRE = .15   # a scene's picture leads its voice a little, so a cut never lands on an empty frame
    eff = [0.0 if i == 0 else ln['start'] - PRE for i, ln in enumerate(timing['lines'])]
    for i, (b, ln) in enumerate(zip(beats, timing['lines'])):
        t0, t1 = eff[i], ln['end']   # first scene is on screen from frame 0: no blank hook
        nxt = eff[i + 1] if i + 1 < len(beats) else DUR
        s.add(f"<g id='sc{i}' opacity='0'>")
        ids = SCENES[b['scene']](s, b, t0, nxt)
        s.add('</g>')
        s.tl(f"tl.set('#sc{i}',{{opacity:1}},{t0-.05:.3f}).set('#sc{i}',{{opacity:0}},{nxt-.03:.3f});")
        s.tl(f"tl.fromTo('#sc{i}',{{y:0,rotation:-.35,svgOrigin:'540 900'}},{{y:-9,rotation:.35,duration:1.1,yoyo:true,repeat:{int((nxt-t0)/1.1)+1},ease:'sine.inOut'}},{t0:.3f});")
        # title + orange sub (top-left, like the reference), popping per beat
        ti = s.text(60, 150, b['title'], 64, NAVY, 'start', 800)
        su = s.text(60, 226, b['sub'], 42, ORANGE, 'start', 700)
        for e in (ti, su):
            s.tl(f"tl.fromTo('#{e}',{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.16,ease:'power2.out'}},{t0:.3f}).set('#{e}',{{opacity:0}},{nxt-.03:.3f});")
        # karaoke word
        for w, a, bb in words_timing(b['narration'], ln['start'], ln['speech'], vdata, vsr):
            wi = s.text(CX, 1560, w.strip('.,?!'), 118, NAVY)
            s.tl(f"tl.set('#{wi}',{{opacity:1}},{a:.3f}).fromTo('#{wi}',{{scale:.86,transformOrigin:'50% 50%'}},{{scale:1,duration:.12,ease:'power2.out'}},{a:.3f}).set('#{wi}',{{opacity:0}},{bb:.3f});")
    s.add("</g>")
    s.add(f"<text x='540' y='1850' text-anchor='middle' font-size='28' fill='{GREY}' {FONT}>Số liệu ví dụ, không phải lời khuyên tài chính</text>")
    s.tl(f"tl.fromTo('.stage',{{scale:1,svgOrigin:'540 900'}},{{scale:1.03,duration:{DUR},ease:'none'}},0);")
    doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>html,body{{margin:0;background:{PAPER};overflow:hidden}}svg{{display:block}}</style><body>"
           f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{''.join(s.svg)}</svg>"
           f"<script>const tl=gsap.timeline({{paused:true}});{''.join(s.js)}window.__timelines={{trending:tl}};</script></body></html>")
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': round(DUR, 2), 'width': W, 'height': H}))
    mix(out / 'mix.wav', voice_wav, s.hits, DUR)
    return {'out': str(out), 'duration': round(DUR, 2), 'sfx': len(s.hits)}


def mix(path, voice_wav, hits, dur):
    v, sr = read_wav(voice_wav)
    total = int(dur * sr)
    sig = np.zeros(total, np.float32)
    sig[:min(len(v), total)] += v[:total]
    vv = np.zeros(total, np.float32); vv[:min(len(v), total)] = v[:total]
    sig += audio_bed.duck(audio_bed.bed(dur, sr, 'bright', .085), vv, sr, .6)[:total]
    for h in hits:
        k = np.arange(int(.12 * sr)); a = int(h * sr)
        if a >= total: continue
        tk = (.12 * np.sin(2 * np.pi * 1500 * k / sr) * np.exp(-k / (.03 * sr)))[:total - a]
        sig[a:a + len(tk)] += tk
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sig, -1, 1) * 32000).astype('<i2').tobytes())


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--script', type=Path, required=True); ap.add_argument('--timing', type=Path, required=True)
    ap.add_argument('--voice-wav', type=Path, required=True); ap.add_argument('--out', required=True); ap.add_argument('--gsap', required=True)
    a = ap.parse_args()
    print(json.dumps(build(json.loads(a.script.read_text(encoding='utf-8')), json.loads(a.timing.read_text()), a.voice_wav, a.out, a.gsap)))
