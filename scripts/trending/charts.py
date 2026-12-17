"""Ink chart and money-object primitives for paper-ink explainers.

Built on WhiteboardStage (whiteboard.py): lines are true path-length ink reveals, filled
shapes appear or grow, labels fade in. Nothing here chooses a story or a number; the author
supplies every value, position and reason. Goods are generic shapes (loaf, carton, apple),
never brands, and money is drawn as plain coins so a script can be localized without
redrawing a currency symbol.

Budget: motion.validate() allows at most 40 tweens in one scene. Each helper lists its
cost; tween_budget(stage) fails early with a readable message instead of at compile time.
"""
import math

from PIL import ImageFont

from stagecraft import rect, circle, path, group
from whiteboard import INK, CORAL, YELLOW, GREEN, BLUE, FONT, label

MAX_TWEENS = 40
BREAD = '#e8c27a'
MILK = '#dfe8f0'
GHOST = 'stroke-opacity="0.35" stroke-dasharray="9 9"'


def _finite(*values):
    if not all(type(v) in (int, float) and math.isfinite(v) for v in values):
        raise ValueError('Chart values and positions must be finite numbers')


def _text_width(text, size):
    return ImageFont.truetype(str(FONT), size).getlength(text)


def _window(start, end, i, n, overlap=.35):
    """The i-th of n staggered reveal windows inside [start, end]."""
    if not 0 <= start < end <= 1:
        raise ValueError('Chart timing needs 0 <= start < end <= 1')
    length = (end - start) / (1 + (n - 1) * (1 - overlap))
    a = start + i * length * (1 - overlap)
    return a, min(end, a + length)


def _appear(s, name, body, start, end, reason, grow_from=None, idle=None):
    """Group the shape under one class and fade it in; grow_from=(x, y) also scales it up from that point on Y.
    idle: optional ambient motion once visible (see ambient())."""
    s._name(name)
    s.action += group(body, name)
    if idle is not None:
        if not hasattr(s, '_live'):
            s._live = []
        s._live.append((name, idle, end))
    if grow_from is None:
        s.move(name, {'opacity': 0}, {'opacity': 1}, start, end, why=reason, ease='sine.out')
    else:
        _finite(*grow_from)
        s.move(name, {'opacity': 0, 'scaleY': 0}, {'opacity': 1, 'scaleY': 1}, start, end, why=reason,
               ease='sine.out', pivot=[round(grow_from[0], 2), round(grow_from[1], 2)])


def tween_budget(s, limit=MAX_TWEENS):
    """Raise if the scene already holds more authored tweens than the motion compiler accepts."""
    if len(s.motions) > limit:
        raise ValueError(f'Scene has {len(s.motions)} object tweens; the compiler allows {limit}. '
                         'Merge reveals into groups or split the beat into two scenes.')
    return len(s.motions)


# The chart is designed in a smaller "design space" and enlarged by K about the middle of its real box, so
# every stroke, label and object grows together and the picture fills the frame instead of floating in it.
K_PORTRAIT, K_LANDSCAPE = 1.3, 1.2


def scale(s):
    return K_PORTRAIT if s.p else K_LANDSCAPE


def real_box(s):
    """The area the finished picture may occupy on screen: below the heading, above the bottom caption."""
    w, h = s.w, s.h
    if s.p:
        return {'x': w * .05, 'y': h * .25, 'w': w * .90, 'h': h * .47}
    return {'x': w * .08, 'y': h * .22, 'w': w * .84, 'h': h * .54}


def layout(s):
    """Chart box (x, y, w, h) in design space: real_box(s) shrunk by scale(s) about its centre. Call fit(s) last."""
    r, k = real_box(s), scale(s)
    cx, cy = r['x'] + r['w'] / 2, r['y'] + r['h'] / 2
    return {'x': cx - r['w'] / 2 / k, 'y': cy - r['h'] / 2 / k, 'w': r['w'] / k, 'h': r['h'] / k, 'k': k, 'cx': cx, 'cy': cy}


def fit(s):
    """Enlarge everything drawn so far by scale(s) about the box centre. Call once, after the scene is complete."""
    L = layout(s)
    s.action = f'<g transform="translate({L["cx"]:.2f} {L["cy"]:.2f}) scale({L["k"]}) translate({-L["cx"]:.2f} {-L["cy"]:.2f})">{s.action}</g>'


def _idle_states(idle):
    """idle: ('y', -9) bob, ('scale', 1.07) pulse, or {'x': dx, 'y': dy} slide. Returns (base, away)."""
    if isinstance(idle, dict):
        return {k: 0 for k in idle}, dict(idle)
    prop, amp = idle
    return ({prop: 1} if prop == 'scale' else {prop: 0}), {prop: amp}


def ambient(s, seconds, period=2.8):
    """Keep every object that asked for idle motion moving, gently, from its reveal to the end of the scene,
    so the picture never sits still while the sentence is spoken. Segments are dealt round-robin so the
    tween budget is shared; the scene never goes over MAX_TWEENS."""
    if seconds <= 0:
        raise ValueError('ambient needs the scene length in seconds')
    seg = max(period / 2, .8) / seconds
    queues = []
    for n, (name, idle, appears) in enumerate(getattr(s, '_live', [])):
        base, away = _idle_states(idle)
        t0 = min(.97, appears + (n % 4) * .25 * seg)
        queue, j = [], 0
        while t0 < .97:
            a, b = t0, min(1.0, t0 + seg)
            frm, to = (base, away) if j % 2 == 0 else (away, base)
            queue.append((name, a, b, frm, to))
            t0, j = b, j + 1
        queues.append(queue)
    room = MAX_TWEENS - len(s.motions)
    while room > 0 and any(queues):
        for queue in queues:
            if queue and room > 0:
                name, a, b, frm, to = queue.pop(0)
                s.move(name, frm, to, a, b, why='Idle motion keeps the drawn object alive while the sentence is spoken.', ease='sine.inOut')
                room -= 1
    return len(s.motions)


def note(s, name, x, y, text, start, end, reason, size=32, color=INK, width=None):
    """A centred handwritten label that fades in. Cost: 1 tween."""
    _appear(s, name, label(x, y, text, size, col=color, width=width or s.w * .6), start, end, reason,
            idle=('scale', 1.06) if color == CORAL else None)


def arrow(s, name, x1, y1, x2, y2, start, end, reason, color=INK, width=6, head=24):
    """One ink stroke: shaft plus open arrowhead drawn from (x1, y1) to (x2, y2). Cost: 1 tween."""
    _finite(x1, y1, x2, y2)
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    if length < head * 1.5:
        raise ValueError('Arrow is too short for its head')
    ux, uy = dx / length, dy / length
    wing = lambda sign: (x2 - head * (ux * math.cos(.5) - sign * uy * math.sin(.5)),
                         y2 - head * (uy * math.cos(.5) + sign * ux * math.sin(.5)))
    (ax, ay), (bx, by) = wing(1), wing(-1)
    s.stroke(name, f'M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}M{ax:.2f} {ay:.2f}L{x2:.2f} {y2:.2f}L{bx:.2f} {by:.2f}',
             start, end, reason, color=color, width=width)
    if not hasattr(s, '_live'):
        s._live = []
    s._live.append((name, {'x': round(ux * 12, 2), 'y': round(uy * 12, 2)}, end))


def coins(s, name, x, y, n, start, end, reason, per_row=10, r=24, groups=1):
    """n plain coins in rows from top-left (x, y). groups>1 reveals them in that many bursts.
    Cost: groups tweens. Returns the bounding box so labels can sit beside it."""
    _finite(x, y, r)
    if not 1 <= n <= 60 or not 1 <= groups <= 4 or per_row < 1:
        raise ValueError('Coins: 1-60 coins in at most 4 reveal groups')
    per_group = math.ceil(n / groups)
    bodies = [''] * groups
    for k in range(n):
        cx, cy = x + r + (k % per_row) * (2 * r + 8), y + r + (k // per_row) * (2 * r + 8)
        coin = path(f'M{cx + r} {cy}a{r} {r} 0 1 0 {-2 * r} 0a{r} {r} 0 1 0 {2 * r} 0Z', YELLOW, INK, 4)
        coin += path(f'M{cx + r * .55} {cy}a{r * .55} {r * .55} 0 1 0 {-r * 1.1} 0', stroke=INK, sw=2.5)
        bodies[min(groups - 1, k // per_group)] += coin
    for g, body in enumerate(bodies):
        a, b = _window(start, end, g, groups)
        _appear(s, f'{name}-{g}' if groups > 1 else name, body, a, b, reason, idle=('y', -8))
    rows = math.ceil(n / per_row)
    return {'x': x, 'y': y, 'w': min(n, per_row) * (2 * r + 8) - 8, 'h': rows * (2 * r + 8) - 8}


def _goods_shape(kind, cx, cy, size, ghost):
    h = size / 2
    attr = GHOST if ghost else ''
    fill = lambda c: 'none' if ghost else c
    if kind == 'loaf':
        body = (f'<path d="M{cx - h} {cy + h * .55}V{cy - h * .1}Q{cx - h} {cy - h * .85} {cx} {cy - h * .85}'
                f'Q{cx + h} {cy - h * .85} {cx + h} {cy - h * .1}V{cy + h * .55}Z" fill="{fill(BREAD)}" stroke="{INK}" '
                f'stroke-width="4" stroke-linejoin="round" {attr}/>')
        if not ghost:
            body += path(f'M{cx - h * .45} {cy - h * .5}l{h * .25} {h * .45}M{cx} {cy - h * .55}l{h * .25} {h * .45}'
                         f'M{cx + h * .45} {cy - h * .5}l{h * .25} {h * .45}', stroke=INK, sw=3)
        return body
    if kind == 'carton':
        body = (f'<path d="M{cx - h * .6} {cy + h * .7}V{cy - h * .35}L{cx - h * .6} {cy - h * .35}L{cx} {cy - h * .9}'
                f'L{cx + h * .6} {cy - h * .35}V{cy + h * .7}Z" fill="{fill(MILK)}" stroke="{INK}" stroke-width="4" '
                f'stroke-linejoin="round" {attr}/>')
        if not ghost:
            body += rect(cx - h * .6 + 2, cy + h * .05, h * 1.2 - 4, h * .32, BLUE)
        return body
    if kind == 'apple':
        body = (f'<circle cx="{cx}" cy="{cy + h * .1}" r="{h * .72}" fill="{fill(CORAL)}" stroke="{INK}" '
                f'stroke-width="4" {attr}/>')
        if not ghost:
            body += path(f'M{cx} {cy - h * .55}q{h * .05} {-h * .3} {h * .22} {-h * .38}', stroke=INK, sw=4)
            body += path(f'M{cx + h * .08} {cy - h * .62}q{h * .3} {-h * .25} {h * .5} {-h * .05}'
                         f'q{-h * .2} {h * .25} {-h * .5} {h * .05}Z', GREEN, INK, 3)
        return body
    raise ValueError('Goods kind must be loaf, carton or apple')


def goods(s, name, kind, x, y, n, start, end, reason, ghost=0, per_row=10, size=62, groups=1):
    """n generic goods in rows; the last `ghost` slots are drawn as faint dashed outlines (what the money no longer buys).
    Cost: groups tweens (+1 when there are ghosts). Returns the bounding box."""
    _finite(x, y, size)
    if not 1 <= n <= 40 or not 0 <= ghost < n or not 1 <= groups <= 3:
        raise ValueError('Goods: 1-40 items, ghost < n, at most 3 reveal groups')
    step = size + 14
    solid = n - ghost
    per_group = math.ceil(solid / groups)
    bodies, ghosts = [''] * groups, ''
    for k in range(n):
        cx, cy = x + size / 2 + (k % per_row) * step, y + size / 2 + (k // per_row) * step
        if k < solid:
            bodies[min(groups - 1, k // per_group)] += _goods_shape(kind, cx, cy, size, False)
        else:
            ghosts += _goods_shape(kind, cx, cy, size, True)
    span_end = end if not ghosts else start + (end - start) * .8
    for g, body in enumerate(bodies):
        a, b = _window(start, span_end, g, groups)
        _appear(s, f'{name}-{g}' if groups > 1 else name, body, a, b, reason, idle=('y', -8))
    if ghosts:
        _appear(s, f'{name}-ghost', ghosts, span_end, end, reason + ' The missing slots show what is no longer bought.')
    rows = math.ceil(n / per_row)
    return {'x': x, 'y': y, 'w': min(n, per_row) * step - 14, 'h': rows * step - 14}


def price_tag(s, name, x, y, text, start, end, reason, color=CORAL, size=34):
    """A tag with the point on its left edge, centred on (x, y). Cost: 1 tween. Returns its width."""
    _finite(x, y)
    tw = _text_width(text, size) + 60
    th = size * 1.9
    left, top = x - tw / 2, y - th / 2
    shape = path(f'M{left} {y}L{left + 26} {top}H{left + tw}V{top + th}H{left + 26}Z', '#fffdf7', color, 5)
    shape += circle(left + 26, y, 5, color)
    _appear(s, name, shape + label(x + 14, y + size * .32, text, size, col=INK, width=tw), start, end, reason, idle=('y', -7))
    return tw


def axes(s, name, x, y, w, h, start, end, reason, zero_y=None, x_label=None, y_label=None, size=30, label_dy=58):
    """Left axis plus a baseline (at zero_y inside the box, else along the bottom), drawn as one ink stroke.
    Cost: 1 tween, +1 when labels are given."""
    _finite(x, y, w, h)
    base = y + h if zero_y is None else zero_y
    s.stroke(f'{name}-axis', f'M{x:.2f} {y:.2f}V{y + h:.2f}M{x:.2f} {base:.2f}H{x + w:.2f}', start, end, reason, width=5)
    text = ''
    if x_label:
        text += label(x + w / 2, y + h + label_dy, x_label, size, col=INK, width=w)
    if y_label:
        text += label(x + max(_text_width(y_label, size) / 2, 40), y - 22, y_label, size, col=INK, width=w)
    if text:
        a, b = (end, min(1, end + (end - start) * .5)) if end < 1 else (max(start, end - .06), end)
        _appear(s, f'{name}-axis-text', text, a, b, reason + ' Name what the axes measure.')


def bars(s, name, x, y, w, h, items, start, end, reason, vmin=None, vmax=None, axis_label=None):
    """Vertical bars from a zero line; negative values hang below it. items: (label, value, color[, shown_text]).
    Bars grow from zero in sequence, then values and category names appear.
    Cost: len(items) + 3 tweens. Returns the zero line, each bar's centre and ends, and the baseline of the category names."""
    _finite(x, y, w, h)
    n = len(items)
    if not 1 <= n <= 8:
        raise ValueError('Bars: 1-8 items')
    values = [it[1] for it in items]
    _finite(*values)
    lo = min(0, *values) if vmin is None else vmin
    hi = max(0, *values) if vmax is None else vmax
    if hi <= lo:
        raise ValueError('Bars need a value range (vmax > vmin)')
    ymap = lambda v: y + h * (hi - v) / (hi - lo)
    zero = ymap(0)
    axes(s, name, x, y, w, h, start, start + (end - start) * .22, reason, zero_y=zero, y_label=axis_label)
    bw = min(120, w / n * .62)
    found, vals, cats = [], '', ''
    for i, it in enumerate(items):
        text, v, color = it[0], it[1], it[2]
        shown = it[3] if len(it) > 3 else f'{v:g}'
        cx = x + w * (i + .5) / n
        top, bottom = min(ymap(v), zero), max(ymap(v), zero)
        bottom = max(bottom, top + 4)
        a, b = _window(start + (end - start) * .2, end - (end - start) * .2, i, n)
        _appear(s, f'{name}-bar{i}', rect(cx - bw / 2, top, bw, bottom - top, color, 4, INK, 3), a, b,
                reason + f' Bar {i + 1} grows from the zero line.', grow_from=(cx, zero))
        vals += label(cx, (top - 16) if v >= 0 else (bottom + 38), shown, 34, col=INK, width=w / n)
        found.append({'cx': cx, 'top': top, 'bottom': bottom, 'value': v, 'text': text})
    # A negative bar's value hangs below it: keep the category names clear of that label.
    cat_y = max([y + h + 46] + [b['bottom'] + 38 + 52 for b in found if b['value'] < 0])
    cats = ''.join(label(b['cx'], cat_y, b['text'], 28, col=INK, width=w / n * .95) for b in found)
    late = end - (end - start) * .2
    _appear(s, f'{name}-values', vals, late, end - (end - start) * .08, reason + ' Values are read after the bars have grown.',
            idle=('scale', 1.06))
    _appear(s, f'{name}-cats', cats, late, end, reason + ' Category names label the bars.')
    return {'zero_y': zero, 'bars': found, 'category_y': cat_y}


def line_chart(s, name, x, y, w, h, series, start, end, reason, xmin, xmax, ymin, ymax, x_ticks=(), x_label=None, y_label=None):
    """Polylines drawn left to right on shared axes. series: {'label', 'points': [(x, y), ...], 'color'}.
    x_ticks: (x value, text) pairs under the axis. Cost: 1 + len(series) + 1 (+1 axis text, +1 ticks).
    Returns each series' end point so annotations can attach to it."""
    _finite(x, y, w, h, xmin, xmax, ymin, ymax)
    if xmax <= xmin or ymax <= ymin or not 1 <= len(series) <= 4:
        raise ValueError('Line chart needs xmax > xmin, ymax > ymin and 1-4 series')
    xm = lambda v: x + w * (v - xmin) / (xmax - xmin)
    ym = lambda v: y + h * (ymax - v) / (ymax - ymin)
    axes(s, name, x, y, w, h, start, start + (end - start) * .2, reason, x_label=x_label, y_label=y_label,
         label_dy=92 if x_ticks else 58)
    ends, tail = [], ''
    for k, sr in enumerate(series):
        pts = sr['points']
        if len(pts) < 2:
            raise ValueError('Each series needs at least two points')
        for px, py in pts:
            _finite(px, py)
            if not (xmin <= px <= xmax and ymin <= py <= ymax):
                raise ValueError('A point lies outside the chart range')
        d = 'M' + 'L'.join(f'{xm(px):.2f} {ym(py):.2f}' for px, py in pts)
        a, b = _window(start + (end - start) * .18, end - (end - start) * .15, k, len(series), overlap=.2)
        s.stroke(f'{name}-s{k}', d, a, b, reason + f' Series {k + 1} is drawn in time order.', color=sr.get('color', INK), width=7)
        ex, ey = xm(pts[-1][0]), ym(pts[-1][1])
        ends.append({'x': ex, 'y': ey, 'label': sr.get('label', '')})
        if sr.get('label'):
            tail += label(min(ex, x + w - 40), ey - 24, sr['label'], 30, col=sr.get('color', INK), width=w * .4)
    late = end - (end - start) * .15
    if tail:
        _appear(s, f'{name}-ends', tail, late, end, reason + ' Series names appear once the lines are complete.',
            idle=('scale', 1.05))
    if x_ticks:
        ticks = ''.join(label(xm(v), y + h + 44, t, 26, col=INK, width=120) for v, t in x_ticks)
        _appear(s, f'{name}-ticks', ticks, late, end, reason + ' Tick labels show the time scale.')
    return ends


def balance(s, name, x, y, w, start, end, reason, tilt_to=0, tilt_from=0, left_text='', right_text=''):
    """A balance scale centred on (x, y) (the fulcrum). The beam, strings and pans rotate from tilt_from to tilt_to degrees
    (positive = right side down). Cost: 2 tweens."""
    _finite(x, y, w, tilt_to, tilt_from)
    if abs(tilt_to) > 12 or abs(tilt_from) > 12:
        raise ValueError('Keep the tilt within 12 degrees so labels stay readable')
    half, drop = w / 2, w * .22
    stand = path(f'M{x} {y}L{x - 34} {y + w * .42}H{x + 34}Z', '#fffdf7', INK, 5) + path(f'M{x - 80} {y + w * .42}H{x + 80}', stroke=INK, sw=8)
    _appear(s, f'{name}-stand', stand, start, start + (end - start) * .4, reason)
    pan = lambda cx: path(f'M{cx - 70} {y + drop}H{cx + 70}Q{cx + 60} {y + drop + 34} {cx} {y + drop + 34}Q{cx - 60} {y + drop + 34} {cx - 70} {y + drop}Z', YELLOW, INK, 5)
    beam = path(f'M{x - half} {y}H{x + half}', stroke=INK, sw=8)
    for cx in (x - half, x + half):
        beam += path(f'M{cx - 60} {y + drop}L{cx} {y}L{cx + 60} {y + drop}', stroke=INK, sw=3) + pan(cx)
    texts = ''
    if left_text:
        texts += label(x - half, y + drop + 90, left_text, 30, col=INK, width=w * .45)
    if right_text:
        texts += label(x + half, y + drop + 90, right_text, 30, col=INK, width=w * .45)
    s._name(f'{name}-beam')
    s.action += group(beam + texts, f'{name}-beam')
    s.move(f'{name}-beam', {'rotation': tilt_from, 'opacity': 0}, {'rotation': tilt_to, 'opacity': 1},
           start + (end - start) * .2, end, why=reason, ease='sine.inOut', pivot=[round(x, 2), round(y, 2)])
