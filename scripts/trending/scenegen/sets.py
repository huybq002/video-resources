"""Full-frame scene sets for the 'mc' look: one place per beat run (living room, office, phone shop, apartment,
restaurant, street, bank), flat vector with thick outlines like the MoneyChoices-style references (see
data/ref-moneychoices.md). Every set draws wall + floor over the whole canvas; `sign` puts a place name plaque on the wall.
Original drawing code."""
INK = '#1b1b2b'


def _r(x, y, w, h, fill, rx=0, sw=4):
    return f"<rect x='{x:.0f}' y='{y:.0f}' width='{w:.0f}' height='{h:.0f}' rx='{rx}' fill='{fill}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>"


def _c(x, y, r, fill, sw=4):
    return f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{fill}' stroke='{INK}' stroke-width='{sw}'/>"


def _window(x, y, w, h, sky='#9fd2ff', city=True):
    s = _r(x, y, w, h, sky, 6)
    if city:
        for i, (bx, bh) in enumerate(((.1, .5), (.34, .72), (.6, .42), (.8, .6))):
            s += f"<rect x='{x + w * bx:.0f}' y='{y + h * (1 - bh):.0f}' width='{w * .18:.0f}' height='{h * bh:.0f}' fill='#5d79b8' stroke='{INK}' stroke-width='3'/>"
    s += f"<line x1='{x + w / 2:.0f}' y1='{y}' x2='{x + w / 2:.0f}' y2='{y + h}' stroke='{INK}' stroke-width='5'/><line x1='{x}' y1='{y + h / 2:.0f}' x2='{x + w}' y2='{y + h / 2:.0f}' stroke='{INK}' stroke-width='5'/>"
    return s


def _picture(x, y, w, h, kind='hill'):
    s = _r(x, y, w, h, '#fff7e3', 4, 5)
    if kind == 'hill':
        s += f"<path d='M{x + w * .12:.0f} {y + h * .82:.0f} L{x + w * .4:.0f} {y + h * .3:.0f} L{x + w * .62:.0f} {y + h * .6:.0f} L{x + w * .72:.0f} {y + h * .45:.0f} L{x + w * .9:.0f} {y + h * .82:.0f} Z' fill='#58b36f' stroke='{INK}' stroke-width='3'/>" + _c(x + w * .7, y + h * .26, w * .08, '#ffd23f', 3)
    else:
        s += f"<ellipse cx='{x + w / 2:.0f}' cy='{y + h / 2:.0f}' rx='{w * .28:.0f}' ry='{h * .2:.0f}' fill='#ff9a5c' stroke='{INK}' stroke-width='3'/>"
    return s


def _sofa(cx, fy, w, col, dk):
    h = w * .42
    return (_r(cx - w / 2, fy - h, w, h * .72, col, 26) + _r(cx - w / 2 - 22, fy - h * .62, 46, h * .62, dk, 16) + _r(cx + w / 2 - 24, fy - h * .62, 46, h * .62, dk, 16)
            + _r(cx - w * .46, fy - h * .62, w * .92, h * .34, dk, 14))


def _plant(x, fy, s=1.0):
    return (f"<path d='M{x - 30 * s:.0f} {fy - 56 * s:.0f} L{x + 30 * s:.0f} {fy - 56 * s:.0f} L{x + 22 * s:.0f} {fy:.0f} L{x - 22 * s:.0f} {fy:.0f} Z' fill='#e0794a' stroke='{INK}' stroke-width='4'/>"
            + ''.join(f"<path d='M{x:.0f} {fy - 56 * s:.0f} Q{x + dx * s:.0f} {fy - 120 * s:.0f} {x + dx * 1.3 * s:.0f} {fy - 150 * s:.0f} Q{x + dx * .3 * s:.0f} {fy - 120 * s:.0f} {x:.0f} {fy - 56 * s:.0f} Z' fill='#3fae5f' stroke='{INK}' stroke-width='3'/>" for dx in (-40, 0, 40)))


def _lamp(x, fy, h=250):
    return (f"<line x1='{x}' y1='{fy}' x2='{x}' y2='{fy - h}' stroke='{INK}' stroke-width='6'/>" + _r(x - 26, fy - 10, 52, 10, '#c9a24a', 4)
            + f"<path d='M{x - 38} {fy - h} L{x - 22} {fy - h - 50} L{x + 22} {fy - h - 50} L{x + 38} {fy - h} Z' fill='#ffe58a' stroke='{INK}' stroke-width='4'/>")


def _sign(txt, cx, y, fill='#22306b', tc='#fff', W=1080):
    sz = 60
    w = max(220, len(txt) * sz * .62 + 70)
    if w > W * .86:
        sz = sz * W * .86 / w; w = W * .86
    return (_r(cx - w / 2, y, w, 96, fill, 22, 5) + f"<text x='{cx}' y='{y + 68}' text-anchor='middle' font-size='{sz:.0f}' fill='{tc}' font-family='Poppins,Arial Black,Arial,sans-serif' font-weight='900'>{txt}</text>")


def _shadow(cx, y, w, o=.22):
    return f"<ellipse cx='{cx:.0f}' cy='{y:.0f}' rx='{w / 2:.0f}' ry='{max(8, w * .05):.0f}' fill='#000' opacity='{o}'/>"


def _glow(x, y, w, fy, H, col='#fff6c8', o=.34):
    """a soft slanted beam of window light falling on the floor"""
    return f"<path d='M{x:.0f} {y:.0f} L{x + w:.0f} {y:.0f} L{x + w + 200:.0f} {H} L{x - 120:.0f} {H} Z' fill='{col}' opacity='{o}' clip-path='url(#fl)'/>"


def _curtain(x, y, w, h, col, side):
    px = x - w * .5 if side == 'l' else x + w
    return f"<path d='M{px:.0f} {y - 20:.0f} h{w * .5:.0f} v{h + 30:.0f} q-{w * .25:.0f} -20 -{w * .5:.0f} 0 Z' fill='{col}' stroke='{INK}' stroke-width='4'/>"


def _shelf(x, y, w, books=6):
    s = _r(x, y + 80, w, 14, '#9a6232', 4, 4)
    cols = ['#e8503a', '#2f7bff', '#ffc933', '#1fc16b', '#8e5fd0', '#ff8f3a']
    bx = x + 12
    for i in range(books):
        bw = 18 + (i * 7) % 14; bh = 50 + (i * 13) % 24
        s += f"<rect x='{bx:.0f}' y='{y + 80 - bh:.0f}' width='{bw}' height='{bh}' fill='{cols[i % 6]}' stroke='{INK}' stroke-width='3'/>"
        bx += bw + 4
    return s


def _tree(x, fy, s=1.0):
    return (_r(x - 14 * s, fy - 130 * s, 28 * s, 130 * s, '#8a5a2b', 4, 4) + _c(x, fy - 170 * s, 70 * s, '#3fae5f') + _c(x - 46 * s, fy - 130 * s, 46 * s, '#58c474') + _c(x + 46 * s, fy - 132 * s, 46 * s, '#58c474'))


def _car(x, fy, col='#e5483b'):
    return (_shadow(x, fy + 4, 300) + f"<path d='M{x - 150} {fy - 20} L{x - 135} {fy - 70} L{x - 70} {fy - 78} L{x - 40} {fy - 120} L{x + 60} {fy - 120} L{x + 100} {fy - 76} L{x + 150} {fy - 66} L{x + 156} {fy - 20} Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            + f"<path d='M{x - 30} {fy - 110} L{x + 56} {fy - 110} L{x + 88} {fy - 76} L{x - 60} {fy - 76} Z' fill='#bfe5ff' stroke='{INK}' stroke-width='4'/>" + _c(x - 86, fy - 18, 28, '#2b2b3a', 5) + _c(x + 96, fy - 18, 28, '#2b2b3a', 5) + _c(x - 86, fy - 18, 10, '#cfcfd8', 3) + _c(x + 96, fy - 18, 10, '#cfcfd8', 3))


def _streetlamp(x, fy):
    return f"<line x1='{x}' y1='{fy}' x2='{x}' y2='{fy - 330}' stroke='{INK}' stroke-width='9'/><path d='M{x - 40} {fy - 330} h80 l-12 -34 h-56 Z' fill='#3b4570' stroke='{INK}' stroke-width='4'/>" + _c(x, fy - 316, 16, '#ffe58a', 4)


def _teller(x, y, w):
    return _r(x, y, w, 190, '#fff8ea', 8, 5) + _r(x + 14, y + 16, w - 28, 98, '#bfe5ff', 8, 4) + f"<line x1='{x + w / 2:.0f}' y1='{y + 16}' x2='{x + w / 2:.0f}' y2='{y + 114}' stroke='{INK}' stroke-width='4'/>" + _r(x - 10, y + 150, w + 20, 40, '#b98a52', 6, 5)


def _floor(fy, W, H, col, kind='planks', line='#00000022'):
    s = f"<rect x='0' y='{fy}' width='{W}' height='{H - fy}' fill='{col}'/><line x1='0' y1='{fy}' x2='{W}' y2='{fy}' stroke='{INK}' stroke-width='5'/>"
    if kind == 'planks':
        for k in range(0, W + 200, 170):
            s += f"<line x1='{k}' y1='{fy}' x2='{k - 120}' y2='{H}' stroke='{line}' stroke-width='4'/>"
    elif kind == 'tiles':
        for k in range(0, W + 200, 140):
            s += f"<line x1='{k}' y1='{fy}' x2='{k - 90}' y2='{H}' stroke='{line}' stroke-width='3'/>"
        for yy in range(int(fy) + 90, H, 120):
            s += f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='{line}' stroke-width='3'/>"
    return s


def _stripes(W, fy, col, a=.35):
    return ''.join(f"<rect x='{k}' y='0' width='70' height='{fy:.0f}' fill='{col}' opacity='{a}'/>" for k in range(0, W, 140))


def _aisle(x, y, w, rows=3, seed=0):
    """A supermarket shelf unit: boards with coloured boxes, bottles and cans."""
    cols = ('#e8503a', '#f3c969', '#7fb0e8', '#6fcf97', '#c9a0ee', '#ff9f68', '#ffffff')
    out = _r(x, y, w, rows * 96 + 14, '#c98e55', 6, 5)
    for r in range(rows):
        by = y + 10 + r * 96
        out += _r(x + 8, by + 80, w - 16, 8, '#8a5a2b', 3, 3)
        k, px = 0, x + 16
        while px < x + w - 40:
            h = 38 + ((seed + r * 7 + k * 5) % 4) * 9
            bw = 26 + ((seed + k * 3 + r) % 3) * 8
            c = cols[(seed + r * 3 + k) % len(cols)]
            if (k + r + seed) % 3 == 0:
                out += _r(px, by + 80 - h, bw - 6, h, c, 10, 3)
            else:
                out += _r(px, by + 80 - h, bw, h, c, 4, 3)
            px += bw + 8
            k += 1
    return out


def room(name, W, H, FY, sign=''):
    f = FY
    cx = W / 2
    left, right = W * .22, W * .78
    s = (f"<defs><linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='.38'/><stop offset='.6' stop-color='#fff' stop-opacity='0'/><stop offset='1' stop-color='#000' stop-opacity='.12'/></linearGradient>"
         f"<linearGradient id='fg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='.16'/><stop offset='1' stop-color='#000' stop-opacity='.26'/></linearGradient>"
         f"<clipPath id='fl'><rect x='0' y='{f}' width='{W}' height='{H - f}'/></clipPath></defs>")
    glow = ''
    if name == 'living':
        s += f"<rect width='{W}' height='{f}' fill='#fbeed0'/>" + _stripes(W, f, '#f1dbb0', .8)
        s += _window(right - 110, f * .12, 220, 260) + _curtain(right - 110, f * .12, 70, 270, '#e8503a', 'l') + _curtain(right + 110, f * .12, 70, 270, '#e8503a', 'r')
        s += _picture(left - 80, f * .13, 150, 170) + _shelf(W * .06, f * .36, 200, 7) + _shadow(cx, f - 2, 470) + _sofa(cx, f, 440, '#b6b8c9', '#8f91a8') + _lamp(int(W * .9), f)
        s += _r(W * .08, f - 80, 110, 80, '#9a6232', 6, 5) + _c(W * .08 + 55, f - 112, 26, '#fff', 4)
        s += _floor(f, W, H, '#d99a5c')
        glow = _glow(right - 110, f, 220, f, H)
        s += f"<ellipse cx='{cx}' cy='{f + 110}' rx='{W * .3:.0f}' ry='46' fill='#e8d7a0' stroke='{INK}' stroke-width='4'/>"
    elif name == 'apartment':
        s += f"<rect width='{W}' height='{f}' fill='#cfe8ee'/>" + _stripes(W, f, '#ffffff', .35)
        s += _window(left - 90, f * .1, 220, 280) + _curtain(left - 90, f * .1, 70, 290, '#f1b92e', 'l') + _curtain(left + 130, f * .1, 70, 290, '#f1b92e', 'r')
        s += _picture(right - 80, f * .12, 160, 170, 'blob') + _shelf(W * .58, f * .3, 170, 5) + _shadow(cx, f - 2, 560) + _sofa(cx, f, 520, '#17a0a0', '#0e7474') + _lamp(int(W * .9), f)
        s += _plant(int(W * .07), f, 1.0)
        s += _floor(f, W, H, '#e0a45e')
        glow = _glow(left - 90, f, 220, f, H)
        s += f"<ellipse cx='{cx}' cy='{f + 110}' rx='{W * .3:.0f}' ry='46' fill='#ffe58a' stroke='{INK}' stroke-width='4'/>"
    elif name == 'office':
        s += f"<rect width='{W}' height='{f}' fill='#e4edf7'/>" + _window(cx - 150, f * .1, 300, 330)
        s += _c(left, f * .15 + 40, 46, '#fff') + f"<path d='M{left:.0f} {f * .15 + 40:.0f} V{f * .15 + 12:.0f} M{left:.0f} {f * .15 + 40:.0f} L{left + 22:.0f} {f * .15 + 40:.0f}' stroke='{INK}' stroke-width='5'/>"
        s += _r(right - 70, f * .12, 150, 110, '#fff', 6, 5) + f"<path d='M{right - 50:.0f} {f * .12 + 85:.0f} L{right - 10:.0f} {f * .12 + 55:.0f} L{right + 20:.0f} {f * .12 + 68:.0f} L{right + 55:.0f} {f * .12 + 25:.0f}' fill='none' stroke='#2da45a' stroke-width='6' stroke-linecap='round'/>"
        dx = cx + W * .16; dw = W * .3
        s += _plant(int(W * .08), f, 1.1) + _shadow(dx + dw / 2, f - 2, dw + 40) + _r(dx, f - 150, dw, 150, '#9a6232', 8, 5) + _r(dx, f - 170, dw, 22, '#b97a40', 6, 5)
        s += _r(dx + 26, f - 250, 120, 80, '#2b3550', 8, 5) + _r(dx + 34, f - 242, 104, 58, '#8fd3ff', 4, 3) + _r(dx + 74, f - 172, 40, 8, '#2b3550', 2, 3)
        s += _r(dx + dw - 100, f - 200, 70, 30, '#fff', 3, 3) + _r(dx + dw - 94, f - 214, 58, 16, '#ffc933', 3, 3)
        s += _floor(f, W, H, '#8c93b4', 'tiles', '#ffffff40')
        glow = _glow(cx - 150, f, 300, f, H, '#ffffff', .28)
    elif name == 'phoneshop':
        s += f"<rect width='{W}' height='{f}' fill='#e9f1f4'/>"
        for r in range(3):
            y = f * .3 + r * 150
            s += _r(W * .06, y + 90, W * .88, 14, '#b78752', 4, 4)
            for k in range(int(W * .88 // 54)):
                s += f"<rect x='{W * .07 + k * 54:.0f}' y='{y + 30:.0f}' width='34' height='60' rx='6' fill='{['#4b86e8', '#ef5d4a', '#3fb274', '#f1b92e', '#8e5fd0'][(k + r) % 5]}' stroke='{INK}' stroke-width='3'/>"
        s += _shadow(W * .16, f - 2, 220) + _r(W * .04, f - 140, 200, 140, '#4b86e8', 10, 5) + _r(W * .04 + 20, f - 170, 160, 36, '#fff', 6, 4) + _r(W * .04 + 60, f - 96, 80, 40, '#2b3550', 6, 3)
        s += f"<rect x='0' y='0' width='{W}' height='46' fill='#22306b'/>" + ''.join(f"<rect x='{k}' y='0' width='60' height='46' fill='#ffc933' opacity='.9'/>" for k in range(0, W, 120))
        s += _floor(f, W, H, '#cfd3da', 'tiles')
    elif name == 'restaurant':
        s += f"<rect width='{W}' height='{f}' fill='#8a1f2c'/>" + _stripes(W, f, '#6c1521', .6)
        s += f"<line x1='{cx}' y1='0' x2='{cx}' y2='{f * .24:.0f}' stroke='{INK}' stroke-width='5'/>" + _c(cx, f * .26, 36, '#ffd45a')
        for k in range(8):
            s += f"<line x1='{cx}' y1='{f * .3:.0f}' x2='{cx + (k - 3.5) * 36:.0f}' y2='{f * .38:.0f}' stroke='#ffd45a' stroke-width='5'/>"
        for sx in (W * .12, W * .76):
            s += _r(sx, f * .64, 90, 110, '#2a0f15', 6, 4) + _c(sx + 45, f * .64 + 36, 16, '#ffd45a', 3) + f"<path d='M{sx + 20:.0f} {f * .64 + 100:.0f} q25 -34 50 0' fill='none' stroke='#ffd45a' stroke-width='4'/>"
        for tx in (W * .16, W * .84):
            s += _shadow(tx, f - 2, 190) + _r(tx - 70, f - 120, 140, 14, '#fff', 4, 4) + _r(tx - 8, f - 106, 16, 106, '#fff', 3, 4) + _c(tx - 30, f - 138, 18, '#f1f1f1', 3)
        s += _shadow(cx, f - 2, 520) + _r(cx - 230, f - 130, 460, 40, '#fff', 8, 5) + _r(cx - 20, f - 90, 40, 90, '#fff', 4, 5) + _c(cx - 90, f - 150, 26, '#f1f1f1', 4) + _c(cx + 90, f - 150, 26, '#f1f1f1', 4)
        s += f"<rect x='{cx - 12}' y='{f - 190}' width='24' height='46' fill='#fff' stroke='{INK}' stroke-width='3'/><path d='M{cx} {f - 224} q-12 18 0 32 q12 -14 0 -32 Z' fill='#ff9a3d' stroke='{INK}' stroke-width='3'/>"
        s += _floor(f, W, H, '#3a1a20', 'planks', '#ffffff22')
        glow = f"<ellipse cx='{cx}' cy='{f + 60}' rx='{W * .45:.0f}' ry='120' fill='#ffd45a' opacity='.18' clip-path='url(#fl)'/>"
    elif name == 'street':
        s += f"<rect width='{W}' height='{f}' fill='#8fd0ff'/>" + _c(W * .84, f * .12, 60, '#ffd23f', 5)
        for i, (x, y) in enumerate(((.2, .18), (.6, .1), (.45, .3))):
            s += f"<ellipse cx='{W * x:.0f}' cy='{f * y:.0f}' rx='90' ry='34' fill='#fff' stroke='{INK}' stroke-width='4'/><ellipse cx='{W * x + 36:.0f}' cy='{f * y - 22:.0f}' rx='56' ry='34' fill='#fff' stroke='{INK}' stroke-width='4'/>"
        s += f"<path d='M0 {f - 120} Q{W * .3:.0f} {f - 210} {W * .6:.0f} {f - 130} T{W} {f - 150} V{f} H0 Z' fill='#9fe08a' stroke='{INK}' stroke-width='4'/>"
        for i, (x, col) in enumerate(((.12, '#e87a5a'), (.5, '#f3c969'), (.86, '#7fb0e8'))):
            hx = W * x
            s += _shadow(hx, f + 2, 270) + _r(hx - 110, f - 240, 220, 240, col, 6, 5) + f"<path d='M{hx - 130:.0f} {f - 240:.0f} L{hx:.0f} {f - 340:.0f} L{hx + 130:.0f} {f - 240:.0f} Z' fill='#8a3b2b' stroke='{INK}' stroke-width='5'/>" + _r(hx - 22, f - 120, 44, 120, '#6b3a1f', 4, 4)
            s += _r(hx + 40, f - 200, 50, 56, '#bfe5ff', 4, 4) + _r(hx - 90, f - 200, 50, 56, '#bfe5ff', 4, 4)
        s += _tree(W * .32, f, .9) + _tree(W * .7, f, 1.0) + _streetlamp(int(W * .94), f + 8)
        s += f"<rect x='0' y='{f}' width='{W}' height='{(H - f) * .22:.0f}' fill='#74c36a'/><rect x='0' y='{f + (H - f) * .22:.0f}' width='{W}' height='{(H - f) * .5:.0f}' fill='#555a6b'/><rect x='0' y='{f + (H - f) * .72:.0f}' width='{W}' height='{(H - f) * .28 + 4:.0f}' fill='#74c36a'/><line x1='0' y1='{f}' x2='{W}' y2='{f}' stroke='{INK}' stroke-width='5'/>"
        yy = f + (H - f) * .47
        s += ''.join(f"<rect x='{k}' y='{yy:.0f}' width='70' height='10' fill='#ffd23f'/>" for k in range(20, W, 150))
        s += _car(W * .86, f + (H - f) * .36, '#e5483b')
    elif name == 'supermarket':
        s += f"<rect width='{W}' height='{f}' fill='#eaf6ee'/>" + _stripes(W, f, '#ffffff', .4)
        s += _aisle(W * .03, f * .26, W * .3, 3, 1) + _aisle(W * .67, f * .26, W * .3, 3, 4) + _aisle(W * .35, f * .34, W * .3, 2, 2)
        s += _r(W * .22, f * .06, W * .56, 70, '#2e9e6b', 12, 5) + f"<text x='{cx}' y='{f * .06 + 50:.0f}' text-anchor='middle' font-size='40' font-weight='900' fill='#fff' font-family='Poppins,Arial Black,Arial,sans-serif'>SUPERMARKET</text>"
        s += _shadow(cx, f - 2, 760)
        s += _floor(f, W, H, '#e9e4d2', 'tiles', '#00000022')
    elif name == 'bank':
        s += f"<rect width='{W}' height='{f}' fill='#f2eadb'/>"
        for k in range(4):
            px = W * (.14 + k * .24)
            s += _r(px - 40, f * .14, 80, f * .78, '#fff8ea', 6, 5) + _r(px - 54, f * .12, 108, 26, '#e6d7b4', 4, 4)
        s += f"<path d='M{cx - 250:.0f} {f * .1:.0f} L{cx:.0f} {f * .02:.0f} L{cx + 250:.0f} {f * .1:.0f} Z' fill='#d9c795' stroke='{INK}' stroke-width='4'/>"
        s += _shadow(cx, f - 2, 640) + _teller(cx - W * .3, f - 190, 190) + _teller(cx + W * .3 - 190, f - 190, 190) + _r(cx - 150, f - 120, 300, 120, '#a8743c', 10, 5)
        s += _c(cx, f - 60, 36, '#ffd45a', 4) + f"<text x='{cx}' y='{f - 46}' text-anchor='middle' font-size='40' font-weight='900' fill='{INK}' font-family='Poppins,Arial Black,Arial,sans-serif'>$</text>"
        s += _floor(f, W, H, '#cdb68a', 'tiles', '#00000018')
    elif name == 'split':       # two people side by side: a lavender column and a peach column with a divider, a window and a plant each
        s += f"<rect width='{cx}' height='{f}' fill='#e6dcf7'/><rect x='{cx}' width='{cx}' height='{f}' fill='#fbe3d6'/>" + _stripes(W, f, '#ffffff', .25)
        s += _window(W * .1, f * .12, 200, 240) + _picture(W * .3, f * .16, 120, 140) + _window(W * .66, f * .12, 200, 240) + _picture(W * .87, f * .16, 110, 130, 'blob')
        s += _plant(int(W * .05), f, 1.0) + _plant(int(W * .95), f, 1.0)
        s += f"<rect x='{cx - 5}' y='0' width='10' height='{f + (H - f)}' fill='{INK}'/>"
        s += _floor(f, W, H, '#d99a5c')
        s += f"<ellipse cx='{W * .25}' cy='{f + 90}' rx='{W * .17:.0f}' ry='38' fill='#c9b8ee' stroke='{INK}' stroke-width='4'/><ellipse cx='{W * .75}' cy='{f + 90}' rx='{W * .17:.0f}' ry='38' fill='#ffc9a8' stroke='{INK}' stroke-width='4'/>"
    elif name == 'night':
        s += f"<rect width='{W}' height='{f}' fill='#1d2457'/>" + _c(W * .78, f * .14, 50, '#fff3b0', 4) + ''.join(f"<circle cx='{W * x:.0f}' cy='{f * y:.0f}' r='5' fill='#fff'/>" for x, y in ((.15, .1), (.3, .2), (.5, .08), (.62, .26), (.9, .3)))
        s += _window(left - 90, f * .3, 200, 240, '#2a3a8a') + _shadow(cx, f - 2, 500) + _sofa(cx, f, 460, '#47507f', '#323a68') + _lamp(int(W * .86), f, 230)
        s += _floor(f, W, H, '#3a3f66')
        glow = f"<ellipse cx='{W * .86:.0f}' cy='{f - 40}' rx='{W * .3:.0f}' ry='200' fill='#ffe58a' opacity='.12'/>"
    else:
        raise ValueError(f'unknown set {name!r}')
    s += f"<rect x='0' y='0' width='{W}' height='{f}' fill='url(#wl)'/><rect x='0' y='{f - 18}' width='{W}' height='18' fill='#000' opacity='.12'/><rect x='0' y='{f}' width='{W}' height='{H - f}' fill='url(#fg)'/>" + glow
    if sign:
        s += _sign(sign, cx, f * {'living': .44, 'apartment': .44, 'phoneshop': .07, 'restaurant': .5, 'bank': .44}.get(name, .06), W=W)
    return s


NAMES = ('split', 'living', 'apartment', 'office', 'phoneshop', 'restaurant', 'street', 'bank', 'night', 'supermarket')
