"""Line-drawing metaphor explainer (style study of a lone stick figure + one big word per beat).

Grammar studied (data/ref-findings-v1.md, nolledge): one horizon line, a lone
figure acting out a metaphor, drawings that DRAW ON, one huge keyword per beat
with a tiny kicker line, a new beat every ~1.5-2 s, constant ambient motion.
Original story and artwork: "the savings bucket with a 3% hole".

    python3 scripts/trending/nolledge/nolledge_pack.py --out OUT --gsap gsap.min.js [--format landscape|portrait] [--theme dark|light]
Render: scripts/trending/examples/inflation/render.py --site OUT --audio OUT/sfx.wav --out OUT/v.mp4
"""
import argparse, json, random, shutil, wave
from pathlib import Path
import numpy as np

W, H, GY = 1080, 1920, 1160           # portrait world; landscape reuses the same world, re-framed
FONT = "font-family='Inter,Helvetica,Arial,sans-serif' font-weight='800'"
THEMES = {
    # dark = faithful to the studied reference: monochrome white line art on black
    'dark': dict(BG='#000', INK='#f5f5f5', GOLD='#000', RED='#f5f5f5', GREY='#9a9a9a', BLUE='#f5f5f5', GREEN='#f5f5f5',
                 DGOLD='#f5f5f5', SOLID='#000', FLOOR='#000', SUB='#b5b5b5', COIN='#000', STROKE=6, FSTROKE=4, LABEL='#cfcfcf'),
    'light': dict(BG='#fbf1d6', INK='#2a2724', GOLD='#f2b705', RED='#e8503a', GREY='#8c8573', BLUE='#3b82c4', GREEN='#2e9e6b',
                  DGOLD='#b97d00', SOLID='#fff8e6', FLOOR='#f1dfae', SUB='#6f695a', COIN='#ffd84a', STROKE=9, FSTROKE=11, LABEL='#6f695a'),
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
        f"<g class='{name}-x'><g transform='translate(0 {GY}) scale(1.7)' stroke='{BLUE}' stroke-width='{FSTROKE}' stroke-linecap='round' fill='none'>"
        f"<g class='{name}-b'><g transform='translate(0 -200)'><g class='{name}-l1'><path d='M0 0 L-8 100 L-20 200'/></g><g class='{name}-l2'><path d='M0 0 L8 100 L20 200'/></g></g>"
        f"<path d='M0 -200 L0 -330'/><g class='{name}-head'><circle cx='0' cy='-376' r='42' fill='{SOLID}' stroke='{INK}' stroke-width='{FSTROKE+1}'/>"
        + ('' if DARK else f"<circle cx='-14' cy='-384' r='5' fill='{INK}' stroke='none'/><circle cx='14' cy='-384' r='5' fill='{INK}' stroke='none'/><path class='{name}-mouth' d='M-14 -362 Q0 -350 14 -362' stroke='{INK}' stroke-width='5'/>") + "</g>"
        f"<g transform='translate(0 -310)'><g class='{name}-a1'><path d='M0 0 L-55 70'/></g><g class='{name}-a2'><path d='M0 0 L58 62'/>" + (f"<path d='M58 62 L178 6' stroke-width='3'/>" if DARK else '') + f"</g></g></g></g></g>")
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
    s.svg.append(f"<circle id='{i}' r='{r}' fill='{COIN}' stroke='{INK}' stroke-width='5' opacity='0'/>")
    s.tl(f"tl.set('#{i}',{{x:{x0},y:{y0},opacity:1,scale:1}},{t:.3f})"
         f".to('#{i}',{{x:{x1},duration:{dur},ease:'none'}},{t:.3f})"
         f".to('#{i}',{{y:{min(y0,y1)-apex},duration:{dur*.45:.3f},ease:'power2.out'}},{t:.3f})"
         f".to('#{i}',{{y:{y1},duration:{dur*.55:.3f},ease:'power2.in'}},{t+dur*.45:.3f})"
         f".to('#{i}',{{opacity:0,scale:.2,duration:.1}},{t+dur:.3f});")
    s.sfx.append(t + dur)


def build(out, gsap, fmt='landscape', theme='dark'):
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

    add(f"<g transform='translate({ox} {oy}) scale({K})'><g class='stage'>")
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
        s.tl("tl.set('#sun',{opacity:1},3.0).fromTo('#sun',{scale:.3,svgOrigin:'900 520'},{scale:1,duration:.5,ease:'back.out(2)'},3.0).to('#sun',{rotation:360,svgOrigin:'900 520',duration:20,ease:'none',repeat:3},3.5);")

    # ---------- bucket, coins, hole ----------
    LEVEL = 290
    lvl_fill = SOLID if DARK else GOLD
    add(f"<g clip-path='url(#bk)'><rect id='lvl' x='{BX-140}' y='{GY-LEVEL}' width='280' height='{LEVEL}' fill='{lvl_fill}' opacity='0'/>"
        + ''.join(f"<circle cx='{BX-100+(k%5)*50}' cy='{GY-30-(k//5)*45}' r='18' fill='{COIN}' stroke='{INK}' stroke-width='4' opacity='.9' class='lc'/>" for k in range(30))
        + (f"<rect id='surf' x='{BX-140}' y='{GY-LEVEL}' width='280' height='4' fill='{INK}' opacity='0'/>" if DARK else '') + "</g>")
    s.draw(f"M{BX-130} {GY-330} L{BX-100} {GY-8} H{BX+100} L{BX+130} {GY-330}", 0.6, .8, INK)
    s.tl("tl.set('.lc',{opacity:0},0);")
    hole = s.id('h')
    add(f"<g id='{hole}' opacity='0'><ellipse cx='{HX}' cy='{GY-34}' rx='16' ry='11' fill='{INK if not DARK else BG}' stroke='{INK}' stroke-width='4'/></g>")
    s.tl(f"tl.set('#{hole}',{{opacity:1}},4.6).fromTo('#{hole}',{{scale:0,svgOrigin:'{HX} {GY-34}'}},{{scale:1,duration:.3,ease:'power2.out'}},4.6);")

    # ---------- figure ----------
    figure(s)
    walk(s, -150, FX0, 0.0, 1.5)
    s.tl(f"tl.set('.fg-x',{{x:{FX0}}},1.6);")
    gesture(s, 3.5, 'wave'); gesture(s, 5.6, 'point'); gesture(s, 10.0, 'shrug'); gesture(s, 16.2, 'shrug'); gesture(s, 22.0, 'point')
    if not DARK:
        s.tl("tl.to('.fg-mouth',{attr:{d:'M-14 -355 Q0 -368 14 -355'},duration:.3},9.5).to('.fg-mouth',{attr:{d:'M-14 -352 Q0 -372 14 -352'},duration:.3},18.0);")
    for k in range(5):
        coin(s, FX0 + 110, GY - 520, BX, GY - 330, 2.0 + k * .28, 220)
    s.tl(f"tl.set('#lvl',{{opacity:1}},2.55).fromTo('#lvl',{{attr:{{height:1,y:{GY-8}}}}},{{attr:{{height:{LEVEL},y:{GY-LEVEL}}},duration:.9,ease:'power2.out'}},2.0);")
    s.tl("tl.set('.lc',{opacity:.9},2.6);")
    if DARK:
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
        if DARK:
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
    s.tl("tl.to('#lvl',{opacity:0,duration:.3},31.0);tl.to('.lc',{opacity:0,duration:.3},31.0);" + ("tl.to('#surf',{opacity:0,duration:.3},31.0);" if DARK else ''))
    TX = 880 if not land else 930
    s.draw(f"M{TX} {GY} V{GY-300}", 32.2, .8, INK if DARK else '#8b5a2b', STROKE + 4)
    crown = s.id('cr')
    leaves = ''.join(f"<path d='M{TX+dx} {GY-380+dy} q14 -20 30 -4' stroke='{INK}' stroke-width='4' fill='none' stroke-linecap='round'/>" for dx, dy in ((-60, -40), (10, -80), (30, 0), (-50, 30))) if DARK else ''
    add(f"<g id='{crown}' opacity='0'><circle cx='{TX}' cy='{GY-380}' r='130' fill='{SOLID if DARK else GREEN}' stroke='{INK}' stroke-width='{STROKE}'/>{leaves}</g>")
    s.tl(f"tl.set('#{crown}',{{opacity:1}},33.0).fromTo('#{crown}',{{scale:0,svgOrigin:'{TX} {GY-330}'}},{{scale:1,duration:.9,ease:'power2.out'}},33.0);")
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
    add("</g></g>")

    # ---------- screen space: kicker + keyword (reference: top, right of centre), readouts ----------
    tx, ky, wy, wsize = (int(SW * .70), int(SH * .085), int(SH * .205), int(SH * .125)) if land else (540, 250, 420, 170)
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
    add(f"<text x='{lx}' y='{ly}' text-anchor='middle' font-size='{26 if land else 42}' letter-spacing='4' fill='{SUB}' {FONT}>YOU HAVE</text>"
        f"<text x='{rx}' y='{ly}' text-anchor='middle' font-size='{26 if land else 42}' letter-spacing='4' fill='{SUB}' {FONT}>IT BUYS</text>")
    add(f"<text id='have' x='{lx}' y='{ny}' text-anchor='middle' font-size='{nsz}' fill='{DGOLD}' opacity='0' {FONT}>$1,000</text>")
    s.tl(f"tl.set('#have',{{opacity:1}},2.9).fromTo('#have',{{y:14}},{{y:0,duration:.3,ease:'power2.out'}},2.9);")
    bx0, by0, BARW = (610, 1046, 700) if land else (140, 1650, 800)
    for y in range(1, 11):
        ty = 7.6 + (y - 1) * 1.9
        buys = round(1000 / (1 + INFL) ** y)
        ri = s.text(rx, ny, f'${buys:,}', nsz, RED)
        s.show(ri, ty, ty + 1.9 if y < 10 else 31.4, pop=False)
        s.tl(f"tl.fromTo('#{ri}',{{y:14}},{{y:0,duration:.3,ease:'power2.out'}},{ty:.3f});")
        s.tl(f"tl.to('#bar',{{attr:{{width:{BARW/(1+INFL)**y:.1f}}},duration:.6,ease:'power2.inOut'}},{ty:.3f});")
    bh = 16 if land else 34
    add(f"<rect x='{bx0}' y='{by0}' width='{BARW}' height='{bh}' rx='{bh//2}' fill='none' stroke='{INK}' stroke-width='3'/>"
        f"<rect id='bar' x='{bx0}' y='{by0}' width='0' height='{bh}' rx='{bh//2}' fill='{INK if DARK else RED}' opacity='0'/>")
    s.tl(f"tl.set('#bar',{{opacity:1}},7.6).fromTo('#bar',{{attr:{{width:0}}}},{{attr:{{width:{BARW}}},duration:.4}},7.2);")
    s.tl(f"tl.to('#bar',{{attr:{{width:{BARW}}},duration:2,ease:'power2.inOut'}},34.0);")
    add(f"<text id='grow' x='{rx}' y='{ny}' text-anchor='middle' font-size='{nsz}' fill='{GREEN}' opacity='0' {FONT}>GROWS</text>")
    s.tl(f"tl.set('#grow',{{opacity:1}},31.4).fromTo('#grow',{{y:14}},{{y:0,duration:.3,ease:'power2.out'}},31.4);")
    if land:
        add(f"<text x='{SW-30}' y='{SH-18}' text-anchor='end' font-size='20' fill='{SUB}' {FONT}>EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.</text>")
    else:
        add(f"<text x='540' y='1735' text-anchor='middle' font-size='30' fill='{SUB}' {FONT}>PURCHASING POWER OF $1,000 AT 3% INFLATION</text>"
            f"<text x='540' y='1860' text-anchor='middle' font-size='28' fill='{SUB}' {FONT}>EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.</text>")

    doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>html,body{{margin:0;background:{BG};overflow:hidden}}svg{{display:block}}</style><body>"
           f"<svg xmlns='http://www.w3.org/2000/svg' width='{SW}' height='{SH}' viewBox='0 0 {SW} {SH}'>{''.join(s.svg)}</svg>"
           f"<script>const tl=gsap.timeline({{paused:true}});{''.join(s.js)}window.__timelines={{trending:tl}};</script></body></html>")
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': DUR, 'width': SW, 'height': SH}))
    audio(out / 'sfx.wav', s.sfx)
    return {'out': str(out), 'duration': DUR, 'sfx': len(s.sfx), 'format': fmt, 'theme': theme}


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
    ap.add_argument('--format', choices=['landscape', 'portrait'], default='landscape'); ap.add_argument('--theme', choices=['dark', 'light'], default='dark')
    a = ap.parse_args(); print(json.dumps(build(a.out, a.gsap, a.format, a.theme)))
