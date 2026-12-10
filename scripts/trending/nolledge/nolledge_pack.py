"""Line-drawing metaphor explainer (style study of a lone stick figure + one big word per beat).

Grammar studied (data/ref-findings-v1.md, nolledge): one horizon line, a lone
figure acting out a metaphor, drawings that DRAW ON, one huge keyword per beat
with a tiny kicker line, a new beat every ~1.5-2 s, constant ambient motion.
Original story and artwork: "the savings bucket with a 3% hole".

    python3 scripts/trending/nolledge/nolledge_pack.py --out OUT --gsap gsap.min.js
Render: scripts/trending/examples/inflation/render.py --site OUT --audio OUT/sfx.wav --out OUT/v.mp4
"""
import argparse, json, random, shutil, wave
from pathlib import Path
import numpy as np

W, H, GY = 1080, 1920, 1160
BG, INK, GOLD, RED, GREY = '#fbf1d6', '#2a2724', '#f2b705', '#e8503a', '#8c8573'
BLUE, GREEN, TEAL, DGOLD = '#3b82c4', '#2e9e6b', '#1fa39a', '#b97d00'
FONT = "font-family='DejaVu Sans,Arial,sans-serif' font-weight='800'"
FX0, BX, HX = 250, 690, 640            # figure rest x, bucket x, hole x
INFL = 0.03
DUR = 47.0


class Scene:
    """Collects SVG + GSAP calls. All motion is on one paused, seekable timeline."""
    def __init__(self):
        self.svg, self.js, self.n, self.rnd, self.sfx = [], [], 0, random.Random(3), []

    def id(self, p='e'):
        self.n += 1
        return f'{p}{self.n}'

    def tl(self, code):
        self.js.append(code)

    def draw(self, d, t, dur=.6, col=INK, sw=9, fill='none', ease='power2.out'):
        """Path that draws on (pathLength-normalised dash)."""
        i = self.id('p')
        self.svg.append(f"<path id='{i}' d='{d}' pathLength='1' stroke='{col}' stroke-width='{sw}' fill='{fill}' stroke-linecap='round' stroke-linejoin='round' stroke-dasharray='1' stroke-dashoffset='1' opacity='0'/>")
        self.tl(f"tl.set('#{i}',{{opacity:1}},{t:.3f}).to('#{i}',{{strokeDashoffset:0,duration:{dur},ease:'{ease}'}},{t:.3f});")
        return i

    def text(self, x, y, s, size, fill=INK, anchor='middle'):
        i = self.id('t')
        self.svg.append(f"<text id='{i}' x='{x}' y='{y}' text-anchor='{anchor}' font-size='{size}' fill='{fill}' opacity='0' {FONT}>{s}</text>")
        return i

    def show(self, i, t, hide=None, pop=True, origin=None):
        o = origin or ''
        self.tl(f"tl.set('#{i}',{{opacity:1}},{t:.3f});")
        if pop:
            self.tl(f"tl.fromTo('#{i}',{{scale:.55,{o}}},{{scale:1,duration:.32,ease:'back.out(2.4)'}},{t:.3f});")
        if hide is not None:
            self.tl(f"tl.set('#{i}',{{opacity:0}},{hide:.3f});")


def figure(s, name='fg'):
    """Stick person with swinging legs and an arm that can gesture; rests at (0, GY)."""
    s.svg.append(
        f"<g class='{name}-x'><g transform='translate(0 {GY}) scale(1.7)' stroke='{BLUE}' stroke-width='11' stroke-linecap='round' fill='none'>"
        f"<g class='{name}-b'><g transform='translate(0 -200)'><g class='{name}-l1'><path d='M0 0 L-8 100 L-20 200'/></g><g class='{name}-l2'><path d='M0 0 L8 100 L20 200'/></g></g>"
        f"<path d='M0 -200 L0 -330'/><g class='{name}-head'><circle cx='0' cy='-376' r='42' fill='#fff8e6' stroke='{INK}' stroke-width='9'/>"
        f"<circle cx='-14' cy='-384' r='5' fill='{INK}' stroke='none'/><circle cx='14' cy='-384' r='5' fill='{INK}' stroke='none'/><path class='{name}-mouth' d='M-14 -362 Q0 -350 14 -362' stroke='{INK}' stroke-width='5'/></g>"
        f"<g transform='translate(0 -310)'><g class='{name}-a1'><path d='M0 0 L-55 70'/></g><g class='{name}-a2'><path d='M0 0 L58 62'/></g></g></g></g></g>")
    s.tl("gsap.set(['.fg-l1','.fg-l2','.fg-a1','.fg-a2'],{transformOrigin:'0 0'});")
    s.tl("tl.to('.fg-b',{y:-6,duration:.4,yoyo:true,repeat:%d,ease:'sine.inOut'},0);" % int(DUR / .4))


def walk(s, x0, x1, t0, t1):
    s.tl(f"tl.fromTo('.fg-x',{{x:{x0}}},{{x:{x1},duration:{t1-t0:.3f},ease:'power1.inOut'}},{t0:.3f});")
    n = max(2, int((t1 - t0) / .28))
    s.tl(f"tl.fromTo('.fg-l1',{{rotation:-24}},{{rotation:24,duration:.28,yoyo:true,repeat:{n},ease:'sine.inOut'}},{t0:.3f});")
    s.tl(f"tl.fromTo('.fg-l2',{{rotation:24}},{{rotation:-24,duration:.28,yoyo:true,repeat:{n},ease:'sine.inOut'}},{t0:.3f});")
    s.tl(f"tl.to(['.fg-l1','.fg-l2'],{{rotation:0,duration:.2}},{t1:.3f});")


def gesture(s, t, kind='wave'):
    a = {'wave': (-150, -20), 'point': (-95, -95), 'shrug': (-50, 40)}[kind]
    s.tl(f"tl.to('.fg-a2',{{rotation:{a[0]},duration:.18,ease:'power2.out'}},{t:.3f}).to('.fg-a2',{{rotation:{a[1]},duration:.12,yoyo:true,repeat:3}},{t+.18:.3f}).to('.fg-a2',{{rotation:0,duration:.25}},{t+.9:.3f});")


def coin(s, x0, y0, x1, y1, t, apex=220, r=22, dur=.7):
    i = s.id('c')
    s.svg.append(f"<circle id='{i}' r='{r}' fill='{GOLD}' stroke='{INK}' stroke-width='5' opacity='0'/>")
    s.tl(f"tl.set('#{i}',{{x:{x0},y:{y0},opacity:1,scale:1}},{t:.3f})"
         f".to('#{i}',{{x:{x1},duration:{dur},ease:'none'}},{t:.3f})"
         f".to('#{i}',{{y:{min(y0,y1)-apex},duration:{dur*.45:.3f},ease:'power2.out'}},{t:.3f})"
         f".to('#{i}',{{y:{y1},duration:{dur*.55:.3f},ease:'power2.in'}},{t+dur*.45:.3f})"
         f".to('#{i}',{{opacity:0,scale:.2,duration:.1}},{t+dur:.3f});")
    s.sfx.append(t + dur)


def build(out, gsap):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(gsap, out / 'gsap.min.js')
    s = Scene()
    add = s.svg.append

    # ---- background: cream grid that drifts, sun, clouds, ground ----
    add(f"<defs><pattern id='grid' width='60' height='60' patternUnits='userSpaceOnUse'><path d='M60 0H0V60' fill='none' stroke='#e6d6a8' stroke-width='2'/></pattern>"
        f"<clipPath id='bk'><path d='M{BX-130} {GY-330} L{BX-100} {GY-8} H{BX+100} L{BX+130} {GY-330}Z'/></clipPath></defs>"
        f"<rect width='{W}' height='{H}' fill='{BG}'/><rect id='gridr' x='0' y='0' width='{W+120}' height='{H}' fill='url(#grid)'/>")
    s.tl(f"tl.fromTo('#gridr',{{x:0}},{{x:-60,duration:3,ease:'none',repeat:{int(DUR/3)+1}}},0);")
    add(f"<g id='sun' opacity='0'><circle cx='900' cy='520' r='70' fill='#ffd84a' stroke='{INK}' stroke-width='8'/>"
        + ''.join(f"<path d='M900 {520-100} v-34' stroke='{INK}' stroke-width='8' stroke-linecap='round' transform='rotate({a} 900 520)'/>" for a in range(0, 360, 45)) + "</g>")
    s.tl("tl.set('#sun',{opacity:1},3.0).fromTo('#sun',{scale:.3,svgOrigin:'900 520'},{scale:1,duration:.5,ease:'back.out(2)'},3.0).to('#sun',{rotation:360,svgOrigin:'900 520',duration:20,ease:'none',repeat:3},3.5);")
    for k, (cx, cy) in enumerate(((620, 700), (860, 650), (760, 780))):
        add(f"<g id='cl{k}'><ellipse cx='{cx}' cy='{cy}' rx='90' ry='34' fill='#fff' stroke='{INK}' stroke-width='6'/><ellipse cx='{cx+50}' cy='{cy-26}' rx='50' ry='30' fill='#fff' stroke='{INK}' stroke-width='6'/></g>")
        s.tl(f"tl.fromTo('#cl{k}',{{x:{-60 if k%2==0 else 60}}},{{x:{60 if k%2==0 else -80},duration:{DUR},ease:'none'}},0);")
    add(f"<rect y='{GY}' width='{W}' height='{H-GY}' fill='#f1dfae'/><rect y='{GY}' width='{W}' height='8' fill='{INK}'/>")
    for k in range(18):  # ground ticks scroll to keep the floor alive
        add(f"<rect class='tick' x='{k*70}' y='{GY+36}' width='34' height='6' rx='3' fill='#d9c487'/>")
    s.tl(f"tl.fromTo('.tick',{{x:0}},{{x:-70,duration:1.4,ease:'none',repeat:{int(DUR/1.4)+1}}},0);")

    # ---- bucket + level + hole ----
    LEVEL = 290  # inner height drawn full
    add(f"<g clip-path='url(#bk)'><rect id='lvl' x='{BX-140}' y='{GY-LEVEL}' width='280' height='{LEVEL}' fill='{GOLD}' opacity='0'/>"
        + ''.join(f"<circle cx='{BX-100+(k%5)*50}' cy='{GY-30-(k//5)*45}' r='18' fill='#ffd84a' stroke='{INK}' stroke-width='4' opacity='.8' class='lc'/>" for k in range(30)) + "</g>")
    s.draw(f"M{BX-130} {GY-330} L{BX-100} {GY-8} H{BX+100} L{BX+130} {GY-330}", 0.6, .8, INK, 11)
    s.tl("tl.set('.lc',{opacity:0},0);")
    hole = s.id('h')
    add(f"<g id='{hole}' opacity='0'><ellipse cx='{HX-BX+BX}' cy='{GY-34}' rx='16' ry='11' fill='{INK}'/></g>")
    s.tl(f"tl.set('#{hole}',{{opacity:1}},4.6).fromTo('#{hole}',{{scale:0,svgOrigin:'{HX} {GY-34}'}},{{scale:1,duration:.3,ease:'back.out(3)'}},4.6);")

    # ---- kicker + keyword ----
    beats = [
        (0.2, 'IMAGINE', 'A BUCKET OF SAVINGS'), (1.9, '$1,000', 'YOUR CASH IN THE BUCKET'),
        (3.4, 'SAFE?', 'IT JUST SITS THERE'), (5.0, 'BUT', 'THE BUCKET HAS A TINY HOLE'),
        (6.4, '3%', 'INFLATION, EVERY YEAR'),
    ]
    yr_words = ['SLOWLY', 'QUIETLY', 'NO ALARM', 'STILL $1,000', 'BUT BUYS LESS', 'EVERY DAY', 'EVERY YEAR', 'NOBODY SEES', 'KEEPS LEAKING', '10 YEARS']
    for y in range(1, 11):
        beats.append((7.6 + (y - 1) * 1.9, yr_words[y - 1], f'YEAR {y}'))
    beats += [(26.8, '$744', 'WHAT $1,000 BUYS NOW'), (29.2, 'PATCH?', 'THE HOLE NEVER CLOSES'),
              (31.2, 'MOVE IT', 'INTO SOMETHING THAT GROWS'), (34.0, 'GROW', 'REAL RETURNS BEAT 3%'),
              (37.5, 'RISK', 'RETURNS ARE NOT GUARANTEED'), (41.0, 'CHECK', 'REAL = RETURN - INFLATION'),
              (44.0, 'BEAT 3%', 'OR YOU LOSE SLOWLY')]
    for k, (t, w, sub) in enumerate(beats):
        nxt = beats[k + 1][0] if k + 1 < len(beats) else DUR
        wi = s.text(540, 420, w, 170 if len(w) < 9 else 120 if len(w) < 14 else 92, INK)
        ki = s.text(540, 250, sub, 44, '#6f695a')
        s.show(wi, t, nxt - .02, origin="svgOrigin:'540 380'")
        s.tl(f"tl.fromTo('#{ki}',{{opacity:0,y:20}},{{opacity:1,y:0,duration:.25}},{t:.3f}).set('#{ki}',{{opacity:0}},{nxt-.02:.3f});")

    # ---- figure acts ----
    figure(s)
    walk(s, -150, FX0, 0.0, 1.5)
    s.tl(f"tl.set('.fg-x',{{x:{FX0}}},1.6);")
    gesture(s, 3.5, 'wave'); gesture(s, 5.6, 'point'); gesture(s, 10.0, 'shrug'); gesture(s, 16.2, 'shrug'); gesture(s, 22.0, 'point')
    s.tl("tl.to('.fg-mouth',{attr:{d:'M-14 -355 Q0 -368 14 -355'},duration:.3},9.5).to('.fg-mouth',{attr:{d:'M-14 -352 Q0 -372 14 -352'},duration:.3},18.0);")
    # coins from figure into bucket
    for k in range(5):
        coin(s, FX0 + 110, GY - 520, BX, GY - 330, 2.0 + k * .28, 220)
    s.tl(f"tl.set('#lvl',{{opacity:1}},2.55).fromTo('#lvl',{{attr:{{height:1,y:{GY-8}}}}},{{attr:{{height:{LEVEL},y:{GY-LEVEL}}},duration:.9,ease:'power2.out'}},2.0);")
    s.tl("tl.set('.lc',{opacity:.8},2.6);")

    # ---- the leak: drips + level drops each year ----
    t, k = 5.0, 0
    while t < 27.0:
        yr = max(0, min(10, (t - 7.6) / 1.9 + 1)) if t > 7.6 else 0
        r = 16 + yr * 1.6
        i = s.id('d')
        add(f"<path id='{i}' d='M0 -{r*1.6:.1f} Q{r:.1f} 0 0 {r:.1f} Q-{r:.1f} 0 0 -{r*1.6:.1f}Z' fill='{GOLD}' stroke='{INK}' stroke-width='4' opacity='0'/>")
        s.tl(f"tl.set('#{i}',{{x:{HX},y:{GY-30},opacity:1,scale:1}},{t:.3f}).to('#{i}',{{y:{GY+120},duration:.5,ease:'power2.in'}},{t:.3f}).to('#{i}',{{opacity:0,scale:.3,duration:.15}},{t+.5:.3f});")
        s.sfx.append(t + .5)
        t += .5 if k % 2 == 0 else .45
        k += 1
    for y in range(1, 11):
        ty = 7.6 + (y - 1) * 1.9
        lvl = LEVEL / (1 + INFL) ** y
        s.tl(f"tl.to('#lvl',{{attr:{{height:{lvl:.1f},y:{GY-lvl:.1f}}},duration:.6,ease:'power2.inOut'}},{ty:.3f});")
        # purchasing-power readout
        buys = round(1000 / (1 + INFL) ** y)
        ri = s.text(800, 1560, f'${buys:,}', 96, RED)
        s.show(ri, ty, ty + 1.9 if y < 10 else 31.4, origin="svgOrigin:'800 1520'")
        s.tl(f"tl.to('#bar',{{attr:{{width:{800*(1/(1+INFL)**y)/1.0:.1f}}},duration:.6,ease:'power2.inOut'}},{ty:.3f});")
    # readout panel
    add(f"<text x='280' y='1450' text-anchor='middle' font-size='42' fill='#6f695a' {FONT}>YOU HAVE</text>"
        f"<text x='800' y='1450' text-anchor='middle' font-size='42' fill='#6f695a' {FONT}>IT BUYS</text>")
    add(f"<text id='have' x='280' y='1560' text-anchor='middle' font-size='96' fill='{DGOLD}' opacity='0' {FONT}>$1,000</text>")
    s.tl("tl.set('#have',{opacity:1},2.9).fromTo('#have',{scale:.6,svgOrigin:'280 1520'},{scale:1,duration:.3,ease:'back.out(2)'},2.9);")
    add(f"<rect x='140' y='1650' width='800' height='34' rx='17' fill='#e6d6a8' stroke='{INK}' stroke-width='5'/>"
        f"<rect id='bar' x='140' y='1650' width='0' height='34' rx='17' fill='{RED}' opacity='0'/>")
    s.tl("tl.set('#bar',{opacity:1},7.6).fromTo('#bar',{attr:{width:0}},{attr:{width:800}},7.2);")
    # (bar starts full at year 0: re-set after the 0 -> 800 grow)
    add(f"<text x='540' y='1735' text-anchor='middle' font-size='30' fill='#6f695a' {FONT}>PURCHASING POWER OF $1,000 AT 3% INFLATION</text>")

    # ---- fix: patch, then a growing tree funded by the same coins ----
    s.draw(f"M{HX-34} {GY-34} h68", 29.4, .5, RED, 14)
    s.tl("tl.to('#lvl',{opacity:0,duration:.3},31.0);tl.to('.lc',{opacity:0,duration:.3},31.0);")
    TX = 880
    s.draw(f"M{TX} {GY} V{GY-300}", 32.2, .8, '#8b5a2b', 18)
    crown = s.id('cr')
    add(f"<circle id='{crown}' cx='{TX}' cy='{GY-380}' r='130' fill='{GREEN}' stroke='{INK}' stroke-width='9' opacity='0'/>")
    s.tl(f"tl.set('#{crown}',{{opacity:1}},33.0).fromTo('#{crown}',{{scale:0,svgOrigin:'{TX} {GY-330}'}},{{scale:1,duration:.9,ease:'back.out(1.8)'}},33.0);")
    for k in range(5):
        coin(s, BX, GY - 340, TX + rndx(k), GY - 400 - 20 * k, 31.4 + k * .35, 200, 20, .8)
    for k in range(7):
        i = s.id('f')
        cx, cy = TX + [-70, 20, 90, -20, 60, -90, 0][k], GY - 380 + [-60, -90, -30, 20, 50, 10, -20][k]
        add(f"<circle id='{i}' cx='{cx}' cy='{cy}' r='20' fill='{GOLD}' stroke='{INK}' stroke-width='5' opacity='0'/>")
        s.tl(f"tl.set('#{i}',{{opacity:1}},{34.3+k*.45:.3f}).fromTo('#{i}',{{scale:0,svgOrigin:'{cx} {cy}'}},{{scale:1,duration:.3,ease:'back.out(3)'}},{34.3+k*.45:.3f});")
    s.tl(f"tl.to('#{crown}',{{rotation:3,svgOrigin:'{TX} {GY}',duration:.9,yoyo:true,repeat:6,ease:'sine.inOut'}},34.0);")
    # tree readout
    add(f"<text id='grow' x='800' y='1560' text-anchor='middle' font-size='96' fill='{GREEN}' opacity='0' {FONT}>GROWS</text>")
    s.tl("tl.set('#grow',{opacity:1},31.4).fromTo('#grow',{scale:.6,svgOrigin:'800 1520'},{scale:1,duration:.3,ease:'back.out(2)'},31.4);")
    s.tl("tl.to('#bar',{attr:{width:800},duration:2,ease:'power2.inOut',fill:'%s'},34.0);" % GREEN)
    add(f"<text x='540' y='1860' text-anchor='middle' font-size='28' fill='#6f695a' {FONT}>EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.</text>")
    s.tl(f"tl.fromTo('.stage',{{scale:1}},{{scale:1.03,duration:{DUR},ease:'none',svgOrigin:'540 960'}},0);")

    doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>html,body{{margin:0;background:{BG};overflow:hidden}}svg{{display:block}}</style><body>"
           f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><g class='stage'>{''.join(s.svg)}</g></svg>"
           f"<script>const tl=gsap.timeline({{paused:true}});{''.join(s.js)}window.__timelines={{trending:tl}};</script></body></html>")
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': DUR, 'width': W, 'height': H}))
    audio(out / 'sfx.wav', s.sfx)
    return {'out': str(out), 'duration': DUR, 'sfx': len(s.sfx)}


def rndx(k):
    return [-60, 40, 80, -30, 10][k]


def audio(path, hits, sr=44100):
    n = int(DUR * sr)
    sig = 0.04 * np.sin(2 * np.pi * 98 * np.arange(n) / sr)
    for i, t in enumerate(hits):
        k = np.arange(int(.14 * sr)); f = 1700 if i % 2 else 1300
        a = int(t * sr)
        if a >= n: continue
        tick = (0.25 * np.sin(2 * np.pi * f * k / sr) * np.exp(-k / (.03 * sr)))[:n - a]
        sig[a:a + len(tick)] += tick
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sig, -1, 1) * 32000).astype('<i2').tobytes())


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--gsap', required=True)
    a = ap.parse_args(); print(json.dumps(build(a.out, a.gsap)))
