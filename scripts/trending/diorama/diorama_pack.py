"""One-shot "diorama" explainer (style study of a continuous two-person money scene).

Original artwork and layout; the reference is only a pace/grammar study
(data/ref-findings-v1.md): a single fixed frame, two stick people, constant
events (a coin or arm swing every ~0.3 s), a year counter, state changes.

    python3 scripts/trending/diorama/diorama_pack.py --out OUT --gsap gsap.min.js
Writes OUT/index.html, proof.json, gsap.min.js, sfx.wav (coin ticks + bed).
Render with scripts/trending/examples/inflation/render.py --site OUT --audio OUT/sfx.wav.
"""
import argparse, json, random, shutil, sys, wave
from pathlib import Path
import numpy as np

W, H = 1080, 1920
GROUND = 1250
# bright cream theme: warm paper, ink-dark lines, saturated accents
BG, INK, GOLD, RED, GREY = '#fbf1d6', '#2a2724', '#f2b705', '#e8503a', '#8c8573'
TEAL, BLUE, GREEN, FLOOR, DGOLD = '#1fa39a', '#3b82c4', '#2e9e6b', '#f1dfae', '#b97d00'
MONTHS, PAY = 96, 450
T0, DT = 0.6, 0.58                 # first payment, seconds per month
DURATION = round(T0 + MONTHS * DT + 4.2, 2)
LX, RX = 340, 650                  # person x
S = 1.5                            # person scale
BANK_X, STASH_X0 = 520, 800
BR_W, BR_H = 30, 26                # brick size (8 columns x 12 rows = 240x312)
FONT = "font-family='DejaVu Sans,Arial,sans-serif' font-weight='700'"


def fig(cx, name, col):
    """Stick person (scaled): legs, body, head, one throwing arm pivoting at the shoulder."""
    return (f"<g transform='translate({cx} {GROUND}) scale({S})' stroke='{col}' stroke-width='12' stroke-linecap='round' fill='none'>"
            f"<g class='{name}-b'><path d='M0 -200 L-30 0 M0 -200 L30 0'/><path d='M0 -200 L0 -330'/>"
            f"<circle cx='0' cy='-376' r='42' fill='#fff8e6' stroke='{INK}' stroke-width='9'/><circle cx='-14' cy='-384' r='5' fill='{INK}' stroke='none'/><circle cx='14' cy='-384' r='5' fill='{INK}' stroke='none'/><path class='{name}-mouth' d='M-14 -362 Q0 -350 14 -362' stroke='{INK}' stroke-width='5'/>"
            f"<g transform='translate(-3 -310)'><g class='{name}-off'><path d='M0 0 L-59 80'/></g></g>"
            f"<g transform='translate(3 -310)'><g class='{name}-arm'><path d='M0 0 L63 60'/></g></g></g></g>")


CUR = '$'
TEXT = {
    'chip_l': 'LOAN: {pay} / MONTH', 'chip_r': 'SAVE: {pay} / MONTH', 'bank': 'BANK',
    'paid': 'PAID {v}', 'saved': 'SAVED {v}', 'car': 'CAR WORTH ~{v}', 'before': '(BEFORE INTEREST)', 'year': 'YEAR {n}',
    'car_values': ['$27K', '$24K', '$21K', '$18K', '$16K', '$14K', '$12K', '$10K'], 'end_save': 'A HOUSE DEPOSIT',
    'caps': [[0, 'SAME PAY. SAME {pay} A MONTH.'], [7.5, 'ONE SENDS IT TO THE BANK...'], [15, '...THE OTHER STACKS IT.'],
             [25, 'THE CAR LOSES VALUE EVERY YEAR.'], [36, 'THE STACK KEEPS GROWING.'], [46, 'AFTER 8 YEARS THE LOAN IS PAID.'],
             [-1, 'USED CAR VS HOUSE FUND.']],
    'hook': ['SAME {pay} A MONTH.', '8 YEARS. WHO WINS?'], 'verdict': ['A CAR WORTH {car_end}', 'A HOUSE DEPOSIT'],
    'note': 'EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.',
}


def money(v):
    return f"{CUR}{v:,}" if CUR in ('$', '€', '£') else f"{v:,}".replace(',', '.') + CUR


def fit(s, w=440, size=38):
    """largest font size (<= size) at which s fits a chip of width w (bold sans: ~.64 em per capital)"""
    return min(size, int(w / (len(s) * .64)))


def text(x, y, s, size, fill=INK, cls='', anchor='middle', op=1):
    return f"<text class='{cls}' x='{x}' y='{y}' text-anchor='{anchor}' font-size='{size}' fill='{fill}' opacity='{op}' {FONT}>{s}</text>"


def build(out, gsap, voice=None, spec=None):
    global PAY, CUR, TEXT
    if spec:
        PAY, CUR, TEXT = spec.get('monthly', PAY), spec.get('currency', CUR), {**TEXT, **spec.get('text', {})}
    fm = lambda s, **k: s.format(pay=money(PAY), car_end=TEXT['car_values'][-1], **k)
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(gsap, out / 'gsap.min.js')
    rnd = random.Random(7)
    svg, js, land = [], [], []
    add = js.append

    # background: lamp cones, floor, header chips
    svg.append(f"<defs><pattern id='grid' width='60' height='60' patternUnits='userSpaceOnUse'><path d='M60 0H0V60' fill='none' stroke='#e6d6a8' stroke-width='2'/></pattern>"
               f"<pattern id='dots' width='60' height='60' patternUnits='userSpaceOnUse'><circle cx='0' cy='0' r='4' fill='#dcc78e'/></pattern></defs>"
               f"<rect width='{W}' height='{H}' fill='{BG}'/><rect width='{W}' height='{H}' fill='url(#grid)'/><rect width='{W}' height='{H}' fill='url(#dots)'/>")
    for x in (LX + 20, RX + 160):
        svg.append(f"<polygon class='cone' points='{x-40},0 {x+40},0 {x+330},{GROUND} {x-330},{GROUND}' fill='#ffd84a' opacity='.22'/>"
                   f"<line x1='{x}' y1='0' x2='{x}' y2='170' stroke='{INK}' stroke-width='5'/><ellipse cx='{x}' cy='180' rx='50' ry='18' fill='{GOLD}' stroke='{INK}' stroke-width='5'/>")
    rb, bx, parts = random.Random(4), 0, []
    while bx < 720:
        bw = rb.choice((90, 110, 130)); bw = min(bw, 720 - bx) if 720 - bx < 160 else bw
        bh = rb.randint(180, 420)
        parts.append(f"<rect x='{bx}' y='{GROUND-bh}' width='{bw}' height='{bh}' fill='{BG}' stroke='{INK}' stroke-width='3'/>"
                     + ''.join(f"<rect x='{bx+14+c*28}' y='{GROUND-bh+18+r*46}' width='12' height='18' fill='none' stroke='{INK}' stroke-width='2'/>" for r in range(bh // 46) for c in range(max(1, (bw - 20) // 28)) if rb.random() < .7))
        bx += bw
    svg.append("<g class='sky' opacity='.22'>" + ''.join(f"<g transform='translate({k*720} 0)'>{''.join(parts)}</g>" for k in range(3)) + "</g>")
    svg.append(f"<rect y='{GROUND}' width='{W}' height='{H-GROUND}' fill='{FLOOR}'/><rect y='{GROUND}' width='{W}' height='8' fill='{INK}'/>")
    svg.append(f"<rect x='40' y='250' width='480' height='84' rx='10' fill='{BLUE}'/>" + text(280, 308, fm(TEXT['chip_l']), fit(fm(TEXT['chip_l'])), '#fff'))
    svg.append(f"<rect x='560' y='250' width='480' height='84' rx='10' fill='{GREEN}'/>" + text(800, 308, fm(TEXT['chip_r']), fit(fm(TEXT['chip_r'])), '#fff'))

    # car (left) with rust overlay, bank bucket, stash wall (right)
    svg.append(f"<g transform='translate(0 {GROUND}) scale(1.35) translate(0 {-GROUND})'><g id='car'><rect x='24' y='{GROUND-110}' width='190' height='62' rx='14' fill='#e8503a' stroke='{INK}' stroke-width='6'/>"
               f"<path d='M62 {GROUND-110} L92 {GROUND-160} L158 {GROUND-160} L186 {GROUND-110}Z' fill='#f4795f' stroke='{INK}' stroke-width='6'/>"
               f"<circle cx='64' cy='{GROUND-44}' r='24' fill='#3a3733' stroke='{INK}' stroke-width='6'/><circle cx='172' cy='{GROUND-44}' r='24' fill='#3a3733' stroke='{INK}' stroke-width='6'/>"
               f"<rect id='rust' x='24' y='{GROUND-160}' width='190' height='116' rx='14' fill='{GREY}' opacity='0'/></g></g>")
    svg.append(f"<g id='bank'><rect id='bankfill' x='{BANK_X-66}' y='{GROUND}' width='132' height='1' fill='{RED}' style='transform-box:fill-box'/>"
               f"<path d='M{BANK_X-80} {GROUND-260} L{BANK_X-64} {GROUND} H{BANK_X+64} L{BANK_X+80} {GROUND-260}' fill='none' stroke='{INK}' stroke-width='9'/>"
               + text(BANK_X, GROUND - 290, TEXT['bank'], 40, INK) + "</g>")
    for m in range(MONTHS):
        c, r = m // 12, m % 12
        svg.append(f"<rect class='brick' id='br{m}' x='{STASH_X0 + c*BR_W}' y='{GROUND-(r+1)*BR_H}' width='{BR_W-2}' height='{BR_H-2}' rx='3' fill='{GOLD}' stroke='{INK}' stroke-width='3' opacity='0'/>")
    top = GROUND - 12 * BR_H
    svg.append(f"<g id='roof' fill='none' stroke='{INK}' stroke-width='12' stroke-linejoin='round' opacity='0'>"
               f"<path id='roofp' d='M{STASH_X0-16} {top} L{STASH_X0+8*BR_W/2} {top-110} L{STASH_X0+8*BR_W+16} {top}Z' stroke-dasharray='700' stroke-dashoffset='700'/></g>"
               f"<rect id='win' x='{STASH_X0+70}' y='{top+40}' width='36' height='46' fill='#fff6c9' stroke='{INK}' stroke-width='4' opacity='0'/>")
    svg.append(fig(LX, 'pl', BLUE) + fig(RX, 'pr', GREEN))

    # stat panels per year + month progress bars + captions
    for y in range(8):
        paid = PAY * 12 * y
        svg.append(text(290, 1390, fm(TEXT['paid'], v=money(paid)), 54, RED, f'sl sl{y}', op=0) + text(290, 1470, fm(TEXT['car'], v=TEXT['car_values'][y]), 40, '#6f695a', f'sl sl{y}', op=0))
        svg.append(text(800, 1390, fm(TEXT['saved'], v=money(paid)), 54, DGOLD, f'sr sr{y}', op=0) + text(800, 1470, TEXT['before'], 36, '#6f695a', f'sr sr{y}', op=0))
        svg.append(text(540, 120, fm(TEXT['year'], n=y + 1), 76, INK, f'yr yr{y}', op=0) + text(540, 720, f'{y+1}', 420, INK, f'bgn bgn{y}', op=0))
    total = money(PAY * 96)
    svg.append(text(290, 1390, fm(TEXT['paid'], v=total), 54, RED, 'sl slend', op=0) + text(290, 1470, fm(TEXT['car'], v=TEXT['car_values'][-1]), 40, GREY, 'sl slend', op=0))
    svg.append(text(800, 1390, fm(TEXT['saved'], v=total), 54, DGOLD, 'sr srend', op=0) + text(800, 1470, TEXT['end_save'], 36, GREY, 'sr srend', op=0))
    svg.append(f"<rect x='80' y='1540' width='920' height='10' fill='#e6d6a8'/><rect id='prog' x='80' y='1540' width='920' height='10' fill='{GOLD}' style='transform-origin:80px 0;transform:scaleX(0)'/>")
    caps = [((T0 + MONTHS * DT + .2) if c[0] < 0 else c[0], fm(c[1])) for c in TEXT['caps']]
    for i, (t, s) in enumerate(caps):
        svg.append(text(540, 1680, s, 46, INK, f'cap cap{i}', op=0))
    svg.append(text(540, 1840, TEXT['note'], 28, '#6f695a'))

    # ---------- timeline ----------
    add(f"gsap.set('.cone',{{transformOrigin:'50% 0'}});")
    add(f"tl.fromTo('.sky',{{x:0}},{{x:-720,duration:40,ease:'none',repeat:{int(DURATION/40)+1}}},0);")
    add(f"tl.to('.cone',{{opacity:.36,duration:1.3,yoyo:true,repeat:{int(DURATION/1.3)},ease:'sine.inOut'}},0);")
    add(f"tl.fromTo('#prog',{{scaleX:0}},{{scaleX:1,duration:{MONTHS*DT},ease:'none'}},{T0});")
    add(f"tl.fromTo('#rust',{{opacity:0}},{{opacity:.85,duration:{MONTHS*DT},ease:'none'}},{T0});")
    add(f"tl.fromTo('#car',{{y:0}},{{y:6,duration:.8,yoyo:true,repeat:{int(DURATION/.8)},ease:'sine.inOut'}},0);")
    for n in ('pl', 'pr'):  # idle breathing keeps people alive between throws
        add(f"tl.to('.{n}-b',{{y:-7,duration:.45,yoyo:true,repeat:{int(DURATION/.45)},ease:'sine.inOut'}},{0 if n=='pl' else .2});")
    add("gsap.set('.pl-arm,.pr-arm',{transformOrigin:'0% 0%'});gsap.set('.pl-off,.pr-off',{transformOrigin:'100% 0%'});")
    for n, ph in (('pl', 0), ('pr', .3)):   # the free arm swings against the body between throws
        add(f"tl.fromTo('.{n}-off',{{rotation:-10}},{{rotation:12,duration:.6,yoyo:true,repeat:{int(DURATION/.6)},ease:'sine.inOut'}},{ph});")
    # camera: slow push-in + gentle drift
    add(f"tl.fromTo('.stage',{{scale:1,x:0}},{{scale:1.03,x:-6,duration:{DURATION},ease:'none',transformOrigin:'50% 55%'}},0);")

    ox, oy = 66, -250 - GROUND  # hand offset relative to person (arm tip), in world coords add person x
    for m in range(MONTHS):
        t = T0 + m * DT
        c, r = m // 12, m % 12
        for who, px, off in (('pl', LX, 0.0), ('pr', RX, 0.29)):
            tt = t + off
            add(f"tl.fromTo('.{who}-arm',{{rotation:-8}},{{rotation:-62,duration:.12,ease:'power2.out'}},{tt:.3f}).to('.{who}-arm',{{rotation:-8,duration:.22,ease:'power2.in'}},{tt+.12:.3f});")
            sx, sy = px + 100, GROUND - 440
            tx = BANK_X if who == 'pl' else STASH_X0 + c * BR_W + BR_W / 2
            ty = (GROUND - 260) if who == 'pl' else GROUND - (r + 1) * BR_H - 8
            apex = sy - rnd.randint(170, 300)
            cid = f"c{who}{m}"
            svg.append(f"<circle id='{cid}' cx='0' cy='0' r='17' fill='{GOLD}' stroke='{INK}' stroke-width='4' opacity='0'/>")
            add(f"tl.set('#{cid}',{{x:{sx},y:{sy},opacity:1,scale:1}},{tt+.1:.3f})"
                f".to('#{cid}',{{x:{tx:.0f},duration:.5,ease:'none'}},{tt+.1:.3f})"
                f".to('#{cid}',{{y:{apex},duration:.22,ease:'power2.out'}},{tt+.1:.3f})"
                f".to('#{cid}',{{y:{ty:.0f},duration:.28,ease:'power2.in'}},{tt+.32:.3f})"
                f".to('#{cid}',{{opacity:0,scale:.2,duration:.1}},{tt+.6:.3f});")
            land.append(tt + .6)
            lab = f"fl{who}{m}"
            fx = LX + 60 if who == 'pl' else RX + 60
            col = RED if who == 'pl' else GREEN
            svg.append(text(0, 0, ('-' if who == 'pl' else '+') + money(PAY), 40, col, f'fl {lab}', op=0))
            add(f"tl.set('.{lab}',{{x:{fx},y:{GROUND-640},opacity:1}},{tt+.55:.3f}).to('.{lab}',{{y:{GROUND-740},opacity:0,duration:.5,ease:'power1.out'}},{tt+.55:.3f});")
            if who == 'pr':
                add(f"tl.fromTo('#br{m}',{{opacity:0,scale:.4,transformOrigin:'50% 100%'}},{{opacity:1,scale:1,duration:.18,ease:'back.out(3)'}},{tt+.55:.3f});")
            else:
                add(f"tl.to('#bankfill',{{attr:{{height:{(m+1)/MONTHS*235:.1f},y:{GROUND-(m+1)/MONTHS*235:.1f}}},duration:.2,ease:'power2.out'}},{tt+.55:.3f});"
                    f"tl.fromTo('#bank',{{scale:1,transformOrigin:'{BANK_X}px {GROUND}px'}},{{scale:1.05,duration:.08,yoyo:true,repeat:1}},{tt+.55:.3f});")
        if r == 0:
            y = c
            add(f"tl.set('.sl{y},.sr{y},.yr{y}',{{opacity:1}},{t:.3f}).set('.bgn{y}',{{opacity:.1}},{t:.3f});")
            if y:
                add(f"tl.set('.sl{y-1},.sr{y-1},.yr{y-1},.bgn{y-1}',{{opacity:0}},{t:.3f});")
            add(f"tl.fromTo('.yr{y}',{{scale:1.5,transformOrigin:'540px 100px'}},{{scale:1,duration:.3,ease:'back.out(2)'}},{t:.3f});")
    end = T0 + MONTHS * DT
    for i, (t, s) in enumerate(caps):
        nxt = caps[i + 1][0] if i + 1 < len(caps) else DURATION
        add(f"tl.fromTo('.cap{i}',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.28,ease:'power3.out'}},{t:.3f}).set('.cap{i}',{{opacity:0}},{nxt-.02:.3f});")
    add(f"tl.set('.sl7,.sr7',{{opacity:0}},{end:.3f}).set('.slend,.srend',{{opacity:1}},{end:.3f});")
    add(f"tl.set('#roof',{{opacity:1}},{end:.3f}).to('#roofp',{{strokeDashoffset:0,duration:.8,ease:'power2.out'}},{end:.3f});")
    add(f"tl.fromTo('#win',{{opacity:0}},{{opacity:1,duration:.3}},{end+.8:.3f});tl.to('#win',{{opacity:.55,duration:.4,yoyo:true,repeat:6}},{end+1.1:.3f});")
    add(f"tl.to('.stage',{{scale:1.04,duration:3,ease:'power1.inOut'}},{end:.3f});")
    add(f"tl.to('.pr-off',{{rotation:107,duration:.35,ease:'back.out(2)'}},{end+.2:.3f});tl.to('.pr-b',{{y:-30,duration:.3,yoyo:true,repeat:5,ease:'power2.out'}},{end+.2:.3f});")
    add(f"tl.to('.pl-b',{{y:8,duration:.6}},{end+.2:.3f});tl.to('.pl-mouth',{{attr:{{d:'M-14 -352 Q0 -366 14 -352'}},duration:.3}},{end+.2:.3f});tl.to('.pr-mouth',{{attr:{{d:'M-18 -364 Q0 -340 18 -364'}},duration:.3}},{end+.2:.3f});")
    # director's pass: a hook over the first seconds, and a verdict tag over each head at the end
    svg.append("<g id='hook' opacity='0'><rect x='110' y='360' width='860' height='230' rx='40' fill='#fffaf0' stroke='#2b2a28' stroke-width='8'/>"
               + text(540, 450, fm(TEXT['hook'][0]), min(60, int(800 / (len(fm(TEXT['hook'][0])) * .62))), INK) + text(540, 545, fm(TEXT['hook'][1]), min(66, int(800 / (len(fm(TEXT['hook'][1])) * .62))), RED) + "</g>")
    add("tl.set('#hook',{opacity:1},0.05).fromTo('#hook',{scale:.6,transformOrigin:'540px 475px'},{scale:1,duration:.35,ease:'back.out(2.5)'},0.05);"
        "tl.to('#hook',{scale:1.04,duration:.5,yoyo:true,repeat:2,ease:'sine.inOut',transformOrigin:'540px 475px'},.5);"
        "tl.to('#hook',{opacity:0,y:-60,duration:.3},2.6);")
    for who, px, col, msg in (('l', LX - 60, RED, fm(TEXT['verdict'][0])), ('r', RX + 60, GREEN, fm(TEXT['verdict'][1]))):
        svg.append(f"<g id='vd{who}' opacity='0'><rect x='{px-165}' y='350' width='330' height='74' rx='20' fill='#fffaf0' stroke='{col}' stroke-width='7'/>" + text(px, 398, msg, min(29, int(300 / (len(msg) * .62))), col) + "</g>")
        add(f"tl.set('#vd{who}',{{opacity:1}},{end+.7:.3f}).fromTo('#vd{who}',{{scale:.3,transformOrigin:'{px}px 387px'}},{{scale:1,duration:.4,ease:'back.out(3)'}},{end+.7:.3f});")
    # ending coin shower on the right keeps the last seconds moving
    for k in range(10):
        t = end + .3 + k * .33
        cid = f"sh{k}"
        svg.append(f"<circle id='{cid}' r='14' fill='{GOLD}' opacity='0'/>")
        x = rnd.randint(STASH_X0 - 20, STASH_X0 + 200)
        add(f"tl.set('#{cid}',{{x:{x},y:230,opacity:1}},{t:.3f}).to('#{cid}',{{y:{GROUND-260},duration:.9,ease:'power2.in'}},{t:.3f}).to('#{cid}',{{opacity:0,duration:.1}},{t+.9:.3f});")

    css = (f"html,body{{margin:0;background:{BG};overflow:hidden}}svg{{display:block}}.fl{{pointer-events:none}}")
    doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>{css}</style><body>"
           f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><g class='stage'>{''.join(svg)}</g></svg>"
           f"<script>const tl=gsap.timeline({{paused:true}});{''.join(js)}window.__timelines={{trending:tl}};</script></body></html>")
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': DURATION, 'width': W, 'height': H, 'events': len(land)}))
    audio(out / 'sfx.wav', land, voice)
    return {'out': str(out), 'duration': DURATION, 'coin_events': len(land)}


def audio(path, land, voice=None, sr=44100):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import audio_bed
    n = int(DURATION * sr)
    sig = audio_bed.bed(DURATION, sr, 'warm', .09)[:n].copy()
    if voice:
        with wave.open(str(voice), 'rb') as w:
            assert w.getframerate() == sr, 'voice wav must be 44.1 kHz (scripts/trending/voice_en.py)'
            v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
        vv = np.zeros(n, np.float32); vv[:min(len(v), n)] = v[:n]
        sig = audio_bed.duck(sig, vv, sr, .6) + vv
    for i, t in enumerate(land):
        k = np.arange(int(.16 * sr)); f = 1900 if i % 2 else 1500
        tick = 0.24 * np.sin(2 * np.pi * f * k / sr) * np.exp(-k / (.035 * sr))
        a = int(t * sr)
        sig[a:a + len(k)] += tick[:max(0, min(len(k), n - a))]
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sig, -1, 1) * 32000).astype('<i2').tobytes())


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--gsap', required=True)
    ap.add_argument('--voice-wav', help='narration wav (44.1 kHz) from voice_en.py or the vi voice tool')
    ap.add_argument('--spec', help='JSON spec: monthly, currency, text overrides')
    a = ap.parse_args(); print(json.dumps(build(a.out, a.gsap, a.voice_wav, json.loads(Path(a.spec).read_text(encoding='utf-8')) if a.spec else None)))
