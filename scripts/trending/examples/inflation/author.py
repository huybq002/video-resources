"""'How Inflation Works': silent paper-ink preview of the 13 authored scenes (trial, money-mechanics branch).

Every scene is drawn with charts.py on WhiteboardStage in both native ratios. Timing is ESTIMATED from
word count (2.4 words/s plus the script's pauses), not measured from speech: this proves the pictures
and their motion compile and read, it is not a production render and it carries no audio.

    python3 scripts/trending/examples/inflation/author.py --out outputs/inflation-preview --gsap /path/to/gsap.min.js
"""
import argparse
import html
import json
import math
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import charts
from charts import layout, note, arrow, coins, goods, price_tag, bars, line_chart, balance
from whiteboard import WhiteboardStage, INK, CORAL, YELLOW, GREEN, BLUE, caption_css, label
from stagecraft import path
from scene_graph import materialize
from motion import compile_motion

LANG = 'en'
SUMMARY = {}
TIMING = None  # measured narration timing (voice.py); None = estimate from word count
WORDS_PER_SECOND = {'en': 2.4, 'vi': 3.6}  # vi counts syllables (space-separated), spoken faster than English words
VI = json.loads((HERE / 'vi-labels.json').read_text(encoding='utf-8'))


def _(text):
    """On-screen label in the active language; an English label without a translation is a bug in vi."""
    if LANG == 'en' or not any(ch.isalpha() for ch in text):
        return text
    if text not in VI:
        raise KeyError(f'no vi label for {text!r}')
    return VI[text]


def set_language(lang):
    global LANG, SUMMARY
    LANG = lang
    SUMMARY = json.loads((HERE / f'summary-{lang}.json').read_text(encoding='utf-8'))

# Charts take their on-screen words as plain strings: translate them at the call, never inside charts.py.
_note, _price_tag, _bars, _line_chart, _balance = note, price_tag, bars, line_chart, balance


def note(s, name, x, y, text, *a, **k):
    return _note(s, name, x, y, _(text), *a, **k)


def price_tag(s, name, x, y, text, *a, **k):
    return _price_tag(s, name, x, y, _(text), *a, **k)


def bars(s, name, x, y, w, h, items, *a, **k):
    return _bars(s, name, x, y, w, h, [(_(lbl), *rest) for lbl, *rest in items], *a, **k)


def line_chart(s, name, x, y, w, h, series, *a, x_ticks=(), x_label=None, **k):
    series = [dict(r, label=_(r['label'])) for r in series]
    return _line_chart(s, name, x, y, w, h, series, *a, x_ticks=[(v, _(lbl)) for v, lbl in x_ticks],
                       x_label=_(x_label) if x_label else None, **k)


def balance(s, *a, left_text='', right_text='', **k):
    return _balance(s, *a, left_text=_(left_text), right_text=_(right_text), **k)


TITLES = ['Same basket, higher price?', 'It has a name', 'Inflation: prices in general', 'An example (invented numbers)',
          'Prices move unevenly', 'From basket to index', 'Force 1: demand outruns supply', 'Force 2: costs and expectations',
          'Why it matters: savings', 'Why it matters: pay', 'Slower is not lower', 'Your basket is not the average',
          'So why the higher price?']


def durations():
    if TIMING:
        ends = [0.0] + [line['end'] for line in TIMING['lines']]
        if len(ends) - 1 != len(SUMMARY['beats']):
            raise ValueError('timing.json does not match the script: re-run voice.py')
        return [round(b - a, 3) for a, b in zip(ends, ends[1:])]
    beats = SUMMARY['beats']
    out = [max(3.0, len(b['narration'].split()) / WORDS_PER_SECOND[LANG]) + b.get('pause_after_ms', 0) / 1000 for b in beats]
    out[-1] += SUMMARY['retention']['tail_ms'] / 1000
    return out


def basket(s, name, cx, top, width, start, end):
    """A basket outline drawn in ink with three generic goods standing in it. Cost: 4 tweens."""
    why = 'The basket is the thing whose price the whole explanation follows.'
    s.stroke(f'{name}-outline',
             f'M{cx - width / 2} {top}L{cx - width * .4} {top + width * .42}H{cx + width * .4}L{cx + width / 2} {top}Z'
             f'M{cx - width * .3} {top}Q{cx} {top - width * .5} {cx + width * .3} {top}', start, end, why, width=6)
    size = width * .26
    for k, (kind, dx) in enumerate((('loaf', -.24), ('carton', 0), ('apple', .24))):
        goods(s, f'{name}-{kind}', kind, cx + dx * width - size / 2, top - size * .35, 1,
              start + (end - start) * (.45 + .15 * k), min(end, start + (end - start) * (.7 + .15 * k)), why, size=size)


def scene(i, fmt, seconds=None):
    s = WhiteboardStage(fmt, _(TITLES[i]), lang=LANG)
    L = layout(s)
    x0, y0, W, H = L['x'], L['y'], L['w'], L['h']
    cx = x0 + W / 2
    wide = not s.p

    if i == 0:
        basket(s, 'basket', cx, y0 + H * .22, min(W * .5, 520), .02, .45)
        price_tag(s, 'now', cx - W * .22, y0 + H * .80, '100 coins', .50, .62, 'This year the basket has a price.')
        note(s, 'now-note', cx - W * .22, y0 + H * .92, 'this year', .54, .64, 'Say when this price applies.', size=30)
        price_tag(s, 'later', cx + W * .22, y0 + H * .80, '? coins', .68, .80, 'The question: what will the same basket cost?', color=BLUE)
        note(s, 'later-note', cx + W * .22, y0 + H * .92, 'next year', .72, .82, 'Say when the unknown price applies.', size=30)
        arrow(s, 'time', cx - W * .09, y0 + H * .80, cx + W * .08, y0 + H * .80, .62, .72, 'Time passes between the two prices.')
    elif i == 1:
        note(s, 'word', cx, y0 + H * .40, 'inflation', .06, .30, 'Give the effect its name.', size=130 if wide else 110, color=CORAL)
        s.stroke('underline', f'M{cx - W * .25} {y0 + H * .50}Q{cx} {y0 + H * .55} {cx + W * .25} {y0 + H * .49}', .30, .55, 'Underline the name the video will explain.', color=INK, width=7)
        for k, dx in enumerate((-.18, 0, .18)):
            arrow(s, f'up{k}', cx + dx * W, y0 + H * .92, cx + dx * W, y0 + H * .66, .55 + k * .08, .68 + k * .08, 'Prices drift upward: the thing to be explained.', color=CORAL)
        note(s, 'tag', cx, y0 + H * .98, 'a mechanism you can draw', .78, .92, 'Promise a mechanism, not a slogan.', size=34)
    elif i == 2:
        per = 10 if wide else 5
        cw = per * 48 - 8
        gw = per * 76 - 14
        gap = 70
        total = cw + gw + gap
        rx = cx - total / 2
        rows = math.ceil(10 / per)
        block = rows * 76
        ra = y0 + H * .06
        rb = y0 + H * .06 + block + (H * .36 if wide else H * .26)
        note(s, 'today', cx, ra - 12, 'today: 10 coins buy 10 loaves', .02, .12, 'State the starting purchasing power.', size=32)
        coins(s, 'c1', rx, ra + 20, 10, .06, .20, 'Ten coins today.', per_row=per, r=20)
        goods(s, 'g1', 'loaf', rx + cw + gap, ra + 20, 10, .18, .34, 'Ten coins buy ten loaves today.', per_row=per, size=62)
        arrow(s, 'next', cx, ra + block + 40, cx, rb - 70, .36, .48, 'A year passes; prices rise.', color=CORAL)
        note(s, 'next-note', cx + (150 if wide else 140), (ra + block + rb) / 2 - 10, 'prices rise', .42, .52, 'Name what changed.', size=30, color=CORAL)
        note(s, 'later', cx, rb - 12, 'next year: the same 10 coins', .50, .60, 'State the later purchasing power.', size=32)
        coins(s, 'c2', rx, rb + 20, 10, .56, .68, 'The same ten coins.', per_row=per, r=20)
        goods(s, 'g2', 'loaf', rx + cw + gap, rb + 20, 10, .66, .90, 'Money buys fewer loaves; two slots stay empty.', per_row=per, ghost=2, size=62)
    elif i == 3:
        basket(s, 'basket', cx, y0 + H * .12, min(W * .42, 440), .02, .35)
        price_tag(s, 'p0', cx - W * .24, y0 + H * .70, '100 coins', .38, .50, 'Today\'s price of the basket (example number).')
        price_tag(s, 'p1', cx + W * .24, y0 + H * .70, '103 coins', .62, .74, 'Next year\'s price after 3% (example number).', color=BLUE)
        arrow(s, 'step', cx - W * .10, y0 + H * .70, cx + W * .08, y0 + H * .70, .52, .62, 'Show the change between the two prices.', color=INK)
        note(s, 'pct', cx - W * .01, y0 + H * .62, '+3%', .56, .66, 'Name the rate of change.', size=46, color=CORAL)
        note(s, 'eg', cx, y0 + H * .88, 'example numbers, not data', .76, .88, 'Flag that the numbers are invented.', size=30)
    elif i == 4:
        info = bars(s, 'ch', x0 + W * .05, y0, W * .9, H * .72, [('bread', 8, CORAL, '+8%'), ('milk', 3, BLUE, '+3%'), ('rent', 3, BLUE, '+3%'), ('fuel', -2, GREEN, '-2%')],
                    .02, .72, 'Each item\'s price changes by a different amount.')
        level = info['bars'][1]['top']
        s.stroke('avg', f'M{x0 + W * .05} {level}H{x0 + W * .95}', .70, .84, 'The average of all four changes is one number.', color=CORAL, width=6)
        note(s, 'avg-note', x0 + W * .86, level - 16, 'average: +3%', .82, .93, 'Name the average.', size=30, color=CORAL)
        note(s, 'eq', cx, y0 + H * .96, 'example numbers: every item counts equally', .86, .98, 'Say how this example weights items.', size=28)
    elif i == 5:
        info = bars(s, 'ix', x0 + W * .15, y0, W * .7, H * .74, [('starting basket', 100, BLUE, '100'), ('same basket, later', 107, CORAL, '107')],
                    .02, .62, 'An index sets the starting basket to 100 and prices it again.', vmin=0, vmax=120)
        a, b = info['bars']
        arrow(s, 'rise', a['cx'] + 110, a['top'] - 8, b['cx'] - 110, b['top'] - 8, .60, .72, 'The same basket now costs more.', color=INK)
        note(s, 'seven', cx, y0 - 30, '107 means prices are 7% higher', .70, .82, 'Read the index in words.', size=36, color=CORAL)
        note(s, 'weights', cx, y0 + H * .96, 'each item weighted by what households spend', .82, .94, 'Say how the items are combined.', size=28)
    elif i == 6:
        balance(s, 'bal', cx, y0 + H * .30, min(W * .45, 480), .02, .60, 'More money chasing the same goods tips the scale.', tilt_to=8, left_text='goods', right_text='money chasing them')
        price_tag(s, 'up', cx + W * .30, y0 + H * .10, 'price up', .62, .74, 'Sellers can charge more.', color=CORAL)
        arrow(s, 'to-up', cx + W * .12, y0 + H * .26, cx + W * .24, y0 + H * .14, .66, .78, 'The tipped scale leads to higher prices.', color=CORAL)
        note(s, 'tag', cx, y0 + H * .98, 'demand outruns supply', .76, .90, 'Name the force.', size=36)
    elif i == 7:
        # Loop of four named steps. Wide: costs feed prices on one row, the loop runs below.
        # Tall: the same steps stacked, because a 800px-wide chart has no room for a horizontal feed arrow.
        if wide:
            pos = {'cost': (cx - W * .36, y0 + H * .12), 'price': (cx, y0 + H * .12),
                   'expect': (cx + W * .26, y0 + H * .64), 'pay': (cx - W * .26, y0 + H * .64)}
            hx, hy, size = W * .14, 34, 34
        else:
            pos = {'cost': (cx, y0 + H * .04), 'price': (cx, y0 + H * .30),
                   'expect': (cx + W * .26, y0 + H * .66), 'pay': (cx - W * .26, y0 + H * .66)}
            hx, hy, size = W * .17, 50, 30
        text = {'cost': 'energy and materials cost more', 'price': 'prices rise', 'expect': 'people expect more', 'pay': 'pay and prices set higher'}
        for k, name in enumerate(pos):
            note(s, f'n-{name}', *pos[name], text[name], .02 + k * .12, .12 + k * .12,
                 'Each step of the loop is named before it is connected.', size=size, width=hx * 2)

        def link(name, a, b, t0, t1, reason):
            ux, uy = pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]
            n = math.hypot(ux, uy)
            ux, uy = ux / n, uy / n
            gap = 14 + min(hx / abs(ux) if ux else math.inf, hy / abs(uy) if uy else math.inf)
            arrow(s, name, pos[a][0] + ux * gap, pos[a][1] + uy * gap, pos[b][0] - ux * gap, pos[b][1] - uy * gap, t0, t1, reason, color=CORAL)
        link('a1', 'cost', 'price', .50, .60, 'Higher costs push prices up.')
        link('a2', 'price', 'expect', .60, .72, 'Rising prices shape what people expect.')
        link('a3', 'expect', 'pay', .72, .84, 'Expecting more, people ask for higher pay.')
        link('a4', 'pay', 'price', .84, .96, 'Higher pay and prices feed back into prices.')
    elif i == 8:
        info = bars(s, 'dr', x0 + W * .15, y0, W * .7, H * .74, [('coins in the drawer', 100, BLUE, '100'), ('what they buy, in starting coins', 74, CORAL, '74')],
                    .02, .66, 'The coin count stays; its purchasing power shrinks.', vmin=0, vmax=120)
        a, b = info['bars']
        arrow(s, 'down', a['cx'] + 110, a['top'] - 6, b['cx'] - 110, b['top'] - 6, .64, .76, 'Ten years of 3% inflation lower what the coins buy.', color=INK)
        note(s, 'years', cx, y0 - 30, 'ten years at 3% a year', .70, .82, 'State the time and rate (example numbers).', size=36, color=CORAL)
        note(s, 'eg', cx, y0 + H * .96, 'example numbers', .82, .92, 'Flag the invented rate.', size=28)
    elif i == 9:
        series = [{'label': 'prices +3%', 'color': CORAL, 'points': [(k, round(100 * 1.03 ** k, 2)) for k in range(11)]},
                  {'label': 'pay +2%', 'color': BLUE, 'points': [(k, round(100 * 1.02 ** k, 2)) for k in range(11)]}]
        ends = line_chart(s, 'pp', x0 + W * .08, y0, W * .84, H * .72, series, .02, .72, 'Prices and pay both rise, but not equally.', 0, 10, 95, 140,
                          x_ticks=[(0, 'start'), (5, '5 years'), (10, '10 years')])
        pr, pa = ends
        s.stroke('gap', f'M{pr["x"] + 14} {pr["y"]}V{pa["y"]}', .72, .82, 'The gap between the two lines is lost buying power.', color=INK, width=6)
        note(s, 'less', cx, y0 + H * .96, 'pay buys about 9% less', .80, .92, 'Say what the gap means.', size=40, color=CORAL)
    elif i == 10:
        pts = [(0, 100.0), (1, 108.0), (2, 112.32), (3, 114.57)]
        line_chart(s, 'sl', x0 + W * .1, y0, W * .8, H * .72, [{'label': 'price level', 'color': CORAL, 'points': pts}], .02, .68,
                   'Falling inflation: the line still climbs, only less steeply.', 0, 3, 95, 120, x_ticks=[(1, '+8%'), (2, '+4%'), (3, '+2%')], x_label='yearly rise in prices')
        note(s, 'still', cx, y0 + H * 1.04, 'prices still rise, just more slowly', .72, .88, 'Say what slowing inflation means.', size=38, color=CORAL)
    elif i == 11:
        bars(s, 'hh', x0 + W * .1, y0, W * .8, H * .74, [('the index', 3, BLUE, '+3%'), ('spends more on rent', 5, CORAL, '+5%'), ('spends less on rent', 2, GREEN, '+2%')],
             .02, .74, 'Different baskets can face different rates.', vmin=0, vmax=6)
        note(s, 'eg', cx, y0 + H * .98, 'example numbers: different baskets, different inflation', .78, .92, 'Flag the invented rates.', size=30)
    else:
        steps = [(0, '100', 'today'), (1, '103', '1 year'), (5, '116', '5 years'), (10, '134', '10 years')]
        px = lambda k: x0 + W * (.10 + .24 * k) if wide else x0 + W * (.14 + .24 * k)
        py = lambda k: y0 + H * (.72 - .20 * k)
        prev = None
        for k, (yrs, text, when) in enumerate(steps):
            a = .04 + k * .2
            price_tag(s, f't{k}', px(k), py(k), text + ' coins' if wide else text, a, a + .12, f'The same basket after {when}.', color=CORAL if k else BLUE, size=34 if wide else 30)
            note(s, f'w{k}', px(k), py(k) + 62, when, a + .04, a + .16, 'Say when this price applies.', size=28)
            if prev is not None:
                arrow(s, f'r{k}', px(prev) + 80, py(prev) - 26, px(k) - 80, py(k) + 26, a - .06, a + .02, 'Each step is a higher price for the same basket.', color=INK, head=20)
            prev = k
        note(s, 'end', cx, y0 + H * .98, 'the same basket, a shrinking coin', .84, .97, 'Close on the opening question\'s answer.', size=38, color=CORAL)
    charts.ambient(s, seconds or durations()[i])
    charts.fit(s)
    charts.tween_budget(s)
    return s


def camera(sid, start, dur, i, portrait):
    """Scene-level motion that never stops: a quick slide-in, then a slow push-in or drift to the cut.
    The caption sits outside .stage, so only the picture moves."""
    dx = (1 if i % 2 == 0 else -1) * (60 if portrait else 90)
    drift = (1 if i % 2 else -1) * (14 if portrait else 24)
    return [f'tl.set("#{sid} .stage",{{scale:1,x:0,y:0,transformOrigin:"50% 50%"}},{start:.3f});',
            f'tl.fromTo("#{sid} svg",{{opacity:0,x:{dx}}},{{opacity:1,x:0,duration:.4,ease:"power2.out",immediateRender:false}},{start:.3f});',
            f'tl.to("#{sid} .stage",{{scale:{1.07 if i % 3 else 1.05},x:{drift},y:{-drift // 2},duration:{dur:.3f},ease:"none",immediateRender:false}},{start:.3f});']


def build(out, gsap, formats=('youtube', 'tiktok')):
    dur = durations()
    starts = [sum(dur[:k]) for k in range(len(dur))]
    total = sum(dur)
    records = []
    for fmt in formats:
        root = out / fmt
        root.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(gsap, root / 'gsap.min.js')
        parts, anim, shots = [], [], []
        for i, beat in enumerate(SUMMARY['beats']):
            s = scene(i, fmt, dur[i])
            sid = f's{i}'
            graph = s.write(root, sid, 'Blank paper', 'Chart and objects drawn for this sentence', beat['narration'])
            svg, assets = materialize(graph, root, s.w, s.h, sid)
            parts.append(f'<section id="{sid}" class="scene"><div class="stage">{svg}</div><div class="caption">{html.escape(beat["narration"])}</div></section>')
            end = starts[i] + dur[i]
            anim += [f'tl.set("#{sid}",{{opacity:1}},{starts[i]:.3f});', f'tl.set("#{sid}",{{opacity:0}},{end:.3f});']
            anim += camera(sid, starts[i], dur[i], i, s.p)
            anim += compile_motion(s.motions, sid, starts[i], dur[i], [svg])
            shots.append({'id': sid, 'start': round(starts[i], 3), 'duration': round(dur[i], 3), 'tweens': len(s.motions), 'assets': assets})
        w, h = s.w, s.h
        css = (f'html,body{{margin:0}}.scene{{position:absolute;inset:0;opacity:0}}.stage{{position:absolute;inset:0}}svg{{width:{w}px;height:{h}px}}'
               f'.caption{{position:absolute;bottom:{220 if s.p else 70}px;left:12%;width:76%;font:600 {40 if s.p else 42}px/1.35 "DejaVu Sans",sans-serif;text-align:center}}'
               + caption_css('paper-ink'))
        doc = (f'<!doctype html><html lang="{LANG}"><meta charset="utf-8"><script src="gsap.min.js"></script><style>{css}</style><body>{"".join(parts)}'
               f'<script>const tl=gsap.timeline({{paused:true}});{"".join(anim)}window.__timelines={{trending:tl}};</script></body></html>')
        (root / 'index.html').write_text(doc, encoding='utf-8')
        (root / 'proof.json').write_text(json.dumps({'status': 'measured-voice-timing' if TIMING else 'silent-trial-estimated-timing-not-production', 'language': LANG, 'width': w, 'height': h,
                                                     'duration': round(total, 2), 'shots': shots}, ensure_ascii=False, indent=2), encoding='utf-8')
        records.append({'format': fmt, 'width': w, 'height': h, 'duration': round(total, 2)})
    (out / 'index.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
    return records


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--gsap', type=Path, required=True)
    parser.add_argument('--timing', type=Path, help='timing.json from voice.py: scene lengths follow the measured voice')
    parser.add_argument('--lang', choices=('en', 'vi'), default='en')
    parser.add_argument('--formats', nargs='+', choices=('youtube', 'tiktok'),
                        help='default: both for en, tiktok only for vi (the Vietnamese edition is published on TikTok)')
    args = parser.parse_args()
    set_language(args.lang)
    if args.timing:
        TIMING = json.loads(args.timing.read_text(encoding='utf-8'))
    args.out.mkdir(parents=True, exist_ok=True)
    print(json.dumps(build(args.out, args.gsap, tuple(args.formats or (('tiktok',) if args.lang == 'vi' else ('youtube', 'tiktok')))), indent=1))
