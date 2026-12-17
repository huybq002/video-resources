"""Line-drawing metaphor explainer (style study of a lone stick figure + one big word per beat).

Grammar studied (data/ref-findings-v1.md, nolledge): one horizon line, a lone
figure acting out a metaphor, drawings that DRAW ON, one huge keyword per beat
with a tiny kicker line, a new beat every ~1.5-2 s, constant ambient motion.
Original story and artwork: "the savings bucket with a 3% hole".

    python3 scripts/trending/nolledge/nolledge_pack.py --out OUT --gsap gsap.min.js [--format landscape|portrait] [--theme dark|light]
Render: scripts/trending/examples/inflation/render.py --site OUT --audio OUT/sfx.wav --out OUT/v.mp4
"""
import argparse, json, random, shutil, sys, wave
from pathlib import Path
import numpy as np

W, H, GY = 1080, 1920, 1160           # portrait world; landscape reuses the same world, re-framed
FONT = "font-family='Inter,Helvetica,Arial,sans-serif' font-weight='800'"
THEMES = {
    # dark = faithful to the studied reference: monochrome white line art on black
    'dark': dict(BG='#000', INK='#f5f5f5', GOLD='#000', RED='#f5f5f5', GREY='#9a9a9a', BLUE='#f5f5f5', GREEN='#f5f5f5',
                 DGOLD='#f5f5f5', SOLID='#000', FLOOR='#000', SUB='#b5b5b5', COIN='#000', STROKE=6, FSTROKE=4, LABEL='#cfcfcf'),
    'light': dict(BG='#fbf1d6', INK='#2a2724', GOLD='#f2b705', RED='#e8503a', GREY='#8c8573', BLUE='#3b82c4', GREEN='#2e9e6b',
                  DGOLD='#b97d00', SOLID='#fff8e6', FLOOR='#f1dfae', SUB='#6f695a', COIN='#fff8e6', STROKE=6, FSTROKE=4, LABEL='#6f695a'),
}
BG = INK = GOLD = RED = GREY = BLUE = GREEN = DGOLD = SOLID = FLOOR = SUB = COIN = LABEL = ''
STROKE = FSTROKE = 6
DARK = True
FMT = 'portrait'


def set_theme(theme, fmt):
    global BG, INK, GOLD, RED, GREY, BLUE, GREEN, DGOLD, SOLID, FLOOR, SUB, COIN, LABEL, STROKE, FSTROKE, DARK, FMT
    p = THEMES[theme]
    BG, INK, GOLD, RED, GREY, BLUE, GREEN, DGOLD = (p[k] for k in ('BG', 'INK', 'GOLD', 'RED', 'GREY', 'BLUE', 'GREEN', 'DGOLD'))
    SOLID, FLOOR, SUB, COIN, LABEL, STROKE, FSTROKE = (p[k] for k in ('SOLID', 'FLOOR', 'SUB', 'COIN', 'LABEL', 'STROKE', 'FSTROKE'))
    DARK, FMT = theme == 'dark', fmt
FX0, BX, HX = 250, 690, 640            # figure rest x, bucket x, hole x
INFL = 0.03
DUR = 47.0
AMOUNT, CUR = 1000, '$'
# every on-screen word of the story; a spec (specs/trending/.../nolledge.json) replaces any of these keys.
# Placeholders: {amt} start amount, {rate} percent, {buys} what it buys after 10 years, {cur} currency.
TEXT = {
    'intro': [['IMAGINE', 'A BUCKET OF SAVINGS'], ['{amt}', 'YOUR CASH IN THE BUCKET'], ['SAFE?', 'IT JUST SITS THERE'],
              ['BUT', 'THE BUCKET HAS A TINY HOLE'], ['{rate}%', 'INFLATION, EVERY YEAR']],
    'years': ['SLOWLY', 'QUIETLY', 'NO ALARM', 'STILL {amt}', 'BUT BUYS LESS', 'EVERY DAY', 'EVERY YEAR', 'NOBODY SEES', 'KEEPS LEAKING', '10 YEARS'],
    'year_label': 'YEAR {n}',
    'outro': [['{buys}', 'WHAT {amt} BUYS NOW'], ['PATCH?', 'THE HOLE NEVER CLOSES'], ['MOVE IT', 'INTO SOMETHING THAT GROWS'],
              ['GROW', 'REAL RETURNS BEAT {rate}%'], ['RISK', 'RETURNS ARE NOT GUARANTEED'], ['CHECK', 'REAL = RETURN - INFLATION'],
              ['BEAT {rate}%', 'OR YOU LOSE SLOWLY']],
    'have': 'YOU HAVE', 'buys': 'IT BUYS', 'grows': 'GROWS',
    'bar': 'PURCHASING POWER OF {amt} AT {rate}% INFLATION', 'note': 'EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.',
}


def money(v):
    return f"{CUR}{v:,}" if CUR in ('$', '€', '£') else f"{v:,}".replace(',', '.') + CUR


def fill(s, **kw):
    return s.format(amt=money(AMOUNT), rate=int(INFL * 100) if abs(INFL * 100 - round(INFL * 100)) < 1e-9 else round(INFL * 100, 1),
                    buys=money(round(AMOUNT / (1 + INFL) ** 10)), cur=CUR, **kw)


class Scene:
    """Collects SVG + GSAP calls. All motion is on one paused, seekable timeline."""
    def __init__(self):
        self.svg, self.js, self.n, self.rnd, self.sfx = [], [], 0, random.Random(3), []

    def id(self, p='e'):
        self.n += 1
        return f'{p}{self.n}'

    def tl(self, code):
        self.js.append(code)

    def draw(self, d, t, dur=.6, col=None, sw=None, fill='none', ease='power2.out'):
        """Path that draws on (pathLength-normalised dash)."""
        col, sw = col or INK, sw or STROKE
        i = self.id('p')
        self.svg.append(f"<path id='{i}' d='{d}' pathLength='1' stroke='{col}' stroke-width='{sw}' fill='{fill}' stroke-linecap='round' stroke-linejoin='round' stroke-dasharray='1' stroke-dashoffset='1' opacity='0'/>")
        self.tl(f"tl.set('#{i}',{{opacity:1}},{t:.3f}).to('#{i}',{{strokeDashoffset:0,duration:{dur},ease:'{ease}'}},{t:.3f});")
        return i

    def text(self, x, y, s, size, fill=None, anchor='middle'):
        fill = fill or INK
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
        f"<g class='{name}-x'><g transform='translate(0 {GY}) scale(1.45)' stroke='{INK}' stroke-width='{FSTROKE}' stroke-linecap='round' fill='none'>"
        f"<g class='{name}-c'><g class='{name}-b'><g transform='translate(0 -200)'><g class='{name}-l1'><path d='M0 0 L-8 100 L-20 200'/></g><g class='{name}-l2'><path d='M0 0 L8 100 L20 200'/></g></g>"
        f"<path d='M0 -200 L0 -330'/><g class='{name}-head'><circle cx='0' cy='-376' r='42' fill='{SOLID}' stroke='{INK}' stroke-width='{FSTROKE+1}'/>"
        + "</g>"
        f"<g transform='translate(0 -310)'><g class='{name}-a1'><path d='M0 0 L-55 70'/></g><g class='{name}-a2'><path d='M0 0 L58 62'/>" + f"<path d='M58 62 L178 6' stroke-width='3'/>" + f"</g></g></g></g></g></g>")
    s.tl("gsap.set(['.fg-l2','.fg-a2'],{transformOrigin:'0% 0%'});gsap.set(['.fg-l1','.fg-a1'],{transformOrigin:'100% 0%'});gsap.set('.fg-head',{svgOrigin:'0 -334'});")
    s.tl("tl.to('.fg-b',{y:-6,duration:.4,yoyo:true,repeat:%d,ease:'sine.inOut'},0);" % int(DUR / .4))


class Actor:
    """Acts the figure like the reference: walks with swinging arms, crouches to inspect, cheers, shrugs,
    scratches its head, points the rod. Every pose is an explicit fromTo from tracked state, so any
    frame can be rendered independently (parallel render segments)."""
    REST = (0, 0)

    def __init__(self, s, x=-150):
        self.s, self.x, self.a1, self.a2, self.crouched, self.head = s, x, 0, 0, False, 0

    def _tw(self, sel, frm, to, t, dur, ease='power2.out', extra=''):
        self.s.tl(f"tl.fromTo('{sel}',{{{frm}}},{{{to},duration:{dur:.3f},ease:'{ease}'{extra}}},{t:.3f});")

    def walk(self, x1, t0, t1):
        n = max(2, int((t1 - t0) / .28))
        self._tw('.fg-x', f'x:{self.x}', f'x:{x1}', t0, t1 - t0, 'power1.inOut')
        self._tw('.fg-l1', 'rotation:-24', 'rotation:24', t0, .28, 'sine.inOut', f',yoyo:true,repeat:{n}')
        self._tw('.fg-l2', 'rotation:24', 'rotation:-24', t0, .28, 'sine.inOut', f',yoyo:true,repeat:{n}')
        self._tw('.fg-a1', f'rotation:{self.a1 - 22}', f'rotation:{self.a1 + 22}', t0, .28, 'sine.inOut', f',yoyo:true,repeat:{n}')
        self.s.tl(f"tl.to(['.fg-l1','.fg-l2'],{{rotation:0,duration:.2}},{t1:.3f});tl.to('.fg-a1',{{rotation:{self.a1},duration:.2}},{t1:.3f});")
        self.x = x1

    def arms(self, t, a1=None, a2=None, dur=.25):
        if a1 is not None:
            self._tw('.fg-a1', f'rotation:{self.a1}', f'rotation:{a1}', t, dur); self.a1 = a1
        if a2 is not None:
            self._tw('.fg-a2', f'rotation:{self.a2}', f'rotation:{a2}', t, dur); self.a2 = a2

    def crouch(self, t, on=True):
        if on == self.crouched:
            return
        self._tw('.fg-c', f'y:{0 if on else 80}', f'y:{80 if on else 0}', t, .3)
        self._tw('.fg-l1,.fg-l2', f'scaleY:{1 if on else .62}', f'scaleY:{.62 if on else 1}', t, .3)
        self.crouched = on

    def look(self, t, rot):
        self._tw('.fg-head', f'rotation:{self.head}', f'rotation:{rot}', t, .3); self.head = rot

    def hop(self, t):
        self.s.tl(f"tl.fromTo('.fg-c',{{y:{80 if self.crouched else 0}}},{{y:{(80 if self.crouched else 0) - 22},duration:.16,yoyo:true,repeat:1,ease:'power2.out'}},{t:.3f});")

    def shake(self, t, arm='a2', amp=14, n=5):
        cur = self.a2 if arm == 'a2' else self.a1
        self.s.tl(f"tl.fromTo('.fg-{arm}',{{rotation:{cur - amp}}},{{rotation:{cur + amp},duration:.09,yoyo:true,repeat:{n},ease:'sine.inOut'}},{t:.3f});tl.set('.fg-{arm}',{{rotation:{cur}}},{t + .09 * (n + 1) + .01:.3f});")


def backdrop(s, add, x0, x1):
    """Three parallax layers behind the action (slowest first): town skyline, rolling hills, picket fence,
    plus birds. Outlined, low-contrast, seamless loops, so the objects in front stay the focus."""
    rnd = random.Random(5)
    PW = 720
    widths, x = [], 0
    while x < PW - 120:
        widths.append(rnd.choice((90, 110, 130)))
        x += widths[-1]
    widths.append(PW - x)
    n = int((x1 - x0) // PW) + 3
    # skyline
    for layer, (period, dur, op) in enumerate(((PW, 36, .30),)):
        parts, bx = [], 0
        for w in widths:
            h = rnd.randint(150, 360)
            parts.append(f"<rect x='{bx}' y='{GY-h}' width='{w}' height='{h}' fill='{SOLID}' stroke='{INK}' stroke-width='3'/>")
            for r in range(h // 48):
                for c in range(max(1, (w - 20) // 30)):
                    if rnd.random() < .75:
                        parts.append(f"<rect x='{bx+14+c*30}' y='{GY-h+16+r*48}' width='12' height='18' fill='none' stroke='{INK}' stroke-width='2'/>")
            if rnd.random() < .5:
                parts.append(f"<path d='M{bx+w/2} {GY-h} v-46 m-10 14 h20' stroke='{INK}' stroke-width='3' fill='none'/>")
            bx += w
        add(f"<g class='sky' opacity='{op}'>" + ''.join(f"<g transform='translate({x0 + k*PW} 0)'>{''.join(parts)}</g>" for k in range(n)) + "</g>")
        s.tl(f"tl.fromTo('.sky',{{x:0}},{{x:-{PW},duration:{dur},ease:'none',repeat:{int(DUR/dur)+1}}},0);")
    # hills
    HP = 540
    add(f"<g class='hill' opacity='.38' fill='none' stroke='{INK}' stroke-width='4'>" + ''.join(
        f"<path d='M{x0 + k*HP} {GY} q{HP/4} -120 {HP/2} 0 t{HP/2} 0'/>" for k in range(n * 2)) + "</g>")
    s.tl(f"tl.fromTo('.hill',{{x:0}},{{x:-{HP},duration:20,ease:'none',repeat:{int(DUR/20)+1}}},0);")
    # picket fence
    FP = 480
    add(f"<g class='fence' opacity='.42' fill='none' stroke='{INK}' stroke-width='3'>" + ''.join(
        f"<path d='M{x0 + k*FP} {GY-30} H{x0 + (k+1)*FP} M{x0 + k*FP} {GY-62} H{x0 + (k+1)*FP}'/>" + ''.join(
            f"<path d='M{x0 + k*FP + i*60} {GY} v-76 l7 -11 l7 11 v76'/>" for i in range(8)) for k in range(n)) + "</g>")
    s.tl(f"tl.fromTo('.fence',{{x:0}},{{x:-{FP},duration:12,ease:'none',repeat:{int(DUR/12)+1}}},0);")
    # birds
    for i in range(3):
        y = 500 + i * 26
        add(f"<g class='bird' id='bd{i}'><path d='M-30 0 Q-15 -22 0 0 Q15 -22 30 0' stroke='{INK}' stroke-width='4.5' fill='none' stroke-linecap='round'/></g>")
        s.tl(f"tl.fromTo('#bd{i}',{{x:{x0 - 60 - i*160},y:{y}}},{{x:{x1 + 80},y:{y - 40 + i*20},duration:{13 + i*3},ease:'none',repeat:{int(DUR/(13+i*3))+1}}},{i*.8});")
        s.tl(f"tl.fromTo('#bd{i} path',{{scaleY:1,transformOrigin:'50% 100%'}},{{scaleY:-.7,duration:.22,yoyo:true,repeat:{int(DUR/.22)},ease:'sine.inOut'}},0);")


def coin(s, x0, y0, x1, y1, t, apex=220, r=22, dur=.7):
    i = s.id('c')
    s.svg.append(f"<circle id='{i}' r='{r}' fill='{COIN}' stroke='{INK}' stroke-width='5' opacity='0'/>")
    s.tl(f"tl.set('#{i}',{{x:{x0},y:{y0},opacity:1,scale:1}},{t:.3f})"
         f".to('#{i}',{{x:{x1},duration:{dur},ease:'none'}},{t:.3f})"
         f".to('#{i}',{{y:{min(y0,y1)-apex},duration:{dur*.45:.3f},ease:'power2.out'}},{t:.3f})"
         f".to('#{i}',{{y:{y1},duration:{dur*.55:.3f},ease:'power2.in'}},{t+dur*.45:.3f})"
         f".to('#{i}',{{opacity:0,scale:.2,duration:.1}},{t+dur:.3f});")
    s.sfx.append(t + dur)


def build(out, gsap, fmt='portrait', theme='light', voice=None, spec=None):
    global INFL, AMOUNT, CUR, TEXT
    if spec:
        INFL, AMOUNT, CUR = spec.get('rate', 3) / 100, spec.get('amount', 1000), spec.get('currency', '$')
        TEXT = {**TEXT, **spec.get('text', {})}
    set_theme(theme, fmt)
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(gsap, out / 'gsap.min.js')
    land = fmt == 'landscape'
    SW, SH = (1920, 1080) if land else (W, H)
    K = 1.15 if land else 1.0
    ox, oy = (round(960 - 590 * K), round(864 - GY * K)) if land else (0, 0)   # world -> screen offset
    s = Scene()
    add = s.svg.append
    rnd = random.Random(11)

    # ---------- screen space: background, drifting specks ----------
    add(f"<defs><clipPath id='bk'><path d='M{BX-130} {GY-330} L{BX-100} {GY-8} H{BX+100} L{BX+130} {GY-330}Z'/></clipPath>"
        f"<linearGradient id='fade' gradientUnits='userSpaceOnUse' x1='{-ox/K}' x2='{(SW-ox)/K}' y1='0' y2='0'><stop offset='0' stop-color='{INK}'/><stop offset='.82' stop-color='{INK}'/><stop offset='1' stop-color='{INK}' stop-opacity='0'/></linearGradient></defs>"
        f"<rect width='{SW}' height='{SH}' fill='{BG}'/>")
    if not DARK:
        add(f"<defs><pattern id='grid' width='60' height='60' patternUnits='userSpaceOnUse'><path d='M60 0H0V60' fill='none' stroke='#e6d6a8' stroke-width='2'/></pattern></defs><rect id='gridr' width='{SW+120}' height='{SH}' fill='url(#grid)'/>")
        s.tl(f"tl.fromTo('#gridr',{{x:0}},{{x:-60,duration:3,ease:'none',repeat:{int(DUR/3)+1}}},0);")
    for k in range(70 if DARK else 0):   # faint dust that twinkles and drifts, like the reference
        x, y, r = rnd.randint(0, SW), rnd.randint(0, SH), rnd.choice((1.2, 1.6, 2.2))
        add(f"<circle class='dust' cx='{x}' cy='{y}' r='{r}' fill='#fff' opacity='.5'/>")
    if DARK:
        s.tl(f"tl.fromTo('.dust',{{opacity:.15}},{{opacity:.75,duration:1.1,yoyo:true,repeat:{int(DUR/1.1)},ease:'sine.inOut',stagger:.07}},0);")
        s.tl(f"tl.fromTo('.dust',{{y:0}},{{y:-30,duration:{DUR},ease:'none'}},0);")

    add(f"<g transform='translate({ox} {oy}) scale({K})'><g class='cam'><g class='stage'>")
    backdrop(s, add, -ox / K - 200, (SW - ox) / K + 200)
    # ground: full-width line that fades out on the right, pebbles and grass tufts scrolling
    add(f"<path d='M{-ox/K-200} {GY} H{(SW-ox)/K+200}' stroke='url(#fade)' stroke-width='{STROKE-1 if DARK else 8}'/>")
    if not DARK:
        add(f"<rect x='{-ox/K-200}' y='{GY+4}' width='{SW/K+400}' height='{H}' fill='{FLOOR}'/>")
    for k in range(0, int(SW / K) + 400, 90):
        x = k - ox / K - 200
        if k % 180 == 0:
            add(f"<path class='tick' d='M{x} {GY-2} q4 -22 10 -4 M{x+12} {GY-2} q6 -28 12 -2' stroke='{INK}' stroke-width='3' fill='none' stroke-linecap='round'/>")
        else:
            add(f"<ellipse class='tick' cx='{x}' cy='{GY-5}' rx='14' ry='5' fill='{SOLID}' stroke='{INK}' stroke-width='3'/>")
    s.tl(f"tl.fromTo('.tick',{{x:0}},{{x:-180,duration:3.2,ease:'none',repeat:{int(DUR/3.2)+1}}},0);")
    if not DARK:
        add(f"<g id='sun' opacity='0'><circle cx='900' cy='520' r='70' fill='#ffd84a' stroke='{INK}' stroke-width='8'/>"
            + ''.join(f"<path d='M900 {520-100} v-34' stroke='{INK}' stroke-width='8' stroke-linecap='round' transform='rotate({a} 900 520)'/>" for a in range(0, 360, 45)) + "</g>")
        for k, (cx, cy) in enumerate(((540, 600), (800, 770))):
            add(f"<g id='cl{k}'><ellipse cx='{cx}' cy='{cy}' rx='80' ry='30' fill='{SOLID}' stroke='{INK}' stroke-width='5'/><ellipse cx='{cx+44}' cy='{cy-24}' rx='44' ry='27' fill='{SOLID}' stroke='{INK}' stroke-width='5'/></g>")
            s.tl(f"tl.fromTo('#cl{k}',{{x:{-20 if k==0 else 20}}},{{x:{20 if k==0 else -20},duration:{DUR},ease:'none'}},0);")
        s.tl("tl.set('#sun',{opacity:1},3.0).fromTo('#sun',{scale:.3,svgOrigin:'900 520'},{scale:1,duration:.5,ease:'back.out(2)'},3.0).to('#sun',{rotation:360,svgOrigin:'900 520',duration:20,ease:'none',repeat:3},3.5);")

    # ---------- bucket, coins, hole ----------
    LEVEL = 290
    lvl_fill = SOLID
    add(f"<g clip-path='url(#bk)'><rect id='lvl' x='{BX-140}' y='{GY-LEVEL}' width='280' height='{LEVEL}' fill='{lvl_fill}' opacity='0'/>"
        + ''.join(f"<circle cx='{BX-100+(k%5)*50}' cy='{GY-30-(k//5)*45}' r='18' fill='{COIN}' stroke='{INK}' stroke-width='4' opacity='.9' class='lc'/>" for k in range(30))
        + f"<rect id='surf' x='{BX-140}' y='{GY-LEVEL}' width='280' height='4' fill='{INK}' opacity='0'/>" + "</g>")
    s.draw(f"M{BX-130} {GY-330} L{BX-100} {GY-8} H{BX+100} L{BX+130} {GY-330}", 0.6, .8, INK)
    s.tl("tl.set('.lc',{opacity:0},0);")
    hole = s.id('h')
    add(f"<g id='{hole}' opacity='0'><ellipse cx='{HX}' cy='{GY-34}' rx='16' ry='11' fill='{INK if not DARK else BG}' stroke='{INK}' stroke-width='4'/></g>")
    s.tl(f"tl.set('#{hole}',{{opacity:1}},4.6).fromTo('#{hole}',{{scale:0,svgOrigin:'{HX} {GY-34}'}},{{scale:1,duration:.3,ease:'power2.out'}},4.6);")

    # ---------- figure ----------
    figure(s)
    A = Actor(s, x=10)
    A.walk(FX0, 0.0, 1.5)
    s.tl(f"tl.set('.fg-x',{{x:{FX0}}},1.6);")
    A.arms(1.6, a1=-10, a2=-10)
    for k in range(5):                                    # throw coins into the bucket
        A.arms(2.0 + k * .28, a2=-75, dur=.1); A.arms(2.0 + k * .28 + .12, a2=-10, dur=.12)
    A.arms(3.4, a1=104, a2=-75); A.hop(3.45); A.hop(3.8)   # "SAFE?": cheers, arms up
    A.arms(4.5, a1=0, a2=-10)
    A.walk(430, 4.5, 5.2)                                  # walks over to see the hole
    A.crouch(5.3); A.look(5.3, 14); A.arms(5.3, a2=-5); A.shake(5.9, 'a2', 6, 3)
    A.crouch(7.4, False); A.look(7.4, 0)
    A.walk(330, 7.4, 8.2)
    A.arms(9.4, a1=40, a2=-40); A.arms(10.4, a1=0, a2=-10)                       # year 2: shrug
    A.arms(11.4, a1=95); A.shake(11.7, 'a1', 10, 5); A.arms(12.8, a1=0)        # year 3: scratches head
    A.look(13.2, -10); A.arms(13.3, a2=-55); A.arms(14.8, a2=-10); A.look(14.9, 0) # year 4: points at bucket
    A.arms(15.2, a1=40, a2=-40); A.arms(16.2, a1=0, a2=-10)                      # year 5: shrug
    A.look(17.0, 12); A.look(18.2, 0)                                           # year 6: looks down
    A.arms(19.0, a1=95); A.shake(19.3, 'a1', 10, 5); A.arms(20.4, a1=0)        # year 7
    A.arms(21.0, a1=40, a2=-40); A.arms(22.0, a1=0, a2=-10)                      # year 8
    A.arms(22.9, a2=-55); A.arms(24.4, a2=-10)                                  # year 9: points
    A.look(25.0, 16); A.arms(25.0, a1=-12)                                       # year 10: slumps
    A.look(26.8, 0); A.arms(26.8, a1=0)
    A.walk(470, 26.9, 28.8)
    A.crouch(29.0); A.look(29.0, 14); A.arms(29.0, a2=0); A.shake(29.4, 'a2', 10, 4)  # patches the hole
    A.crouch(30.8, False); A.look(30.8, 0)
    A.arms(34.4, a1=72, a2=-75); A.hop(34.5); A.hop(34.9)                      # tree grows: cheers
    A.arms(36.2, a1=0, a2=-55); A.arms(38.0, a2=-10)                              # points at tree
    A.arms(41.0, a1=40, a2=-40); A.arms(42.5, a1=0, a2=-10)
    A.hop(44.2)
    for k in range(5):
        coin(s, FX0 + 100, GY - 400, BX, GY - 330, 2.0 + k * .28, 230)
    s.tl(f"tl.set('#lvl',{{opacity:1}},2.55).fromTo('#lvl',{{attr:{{height:1,y:{GY-8}}}}},{{attr:{{height:{LEVEL},y:{GY-LEVEL}}},duration:.9,ease:'power2.out'}},2.0);")
    s.tl("tl.set('.lc',{opacity:.9},2.6);")
    if True:
        s.tl(f"tl.set('#surf',{{opacity:1}},2.55).fromTo('#surf',{{attr:{{y:{GY-8}}}}},{{attr:{{y:{GY-LEVEL}}},duration:.9,ease:'power2.out'}},2.0);")

    # ---------- the leak ----------
    t, k = 5.0, 0
    while t < 27.0:
        yr = max(0, min(10, (t - 7.6) / 1.9 + 1)) if t > 7.6 else 0
        r = 16 + yr * 1.6
        i = s.id('d')
        add(f"<path id='{i}' d='M0 -{r*1.6:.1f} Q{r:.1f} 0 0 {r:.1f} Q-{r:.1f} 0 0 -{r*1.6:.1f}Z' fill='{COIN}' stroke='{INK}' stroke-width='4' opacity='0'/>")
        s.tl(f"tl.set('#{i}',{{x:{HX},y:{GY-30},opacity:1,scale:1}},{t:.3f}).to('#{i}',{{y:{GY+120},duration:.5,ease:'power2.in'}},{t:.3f}).to('#{i}',{{opacity:0,scale:.3,duration:.15}},{t+.5:.3f});")
        s.sfx.append(t + .5)
        t += .5 if k % 2 == 0 else .45
        k += 1
    for y in range(1, 11):
        ty = 7.6 + (y - 1) * 1.9
        lvl = LEVEL / (1 + INFL) ** y
        s.tl(f"tl.to('#lvl',{{attr:{{height:{lvl:.1f},y:{GY-lvl:.1f}}},duration:.6,ease:'power2.inOut'}},{ty:.3f});")
        if True:
            s.tl(f"tl.to('#surf',{{attr:{{y:{GY-lvl:.1f}}},duration:.6,ease:'power2.inOut'}},{ty:.3f});")
    # tidy: coins ride the surface down by hiding rows that are above it
    for y in range(1, 11):
        ty = 7.6 + (y - 1) * 1.9
        lvl = LEVEL / (1 + INFL) ** y
        rows_hidden = int((LEVEL - lvl) // 45)
        for row in range(6 - rows_hidden, 6):
            s.tl(f"tl.to('.lc:nth-child({row*5+1}),.lc:nth-child({row*5+2}),.lc:nth-child({row*5+3}),.lc:nth-child({row*5+4}),.lc:nth-child({row*5+5})',{{opacity:0,duration:.3}},{ty+.2:.3f});")

    # ---------- fix: patch, then a tree ----------
    s.draw(f"M{HX-34} {GY-34} h68", 29.4, .5, INK, STROKE + 2)
    s.tl("tl.to('#lvl',{opacity:0,duration:.3},31.0);tl.to('.lc',{opacity:0,duration:.3},31.0);" + "tl.to('#surf',{opacity:0,duration:.3},31.0);")
    TX = 880 if not land else 930
    s.draw(f"M{TX} {GY} V{GY-300}", 32.2, .8, INK, STROKE + 4)
    crown = s.id('cr')
    leaves = ''.join(f"<path d='M{TX+dx} {GY-380+dy} q14 -20 30 -4' stroke='{INK}' stroke-width='4' fill='none' stroke-linecap='round'/>" for dx, dy in ((-60, -40), (10, -80), (30, 0), (-50, 30)))
    add(f"<g id='{crown}' opacity='0'><circle cx='{TX}' cy='{GY-380}' r='130' fill='{SOLID}' stroke='{INK}' stroke-width='{STROKE}'/>{leaves}</g>")
    s.tl(f"tl.set('#{crown}',{{opacity:1}},33.0).fromTo('#{crown}',{{scale:0,svgOrigin:'{TX} {GY-330}'}},{{scale:.82,duration:.9,ease:'power2.out'}},33.0);")
    for k in range(5):
        coin(s, BX, GY - 340, TX + rndx(k), GY - 400 - 20 * k, 31.4 + k * .35, 200, 20, .8)
    for k in range(7):
        i = s.id('f')
        cx, cy = TX + [-70, 20, 90, -20, 60, -90, 0][k], GY - 380 + [-60, -90, -30, 20, 50, 10, -20][k]
        add(f"<circle id='{i}' cx='{cx}' cy='{cy}' r='20' fill='{COIN}' stroke='{INK}' stroke-width='5' opacity='0'/>")
        s.tl(f"tl.set('#{i}',{{opacity:1}},{34.3+k*.45:.3f}).fromTo('#{i}',{{scale:0,svgOrigin:'{cx} {cy}'}},{{scale:1,duration:.3,ease:'power2.out'}},{34.3+k*.45:.3f});")
    s.tl(f"tl.to('#{crown}',{{rotation:3,svgOrigin:'{TX} {GY}',duration:.9,yoyo:true,repeat:6,ease:'sine.inOut'}},34.0);")
    # camera: slow push-in on the world, nothing else
    s.tl(f"tl.fromTo('.stage',{{scale:1,svgOrigin:'{540} {GY-300}'}},{{scale:1.04,duration:{DUR},ease:'none'}},0);")
    # camera moves on its own group: punch in on the hole, on the patch and on the tree, then back out
    s.tl("gsap.set('.cam',{svgOrigin:'0 0'});")
    for (ti, tj, tk, tl_, k, ox_, oy_) in ((4.9, 5.6, 7.2, 7.9, 1.3, 560, GY - 120), (28.8, 29.4, 30.8, 31.4, 1.3, 560, GY - 120), (33.0, 33.8, 36.5, 37.2, 1.2, 880, GY - 150)):
        # zoom about (ox_, oy_) without changing the transform origin: scale k plus the matching offset
        dx, dy = ox_ * (1 - k), oy_ * (1 - k)
        s.tl(f"tl.fromTo('.cam',{{scale:1,x:0,y:0}},{{scale:{k},x:{dx:.1f},y:{dy:.1f},duration:{tj-ti:.2f},ease:'power2.inOut'}},{ti:.2f});"
             f"tl.fromTo('.cam',{{scale:{k},x:{dx:.1f},y:{dy:.1f}}},{{scale:1,x:0,y:0,duration:{tl_-tk:.2f},ease:'power2.inOut'}},{tk:.2f});")
        # sky props would ride up into the headline while zoomed: fade them out for the shot
        s.tl(f"tl.to('#cl0,#cl1,#sun,.bird',{{opacity:0,duration:.3}},{ti:.2f});tl.to('{'#sun,.bird' if tl_ > 30 else '#cl0,#cl1,#sun,.bird'}',{{opacity:1,duration:.4}},{tl_-.2:.2f});")  # clouds stay gone once the tree is up: they would sit on it
    add("</g></g></g>")

    # ---------- screen space: kicker + keyword (reference: top, right of centre), readouts ----------
    tx, ky, wy, wsize = (int(SW * .70), int(SH * .085), int(SH * .205), int(SH * .125)) if land else (540, 190, 345, 150)
    T0 = [0.2, 1.9, 3.4, 5.0, 6.4]
    beats = [(T0[i], fill(w), fill(sub)) for i, (w, sub) in enumerate(TEXT['intro'])]
    for y in range(1, 11):
        beats.append((7.6 + (y - 1) * 1.9, fill(TEXT['years'][y - 1]), fill(TEXT['year_label'], n=y)))
    T1 = [26.8, 29.2, 31.2, 34.0, 37.5, 41.0, 44.0]
    beats += [(T1[i], fill(w), fill(sub)) for i, (w, sub) in enumerate(TEXT['outro'])]
    for k, (t, w, sub) in enumerate(beats):
        nxt = beats[k + 1][0] if k + 1 < len(beats) else DUR
        size = wsize if len(w) < 9 else int(wsize * .72) if len(w) < 14 else int(wsize * .55)
        wi = s.text(tx, wy, w, size, INK)
        ki = s.text(tx, ky, sub, 26 if land else 44, SUB)
        s.svg[-1] = s.svg[-1].replace("font-weight='800'", f"font-weight='600' letter-spacing='{6 if land else 8}'")
        s.show(wi, t, nxt - .02, pop=False)
        s.tl(f"tl.fromTo('#{wi}',{{y:14}},{{y:0,duration:.28,ease:'power2.out'}},{t:.3f});")
        s.tl(f"tl.fromTo('#{ki}',{{opacity:0}},{{opacity:1,duration:.25}},{t:.3f}).set('#{ki}',{{opacity:0}},{nxt-.02:.3f});")

    lx, rx = (700, 1220) if land else (280, 800)
    ly, ny = (930, 1010) if land else (1450, 1560)
    nsz = 72 if land else 96
    nsz = min(nsz, int((470 if land else 400) / (max(len(money(AMOUNT)), len(money(round(AMOUNT / (1 + INFL) ** 10)))) * .64)))   # long currencies (VND) still fit the panel
    add(f"<text x='{lx}' y='{ly}' text-anchor='middle' font-size='{26 if land else 42}' letter-spacing='4' fill='{SUB}' {FONT}>{TEXT['have']}</text>"
        f"<text x='{rx}' y='{ly}' text-anchor='middle' font-size='{26 if land else 42}' letter-spacing='4' fill='{SUB}' {FONT}>{TEXT['buys']}</text>")
    add(f"<text id='have' x='{lx}' y='{ny}' text-anchor='middle' font-size='{nsz}' fill='{DGOLD}' opacity='0' {FONT}>{money(AMOUNT)}</text>")
    s.tl(f"tl.set('#have',{{opacity:1}},2.9).fromTo('#have',{{y:14}},{{y:0,duration:.3,ease:'power2.out'}},2.9);")
    bx0, by0, BARW = (610, 1046, 700) if land else (140, 1650, 800)
    for y in range(1, 11):
        ty = 7.6 + (y - 1) * 1.9
        buys = round(AMOUNT / (1 + INFL) ** y)
        ri = s.text(rx, ny, money(buys), nsz, RED)
        s.show(ri, ty, ty + 1.9 if y < 10 else 31.4, pop=False)
        s.tl(f"tl.fromTo('#{ri}',{{y:14}},{{y:0,duration:.3,ease:'power2.out'}},{ty:.3f});")
        s.tl(f"tl.to('#bar',{{attr:{{width:{BARW/(1+INFL)**y:.1f}}},duration:.6,ease:'power2.inOut'}},{ty:.3f});")
    bh = 16 if land else 34
    add(f"<rect x='{bx0}' y='{by0}' width='{BARW}' height='{bh}' rx='{bh//2}' fill='none' stroke='{INK}' stroke-width='3'/>"
        f"<rect id='bar' x='{bx0}' y='{by0}' width='0' height='{bh}' rx='{bh//2}' fill='{INK if DARK else RED}' opacity='0'/>")
    s.tl(f"tl.set('#bar',{{opacity:1}},7.6).fromTo('#bar',{{attr:{{width:0}}}},{{attr:{{width:{BARW}}},duration:.4}},7.2);")
    s.tl(f"tl.to('#bar',{{attr:{{width:{BARW}}},duration:2,ease:'power2.inOut'}},34.0);")
    add(f"<text id='grow' x='{rx}' y='{ny}' text-anchor='middle' font-size='{nsz}' fill='{GREEN}' opacity='0' {FONT}>{TEXT['grows']}</text>")
    s.tl(f"tl.set('#grow',{{opacity:1}},31.4).fromTo('#grow',{{y:14}},{{y:0,duration:.3,ease:'power2.out'}},31.4);")
    if land:
        add(f"<text x='{SW-30}' y='{SH-18}' text-anchor='end' font-size='20' fill='{SUB}' {FONT}>{TEXT['note']}</text>")
    else:
        add(f"<text x='540' y='1735' text-anchor='middle' font-size='30' fill='{SUB}' {FONT}>{fill(TEXT['bar'])}</text>"
            f"<text x='540' y='1860' text-anchor='middle' font-size='28' fill='{SUB}' {FONT}>{TEXT['note']}</text>")

    doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>html,body{{margin:0;background:{BG};overflow:hidden}}svg{{display:block}}</style><body>"
           f"<svg xmlns='http://www.w3.org/2000/svg' width='{SW}' height='{SH}' viewBox='0 0 {SW} {SH}'>{''.join(s.svg)}</svg>"
           f"<script>const tl=gsap.timeline({{paused:true}});{''.join(s.js)}window.__timelines={{trending:tl}};</script></body></html>")
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': DUR, 'width': SW, 'height': SH}))
    audio(out / 'sfx.wav', s.sfx, voice)
    return {'out': str(out), 'duration': DUR, 'sfx': len(s.sfx), 'format': fmt, 'theme': theme}


def rndx(k):
    return [-60, 40, 80, -30, 10][k]


def audio(path, hits, voice=None, sr=44100):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import audio_bed
    n = int(DUR * sr)
    sig = audio_bed.bed(DUR, sr, 'warm', .09)[:n].copy()
    if voice:
        sig = voice_mix(sig, voice, sr, audio_bed)
    for i, t in enumerate(hits):
        k = np.arange(int(.14 * sr)); f = 1700 if i % 2 else 1300
        a = int(t * sr)
        if a >= n: continue
        tick = (0.22 * np.sin(2 * np.pi * f * k / sr) * np.exp(-k / (.03 * sr)))[:n - a]
        sig[a:a + len(tick)] += tick
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sig, -1, 1) * 32000).astype('<i2').tobytes())


def voice_mix(bed, voice_wav, sr, audio_bed):
    with wave.open(str(voice_wav), 'rb') as w:
        assert w.getframerate() == sr, 'voice wav must be 44.1 kHz (scripts/trending/voice_en.py)'
        v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
    vv = np.zeros(len(bed), np.float32); vv[:min(len(v), len(bed))] = v[:len(bed)]
    return audio_bed.duck(bed, vv, sr, .6) + vv


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--gsap', required=True)
    ap.add_argument('--format', choices=['landscape', 'portrait'], default='portrait'); ap.add_argument('--theme', choices=['dark', 'light'], default='light'); ap.add_argument('--voice-wav', help='English narration wav from voice_en.py (mixed over a ducked bed)'); ap.add_argument('--spec', help='JSON spec: amount, rate, currency, text overrides')
    a = ap.parse_args(); print(json.dumps(build(a.out, a.gsap, a.format, a.theme, a.voice_wav, json.loads(Path(a.spec).read_text(encoding='utf-8')) if a.spec else None)))
