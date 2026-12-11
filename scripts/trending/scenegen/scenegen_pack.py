"""Generated-scene pack: a short JSON scene script (written per idea) -> animated SVG/GSAP video, 9:16 and 16:9 both native.

The script is a SCENE DSL, not free-form code, so a bad draft fails a check instead of making a broken video:
the library draws every object in one fixed style (palette, line weight, stick figures), the script only places and animates them.

  {"duration": 40, "palette": "cream" | "line", "note": "EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.",
   "beats": [ {"at": 0, "caption": "BIG WORDS", "sub": "small kicker",
               "items": [ {"id": "p", "kind": "figure", "x": 300, "y": 900, "pose": "idle", "life": "all",
                           "anim": [{"t": 1.0, "do": "move", "x": 500, "y": 900, "d": .8}]} ],
               "anims": [ {"target": "p", "t": 2, "do": "pop"} ] } ]}

Stage = 1080x1080 square (x, y in stage units, items anchored at bottom-centre).  Portrait: caption on top, stage below.
Landscape: stage left, caption right.  Item `t` and anim `t` are seconds after the beat starts; an item with no `t` appears 0.3 s after
the previous one (stagger).  `life: "all"` keeps it to the end; otherwise it leaves with its beat.
kinds: text box circle coin stack bar figure house car tree bucket bag arrow tag counter clock
anims: pop shake move(x,y,d) scale(to,d) fade grow(to,d: bar height / stack n / bucket level / tree) count(to,d) tilt(deg)
"""
import argparse, json, math, shutil, sys, wave
from pathlib import Path
import numpy as np

STAGE = 1080
FONT = "font-family='Inter,Helvetica,DejaVu Sans,Arial,sans-serif' font-weight='800'"
PAL = {
    'cream': dict(BG='#fbf1d6', INK='#2a2724', ACC='#f2b705', RED='#e8503a', BLUE='#3b82c4', GREEN='#2e9e6b', PAPER='#fff8e6', SUB='#6f695a', FLOOR='#f1dfae', SW=8),
    'line': dict(BG='#f4f1ea', INK='#1d1d1b', ACC='#1d1d1b', RED='#d9412b', BLUE='#2f6fb3', GREEN='#2a8a5c', PAPER='#ffffff', SUB='#6a6a64', FLOOR='#e5e0d3', SW=5),
}
DEFS = {'figure': 1.7, 'house': 1.6, 'car': 1.6, 'tree': 1.3, 'bag': 1.5, 'bucket': 1.4, 'coin': 1.5, 'stack': 1.5, 'clock': 1.4}
KINDS = {'text', 'box', 'circle', 'coin', 'stack', 'bar', 'figure', 'house', 'car', 'tree', 'bucket', 'bag', 'arrow', 'tag', 'counter', 'clock'}
DOS = {'pop', 'shake', 'move', 'scale', 'fade', 'grow', 'count', 'tilt'}
COLORS = {'ink', 'acc', 'red', 'blue', 'green', 'paper', 'sub'}
P = PAL['cream']


def col(c, d='ink'):
    return P.get((c or d).upper(), c) if (c or d).lower() in COLORS else (c or d)


def fnum(v, fmt, sep=','):
    s = f'{round(v):,}'.replace(',', sep)
    return fmt.replace('%d', s)


def draw(it):
    """inner SVG of one item, anchored at (0,0) = bottom-centre. Returns (svg, extra_ids)"""
    k, c, sw = it['kind'], col(it.get('color')), P['SW']
    INK, PAPER = P['INK'], P['PAPER']
    if k == 'text':
        return f"<text class='in' x='0' y='0' text-anchor='middle' font-size='{it.get('size', 56)}' fill='{col(it.get('color'))}' {FONT}>{it['text']}</text>"
    if k == 'box':
        w, h = it.get('w', 300), it.get('h', 120)
        lab = f"<text x='0' y='{-h / 2 + it.get('size', 40) * .35}' text-anchor='middle' font-size='{it.get('size', 40)}' fill='{col(it.get('tcolor'), 'paper')}' {FONT}>{it.get('text', '')}</text>"
        return f"<rect x='{-w / 2}' y='{-h}' width='{w}' height='{h}' rx='16' fill='{col(it.get('color'), 'blue')}' stroke='{INK}' stroke-width='{sw - 2}'/>" + lab
    if k == 'circle':
        r = it.get('r', 60)
        return f"<circle cx='0' cy='{-r}' r='{r}' fill='{col(it.get('color'), 'acc')}' stroke='{INK}' stroke-width='{sw - 2}'/>" + (f"<text x='0' y='{-r + it.get('size', 40) * .35}' text-anchor='middle' font-size='{it.get('size', 40)}' fill='{INK}' {FONT}>{it['text']}</text>" if it.get('text') else '')
    if k == 'coin':
        return f"<circle cx='0' cy='-34' r='34' fill='{P['ACC']}' stroke='{INK}' stroke-width='5'/><circle cx='0' cy='-34' r='22' fill='none' stroke='{INK}' stroke-width='3' opacity='.5'/>"
    if k == 'stack':
        cols, n = it.get('cols', 4), it.get('n', 8)
        top = max(n, it.get('to', n))
        return ''.join(f"<rect class='br' data-i='{i}' x='{-cols * 20 + (i % cols) * 40}' y='{-30 - (i // cols) * 30}' width='38' height='28' rx='4' fill='{col(it.get('color'), 'acc')}' stroke='{INK}' stroke-width='3' opacity='{1 if i < n else 0}'/>" for i in range(top))
    if k == 'bar':
        w, h = it.get('w', 120), it.get('h', 200)
        return (f"<rect class='bar' x='{-w / 2}' y='{-h}' width='{w}' height='{h}' rx='10' fill='{col(it.get('color'), 'blue')}' stroke='{INK}' stroke-width='{sw - 2}'/>"
                + (f"<text class='barlab' x='0' y='{-h - 16}' text-anchor='middle' font-size='{it.get('size', 38)}' fill='{INK}' {FONT}>{it['text']}</text>" if it.get('text') else ''))
    if k == 'figure':
        pose, c = it.get('pose', 'idle'), col(it.get('color'), 'blue')
        arm = {'idle': 'M0 -150 L45 -95', 'cheer': 'M0 -150 L55 -215', 'shrug': 'M0 -150 L55 -130', 'sad': 'M0 -150 L35 -80', 'point': 'M0 -150 L80 -150'}.get(pose, 'M0 -150 L45 -95')
        arm2 = {'idle': 'M0 -150 L-45 -95', 'cheer': 'M0 -150 L-55 -215', 'shrug': 'M0 -150 L-55 -130', 'sad': 'M0 -150 L-35 -80', 'point': 'M0 -150 L-45 -95'}.get(pose, 'M0 -150 L-45 -95')
        mouth = 'M-10 -196 Q0 -186 10 -196' if pose != 'sad' else 'M-10 -190 Q0 -199 10 -190'
        return (f"<g stroke='{c}' stroke-width='9' stroke-linecap='round' fill='none'><path d='M0 -100 L-22 0 M0 -100 L22 0 M0 -100 L0 -170'/><path d='{arm}'/><path d='{arm2}'/>"
                f"<circle cx='0' cy='-205' r='30' fill='{PAPER}' stroke='{INK}' stroke-width='6'/><circle cx='-10' cy='-211' r='4' fill='{INK}' stroke='none'/><circle cx='10' cy='-211' r='4' fill='{INK}' stroke='none'/><path d='{mouth}' stroke='{INK}' stroke-width='4'/></g>")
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
        return (f"<rect class='water' x='-76' y='-150' width='152' height='0' fill='{P['BLUE']}' opacity='.8'/><path d='M-90 -170 L-70 0 L70 0 L90 -170' fill='none' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>"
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
        return (f"<g stroke='{INK}' stroke-width='{sw - 2}' stroke-linejoin='round'><path d='M-120 -40 L-80 -90 L120 -90 L120 0 L-80 0 Z' fill='{col(it.get('color'), 'acc')}'/><circle cx='-80' cy='-45' r='9' fill='{PAPER}'/></g>"
                f"<text x='20' y='-30' text-anchor='middle' font-size='{it.get('size', 48)}' fill='{INK}' {FONT}>{it['text']}</text>")
    if k == 'counter':
        return f"<text class='cnt' x='0' y='0' text-anchor='middle' font-size='{it.get('size', 96)}' fill='{col(it.get('color'))}' {FONT}>{fnum(it.get('from', 0), it.get('fmt', '%d'), it.get('sep', ','))}</text>"
    if k == 'clock':
        return (f"<circle cx='0' cy='-70' r='70' fill='{PAPER}' stroke='{INK}' stroke-width='{sw}'/><path class='hand' d='M0 -70 L0 -118' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
                f"<path d='M0 -70 L34 -70' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    raise ValueError(k)


def wrap(text, size, width):
    words, lines, cur = text.split(), [], ''
    per = max(4, int(width / (size * .62)))
    for w in words:
        if len(cur) + len(w) + 1 > per and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + [cur]


def build(out, gsap, fmt='portrait', voice=None, spec=None):
    global P
    P = PAL[spec.get('palette', 'cream')]
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(gsap, out / 'gsap.min.js')
    land = fmt == 'landscape'
    CW, CH = (1920, 1080) if land else (1080, 1920)
    OX, OY = (0, 0) if land else (0, 430)
    dur, beats = float(spec['duration']), spec['beats']
    svg, js, hits = [], [], []
    tl = js.append
    svg.append(f"<defs><pattern id='g' width='60' height='60' patternUnits='userSpaceOnUse'><path d='M60 0H0V60' fill='none' stroke='{P['FLOOR']}' stroke-width='2'/></pattern></defs>"
               f"<rect width='{CW}' height='{CH}' fill='{P['BG']}'/><rect width='{CW}' height='{CH}' fill='url(#g)'/>")
    # stage: floor band
    svg.append(f"<rect x='{OX}' y='{OY + 900}' width='{STAGE}' height='{STAGE - 900}' fill='{P['FLOOR']}' opacity='.7'/><line x1='{OX}' y1='{OY + 900}' x2='{OX + STAGE}' y2='{OY + 900}' stroke='{P['INK']}' stroke-width='{P['SW']}'/>")
    ends = [b['at'] for b in beats[1:]] + [dur]
    ids, info = {}, {}      # id -> element id ; item spec
    # captions
    capx, capw = (1500, 700) if land else (540, 960)
    for bi, b in enumerate(beats):
        t0, t1 = b['at'], ends[bi]
        size = (84 if land else 92)
        lines = wrap(b['caption'], size, capw)
        while len(lines) > (4 if land else 2) and size > 46:
            size -= 6; lines = wrap(b['caption'], size, capw)
        cy = (430 - len(lines) * size * .6) if land else (170 if len(lines) == 2 else 230)
        gid = f'cap{bi}'
        body = ''.join(f"<text x='{capx}' y='{cy + i * size * 1.25:.0f}' text-anchor='middle' font-size='{size}' fill='{P['INK']}' {FONT}>{ln}</text>" for i, ln in enumerate(lines))
        if b.get('sub'):
            body += f"<text x='{capx}' y='{cy + len(lines) * size * 1.25 + 20:.0f}' text-anchor='middle' font-size='{44 if not land else 46}' fill='{P['RED']}' {FONT}>{b['sub']}</text>"
        svg.append(f"<g id='{gid}' opacity='0'>{body}</g>")
        tl(f"tl.set('#{gid}',{{opacity:1}},{t0:.3f}).fromTo('#{gid}',{{y:30}},{{y:0,duration:.35,ease:'back.out(2)'}},{t0:.3f}).set('#{gid}',{{opacity:0}},{t1:.3f});")
        hits.append(t0)
        # items
        prev_t = -.3
        for ii, it in enumerate(b.get('items', [])):
            eid = f"i{bi}_{ii}"
            ids.setdefault(it.get('id', eid), eid)
            t = it.get('t', round(prev_t + .3, 2)); prev_t = t
            ts = t0 + t
            te = dur if it.get('life') == 'all' else t1
            x, y, s = OX + it['x'], OY + it['y'], it.get('s', DEFS.get(it['kind'], 1))
            info[ids[it.get('id', eid)]] = dict(it, x=x, y=y, s=s, ts=ts, te=te, ox=OX, oy=OY)
            svg.append(f"<g id='{eid}' data-n='{it.get('id', it['kind'])}' opacity='0'><g class='in'>{draw(it)}</g></g>")
            tl(f"tl.set('#{eid}',{{x:{x},y:{y},scale:{s},transformOrigin:'0px 0px',opacity:0}},0)")
            tl(f".set('#{eid}',{{opacity:1}},{ts:.3f}).fromTo('#{eid}',{{scale:{s * .2:.3f},y:{y + 30}}},{{scale:{s},y:{y},duration:.4,ease:'back.out(2.2)'}},{ts:.3f});")
            hits.append(ts)
            if te < dur:
                tl(f"tl.set('#{eid}',{{opacity:0}},{te:.3f});")
            amp = 5 if it['kind'] in ('figure', 'coin', 'bag', 'tag') else 3
            n = max(1, int((te - ts) / .9)) if te - ts > .9 else 1
            tl(f"tl.to('#{eid} .in',{{y:-{amp},duration:.45,repeat:{n * 2 - 1},yoyo:true,ease:'sine.inOut'}},{ts + .45:.3f});")
        for a in b.get('anims', []):
            apply_anim(tl, hits, info, ids, a['target'], t0 + a['t'], a)
        for it in b.get('items', []):
            for a in it.get('anim', []):
                apply_anim(tl, hits, info, ids, it.get('id') or f"i{bi}_{b['items'].index(it)}", t0 + a['t'], a)
    # progress bar + note
    if land:
        px, py, pw = 1150, 1020, 700
    else:
        px, py, pw = 60, 1600, 960
    svg.append(f"<rect x='{px}' y='{py}' width='{pw}' height='14' rx='7' fill='none' stroke='{P['INK']}' stroke-width='3' opacity='.5'/><rect id='prog' x='{px}' y='{py}' width='0' height='14' rx='7' fill='{P['ACC']}'/>")
    tl(f"tl.to('#prog',{{attr:{{width:{pw}}},duration:{dur},ease:'none'}},0);")
    nx, ny = (1500, 1066) if land else (540, 1850)
    svg.append(f"<text x='{nx}' y='{ny}' text-anchor='middle' font-size='26' fill='{P['SUB']}' {FONT}>{spec.get('note', 'EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.')}</text>")
    doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>html,body{{margin:0;background:{P['BG']};overflow:hidden}}svg{{display:block}}</style><body>"
           f"<svg xmlns='http://www.w3.org/2000/svg' width='{CW}' height='{CH}' viewBox='0 0 {CW} {CH}'>{''.join(svg)}</svg>"
           f"<script>const tl=gsap.timeline({{paused:true}});{''.join(js)}window.__timelines={{trending:tl}};</script></body></html>")
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': dur, 'width': CW, 'height': CH}))
    (out / 'events.json').write_text(json.dumps(sorted(round(h, 2) for h in hits)))
    audio(out / 'sfx.wav', hits, dur, voice)
    return {'out': str(out), 'duration': dur, 'events': len(hits), 'format': fmt}


def apply_anim(tl, hits, info, ids, target, t, a):
    eid = ids.get(target)
    if not eid:
        raise ValueError(f'anim target {target!r} is not an item id')
    it, do = info[eid], a['do']
    d = a.get('d', .6)
    base = f"{t:.3f}"
    x0, y0, s0 = it['x'], it['y'], it['s']
    if do == 'pop':
        tl(f"tl.to('#{eid}',{{scale:{s0 * 1.3:.3f},duration:.18,ease:'power2.out'}},{base}).to('#{eid}',{{scale:{s0},duration:.3,ease:'back.out(3)'}},{t + .18:.3f});")
    elif do == 'shake':
        tl(f"tl.to('#{eid}',{{x:'+=14',duration:.06,repeat:7,yoyo:true}},{base});")
    elif do == 'move':
        nx, ny = it['ox'] + a.get('x', it['x'] - it['ox']), it['oy'] + a.get('y', it['y'] - it['oy'])
        tl(f"tl.to('#{eid}',{{x:{nx},y:{ny},duration:{d},ease:'power2.inOut'}},{base});")
        it['x'], it['y'] = nx, ny
    elif do == 'scale':
        tl(f"tl.to('#{eid}',{{scale:{a['to']},duration:{d},ease:'back.out(2)'}},{base});"); it['s'] = a['to']
    elif do == 'fade':
        tl(f"tl.to('#{eid}',{{opacity:0,duration:{d}}},{base});")
    elif do == 'tilt':
        tl(f"tl.to('#{eid}',{{rotation:{a['deg']},duration:{d},ease:'power2.inOut'}},{base});")
    elif do == 'grow':
        k = it['kind']
        if k == 'bar':
            h0, h1 = it.get('h', 200), a['to']
            tl(f"tl.fromTo('#{eid} .bar',{{attr:{{height:{h0},y:{-h0}}}}},{{attr:{{height:{h1},y:{-h1}}},duration:{d},ease:'power2.out'}},{base});")
            tl(f"tl.fromTo('#{eid} .barlab',{{y:{-h0 - 16}}},{{y:{-h1 - 16},duration:{d},ease:'power2.out'}},{base});")
            it['h'] = h1
        elif k == 'stack':
            n0, n1 = it.get('n', 8), a['to']
            for i in range(n0, n1):
                tl(f"tl.fromTo('#{eid} .br[data-i=\"{i}\"]',{{opacity:0,y:'-=40'}},{{opacity:1,y:'+=40',duration:.15}},{t + (i - n0) * min(.12, d / max(1, n1 - n0)):.3f});")
                hits.append(t + (i - n0) * min(.12, d / max(1, n1 - n0)))
            it['n'] = n1
        elif k == 'bucket':
            lv = a['to']
            tl(f"tl.to('#{eid} .water',{{attr:{{height:{150 * lv:.0f},y:{-150 * lv:.0f}}},duration:{d},ease:'power2.inOut'}},{base});")
        elif k == 'tree':
            tl(f"tl.to('#{eid}',{{scale:{it['s'] * a['to']:.3f},duration:{d},ease:'back.out(1.6)'}},{base});")
        else:
            raise ValueError(f'grow does not apply to {k}')
    elif do == 'count':
        fmt, sep = it.get('fmt', '%d'), it.get('sep', ',')
        tl(f"(function(){{const o={{v:{it.get('from', 0)}}};tl.to(o,{{v:{a['to']},duration:{d},ease:'power2.out',onUpdate:function(){{document.querySelector('#{eid} .cnt').textContent={json.dumps(fmt)}.replace('%d',Math.round(o.v).toLocaleString('en-US').replace(/,/g,{json.dumps(sep)}))}}}},{base})}})();")
        it['from'] = a['to']
    else:
        raise ValueError(do)
    hits.append(t)


def audio(path, hits, dur, voice=None, sr=44100):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import audio_bed
    n = int(dur * sr)
    sig = audio_bed.bed(dur, sr, 'warm', .09)[:n].copy()
    if voice:
        with wave.open(str(voice), 'rb') as w:
            assert w.getframerate() == sr, 'voice wav must be 44.1 kHz'
            v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
        vv = np.zeros(n, np.float32); vv[:min(len(v), n)] = v[:n]
        sig = audio_bed.duck(sig, vv, sr, .6) + vv
    for i, t in enumerate(sorted(hits)):
        a = int(t * sr)
        if a >= n:
            continue
        k = np.arange(int(.14 * sr)); f = 1700 if i % 2 else 1300
        tick = (0.2 * np.sin(2 * np.pi * f * k / sr) * np.exp(-k / (.03 * sr)))[:n - a]
        sig[a:a + len(tick)] += tick
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sig, -1, 1) * 32000).astype('<i2').tobytes())


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', required=True); ap.add_argument('--gsap', required=True); ap.add_argument('--spec', type=Path, required=True)
    ap.add_argument('--format', choices=['portrait', 'landscape'], default='portrait'); ap.add_argument('--voice-wav')
    a = ap.parse_args()
    print(json.dumps(build(a.out, a.gsap, a.format, a.voice_wav, json.loads(a.spec.read_text(encoding='utf-8')))))
