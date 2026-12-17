"""Generated-scene pack: a short JSON scene script (written per idea) -> animated SVG/GSAP video, 9:16 and 16:9 both native.

NARRATION-DRIVEN: every beat carries the sentence it `say`s. The voice is made first (sentences back to back, short natural gaps) and the picture
follows it, so the narrator never waits for the animation or a sound effect. Beat windows come from the real speech; `t` values are FRACTIONS (0..1)
of the beat; `d` is seconds. The engine also adds: slow camera push (in on even beats, out on odd ones), drifting clouds and dots, karaoke subtitle chunks
timed over the speech, a soft whoosh under the voice at each beat, and a pop at least every ~0.85 s so nothing sits still.

  {"palette": "cream" | "line" | "bee" | "taichinh", "lang": "en" | "vi", "note": "EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.",
   "beats": [ {"say": "One coffee a day.", "caption": "ONE COFFEE A DAY", "sub": "small kicker",
               "items": [ {"id": "p", "kind": "figure", "x": 300, "y": 900, "pose": "idle", "t": 0.1,
                           "anim": [{"t": 0.5, "do": "pose", "to": "cheer"}]} ],   # no life:"all": a figure in every beat is a template trap
               "anims": [ {"target": "p", "t": 0.6, "do": "burst"} ] } ]}

Stage = 1080x1080 square (x, y in stage units, items anchored at bottom-centre).  Portrait: caption on top, stage below, karaoke under it.
Landscape: stage left, caption and karaoke right.  An item with no `t` appears in order (about 0.14 of the beat after the previous one).
`life: "all"` keeps an item to the end; otherwise it leaves with its beat.
kinds: text box circle coin stack bar figure house car tree bucket bag arrow tag counter clock scale road ladder piggy gift phone calendar card chart magnifier checklist pie receipt
anims: pop shake move(x,y,d) scale(to,d) fade grow(to,d: bar/stack/bucket/tree/checklist) count(to,d) tilt(deg) pose(to: idle|cheer|shrug|sad|point|think; style kid adds shock|wide|hold) burst
figure style "kid": hoodie green|red|blue|purple|yellow|teal|navy, hairstyle spiky|flat|bowl, hair colour, pants (see kid.py)
"""
import argparse, json, math, shutil, sys, wave
from pathlib import Path
import numpy as np
try:
    from . import kid, sets
except ImportError:
    import kid, sets

STAGE = 1080
FONT = "font-family='Inter,Helvetica,DejaVu Sans,Arial,sans-serif' font-weight='800'"
def fit(text, size, maxw):
    """font size that keeps `text` (bold sans, ~.64 em per character) inside `maxw`"""
    return max(14, min(size, maxw / (.64 * max(1, len(str(text))))))


PAL = {
    'cream': dict(BG='#fbf1d6', INK='#2a2724', ACC='#f2b705', RED='#e8503a', BLUE='#3b82c4', GREEN='#2e9e6b', PAPER='#fff8e6', SUB='#6f695a', FLOOR='#f1dfae', SW=8),
    'bee': dict(BG='#ffe9a8', INK='#14196b', ACC='#ffc400', RED='#ff5a1f', BLUE='#1e6fff', GREEN='#00c853', PAPER='#fffdf5', SUB='#6b5f3a', FLOOR='#ffd66b', SW=8),
    'taichinh': dict(BG='#ffe2a0', INK='#2b1a10', ACC='#ffc400', RED='#ff4b1f', BLUE='#1e6fff', GREEN='#00c853', PAPER='#fffdf5', SUB='#7a5a30', FLOOR='#ffc94d', SW=8),
    'line': dict(BG='#f4f1ea', INK='#1d1d1b', ACC='#1d1d1b', RED='#d9412b', BLUE='#2f6fb3', GREEN='#2a8a5c', PAPER='#ffffff', SUB='#6a6a64', FLOOR='#e5e0d3', SW=5),
    # moneyinmono: a bright toy-like room, two warm lamps, coloured stick people, white plaques
    'dio': dict(BG='#cfeaff', INK='#1c2b5a', ACC='#ffc933', RED='#ff5a4a', BLUE='#2f7bff', GREEN='#1fc16b', PAPER='#ffffff', SUB='#54628f', FLOOR='#f2b66d', SW=6),
    # mc: MoneyChoices-style full-frame sets, kid characters in hoodies, yellow title pill, outlined one-word karaoke
    'mc': dict(BG='#cfeaff', INK='#1b1b2b', ACC='#ffc933', RED='#ff5a4a', BLUE='#2f7bff', GREEN='#1fc16b', PAPER='#ffffff', SUB='#54628f', FLOOR='#e0a45e', SW=5),
    # nolledge: white paper, thick black line drawing, one horizon, one huge keyword, bright colour fills
    'nol': dict(BG='#fffdf3', INK='#151515', ACC='#ffc933', RED='#ff4d4d', BLUE='#2f7bff', GREEN='#1fc16b', PAPER='#ffffff', SUB='#6b6b6b', FLOOR='#bdeab0', SW=5),
}
for _p in PAL.values():
    _p.setdefault('FIG', _p['BLUE']); _p['HEAD'] = '#ffdcb5'; _p.setdefault('EYE', _p['INK'])
# how each video type looks: bg, floor, deco, caption, karaoke, progress, zoom (portrait, landscape), dots
LOOKS = {
    'cream': dict(bg='grid', floor='solid', deco=True, cap='center', kar='chunks', prog='bar', zoom=(1.24, 1.0), dots=1.0, sound='nol', kid=True, kidfit=.7),
    'bee': dict(bg='grid', floor='none', deco=False, cap='left', kar='word', prog='top', zoom=(1.12, 1.0), dots=1.0, dotop=.55, card=True, sound='bee', kid=True, kidfit=.7),
    'taichinh': dict(bg='plain', floor='none', deco=False, cap='head', kar='pill', prog='none', zoom=(1.12, 1.0), dots=1.1, dotop=.55, card=True, sound='taichinh', kid=True, kidfit=.7),
    'dio': dict(bg='room', floor='planks', deco=False, cap='plaque', kar='small', prog='none', zoom=(1.08, 1.0), dots=.0, sound='dio', kid=True),
    'nol': dict(bg='paper', floor='grass', deco=False, cap='huge', kar='none', prog='none', zoom=(1.12, 1.0), dots=.0, oy=520, sound='nol', kid=True, kidfit=.7),
    'mc': dict(bg='sets', floor='none', deco=False, cap='pill', kar='outline', prog='none', zoom=(1.0, 1.0), dots=.0, sound='nol', kid=True),
    'line': dict(bg='grid', floor='solid', deco=True, cap='center', kar='chunks', prog='bar', zoom=(1.24, 1.0), dots=1.0, sound='nol', kid=True, kidfit=.7),
}
DEFS = {'shapes': 1.0, 'cup': 1.5, 'cart': 1.4, 'bank': 1.4, 'wallet': 1.5, 'sprout': 1.5, 'figure': 1.4, 'house': 1.6, 'car': 1.6, 'tree': 1.3, 'bag': 1.5, 'bucket': 1.4, 'coin': 1.5, 'stack': 1.5, 'clock': 1.4, 'scale': 1.3, 'road': 1.2, 'ladder': 1.3, 'piggy': 1.4, 'gift': 1.5, 'phone': 1.5, 'calendar': 1.5, 'card': 1.4, 'chart': 1.0, 'magnifier': 1.5, 'checklist': 1.2, 'pie': 1.2, 'receipt': 1.4, 'cash': 1.3, 'pill': 1.0, 'coffee': 1.5, 'suitcase': 1.4}
KINDS = {'shapes', 'cup', 'cart', 'bank', 'wallet', 'sprout', 'scale', 'road', 'ladder', 'piggy', 'gift', 'phone', 'calendar', 'card', 'chart', 'magnifier', 'checklist', 'pie', 'receipt', 'text', 'box', 'circle', 'coin', 'stack', 'bar', 'figure', 'house', 'car', 'tree', 'bucket', 'bag', 'arrow', 'tag', 'counter', 'clock', 'cash', 'pill', 'coffee', 'suitcase'}
DOS = {'burst', 'pose', 'pop', 'shake', 'move', 'scale', 'fade', 'grow', 'count', 'tilt', 'sweep'}
COLORS = {'ink', 'acc', 'red', 'blue', 'green', 'paper', 'sub', 'fig'}
P = PAL['cream']


def col(c, d='ink'):
    return P.get((c or d).upper(), c) if (c or d).lower() in COLORS else (c or d)


def fnum(v, fmt, sep=','):
    s = f'{round(v):,}'.replace(',', sep)
    return fmt.replace('%d', s)


PATH_OK = set('0123456789MmLlHhVvCcSsQqTtAaZz ,.-eE')


def shapes_svg(shapes, INK, sw):
    """custom prop: list of primitives in local coordinates (0,0 = bottom-centre, y up is negative):
    rect {x,y,w,h,r}, circle {cx,cy,r}, ellipse {cx,cy,rx,ry}, line {x1,y1,x2,y2}, path {d}, text {x,y,text,size}; each takes fill, stroke, sw, opacity"""
    import html
    out = []
    if not shapes:      # an empty custom prop is a spec bug: show a visible placeholder instead of nothing
        shapes = [{'t': 'rect', 'x': -40, 'y': -80, 'w': 80, 'h': 80, 'r': 10, 'fill': 'acc'}, {'t': 'text', 'x': 0, 'y': -26, 'text': '?', 'size': 54}]
    for sh in shapes:
        t = sh.get('t')
        fill, stroke = col(sh.get('fill'), 'paper') if sh.get('fill') != 'none' else 'none', col(sh.get('stroke'), 'ink') if sh.get('stroke') != 'none' else 'none'
        st = f"fill='{fill}' stroke='{stroke}' stroke-width='{sh.get('sw', sw - 2)}' stroke-linejoin='round' stroke-linecap='round' opacity='{sh.get('opacity', 1)}'"
        if t == 'rect':
            out.append(f"<rect x='{sh['x']}' y='{sh['y']}' width='{sh['w']}' height='{sh['h']}' rx='{sh.get('r', 0)}' {st}/>")
        elif t == 'circle':
            out.append(f"<circle cx='{sh['cx']}' cy='{sh['cy']}' r='{sh['r']}' {st}/>")
        elif t == 'ellipse':
            out.append(f"<ellipse cx='{sh['cx']}' cy='{sh['cy']}' rx='{sh['rx']}' ry='{sh['ry']}' {st}/>")
        elif t == 'line':
            out.append(f"<line x1='{sh['x1']}' y1='{sh['y1']}' x2='{sh['x2']}' y2='{sh['y2']}' {st.replace(f'fill={chr(39)}{fill}{chr(39)}', 'fill=' + chr(39) + 'none' + chr(39))}/>")
        elif t == 'path' and set(sh['d']) <= PATH_OK:
            out.append(f"<path d='{sh['d']}' {st}/>")
        elif t == 'text':
            out.append(f"<text x='{sh['x']}' y='{sh['y']}' text-anchor='middle' font-size='{sh.get('size', 32)}' fill='{col(sh.get('fill'), 'ink')}' {FONT}>{html.escape(str(sh['text']))}</text>")
    return ''.join(out)


def draw(it):
    """inner SVG of one item, anchored at (0,0) = bottom-centre. Returns (svg, extra_ids)"""
    k, c, sw = it['kind'], col(it.get('color')), P['SW']
    INK, PAPER = P['INK'], P['PAPER']
    if k == 'shapes':      # an idea-specific object drawn from primitives (see shapes_svg)
        return shapes_svg(it.get('shapes') or [], INK, sw)
    if k == 'text':
        if it.get('sweep'):         # Vox-style highlight sweep: a marker bar behind the words that wipes across on a `sweep` anim
            sz = it.get('size', 56); tw = len(str(it['text'])) * sz * .6
            return (f"<rect class='sw' x='{-tw / 2 - 12:.0f}' y='{-sz * .82:.0f}' width='0' height='{sz * 1.05:.0f}' rx='8' fill='{P['ACC']}' opacity='.65' data-w='{tw + 24:.0f}'/>"
                    f"<text class='in' x='0' y='0' text-anchor='middle' font-size='{sz}' fill='{col(it.get('color'))}' {FONT}>{it['text']}</text>")
        return f"<text class='in' x='0' y='0' text-anchor='middle' font-size='{it.get('size', 56)}' fill='{col(it.get('color'))}' {FONT}>{it['text']}</text>"
    if k == 'box':
        w, h = it.get('w', 300), it.get('h', 120)
        bs = fit(it.get('text', ''), it.get('size', 40), w - 36)
        lab = f"<text x='0' y='{-h / 2 + bs * .35}' text-anchor='middle' font-size='{bs:.0f}' fill='{col(it.get('tcolor'), 'paper')}' {FONT}>{it.get('text', '')}</text>"
        return f"<rect x='{-w / 2}' y='{-h}' width='{w}' height='{h}' rx='16' fill='{col(it.get('color'), 'blue')}' stroke='{INK}' stroke-width='{sw - 2}'/>" + lab
    if k == 'circle':
        r = it.get('r', 60)
        cs = fit(it.get('text', ''), it.get('size', 40), 2 * r * .86)
        return f"<circle cx='0' cy='{-r}' r='{r}' fill='{col(it.get('color'), 'acc')}' stroke='{INK}' stroke-width='{sw - 2}'/>" + (f"<text x='0' y='{-r + cs * .35}' text-anchor='middle' font-size='{cs:.0f}' fill='{INK}' {FONT}>{it['text']}</text>" if it.get('text') else '')
    if k == 'coin':
        return (f"<circle cx='0' cy='-34' r='34' fill='{P['ACC']}' stroke='{INK}' stroke-width='5'/><circle cx='0' cy='-34' r='25' fill='none' stroke='{INK}' stroke-width='3' opacity='.35'/>"
                f"<text x='0' y='-23' text-anchor='middle' font-size='34' fill='{INK}' {FONT}>$</text><path d='M-22 -50 Q-14 -60 -4 -58' stroke='#fff' stroke-width='5' fill='none' stroke-linecap='round' opacity='.8'/>")
    if k == 'stack':
        cols, n = it.get('cols', 4), it.get('n', 8)
        top = max(n, it.get('to', n))
        return ''.join(f"<rect class='br' data-i='{i}' x='{-cols * 20 + (i % cols) * 40}' y='{-30 - (i // cols) * 30}' width='38' height='28' rx='4' fill='{col(it.get('color'), 'acc')}' stroke='{INK}' stroke-width='3' opacity='{1 if i < n else 0}'/>" for i in range(top))
    if k == 'bar':
        w, h = it.get('w', 120), it.get('h', 200)
        return (f"<rect class='bar' x='{-w / 2}' y='{-h}' width='{w}' height='{h}' rx='10' fill='{col(it.get('color'), 'blue')}' stroke='{INK}' stroke-width='{sw - 2}'/>"
                + (f"<text class='barlab' x='0' y='{-h - 16}' text-anchor='middle' font-size='{fit(it['text'], it.get('size', 38), max(w, 380)):.0f}' fill='{INK}' {FONT}>{it['text']}</text>" if it.get('text') else ''))
    if k == 'figure' and it.get('style') == 'kid':
        return kid.kid(it, P, INK)
    if k == 'figure':
        pose, c = it.get('pose', 'idle'), col(it.get('color'), 'fig')
        ARMS = {'idle': ('M0 -150 L45 -95', 'M0 -150 L-45 -95', 'M-10 -196 Q0 -186 10 -196'), 'cheer': ('M0 -150 L55 -215', 'M0 -150 L-55 -215', 'M-12 -198 Q0 -176 12 -198 Z'),
                'shrug': ('M0 -150 L55 -130', 'M0 -150 L-55 -130', 'M-9 -192 L9 -192'), 'sad': ('M0 -150 L35 -80', 'M0 -150 L-35 -80', 'M-10 -190 Q0 -199 10 -190'),
                'point': ('M0 -150 L90 -150', 'M0 -150 L-45 -95', 'M-10 -196 Q0 -186 10 -196'), 'think': ('M0 -150 L30 -190', 'M0 -150 L-45 -95', 'M-8 -192 Q0 -196 8 -192')}
        poses = ''.join(f"<g class='ps ps-{n}' opacity='{1 if n == pose else 0}'><path d='{a1}'/><path d='{a2}'/></g>" for n, (a1, a2, m) in ARMS.items())
        mouths = ''.join(f"<g class='ps ps-{n}' opacity='{1 if n == pose else 0}'><path d='{m}' stroke='{INK}' stroke-width='4' fill='{P['RED'] if n == 'cheer' else 'none'}' stroke-linecap='round'/></g>" for n, (a1, a2, m) in ARMS.items())
        pants, hair = it.get('pants', '#34406e' if c != P['INK'] else P['INK']), it.get('hair', '#5a3418' if c != P['INK'] else P['INK'])
        return (f"<g stroke-linecap='round' fill='none'>"
                f"<path d='M-22 0 L0 -100 L22 0' stroke='{pants}' stroke-width='12' stroke-linejoin='round'/>"
                f"<ellipse cx='-26' cy='-3' rx='17' ry='8' fill='{INK}' stroke='none'/><ellipse cx='26' cy='-3' rx='17' ry='8' fill='{INK}' stroke='none'/>"
                f"<path d='M0 -100 L0 -170' stroke='{c}' stroke-width='26'/>"
                f"<g stroke='{c}' stroke-width='11'>{poses}</g>"
                f"<path d='M-32 -208 Q-34 -246 0 -244 Q34 -246 32 -208 Q16 -226 0 -222 Q-16 -226 -32 -208 Z' fill='{hair}' stroke='{hair}' stroke-width='4' stroke-linejoin='round'/>"
                f"<circle cx='0' cy='-205' r='30' fill='{P['HEAD']}' stroke='{INK}' stroke-width='5'/>"
                f"<path d='M-32 -208 Q-34 -246 0 -244 Q34 -246 32 -208 Q16 -226 0 -222 Q-16 -226 -32 -208 Z' fill='{hair}' stroke='none'/>"
                f"<circle cx='-10' cy='-206' r='4' fill='{P['EYE']}' stroke='none'/><circle cx='10' cy='-206' r='4' fill='{P['EYE']}' stroke='none'/>"
                f"<circle cx='-19' cy='-196' r='5' fill='#ff9aa2' opacity='.7' stroke='none'/><circle cx='19' cy='-196' r='5' fill='#ff9aa2' opacity='.7' stroke='none'/>{mouths}</g>")
    if k == 'coffee':      # a coffee: takeaway paper cup (lid, brown sleeve, steam) or, with "home": true, a ceramic mug
        if it.get('home'):
            mc = col(it.get('color'), 'blue')
            return (f"<path d='M-46 -104 L-40 -6 Q-40 0 -32 0 L32 0 Q40 0 40 -6 L46 -104 Z' fill='{mc}' stroke='{INK}' stroke-width='{sw - 1}' stroke-linejoin='round'/>"
                    f"<ellipse cx='0' cy='-104' rx='46' ry='11' fill='#6b3f1d' stroke='{INK}' stroke-width='{sw - 1}'/>"
                    f"<path d='M44 -84 Q82 -84 78 -50 Q74 -24 38 -28' fill='none' stroke='{INK}' stroke-width='{sw + 5}' stroke-linecap='round'/><path d='M44 -84 Q82 -84 78 -50 Q74 -24 38 -28' fill='none' stroke='{mc}' stroke-width='{sw - 1}' stroke-linecap='round'/>"
                    f"<path d='M-18 -128 q-12 -20 0 -36 q12 -16 0 -32 M14 -128 q-12 -20 0 -36 q12 -16 0 -32' stroke='{P['SUB']}' stroke-width='6' fill='none' stroke-linecap='round' opacity='.55'/>")
        return (f"<path d='M-44 -138 L-32 -4 Q-31 0 -24 0 L24 0 Q31 0 32 -4 L44 -138 Z' fill='#fff' stroke='{INK}' stroke-width='{sw - 1}' stroke-linejoin='round'/>"
                f"<path d='M-41 -104 L-35 -50 L35 -50 L41 -104 Z' fill='#c68a52' stroke='{INK}' stroke-width='3'/>"
                f"<rect x='-52' y='-160' width='104' height='26' rx='9' fill='#3b2a22' stroke='{INK}' stroke-width='{sw - 1}'/><rect x='-40' y='-172' width='80' height='16' rx='7' fill='#4a362c' stroke='{INK}' stroke-width='{sw - 1}'/>"
                f"<path d='M-14 -190 q-12 -18 0 -34 q12 -16 0 -32 M16 -190 q-12 -18 0 -34 q12 -16 0 -32' stroke='{P['SUB']}' stroke-width='6' fill='none' stroke-linecap='round' opacity='.55'/>")
    if k == 'suitcase':
        sc = col(it.get('color'), 'red')
        return (f"<path d='M-26 -118 V-136 Q-26 -144 -18 -144 H18 Q26 -144 26 -136 V-118' fill='none' stroke='{INK}' stroke-width='{sw + 3}'/>"
                f"<rect x='-72' y='-120' width='144' height='112' rx='16' fill='{sc}' stroke='{INK}' stroke-width='{sw - 1}'/>"
                f"<path d='M-34 -120 V-8 M34 -120 V-8' stroke='{INK}' stroke-width='4' opacity='.5'/><rect x='-14' y='-72' width='28' height='18' rx='4' fill='#ffc933' stroke='{INK}' stroke-width='3'/>"
                f"<circle cx='-44' cy='0' r='9' fill='{INK}'/><circle cx='44' cy='0' r='9' fill='{INK}'/>")
    if k == 'cup':
        return (f"<path d='M-60 -150 Q-40 -170 0 -170 Q40 -170 60 -150 Z' fill='#fff' stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'/>"
                f"<path d='M-56 -150 L-42 0 L42 0 L56 -150 Z' fill='#fff' stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'/>"
                f"<path d='M-51 -108 L-46 -52 L46 -52 L51 -108 Z' fill='{col(it.get('color'), 'red')}'/>"
                f"<text x='0' y='-72' text-anchor='middle' font-size='{it.get('size', 30)}' fill='#fff' {FONT}>{it.get('text', '')}</text>"
                f"<path class='steam' d='M-20 -190 q-14 -22 0 -40 q14 -18 0 -38 M18 -190 q-14 -22 0 -40 q14 -18 0 -38' stroke='{P['SUB']}' stroke-width='6' fill='none' stroke-linecap='round' opacity='.6'/>")
    if k == 'cart':
        return (f"<path d='M-110 -150 L-80 -150 L-50 -50 L80 -50 L105 -120 L-66 -120' fill='{P['BLUE']}' fill-opacity='.25' stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round' stroke-linecap='round'/>"
                f"<rect x='-40' y='-108' width='30' height='40' rx='5' fill='{P['RED']}' stroke='{INK}' stroke-width='3'/><rect x='0' y='-120' width='30' height='52' rx='5' fill='{P['GREEN']}' stroke='{INK}' stroke-width='3'/><circle cx='52' cy='-92' r='17' fill='{P['ACC']}' stroke='{INK}' stroke-width='3'/>"
                f"<circle cx='-30' cy='-22' r='16' fill='{INK}'/><circle cx='62' cy='-22' r='16' fill='{INK}'/>")
    if k == 'bank':
        return (f"<path d='M-110 -150 L0 -230 L110 -150 Z' fill='{P['BLUE']}' stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'/>"
                + ''.join(f"<rect x='{x}' y='-146' width='28' height='110' fill='#fff' stroke='{INK}' stroke-width='4'/>" for x in (-88, -44, 16, 60))
                + f"<rect x='-116' y='-36' width='232' height='36' rx='4' fill='#fff' stroke='{INK}' stroke-width='{sw - 2}'/>"
                f"<circle cx='0' cy='-176' r='20' fill='{P['ACC']}' stroke='{INK}' stroke-width='4'/><text x='0' y='-168' text-anchor='middle' font-size='26' fill='{INK}' {FONT}>$</text>")
    if k == 'wallet':
        return (f"<rect x='-30' y='-170' width='60' height='60' rx='6' fill='{P['GREEN']}' stroke='{INK}' stroke-width='4' transform='rotate(-12 0 -140)'/><rect x='-8' y='-176' width='60' height='60' rx='6' fill='#7be39f' stroke='{INK}' stroke-width='4' transform='rotate(8 20 -146)'/>"
                f"<rect x='-100' y='-130' width='200' height='130' rx='22' fill='#b9772e' stroke='{INK}' stroke-width='{sw - 2}'/><path d='M-100 -100 H100' stroke='{INK}' stroke-width='4'/>"
                f"<rect x='46' y='-86' width='62' height='44' rx='14' fill='{P['ACC']}' stroke='{INK}' stroke-width='4'/><circle cx='70' cy='-64' r='7' fill='{INK}'/>")
    if k == 'sprout':
        return (f"<path d='M-50 -70 L-40 0 L40 0 L50 -70 Z' fill='#d9733a' stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'/><rect x='-58' y='-86' width='116' height='22' rx='6' fill='#e8854b' stroke='{INK}' stroke-width='{sw - 2}'/>"
                f"<path d='M0 -86 Q0 -140 6 -170' stroke='#2e9e4a' stroke-width='9' fill='none' stroke-linecap='round'/>"
                f"<path d='M4 -150 Q-50 -170 -64 -130 Q-20 -112 4 -150 Z' fill='{P['GREEN']}' stroke='{INK}' stroke-width='4'/><path d='M6 -166 Q56 -196 76 -156 Q30 -134 6 -166 Z' fill='#35d982' stroke='{INK}' stroke-width='4'/>")
    if k == 'house':
        c = col(it.get('color'), 'red')
        return (f"<g stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'><rect x='-90' y='-130' width='180' height='130' fill='{PAPER}'/><path d='M-110 -130 L0 -220 L110 -130 Z' fill='{c}'/>"
                f"<rect x='-22' y='-80' width='44' height='80' fill='{P['ACC']}'/><rect x='46' y='-100' width='32' height='32' fill='{P['BLUE']}'/></g>")
    if k == 'car':
        c = col(it.get('color'), 'red')
        return (f"<g stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'><path d='M-110 -40 L-100 -80 L-50 -80 L-25 -120 L55 -120 L85 -80 L110 -70 L110 -40 Z' fill='{c}'/>"
                f"<circle cx='-60' cy='-30' r='24' fill='{INK}'/><circle cx='65' cy='-30' r='24' fill='{INK}'/><circle cx='-60' cy='-30' r='9' fill='{PAPER}'/><circle cx='65' cy='-30' r='9' fill='{PAPER}'/></g>")
    if k == 'tree':
        return (f"<g stroke='{INK}' stroke-width='{sw - 2}'><rect x='-14' y='-110' width='28' height='110' fill='#8a5a2b'/><circle cx='0' cy='-170' r='85' fill='{col(it.get('color'), 'green')}'/>"
                f"<circle cx='-30' cy='-190' r='10' fill='{P['RED']}'/><circle cx='34' cy='-155' r='10' fill='{P['RED']}'/><circle cx='8' cy='-220' r='10' fill='{P['RED']}'/></g>")
    if k == 'bucket':
        return (f"<rect class='water' x='-76' y='-150' width='152' height='0' fill='{col(it.get('color'), 'blue')}' opacity='.8'/><path d='M-90 -170 L-70 0 L70 0 L90 -170' fill='none' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>"
                + (f"<circle cx='40' cy='-20' r='8' fill='{INK}'/>" if it.get('hole') else ''))
    if k == 'bag':
        return (f"<path d='M-70 0 Q-95 -90 -35 -135 L-45 -165 L45 -165 L35 -135 Q95 -90 70 0 Z' fill='{col(it.get('color'), 'green')}' stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'/>"
                f"<text x='0' y='-45' text-anchor='middle' font-size='{it.get('size', 64)}' fill='{PAPER}' {FONT}>{it.get('text', '$')}</text>")
    if k == 'arrow':
        dx, dy = it.get('dx', 0), it.get('dy', -140)
        a = math.atan2(dy, dx)
        hx, hy = dx - 30 * math.cos(a - .5), dy - 30 * math.sin(a - .5)
        gx, gy = dx - 30 * math.cos(a + .5), dy - 30 * math.sin(a + .5)
        return f"<g stroke='{col(it.get('color'), 'red')}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round' fill='none'><path d='M0 0 L{dx} {dy}'/><path d='M{hx:.0f} {hy:.0f} L{dx} {dy} L{gx:.0f} {gy:.0f}'/></g>"
    if k == 'tag':
        sz = it.get('size', 48); n = max(1, len(str(it['text'])))
        sz = min(sz, 2 * (300 - 70) / (.62 * n))              # very long text shrinks a little instead of overflowing
        hw = max(120, .62 * sz * n / 2 + 70)                  # the tag grows with its text
        return (f"<g stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'><path d='M{-hw:.0f} -40 L{-hw + 40:.0f} -90 L{hw:.0f} -90 L{hw:.0f} 0 L{-hw + 40:.0f} 0 Z' fill='{col(it.get('color'), 'acc')}'/><circle cx='{-hw + 40:.0f}' cy='-45' r='9' fill='{PAPER}'/></g>"
                f"<text x='20' y='-30' text-anchor='middle' font-size='{sz:.0f}' fill='{INK}' {FONT}>{it['text']}</text>")
    if k == 'cash':        # white money card: coloured name header, big amount, CASH caption
        w = it.get('w', 300); nm = str(it.get('name', '')).upper(); am = fnum(it['from'], it.get('fmt', '%d'), it.get('sep', ',')) if 'from' in it else str(it.get('text', '$0'))
        asz = fit(am, 62, w - 40)
        return (f"<rect x='{-w / 2}' y='-150' width='{w}' height='150' rx='16' fill='#fff' stroke='{INK}' stroke-width='{sw - 1}'/>"
                f"<path d='M{-w / 2} -112 V-134 Q{-w / 2} -150 {-w / 2 + 16} -150 H{w / 2 - 16} Q{w / 2} -150 {w / 2} -134 V-112 Z' fill='{col(it.get('color'), 'green')}' stroke='{INK}' stroke-width='{sw - 1}'/>"
                f"<text x='0' y='-122' text-anchor='middle' font-size='22' fill='#fff' {FONT}>{nm}</text>"
                f"<text class='cnt' x='0' y='-48' text-anchor='middle' font-size='{asz:.0f}' fill='{INK}' {FONT}>{am}</text>"
                f"<text x='0' y='-16' text-anchor='middle' font-size='20' fill='{P['SUB']}' {FONT}>{it.get('sub', 'CASH')}</text>")
    if k == 'pill':        # rounded label: navy (DAY 07 / 30) or yellow title
        tx = str(it.get('text', '')); sz = it.get('size', 44)
        w = max(200, .62 * sz * len(tx) + 70)
        if w > 940:
            sz = sz * 940 / w; w = 940
        fl = col(it.get('color'), 'acc'); tc = INK if it.get('color', 'acc') in ('acc', 'paper') else '#fff'
        return (f"<rect x='{-w / 2:.0f}' y='-{sz * 1.9:.0f}' width='{w:.0f}' height='{sz * 1.9:.0f}' rx='{sz * .95:.0f}' fill='{fl}' stroke='{INK}' stroke-width='{sw - 1}'/>"
                f"<text x='0' y='-{sz * .6:.0f}' text-anchor='middle' font-size='{sz:.0f}' fill='{tc}' {FONT}>{tx}</text>")
    if k == 'counter' and it.get('pill'):      # counter on a navy rounded plate (time marker: MONTH 12)
        sz = it.get('size', 52); w = it.get('w', 400)
        return (f"<rect x='{-w / 2}' y='{-sz * 1.3:.0f}' width='{w}' height='{sz * 1.75:.0f}' rx='{sz * .87:.0f}' fill='#22306b' stroke='{INK}' stroke-width='{sw - 1}'/>"
                f"<text class='cnt' x='0' y='0' text-anchor='middle' font-size='{sz}' fill='#fff' {FONT}>{fnum(it.get('from', 0), it.get('fmt', '%d'), it.get('sep', ','))}</text>")
    if k == 'counter':
        return f"<text class='cnt' x='0' y='0' text-anchor='middle' font-size='{it.get('size', 96)}' fill='{col(it.get('color'))}' {FONT}>{fnum(it.get('from', 0), it.get('fmt', '%d'), it.get('sep', ','))}</text>"
    if k == 'clock':
        return (f"<circle cx='0' cy='-70' r='70' fill='{PAPER}' stroke='{INK}' stroke-width='{sw}'/><path class='hand' d='M0 -70 L0 -118' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
                f"<path d='M0 -70 L34 -70' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")

    if k == 'scale':
        L = 150
        pan = lambda sx, name: (f"<g class='{name}'><path d='M{sx} -240 L{sx - 60} -150 M{sx} -240 L{sx + 60} -150' stroke='{INK}' stroke-width='5' fill='none'/>"
                                f"<path d='M{sx - 75} -150 L{sx + 75} -150 Q{sx + 70} -110 {sx} -108 Q{sx - 70} -110 {sx - 75} -150 Z' fill='{PAPER}' stroke='{INK}' stroke-width='{sw - 2}'/>"
                                f"<text x='{sx}' y='-60' text-anchor='middle' font-size='{it.get('size', 36)}' fill='{INK}' {FONT}>{it.get('left' if sx < 0 else 'right', '')}</text></g>")
        return (f"<path d='M-60 0 L60 0 M0 0 L0 -240' stroke='{INK}' stroke-width='{sw + 2}' stroke-linecap='round'/>"
                f"<path class='beam' d='M-{L} -240 L{L} -240' stroke='{INK}' stroke-width='{sw + 2}' stroke-linecap='round'/>"
                f"<circle cx='0' cy='-240' r='12' fill='{P['ACC']}' stroke='{INK}' stroke-width='4'/>" + pan(-L, 'pl') + pan(L, 'pr'))
    if k == 'road':
        w = it.get('w', 420)
        lab = lambda x, key, c: f"<text x='{x}' y='-330' text-anchor='middle' font-size='{it.get('size', 38)}' fill='{c}' {FONT}>{it.get(key, '')}</text>"
        return (f"<path d='M0 0 L0 -120 Q0 -170 -{w // 3} -230 L-{w // 2} -300' stroke='{P['RED']}' stroke-width='34' stroke-linecap='round' fill='none'/>"
                f"<path d='M0 0 L0 -120 Q0 -170 {w // 3} -230 L{w // 2} -300' stroke='{P['GREEN']}' stroke-width='34' stroke-linecap='round' fill='none'/>"
                f"<path d='M0 -10 L0 -110' stroke='{PAPER}' stroke-width='6' stroke-dasharray='18 16'/>" + lab(-w // 2, 'left', P['RED']) + lab(w // 2, 'right', P['GREEN']))
    if k == 'ladder':
        n, h = it.get('n', 5), it.get('h', 320)
        return (f"<g stroke='{INK}' stroke-width='{sw}' stroke-linecap='round'><path d='M-50 0 L-40 {-h} M50 0 L40 {-h}'/>" + ''.join(f"<path d='M{-47 + i * 1} {-(i + 1) * h / (n + 1):.0f} L{47 - i * 1} {-(i + 1) * h / (n + 1):.0f}'/>" for i in range(n)) + '</g>')
    if k == 'piggy':
        return (f"<g stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'><ellipse cx='0' cy='-80' rx='110' ry='80' fill='{col(it.get('color'), 'red')}'/><rect x='-70' y='-30' width='28' height='30' fill='{col(it.get('color'), 'red')}'/><rect x='42' y='-30' width='28' height='30' fill='{col(it.get('color'), 'red')}'/>"
                f"<ellipse cx='105' cy='-80' rx='26' ry='20' fill='#f5a597'/><circle cx='55' cy='-110' r='7' fill='{INK}'/><path d='M-40 -150 L0 -145' stroke-width='10'/><path d='M-20 -150 L20 -150' stroke='{PAPER}' stroke-width='8'/></g>")
    if k == 'gift':
        c = col(it.get('color'), 'red')
        return (f"<g stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'><rect x='-80' y='-110' width='160' height='110' fill='{c}'/><rect x='-92' y='-150' width='184' height='44' fill='{c}'/>"
                f"<rect x='-14' y='-150' width='28' height='150' fill='{P['ACC']}'/><path d='M0 -150 Q-50 -210 -60 -170 Q-30 -150 0 -150 Q30 -150 60 -170 Q50 -210 0 -150' fill='{P['ACC']}'/></g>")
    if k == 'phone':
        return (f"<rect x='-70' y='-220' width='140' height='220' rx='22' fill='{INK}'/><rect x='-60' y='-205' width='120' height='185' rx='10' fill='{col(it.get('color'), 'paper')}'/>"
                f"<text x='0' y='-100' text-anchor='middle' font-size='{fit(it.get('text', ''), it.get('size', 34), 108):.0f}' fill='{INK}' {FONT}>{it.get('text', '')}</text>")
    if k == 'calendar':
        return (f"<rect x='-85' y='-170' width='170' height='170' rx='14' fill='{PAPER}' stroke='{INK}' stroke-width='{sw - 2}'/><rect x='-85' y='-170' width='170' height='46' rx='14' fill='{P['RED']}' stroke='{INK}' stroke-width='{sw - 2}'/>"
                f"<text x='0' y='-30' text-anchor='middle' font-size='{fit(it.get('text', '12'), it.get('size', 80), 150):.0f}' fill='{INK}' {FONT}>{it.get('text', '12')}</text>")
    if k == 'card':
        return (f"<rect x='-130' y='-170' width='260' height='170' rx='18' fill='{col(it.get('color'), 'blue')}' stroke='{INK}' stroke-width='{sw - 2}'/><rect x='-130' y='-130' width='260' height='34' fill='{INK}'/>"
                f"<rect x='-100' y='-70' width='56' height='40' rx='6' fill='{P['ACC']}' stroke='{INK}' stroke-width='3'/>"
                f"<text x='0' y='-8' text-anchor='middle' font-size='{fit(it.get('text', ''), it.get('size', 30), 236):.0f}' fill='{PAPER}' {FONT}>{it.get('text', '')}</text>")
    if k == 'chart':
        pts = it.get('pts', [[0, 0], [.3, .15], [.6, .4], [1, 1]])
        w, h = it.get('w', 520), it.get('h', 320)
        d = ' '.join(f"{'M' if i == 0 else 'L'}{-w / 2 + x * w:.0f} {-y * h:.0f}" for i, (x, y) in enumerate(pts))
        return (f"<path d='M{-w / 2} {-h - 10} L{-w / 2} 0 L{w / 2 + 10} 0' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>"
                f"<path class='ln' d='{d}' pathLength='1' stroke-dasharray='1' stroke-dashoffset='1' stroke='{col(it.get('color'), 'green')}' stroke-width='14' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
    if k == 'magnifier':
        return (f"<circle cx='0' cy='-120' r='70' fill='{PAPER}' fill-opacity='.6' stroke='{INK}' stroke-width='{sw + 2}'/><path d='M50 -70 L110 0' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
                f"<text x='0' y='-102' text-anchor='middle' font-size='{it.get('size', 56)}' fill='{P['RED']}' {FONT}>{it.get('text', '?')}</text>")
    if k == 'checklist':
        rows, n = it.get('items', []), it.get('n', 0)
        it = {**it, 'size': min(it.get('size', 34), 495 / (.64 * max([len(str(r)) for r in rows] or [1])))}   # long lines shrink to stay on the card
        return ''.join(f"<g class='row' data-i='{i}' opacity='{1 if i < n else 0}'><rect x='-300' y='{-(len(rows) - i) * 90}' width='600' height='78' rx='14' fill='{PAPER}' stroke='{INK}' stroke-width='4'/>"
                       f"<path d='M-270 {-(len(rows) - i) * 90 + 40} l16 16 l30 -34' stroke='{P['GREEN']}' stroke-width='9' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
                       f"<text x='-195' y='{-(len(rows) - i) * 90 + 52}' font-size='{it.get('size', 34)}' fill='{INK}' {FONT}>{r}</text></g>" for i, r in enumerate(rows))
    if k == 'pie':
        parts, r, a0, out = it.get('parts', [['A', 60, 'green'], ['B', 40, 'red']]), it.get('r', 130), -math.pi / 2, ''
        tot = sum(x[1] for x in parts)
        for lab, v, c in parts:
            a1 = a0 + 2 * math.pi * v / tot
            x0, y0, x1, y1 = r * math.cos(a0), r * math.sin(a0), r * math.cos(a1), r * math.sin(a1)
            out += f"<path d='M0 0 L{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if a1 - a0 > math.pi else 0} 1 {x1:.1f} {y1:.1f} Z' fill='{col(c)}' stroke='{INK}' stroke-width='4' transform='translate(0 {-r - 10})'/>"
            a0 = a1
        return out + (f"<circle cx='0' cy='{-r - 10}' r='{r * .5:.0f}' fill='{P['BG']}' stroke='{INK}' stroke-width='4'/><text x='0' y='{-r - 10 + it.get('size', 36) * .35:.0f}' text-anchor='middle' font-size='{it.get('size', 36)}' fill='{INK}' {FONT}>{it.get('text', '')}</text>")
    if k == 'receipt':
        rows = it.get('items', ['', '', ''])
        sz = it.get('size', 30); n = max(len(str(r)) for r in rows) or 1
        sz = min(sz, 2 * (300 - 28) / (.64 * n))                  # a long line shrinks instead of leaving the paper
        hw = max(110, .64 * sz * n / 2 + 28)                       # the paper widens to its longest line
        zig = ''.join(f' L{hw - 20 - 40 * j:.0f} -14 L{hw - 40 - 40 * j:.0f} 0' for j in range(int(hw // 20)))
        return (f"<path d='M{-hw:.0f} 0 L{-hw:.0f} -240 L{hw:.0f} -240 L{hw:.0f} 0{zig} L{-hw:.0f} 0 Z' fill='{PAPER}' stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'/>"
                + ''.join(f"<text x='0' y='{-190 + i * 52}' text-anchor='middle' font-size='{sz:.0f}' fill='{INK}' {FONT}>{r}</text>" for i, r in enumerate(rows)))
    raise ValueError(k)


def shadow(it):
    if it['kind'] in ('text', 'counter', 'arrow', 'chart', 'checklist', 'tag', 'bar', 'pie', 'pill', 'cash'):
        return ''
    w = {'figure': 62, 'house': 120, 'car': 125, 'bank': 128, 'cart': 110, 'tree': 70}.get(it['kind'], 80)
    return f"<ellipse cx='0' cy='2' rx='{w}' ry='11' fill='#000' opacity='.16'/>"


def wrap(text, size, width):
    words, lines, cur = text.split(), [], ''
    per = max(4, int(width / (size * .62)))
    for w in words:
        if len(cur) + len(w) + 1 > per and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + [cur]


def nominal(spec):
    """speech spans before any voice exists (QA): ~2.4 words/s English, ~3 syllable-words/s Vietnamese"""
    if spec.get('silent'):                       # no voice: every beat lasts its own `d` seconds
        pos, spans = .5, []
        for b in spec['beats']:
            spans.append((round(pos, 2), round(pos + b.get('d', 5) - .3, 2))); pos += b.get('d', 5)
        return spans, round(pos + .8, 2)
    rate = 3.0 if spec.get('lang') == 'vi' else 2.4
    pos, spans = .35, []
    for b in spec['beats']:
        n = len(b['say'].split()) / rate
        spans.append((round(pos, 2), round(pos + n, 2))); pos += n + .3
    return spans, round(spans[-1][1] + 1.2, 2)


class Build:
    def __init__(self, spec, fmt, timing):
        global P
        self.pal = spec.get('palette', 'cream')
        P = PAL[self.pal]
        self.lk = LOOKS.get(self.pal, LOOKS['cream'])
        self.land = fmt == 'landscape'
        self.CW, self.CH = (1920, 1080) if self.land else (1080, 1920)
        self.LS = 1.15 if self.land else 1.0            # item scale on the wide frame
        self.FY = int(round(self.my(900)))                          # floor line (canvas y)
        self.spec, self.beats = spec, spec['beats']
        spans, dur = timing if timing else nominal(spec)
        self.spans, self.dur = spans, dur
        self.w0 = [0.0] + [max(0.0, s[0] - .12) for s in spans[1:]]
        self.w1 = self.w0[1:] + [dur]
        self.cap, self.stg, self.js, self.hits, self.whoosh, self.snd = [], [], [], [], [], []   # snd: typed sound events (time, name)
        self.info, self.ids, self.nb = {}, {}, 0

    def mx(self, x):            # stage x (0..1080) -> canvas x. The wide frame spreads the scene over the whole width, no side panel
        return 130 + x * 1.5 if self.land else x

    def my(self, y):
        return 70 + y * .85 if self.land else self.lk.get('oy', 340) + y

    def tl(self, s):
        self.js.append(s)

    def backdrop(self):
        """background, floor and decor of this video type"""
        import random
        P_, lk, land, dur, CW, CH, FY = P, self.lk, self.land, self.dur, self.CW, self.CH, self.FY
        tl, rnd, bg = self.tl, random.Random(5), self.lk['bg']
        svg = ''
        if bg == 'grid':
            step = 48 if self.pal == 'bee' else 60
            svg += (f"<defs><pattern id='g' width='{step}' height='{step}' patternUnits='userSpaceOnUse'><path d='M{step} 0H0V{step}' fill='none' stroke='{P_['FLOOR']}' stroke-width='2'/></pattern></defs>"
                    f"<rect width='{CW}' height='{CH}' fill='{P_['BG']}'/><rect width='{CW}' height='{CH}' fill='url(#g)'/>")
        elif bg == 'room' and self.spec.get('backdrop') in sets.NAMES:     # topic place (bank, supermarket, office...) instead of the toy room
            svg += sets.room(self.spec['backdrop'], CW, CH, FY, self.spec.get('sign', '')) + f"<rect width='{CW}' height='{CH}' fill='#ffffff' opacity='{self.spec.get('veil', .62)}'/>"   # soft veil: the place stays readable but the labels and jars stay on top
        elif bg == 'room':      # bright toy room: sky-blue wall, a window with a sun, a shelf, two warm lamps
            svg += (f"<defs><linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#bfe3ff'/><stop offset='1' stop-color='#e9f6ff'/></linearGradient>"
                    f"<linearGradient id='cone' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff2a8' stop-opacity='.75'/><stop offset='1' stop-color='#fff2a8' stop-opacity='0'/></linearGradient></defs>"
                    f"<rect width='{CW}' height='{CH}' fill='url(#wall)'/>")
            for k in range(0, CW, 120):          # wallpaper stripes
                svg += f"<rect x='{k}' y='0' width='60' height='{FY}' fill='#ffffff' opacity='.28'/>"
            for k in range(7):                   # bunting along the top wall
                bx = CW * (k + .5) / 7
                svg += f"<path d='M{bx - 40} {250 if not land else 170} L{bx + 40} {250 if not land else 170} L{bx} {310 if not land else 230} Z' fill='{[P_['RED'], P_['ACC'], P_['GREEN'], P_['BLUE']][k % 4]}' stroke='{P_['INK']}' stroke-width='3'/>"
            for i, lx in enumerate((CW * .16, CW * .84)):       # two hanging lamps with a yellow pool of light
                top, half = (170 if not land else 110), (300 if not land else 330)
                svg += (f"<g id='lamp{i}'><line x1='{lx}' y1='0' x2='{lx}' y2='{top}' stroke='{P_['INK']}' stroke-width='5'/>"
                        f"<path d='M{lx - 22} {top + 30} L{lx - half} {FY} L{lx + half} {FY} L{lx + 22} {top + 30} Z' fill='url(#cone)'/>"
                        f"<path d='M{lx - 44} {top + 34} L{lx - 24} {top} L{lx + 24} {top} L{lx + 44} {top + 34} Z' fill='#ff8a3d' stroke='{P_['INK']}' stroke-width='4'/></g>")
                tl(f"tl.to('#lamp{i}',{{opacity:.8,duration:{2.2 + i * .7},repeat:{int(dur / 2) + 1},yoyo:true,ease:'sine.inOut'}},0);")
        elif bg == 'sets':      # the beats bring their own full-frame sets
            svg += f"<rect width='{CW}' height='{CH}' fill='{P_['BG']}'/>"
        elif bg == 'paper':     # bright paper: sun with rays, soft clouds, green hill behind the horizon
            svg += (f"<rect width='{CW}' height='{CH}' fill='{P_['BG']}'/>"
                    f"<g id='sun'><circle cx='{CW - 150 if not land else 150}' cy='{150 if land else 120}' r='46' fill='#ffd23f' stroke='{P_['INK']}' stroke-width='6'/>"
                    + ''.join(f"<line x1='{(CW - 150 if not land else 150) + 70 * math.cos(k * math.pi / 4)}' y1='{(150 if land else 120) + 70 * math.sin(k * math.pi / 4)}' x2='{(CW - 150 if not land else 150) + 96 * math.cos(k * math.pi / 4)}' y2='{(150 if land else 120) + 96 * math.sin(k * math.pi / 4)}' stroke='{P_['INK']}' stroke-width='6' stroke-linecap='round'/>" for k in range(8)) + "</g>")
            tl(f"tl.to('#sun',{{rotation:30,svgOrigin:'{CW - 150 if not land else 150} {150 if land else 120}',duration:{dur:.1f},ease:'none'}},0);")
            svg += f"<path d='M0 {FY} Q{CW * .25} {FY - 150} {CW * .5} {FY - 40} T{CW} {FY - 90} V{FY} Z' fill='#c9f0b8' stroke='{P_['INK']}' stroke-width='5'/>"
            for i, (cx, cy) in enumerate(((CW * .3, 700 if not land else 330), (CW * .72, 840 if not land else 470))):
                svg += f"<g id='cl{i}' transform='translate({cx} {cy})'><ellipse rx='80' ry='28' fill='#fff' stroke='{P_['INK']}' stroke-width='5'/><ellipse cx='-30' cy='-22' rx='42' ry='28' fill='#fff' stroke='{P_['INK']}' stroke-width='5'/><ellipse cx='28' cy='-26' rx='46' ry='30' fill='#fff' stroke='{P_['INK']}' stroke-width='5'/><ellipse rx='78' ry='24' fill='#fff'/></g>"
                tl(f"tl.to('#cl{i}',{{x:{160 if i % 2 else -160},duration:{dur / 2:.1f},repeat:1,yoyo:true,ease:'sine.inOut'}},0);")
        else:
            svg += (f"<defs><linearGradient id='pg' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{P_['BG']}'/><stop offset='1' stop-color='#ffb99a'/></linearGradient></defs>"
                    f"<rect width='{CW}' height='{CH}' fill='url(#pg)'/>")
        cardsvg = ''
        if lk.get('card') and land:
            ec = P_['INK'] if self.pal == 'bee' else P_['RED']
            cardsvg += (f"<rect x='104' y='266' width='1740' height='640' rx='44' fill='{P_['ACC']}'/>"
                    f"<rect x='90' y='250' width='1740' height='640' rx='44' fill='{P_['PAPER']}' stroke='{ec}' stroke-width='8'/>")
        if lk.get('card') and not land:     # a paper card behind the picture, like the infographic cards of the references
            ec = P_['INK'] if self.pal == 'bee' else P_['RED']
            cardsvg += (f"<rect x='52' y='416' width='1008' height='1060' rx='44' fill='{P_['ACC']}'/>"
                    f"<rect x='36' y='400' width='1008' height='1060' rx='44' fill='{P_['PAPER']}' stroke='{ec}' stroke-width='8'/>")
        dots = []
        nd = int((56 if land else 26) * lk['dots'])
        for i in range(nd):
            r, x0, y0 = rnd.choice((18, 26, 36, 48) if land else (14, 22, 32, 42)), rnd.randint(30, CW - 30), rnd.randint(0, CH)
            dots.append(f"<circle id='d{i}' cx='{x0}' cy='{y0}' r='{r}' fill='{rnd.choice((P_['ACC'], P_['RED'], P_['BLUE'], P_['GREEN']))}' opacity='{lk.get('dotop', .28)}'/>")
            tl(f"tl.to('#d{i}',{{y:{-rnd.randint(260, 520)},x:{rnd.randint(-70, 70)},duration:{rnd.uniform(5, 9):.1f},repeat:{int(dur / 5) + 1},yoyo:true,ease:'sine.inOut'}},0);")
        if bg == 'paper':       # slow coloured motes drifting up through the dark, so a drawing-only beat is never frozen
            for i in range(16):
                dots.append(f"<circle id='m{i}' cx='{rnd.randint(40, CW - 40)}' cy='{rnd.randint(300, CH - 100)}' r='{rnd.choice((3, 4, 5))}' fill='{rnd.choice((P_['ACC'], P_['RED'], P_['BLUE'], P_['GREEN']))}' opacity='.5'/>")
                tl(f"tl.to('#m{i}',{{y:{-rnd.randint(140, 320)},x:{rnd.randint(-80, 80)},duration:{rnd.uniform(2.5, 4.5):.1f},repeat:{int(dur / 2.5) + 1},yoyo:true,ease:'sine.inOut'}},0);")
        if bg == 'room':        # sparkles (also over a topic place: keeps ambient motion) floating in the lamp light
            for i in range(22):
                dots.append(f"<circle id='d{i}' cx='{rnd.randint(40, CW - 40)}' cy='{rnd.randint(200, FY)}' r='{rnd.choice((3, 4, 5))}' fill='{rnd.choice((P_['ACC'], '#ffffff', P_['RED']))}' opacity='.6'/>")
                tl(f"tl.to('#d{i}',{{y:{-rnd.randint(60, 200)},x:{rnd.randint(-40, 40)},duration:{rnd.uniform(4, 8):.1f},repeat:{int(dur / 4) + 1},yoyo:true,ease:'sine.inOut'}},0);")
        if lk['deco']:      # clouds and a two-layer skyline (parallax) behind the stage
            clouds = []
            for i, (cx, cy, sc) in enumerate(((260, 190, 1.0), (900, 300, .8), (1500, 150, 1.2))) if land else enumerate(((220, 510, 1.0), (700, 640, .8), (940, 460, 1.2))):
                clouds.append(f"<g id='cl{i}' opacity='.8' transform='translate({cx} {cy}) scale({sc})'><ellipse cx='0' cy='0' rx='90' ry='34' fill='{P_['PAPER']}'/><ellipse cx='-40' cy='-22' rx='50' ry='34' fill='{P_['PAPER']}'/><ellipse cx='36' cy='-28' rx='56' ry='38' fill='{P_['PAPER']}'/></g>")
                tl(f"tl.to('#cl{i}',{{x:{(160 if i % 2 else -160)},duration:{dur / 2:.1f},repeat:1,yoyo:true,ease:'sine.inOut'}},0);")
            for li, (op, hmin, hmax, drift) in enumerate(((.07, 200, 560, 50), (.12, 120, 380, -90))):
                x, parts = -260, []
                while x < CW + 260:
                    bw, bh = rnd.choice((90, 110, 140, 170)), rnd.randint(hmin, hmax)
                    parts.append(f"<rect x='{x}' y='{FY - bh}' width='{bw}' height='{bh}' fill='{P_['INK']}' opacity='{op}'/>")
                    for wy in range(60, bh - 20, 52):
                        for wx in range(18, bw - 20, 36):
                            parts.append(f"<rect x='{x + wx}' y='{FY - bh + wy}' width='14' height='20' fill='{P_['PAPER']}' opacity='{op * 4:.2f}'/>")
                    x += bw + rnd.randint(4, 24)
                self.stg.append(f"<g id='sky{li}'>{''.join(parts)}</g>")
                tl(f"tl.to('#sky{li}',{{x:{drift},duration:{dur:.1f},ease:'none'}},0);")
            self.stg.append(''.join(clouds))
        fl = lk['floor']
        if bg == 'room' and self.spec.get('backdrop') in sets.NAMES:
            fl = 'none'                   # the place brings its own floor
        if fl == 'solid':
            self.stg.append(f"<rect x='0' y='{FY}' width='{CW}' height='{CH - FY}' fill='{P_['FLOOR']}' opacity='.7'/><line x1='0' y1='{FY}' x2='{CW}' y2='{FY}' stroke='{P_['INK']}' stroke-width='{P_['SW']}'/>")
        elif fl == 'planks':          # warm wood floor with plank lines and a soft rug
            s = f"<rect x='0' y='{FY}' width='{CW}' height='{CH - FY}' fill='{P_['FLOOR']}'/><line x1='0' y1='{FY}' x2='{CW}' y2='{FY}' stroke='{P_['INK']}' stroke-width='5'/>"
            for k in range(0, CW + 160, 160):
                s += f"<line x1='{k}' y1='{FY}' x2='{k - 90}' y2='{CH}' stroke='#d99a4e' stroke-width='3'/>"
            s += f"<ellipse cx='{CW / 2}' cy='{FY + 70}' rx='{CW * .34}' ry='34' fill='#ff8a8a' opacity='.55'/>"
            self.stg.append(s)
        elif fl == 'grass':           # thin ink horizon, grass band below it
            self.stg.append(f"<rect x='0' y='{FY}' width='{CW}' height='{CH - FY}' fill='{P_['FLOOR']}'/><line x1='0' y1='{FY}' x2='{CW}' y2='{FY}' stroke='{P_['INK']}' stroke-width='{P_['SW'] + 2}'/>"
                            + ''.join(f"<path d='M{k} {FY + 4} l-8 -22 M{k} {FY + 4} l8 -22' stroke='{P_['INK']}' stroke-width='4' stroke-linecap='round'/>" for k in range(40, CW, 90))
                            + ''.join(f"<g transform='translate({rnd.randint(40, CW - 40)} {rnd.randint(FY + 60, CH - 40)})'><circle r='11' fill='{rnd.choice((P_['RED'], P_['ACC'], '#ff8fc0', '#ffffff'))}' stroke='{P_['INK']}' stroke-width='3'/><circle r='4' fill='{P_['INK']}'/></g>" for _ in range(14 if land else 20)))
        return svg, ''.join(dots) + cardsvg

    def caption(self, bi, b, w0, w1):
        P_, land, cap = P, self.land, self.lk['cap']
        ink, sub = P_['INK'], b.get('sub')
        if not b.get('caption') or (cap == 'pill' and not b.get('title')):
            return                          # silent videos carry their words in objects (labels, year chip), not in a caption
        lg = 1.25 if b['caption'].isascii() else 1.42
        W = self.CW
        if cap == 'plaque':                 # a cream plaque hanging from two strings, like the signs over the lamps
            size = 54 if land else 56
            lines = wrap(b['caption'].upper(), size, 900 if land else 900)
            pw = max(len(l) for l in lines) * size * .72 + 80
            ph = len(lines) * size * lg + 36
            cx, top = W / 2, (30 if land else 70)
            body = (f"<line x1='{cx - pw / 2 + 30}' y1='0' x2='{cx - pw / 2 + 30}' y2='{top}' stroke='{P_['SUB']}' stroke-width='3'/><line x1='{cx + pw / 2 - 30}' y1='0' x2='{cx + pw / 2 - 30}' y2='{top}' stroke='{P_['SUB']}' stroke-width='3'/>"
                    f"<rect x='{cx - pw / 2}' y='{top}' width='{pw}' height='{ph}' rx='10' fill='#efe6d2' stroke='{ink}' stroke-width='3'/>")
            body += ''.join(f"<text x='{cx}' y='{top + 18 + size * .8 + i * size * lg:.0f}' text-anchor='middle' font-size='{size}' letter-spacing='3' fill='#1b1a1c' {FONT}>{ln}</text>" for i, ln in enumerate(lines))
            if sub:
                body += f"<text x='{cx}' y='{top + ph + 50}' text-anchor='middle' font-size='36' letter-spacing='4' fill='{P_['ACC']}' {FONT}>{sub}</text>"
        elif cap == 'huge':                 # one huge keyword, a tiny spaced kicker above it
            size = 120 if land else 130
            x, anc, wd = (W - 90, 'end', 1000) if land else (W / 2, 'middle', 960)
            lines = wrap(b['caption'].upper(), size, wd)
            while len(lines) > 2 and size > 70:
                size -= 8; lines = wrap(b['caption'].upper(), size, wd)
            y0 = 270 if land else 330
            body = (f"<text x='{x}' y='{y0 - size * 1.2:.0f}' text-anchor='{anc}' font-size='34' letter-spacing='9' fill='{P_['SUB']}' {FONT}>{(sub or '').upper()}</text>" if sub else '')
            body += ''.join(f"<text x='{x}' y='{y0 + i * size * lg:.0f}' text-anchor='{anc}' font-size='{size}' fill='{ink}' {FONT}>{ln}</text>" for i, ln in enumerate(lines))
        elif cap == 'left':                 # navy title top-left, the key line on a yellow marker stroke
            size = 80 if land else 66
            x, wd = (110, 1500) if land else (70, 940)
            lines = wrap(b['caption'], size, wd)
            while len(lines) > 3 and size > 46:
                size -= 6; lines = wrap(b['caption'], size, wd)
            y0 = 190 if land else 200
            body = ''
            for i, ln in enumerate(lines):
                yy = y0 + i * size * lg
                if i == len(lines) - 1:
                    body += f"<rect x='{x - 10}' y='{yy - size * .75:.0f}' width='{len(ln) * size * .56 + 20:.0f}' height='{size * .95:.0f}' rx='6' fill='{P_['ACC']}' opacity='.75'/>"
                body += f"<text x='{x}' y='{yy:.0f}' font-size='{size}' fill='{ink}' {FONT}>{ln}</text>"
            if sub:
                body += f"<text x='{x}' y='{y0 + len(lines) * size * lg + 6:.0f}' font-size='38' fill='{P_['RED']}' {FONT}>{sub}</text>"
        elif cap == 'pill':                 # yellow rounded title pill at the top (only on beats with "title": true)
            size = 44 if land else 50
            tx = b['caption'].upper()
            pw = min(self.CW * .9, len(tx) * size * .64 + 80)
            size = min(size, size * (pw - 80) / max(1, len(tx) * size * .64))
            y0 = 120 if land else 330
            body = (f"<rect x='{W / 2 - pw / 2:.0f}' y='{y0}' width='{pw:.0f}' height='{size * 1.9:.0f}' rx='{size * .95:.0f}' fill='{P_['ACC']}' stroke='{ink}' stroke-width='5'/>"
                    f"<text x='{W / 2}' y='{y0 + size * 1.3:.0f}' text-anchor='middle' font-size='{size:.0f}' fill='{ink}' {FONT}>{tx}</text>")
        elif cap == 'head':                 # news-style big coloured headline
            size = 96 if land else 88
            wd = 1500 if land else 960
            lines = wrap(b['caption'], size, wd)
            while len(lines) > (2 if land else 3) and size > 52:
                size -= 6; lines = wrap(b['caption'], size, wd)
            y0 = 160 if land else 220
            body = ''
            for i, ln in enumerate(lines):
                yy = y0 + i * size * lg
                last = i == len(lines) - 1
                if last:
                    body += f"<rect x='{W / 2 - len(ln) * size * .29 - 14:.0f}' y='{yy - size * .76:.0f}' width='{len(ln) * size * .58 + 28:.0f}' height='{size * .95:.0f}' rx='8' fill='{P_['ACC']}' opacity='.8'/>"
                body += f"<text x='{W / 2}' y='{yy:.0f}' text-anchor='middle' font-size='{size}' fill='{P_['RED'] if last else ink}' {FONT}>{ln}</text>"
            if sub:
                body += f"<text x='{W / 2}' y='{y0 + len(lines) * size * lg + 10:.0f}' text-anchor='middle' font-size='42' fill='{P_['SUB']}' {FONT}>{sub}</text>"
        else:                               # 'center'
            capx, capw = (W / 2, 1500) if land else (540, 960)
            size = 84 if land else 92
            lines = wrap(b['caption'], size, capw)
            while len(lines) > (2 if land else 2) and size > 46:
                size -= 6; lines = wrap(b['caption'], size, capw)
            cy = 150 if land else (170 if len(lines) == 2 else 230)
            body = ''.join(f"<text x='{capx}' y='{cy + i * size * lg:.0f}' text-anchor='middle' font-size='{size}' fill='{ink}' {FONT}>{ln}</text>" for i, ln in enumerate(lines))
            if sub:
                body += f"<text x='{capx}' y='{cy + len(lines) * size * lg + 20:.0f}' text-anchor='middle' font-size='{46 if land else 44}' fill='{P_['RED']}' {FONT}>{sub}</text>"
        self.cap.append(f"<g id='cap{bi}' opacity='0'>{body}</g>")
        self.tl(f"tl.set('#cap{bi}',{{opacity:1}},{w0:.3f}).fromTo('#cap{bi}',{{y:30}},{{y:0,duration:.35,ease:'back.out(2)'}},{w0:.3f}).set('#cap{bi}',{{opacity:0}},{w1:.3f});")

    def karaoke(self, bi, b, s0, s1):
        P_, land, kar = P, self.land, self.lk['kar']
        if kar == 'none':
            return
        if not b.get('say'):
            return
        words = b['say'].split()
        per = 1 if kar in ('word', 'outline') else 3
        chunks, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) >= per or len(' '.join(cur)) > 18:
                chunks.append(' '.join(cur)); cur = []
        if cur:
            chunks.append(' '.join(cur))
        tot = sum(len(c) for c in chunks) or 1
        tt = s0
        kx = self.CW / 2
        ky = {'chunks': 1620, 'word': 1640, 'pill': 1640, 'small': 1640, 'outline': 1560}[kar] if not land else {'chunks': 950, 'word': 995, 'pill': 995, 'small': 980, 'outline': 960}[kar]
        kw = 1500 if land else 980
        for ci, c in enumerate(chunks):
            dd = (s1 - s0) * len(c) / tot
            ks = min(96 if kar == 'outline' else 80 if kar == 'word' else (46 if kar == 'small' else 66), int(kw / (len(c) * .6)))
            eid = f'k{bi}_{ci}'
            pill = ''
            if kar == 'pill':
                pw = len(c) * ks * .58 + 90
                pill = f"<rect x='{kx - pw / 2:.0f}' y='{ky - ks * .95:.0f}' width='{pw:.0f}' height='{ks * 1.45:.0f}' rx='{ks * .72:.0f}' fill='{P_['RED']}' stroke='{P_['INK']}' stroke-width='4'/>"
            fill = '#ffffff' if kar in ('pill', 'outline') else (P_['INK'] if kar in ('small', 'word') or ci % 2 == 0 else P_['RED'])
            stroke = '' if kar == 'pill' else (f" stroke='{P_['INK']}' stroke-width='16' stroke-linejoin='round' paint-order='stroke'" if kar == 'outline' else f" stroke='{P_['BG']}' stroke-width='10' paint-order='stroke'")
            self.cap.append(f"<g id='{eid}' opacity='0'>{pill}<text x='{kx}' y='{ky}' text-anchor='middle' font-size='{ks}' fill='{fill}'{stroke} {FONT}>{c}</text></g>")
            self.tl(f"tl.set('#{eid}',{{opacity:1}},{tt:.3f}).fromTo('#{eid}',{{scale:.85,svgOrigin:'{kx} {ky}'}},{{scale:1,duration:.15}},{tt:.3f}).set('#{eid}',{{opacity:0}},{tt + dd:.3f});")
            tt += dd

    def run(self):
        P_, land, dur, tl, lk = P, self.land, self.dur, self.tl, self.lk
        svg0, dots = self.backdrop()
        zb = lk['zoom'][1 if land else 0]
        tl(f"const cam={{z:1}};function camApply(){{document.querySelector('#stg').setAttribute('transform','matrix('+cam.z+',0,0,'+cam.z+','+({self.CW / 2}*(1-cam.z))+','+({self.FY}*(1-cam.z))+')')}};")
        pers = []     # persistent item element ids
        cur_set, nset = None, 0
        for bi, b in enumerate(self.beats):
            w0, w1, (s0, s1) = self.w0[bi], self.w1[bi], self.spans[bi]
            L = w1 - w0
            span = L * .85
            ev = [w0]
            self.whoosh.append(w0); self.snd.append((w0, 'whoosh'))
            # camera: slow push in on even beats, push out on odd beats (never a jump)
            z0, z1 = (zb, zb * 1.04) if bi % 2 == 0 else (zb * 1.04, zb)
            tl(f"tl.fromTo(cam,{{z:{z0:.3f}}},{{z:{z1:.3f},duration:{L:.3f},ease:'none',onUpdate:camApply}},{w0:.3f});")
            self.caption(bi, b, w0, w1)
            self.karaoke(bi, b, s0, s1)
            if b.get('set') and (b['set'], b.get('sign', '')) != cur_set:      # a new place: full-frame set + a navy wipe panel crossing the picture
                key = (b['set'], b.get('sign', ''))
                sid = f'set{nset}'; nset += 1
                self.stg.append(f"<g id='{sid}' opacity='0'>{sets.room(b['set'], self.CW, self.CH, self.FY, b.get('sign', ''))}</g>")
                tl(f"tl.set('#{sid}',{{opacity:1}},{w0:.3f});")
                if nset > 1:
                    tl(f"tl.set('#set{nset - 2}',{{opacity:0}},{w0:.3f});")
                if cur_set is not None:
                    wid = f'wipe{nset}'
                    self.cap.append(f"<g id='{wid}' opacity='0'><polygon points='{self.CW + 160},0 {self.CW * 2 + 160},0 {self.CW * 2},{self.CH} {self.CW},{self.CH}' fill='#1d2457'/><polygon points='{self.CW + 130},0 {self.CW + 160},0 {self.CW},{self.CH} {self.CW - 30},{self.CH}' fill='#ffc933'/></g>")
                    tl(f"tl.set('#{wid}',{{opacity:1,x:0}},{w0:.3f}).to('#{wid}',{{x:{-self.CW * 2 - 200},duration:.42,ease:'power2.inOut'}},{w0:.3f}).set('#{wid}',{{opacity:0}},{w0 + .44:.3f});")
                cur_set = key
            # items
            local = []
            for ii, it in enumerate(b.get('items', [])):
                eid = f"i{bi}_{ii}"
                key = it.get('id', eid)
                if lk.get('kid') and it['kind'] == 'figure':
                    it.setdefault('style', 'kid')
                self.ids[key] = eid
                frac = it.get('t', min(.8, .04 + .14 * ii))
                ts = w0 + frac * span
                te = dur if it.get('life') == 'all' else w1
                x, y, s = self.mx(it['x']), self.my(it['y']), it.get('s', 1.6 if it.get('style') == 'kid' else DEFS.get(it['kind'], 1)) * self.LS
                if it['kind'] == 'figure' and it.get('style') == 'kid':
                    s *= lk.get('kidfit', 1.0)           # specs written for the stick figure: the kid is wider, so it is drawn a bit smaller
                self.info[eid] = dict(it, x=x, y=y, s=s, ts=ts, te=te, bi=bi)
                # outer g: plain translate (moved/shaken/faded by GSAP as x,y,opacity); .sc: scale about the anchor; .in: idle bob
                self.stg.append(f"<g id='{eid}' data-n='{key}' opacity='0' transform='translate({x} {y})'><g class='sc' data-svg-origin='0 0'>{shadow(it)}<g class='in'>{draw(it)}</g></g></g>")
                tl(f"tl.set('#{eid} .sc',{{scale:{s}}},0).set('#{eid}',{{opacity:0}},0)")
                tl(f".set('#{eid}',{{opacity:1}},{ts:.3f}).fromTo('#{eid} .sc',{{scale:{s * .2:.3f},y:30}},{{scale:{s},y:0,duration:.4,ease:'back.out(2.2)'}},{ts:.3f});")
                self.hits.append(ts); ev.append(ts)
                self.snd.append((ts, 'coin' if it['kind'] in ('coin', 'bag', 'wallet', 'piggy', 'stack', 'gift') else 'blip' if it['kind'] in ('figure', 'counter', 'text') else 'pop'))
                if it.get('life') == 'all':
                    pers.append(eid)
                else:
                    local.append(eid)
                if it['kind'] == 'chart':
                    tl(f"tl.to('#{eid} .ln',{{strokeDashoffset:0,duration:{it.get('d', 1.6)},ease:'power1.inOut'}},{ts + .3:.3f});")
                    ev.append(ts + .9)
                if te < dur:
                    tl(f"tl.set('#{eid}',{{opacity:0}},{te:.3f});")
                amp = 5 if it['kind'] in ('figure', 'coin', 'bag', 'tag') else 3
                n = max(1, int((te - ts) / .9)) if te - ts > .9 else 1
                tl(f"tl.to('#{eid} .in',{{y:-{amp},duration:.45,repeat:{n * 2 - 1},yoyo:true,ease:'sine.inOut'}},{ts + .45:.3f});")
                for a in it.get('anim', []):
                    ev.append(self.anim(eid, w0 + a['t'] * span, a))
            for a in b.get('anims', []):
                eid = self.ids.get(a['target'])
                if not eid:
                    raise ValueError(f"anim target {a['target']!r} is not an item id")
                ev.append(self.anim(eid, w0 + a['t'] * span, a))
            # a viewer should see something change at least every ~0.9 s: fill the gaps with pops on this beat's objects
            pool = [e for e in local + pers if e in self.info and self.info[e]['kind'] not in ('checklist',)]
            ev = sorted(set(round(e, 2) for e in ev if e <= w1)) + [w1]
            k = 0
            for a_, c_ in zip(ev, ev[1:]):
                x = a_ + .85
                while x < c_ - .15 and pool:
                    self.anim(pool[k % len(pool)], x, {'do': 'pop'}); k += 1; x += .85
        # progress + note
        if lk['prog'] == 'bar':
            px, py, pw = (610, 1010, 700) if land else (60, 1720, 960)
            self.cap.append(f"<rect x='{px}' y='{py}' width='{pw}' height='14' rx='7' fill='none' stroke='{P_['INK']}' stroke-width='3' opacity='.5'/><rect id='prog' x='{px}' y='{py}' width='0' height='14' rx='7' fill='{P_['ACC']}'/>")
            tl(f"tl.to('#prog',{{attr:{{width:{pw}}},duration:{dur},ease:'none'}},0);")
        elif lk['prog'] == 'top':     # thin line with a round icon, like the reference's top-left progress
            px, py, pw = (110, 56, 1700) if land else (120, 64, 880)
            self.cap.append(f"<circle cx='{px - 40}' cy='{py}' r='18' fill='none' stroke='{P_['INK']}' stroke-width='4'/><circle cx='{px - 40}' cy='{py}' r='6' fill='{P_['INK']}'/><rect x='{px}' y='{py - 3}' width='{pw}' height='6' rx='3' fill='{P_['SUB']}' opacity='.35'/><rect id='prog' x='{px}' y='{py - 3}' width='0' height='6' rx='3' fill='{P_['INK']}'/>")
            tl(f"tl.to('#prog',{{attr:{{width:{pw}}},duration:{dur},ease:'none'}},0);")
        nx, ny = (self.CW / 2, 1058) if land else (540, 1850)
        self.cap.append(f"<text x='{nx}' y='{ny}' text-anchor='middle' font-size='26' fill='{P_['SUB']}' {FONT}>{self.spec.get('note', 'EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.')}</text>")
        doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>html,body{{margin:0;background:{P_['BG']};overflow:hidden}}svg{{display:block}}</style><body>"
               f"<svg xmlns='http://www.w3.org/2000/svg' width='{self.CW}' height='{self.CH}' viewBox='0 0 {self.CW} {self.CH}'>{svg0}{dots}<g id='stg'>{''.join(self.stg)}</g>{''.join(self.cap)}</svg>"
               f"<script>const tl=gsap.timeline({{paused:true}});{''.join(self.js)}window.__timelines={{trending:tl}};</script></body></html>")
        return doc

    def anim(self, eid, t, a):
        """one animation on an item; returns its start time"""
        it, do, tl = self.info[eid], a['do'], self.tl
        d = a.get('d', .6)
        base = f"{t:.3f}"
        s0 = it['s']
        if do == 'pop':
            amp = 1.1 if it['kind'] in ('figure', 'cash', 'pill', 'counter') else 1.3     # big objects hop a little so they never swallow their neighbours
            tl(f"tl.to('#{eid} .sc',{{scale:{s0 * amp:.3f},duration:.18,ease:'power2.out'}},{base}).to('#{eid} .sc',{{scale:{s0},duration:.3,ease:'back.out(3)'}},{t + .18:.3f});")
        elif do == 'sweep' and it['kind'] == 'text':
            tl(f"tl.to('#{eid} .sw',{{attr:{{width:document.querySelector('#{eid} .sw').dataset.w}},duration:{d},ease:'power2.out'}},{base});")
        elif do == 'shake':
            tl(f"tl.to('#{eid}',{{x:'+=14',duration:.06,repeat:7,yoyo:true}},{base});")
        elif do == 'move':
            nx, ny = (self.mx(a['x']) if 'x' in a else it['x']), (self.my(a['y']) if 'y' in a else it['y'])
            tl(f"tl.to('#{eid}',{{x:{nx},y:{ny},duration:{d},ease:'power2.inOut'}},{base});")
            it['x'], it['y'] = nx, ny
        elif do == 'scale':
            it['s'] = a['to'] * self.LS; tl(f"tl.to('#{eid} .sc',{{scale:{it['s']},duration:{d},ease:'back.out(2)'}},{base});")
        elif do == 'fade':
            tl(f"tl.to('#{eid}',{{opacity:0,duration:{d}}},{base});")
        elif do == 'pose':
            tl(f"tl.set('#{eid} .ps',{{opacity:0}},{base}).set('#{eid} .ps-{a['to']}',{{opacity:1}},{base});")
        elif do == 'burst':
            cx, cy = it['x'], it['y'] - 90 * it['s']
            for j in range(10):
                ang = j * 2 * math.pi / 10
                pid = f"bu{self.nb}"; self.nb += 1
                self.stg.append(f"<circle id='{pid}' cx='{cx:.0f}' cy='{cy:.0f}' r='{8 if j % 2 else 12}' fill='{[P['ACC'], P['RED'], P['GREEN'], P['BLUE']][j % 4]}' stroke='{P['INK']}' stroke-width='3' opacity='0'/>")
                tl(f"tl.set('#{pid}',{{opacity:1,x:0,y:0,scale:1}},{base}).to('#{pid}',{{x:{150 * math.cos(ang):.0f},y:{150 * math.sin(ang):.0f},scale:.2,opacity:0,duration:.7,ease:'power2.out'}},{base});")
        elif do == 'tilt' and it['kind'] == 'scale':
            dy = 150 * math.sin(math.radians(a['deg']))
            tl(f"tl.to('#{eid} .beam',{{rotation:{a['deg']},svgOrigin:'0 -240',duration:{d},ease:'back.out(1.5)'}},{base}).to('#{eid} .pl',{{y:{-dy:.0f},duration:{d},ease:'back.out(1.5)'}},{base}).to('#{eid} .pr',{{y:{dy:.0f},duration:{d},ease:'back.out(1.5)'}},{base});")
        elif do == 'tilt':
            tl(f"tl.to('#{eid} .sc',{{rotation:{a['deg']},duration:{d},ease:'power2.inOut'}},{base});")
        elif do == 'grow':
            k = it['kind']
            if k == 'bar':
                h0, h1 = it.get('h', 200), a['to']
                tl(f"tl.fromTo('#{eid} .bar',{{attr:{{height:{h0},y:{-h0}}}}},{{attr:{{height:{h1},y:{-h1}}},duration:{d},ease:'power2.out'}},{base});")
                tl(f"tl.fromTo('#{eid} .barlab',{{y:0}},{{y:{-(h1 - h0)},duration:{d},ease:'power2.out'}},{base});")
                it['h'] = h1
            elif k == 'stack':
                n0, n1 = it.get('n', 8), a['to']
                for i in range(n0, n1):
                    tt = t + (i - n0) * min(.12, d / max(1, n1 - n0))
                    tl(f"tl.fromTo('#{eid} .br[data-i=\"{i}\"]',{{opacity:0,y:'-=40'}},{{opacity:1,y:'+=40',duration:.15}},{tt:.3f});")
                    self.hits.append(tt); self.snd.append((tt, 'coin'))
                it['n'] = n1
            elif k == 'checklist':
                n0, n1 = it.get('n', 0), a['to']
                for i in range(n0, n1):
                    tt = t + (i - n0) * .5
                    tl(f"tl.fromTo('#{eid} .row[data-i=\"{i}\"]',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.3,ease:'back.out(2)'}},{tt:.3f});")
                    self.hits.append(tt); self.snd.append((tt, 'tick'))
                it['n'] = n1
            elif k == 'bucket':
                tl(f"tl.to('#{eid} .water',{{attr:{{height:{150 * a['to']:.0f},y:{-150 * a['to']:.0f}}},duration:{d},ease:'power2.inOut'}},{base});")
            elif k == 'tree':
                tl(f"tl.to('#{eid} .sc',{{scale:{it['s'] * a['to']:.3f},duration:{d},ease:'back.out(1.6)'}},{base});")
            else:
                raise ValueError(f'grow does not apply to {k}')
        elif do == 'count':
            fmt, sep = it.get('fmt', '%d'), it.get('sep', ',')
            tl(f"(function(){{const o={{v:{it.get('from', 0)}}};tl.to(o,{{v:{a['to']},duration:{d},ease:'power2.out',onUpdate:function(){{document.querySelector('#{eid} .cnt').textContent={json.dumps(fmt)}.replace('%d',Math.round(o.v).toLocaleString('en-US').replace(/,/g,{json.dumps(sep)}))}}}},{base})}})();")
            it['from'] = a['to']
        else:
            raise ValueError(do)
        self.hits.append(t)
        name = {'pop': 'pop', 'burst': 'sparkle', 'move': 'whoosh', 'shake': 'thud', 'scale': 'rise', 'grow': 'rise', 'tilt': 'thud', 'pose': 'blip', 'fade': 'whoosh'}.get(do)
        if do == 'count':
            for j in range(max(2, int(d / .09))):
                self.snd.append((t + j * .09, 'tick'))
        elif name:
            self.snd.append((t, name))
        return t


def build(out, gsap, fmt='portrait', voice=None, spec=None, timing=None):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(gsap, out / 'gsap.min.js')
    b = Build(spec, fmt, timing)
    doc = b.run()
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': b.dur, 'width': b.CW, 'height': b.CH}))
    (out / 'beats.json').write_text(json.dumps([[round(a, 2), round(c, 2)] for a, c in zip(b.w0, b.w1)]))
    (out / 'events.json').write_text(json.dumps(sorted(round(h, 2) for h in b.hits + b.whoosh)))
    audio(out / 'sfx.wav', b.hits, b.whoosh, b.dur, voice, snd=b.snd, sound=b.lk.get('sound'))
    return {'out': str(out), 'duration': b.dur, 'events': len(b.hits), 'format': fmt}


def audio(path, hits, whoosh, dur, voice=None, sr=44100, snd=None, sound=None):
    if snd is not None and sound:
        return audio2(path, snd, dur, voice, sound, sr)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import audio_bed
    n = int(dur * sr)
    sig = audio_bed.bed(dur, sr, 'warm', .08)[:n].copy()
    if voice:
        with wave.open(str(voice), 'rb') as w:
            assert w.getframerate() == sr, 'voice wav must be 44.1 kHz'
            v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
        vv = np.zeros(n, np.float32); vv[:min(len(v), n)] = v[:n]
        sig = audio_bed.duck(sig, vv, sr, .6) + vv
    rng = np.random.default_rng(3)
    for t in whoosh:        # soft air sweep where the picture changes beat: it rides UNDER the voice, nothing waits for it
        a = int(t * sr); k = int(.28 * sr)
        if a >= n: continue
        noise = rng.standard_normal(k).astype(np.float32)
        lp = np.convolve(noise, np.ones(40) / 40, 'same') * np.hanning(k) * .10
        sig[a:a + k] += lp[:n - a]
    for i, t in enumerate(sorted(hits)):
        a = int(t * sr)
        if a >= n:
            continue
        k = np.arange(int(.12 * sr)); f = 1700 if i % 2 else 1300
        tick = (0.13 * np.sin(2 * np.pi * f * k / sr) * np.exp(-k / (.025 * sr)))[:n - a]
        sig[a:a + len(tick)] += tick
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sig, -1, 1) * 32000).astype('<i2').tobytes())


def audio2(path, snd, dur, voice, sound, sr=44100):
    """music bed (ducked under the voice) + a typed sound for every event on screen, normalised to -13 LUFS"""
    import subprocess, tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import sound as SN
    n = int(dur * sr)
    vv = None
    if voice:
        with wave.open(str(voice), 'rb') as w:
            assert w.getframerate() == sr, 'voice wav must be 44.1 kHz'
            v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
        vv = np.zeros(n, np.float32); vv[:min(len(v), n)] = v[:n]
    sig = SN.mix(dur, vv, snd + [(max(0, dur - 1.6), 'chime')] if sound == 'dio' else snd, sound, sr)
    sig = sig / max(1.0, float(np.abs(sig).max()) / .98)
    raw = Path(str(path) + '.raw.wav')
    with wave.open(str(raw), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sig, -1, 1) * 32000).astype('<i2').tobytes())
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-af', 'loudnorm=I=-13:TP=-1.5:LRA=9', '-ar', str(sr), '-ac', '1', str(path)], capture_output=True)
    if r.returncode:
        raw.replace(path)
    else:
        raw.unlink()


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', required=True); ap.add_argument('--gsap', required=True); ap.add_argument('--spec', type=Path, required=True)
    ap.add_argument('--format', choices=['portrait', 'landscape'], default='portrait'); ap.add_argument('--voice-wav')
    a = ap.parse_args()
    print(json.dumps(build(a.out, a.gsap, a.format, a.voice_wav, json.loads(a.spec.read_text(encoding='utf-8')))))
