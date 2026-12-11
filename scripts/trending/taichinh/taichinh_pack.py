"""News-hook finance explainer (style study: cream infographic cards + illustrated "b-roll" scenes with big
colour headlines and a lower-third banner, pastel specks, pill buttons). Original artwork and script; no
footage, no real news brands.

    python3 scripts/trending/taichinh/taichinh_pack.py --script SCRIPT.json --timing voice/timing.json \
        --voice-wav voice/narration.wav --out OUT --gsap gsap.min.js
Render: scripts/trending/examples/inflation/render.py --site OUT --audio OUT/mix.wav --out OUT/v.mp4
"""
import argparse, json, math, random, shutil, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bee'))
import bee_pack as B

W, H = 1080, 1920
CREAM, INK, ORANGE, GREEN, YELLOW, BLUE, RED, GREY, CARD = '#fdf1dc', '#1b1b1b', '#f0642a', '#17c964', '#ffd23f', '#3b82c4', '#e0392d', '#8a8473', '#fffaf0'
FONT = "font-family='Inter,Arial,sans-serif' font-weight='800'"
CX = 540


def logo(x, y, r, brand=None):
    return (f"<circle cx='{x}' cy='{y}' r='{r}' fill='{ORANGE}' stroke='{INK}' stroke-width='{max(3, r//14)}'/>"
            + ''.join(f"<rect x='{x - r*.5 + k*r*.36:.0f}' y='{y + r*.35 - h*r:.0f}' width='{r*.26:.0f}' height='{h*r:.0f}' rx='3' fill='{CARD}'/>" for k, h in enumerate((.35, .6, .9))))


def wrap2(text, n=30):
    w, l1 = text.split(), ''
    while w and len(l1) + len(w[0]) + 1 <= n:
        l1 += (' ' if l1 else '') + w.pop(0)
    return l1, ' '.join(w)


def lower_third(s, b, brand, t0):
    l1, l2 = wrap2(b['banner'])
    g = s.raw(f"<rect x='60' y='1400' width='960' height='190' rx='16' fill='#0e0e0e' fill-opacity='.9'/><rect x='60' y='1400' width='10' height='190' fill='{YELLOW}'/>"
              + logo(150, 1495, 62) +
              f"<text x='260' y='1458' font-size='34' fill='{YELLOW}' {FONT}>{b['tag']}  ❯❯❯</text>"
              f"<text x='260' y='1520' font-size='38' fill='#fff' {FONT}>{l1}</text>"
              f"<text x='260' y='1566' font-size='38' fill='#fff' {FONT}>{l2}</text>"
              f"<text x='540' y='1620' text-anchor='middle' font-size='24' fill='#aaa' {FONT}>{brand} · SỐ LIỆU GIẢ ĐỊNH</text>")
    s.tl(f"tl.set('#{g}',{{opacity:1}},{t0+.3:.3f}).fromTo('#{g}',{{x:-1100}},{{x:0,duration:.45,ease:'power3.out'}},{t0+.3:.3f});")
    s.hits.append(t0 + .5)
    return g


def scene_broll_number(s, b, t0, t1, brand):
    bg = s.raw(f"<defs><linearGradient id='gp' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0b2530'/><stop offset='1' stop-color='#1f5560'/></linearGradient></defs>"
               f"<rect width='{W}' height='{H}' fill='url(#gp)'/>"
               + ''.join(f"<rect x='{80+k*190}' y='-200' width='6' height='700' fill='#ffffff' opacity='.07' class='streak'/>" for k in range(6)))
    s.tl(f"tl.set('#{bg}',{{opacity:1}},{t0-.05:.3f});tl.fromTo('#{bg} .streak',{{y:0}},{{y:900,duration:1.6,ease:'none',repeat:{int((t1-t0)/1.6)+1},stagger:.2}},{t0:.3f});")
    pump = s.raw(f"<rect x='300' y='640' width='480' height='760' rx='40' fill='#2a7f8a' stroke='#fff' stroke-width='6'/><rect x='350' y='700' width='380' height='170' rx='16' fill='#06141a' stroke='#fff' stroke-width='4'/>"
                 f"<text x='540' y='790' text-anchor='middle' font-size='54' fill='{GREEN}' {FONT}>E5 · 20.150đ</text><text x='540' y='845' text-anchor='middle' font-size='34' fill='#9bd' {FONT}>XĂNG / LÍT</text>"
                 f"<rect x='350' y='920' width='380' height='60' rx='12' fill='#134' stroke='#fff' stroke-width='3'/><rect x='350' y='1010' width='380' height='360' rx='16' fill='#1c5f69'/>"
                 f"<path d='M780 760 C900 760 920 900 900 1040' stroke='#111' stroke-width='22' fill='none' stroke-linecap='round'/><path d='M880 1030 h56 l-8 120 h-40Z' fill='{ORANGE}' stroke='#fff' stroke-width='5'/>")
    s.pop(pump, t0 + .1, .4, .8)
    s.bob(pump, 8, .8, t0 + .5, t1)
    for k in range(5):  # drops from the nozzle
        d = s.raw(f"<path d='M0 -18 Q14 6 0 16 Q-14 6 0 -18Z' fill='{YELLOW}'/>")
        s.tl(f"tl.set('#{d}',{{x:908,y:1160,opacity:1}},{t0+.4+k*.33:.3f}).to('#{d}',{{y:1330,duration:.5,ease:'power2.in'}},{t0+.4+k*.33:.3f}).set('#{d}',{{opacity:0}},{t0+.9+k*.33:.3f});")
    k1 = s.text(CX, 330, b['kicker'], 64, '#fff'); s.pop(k1, t0 + .15, .3, .8, hit=False)
    big = s.text(CX, 590, b['big'], 260, GREEN); s.slam(big, t0 + .35)
    s.tl(f"tl.to('#{big}',{{scale:1.06,transformOrigin:'50% 50%',duration:.5,yoyo:true,repeat:{int((t1-t0)/.5)},ease:'sine.inOut'}},{t0+.7:.3f});")
    lower_third(s, b, brand, t0)
    return [bg, pump, k1, big]


def scene_broll_pho(s, b, t0, t1, brand):
    bg = s.raw(f"<defs><linearGradient id='gb' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2b160c'/><stop offset='1' stop-color='#6b3a1d'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#gb)'/>")
    s.tl(f"tl.set('#{bg}',{{opacity:1}},{t0-.05:.3f});")
    bowl = s.raw(f"<path d='M260 900 Q540 1290 820 900Z' fill='{CARD}' stroke='#fff' stroke-width='7'/><ellipse cx='540' cy='900' rx='280' ry='62' fill='#d9892b' stroke='#fff' stroke-width='7'/>"
                 + ''.join(f"<path d='M{330+k*52} 900 q16 -26 32 0 t32 0' stroke='#fff3cf' stroke-width='8' fill='none' stroke-linecap='round'/>" for k in range(7))
                 + ''.join(f"<ellipse cx='{x}' cy='{y}' rx='46' ry='16' fill='#c75b57' stroke='#6b1f1f' stroke-width='4'/>" for x, y in ((430, 880), (560, 905), (650, 872)))
                 + ''.join(f"<circle cx='{x}' cy='{y}' r='9' fill='{GREEN}'/>" for x, y in ((380, 930), (500, 868), (600, 930), (700, 900), (470, 925)))
                 + "<path d='M640 760 L880 640 M670 780 L910 664' stroke='#e9c36a' stroke-width='12' stroke-linecap='round'/>")
    s.pop(bowl, t0 + .1, .4, .8)
    s.bob(bowl, 8, .9, t0 + .5, t1)
    for k in range(3):   # steam keeps the frame moving
        st = s.raw(f"<path d='M{400+k*140} 840 q-30 -50 0 -100 t0 -100' stroke='#fff' stroke-width='12' fill='none' stroke-linecap='round' opacity='.55'/>")
        s.tl(f"tl.set('#{st}',{{opacity:.8}},{t0+.2:.3f}).fromTo('#{st}',{{y:0,opacity:.7}},{{y:-60,opacity:.05,duration:1.1,repeat:{int((t1-t0)/1.1)+1},ease:'power1.out'}},{t0+.2+k*.35:.3f});")
    k1 = s.text(CX, 330, b['kicker'], 70, '#fff'); s.pop(k1, t0 + .15, .3, .8, hit=False)
    big = s.text(CX, 520, b['big'], 96, '#ff7a45'); s.slam(big, t0 + .5)
    lower_third(s, b, brand, t0)
    return [bg, bowl, k1, big]


def scene_broll_coins(s, b, t0, t1, brand):
    """Dark b-roll: a stack of coins that grows (or, with alt, shrinks in purchasing power) under a huge headline."""
    alt = b.get('alt')
    bg = s.raw(f"<defs><linearGradient id='gc{int(alt or 0)}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{'#2a0f14' if alt else '#0b2530'}'/><stop offset='1' stop-color='{'#5a1f26' if alt else '#1f5560'}'/></linearGradient></defs>"
               f"<rect width='{W}' height='{H}' fill='url(#gc{int(alt or 0)})'/>"
               + ''.join(f"<circle cx='{110+k*170}' cy='-120' r='{6+k%3*3}' fill='#fff' opacity='.12' class='dust'/>" for k in range(7)))
    s.tl(f"tl.set('#{bg}',{{opacity:1}},{t0-.05:.3f});tl.fromTo('#{bg} .dust',{{y:0}},{{y:1700,duration:2.2,ease:'none',repeat:{int((t1-t0)/2.2)+1},stagger:.3}},{t0:.3f});")
    n = 9
    for k in range(n):
        y = 1330 - k * 62
        c = s.raw(f"<ellipse cx='540' cy='{y}' rx='250' ry='52' fill='{YELLOW if not alt else '#c9a15a'}' stroke='#fff' stroke-width='6'/><rect x='290' y='{y}' width='500' height='34' fill='{YELLOW if not alt else '#c9a15a'}' stroke='#fff' stroke-width='6'/>")
        tt = t0 + .2 + k * .12
        s.tl(f"tl.set('#{c}',{{opacity:1}},{tt:.3f}).fromTo('#{c}',{{y:-500}},{{y:0,duration:.3,ease:'bounce.out'}},{tt:.3f});")
        s.hits.append(tt + .2)
        if alt:   # the same stack, but each coin buys less: dim from the top
            s.tl(f"tl.to('#{c}',{{opacity:{.25 + .08 * (n - k) / n:.2f},duration:.4}},{t0 + (t1 - t0) * .5 + k * .08:.3f});")
        s.bob(c, 6 + k, .7 + k * .05, t0 + 1.4, t1)
    k1 = s.text(CX, 330, b['kicker'], 64, '#fff'); s.pop(k1, t0 + .15, .3, .8, hit=False)
    big = s.text(CX, 600, b['big'], 230, '#ff5b57' if alt else GREEN); s.slam(big, t0 + .35)
    s.tl(f"tl.to('#{big}',{{scale:1.06,transformOrigin:'50% 50%',duration:.5,yoyo:true,repeat:{int((t1-t0)/.5)},ease:'sine.inOut'}},{t0+.7:.3f});")
    lower_third(s, b, brand, t0)
    return [bg, k1, big]


def top_logo(s, t0, t1):
    g = s.raw(logo(62, 66, 30))
    s.tl(f"tl.set('#{g}',{{opacity:1}},{t0:.3f});")
    return g


def title(s, text, t0, y=300, size=62, col=INK):
    size = min(size, int(940 / (len(text) * .56)))
    i = s.text(CX, y, text, size, col)
    s.pop(i, t0 + .1, .3, .8, hit=False)
    return i


def scene_donut(s, b, t0, t1, brand):
    d = t1 - t0
    title(s, b['title'], t0)
    cx, cy, r, sw = CX, 760, 230, 120
    C = 2 * math.pi * r
    s.add(f"<g id='donutwrap' opacity='0'><circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#eadfc6' stroke-width='{sw}'/></g>")
    s.tl(f"tl.set('#donutwrap',{{opacity:1}},{t0+.1:.3f});")
    acc, n = 0.0, len(b['parts'])
    for k, (name, pct, col) in enumerate(b['parts']):
        ln = C * pct / 100
        seg = f"seg{k}"
        s.add(f"<circle id='{seg}' cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{col}' stroke-width='{sw}' stroke-dasharray='0 {C:.1f}' stroke-dashoffset='{-acc:.1f}' transform='rotate(-90 {cx} {cy})' opacity='0'/>")
        t = t0 + .5 + k * (d * .65) / n
        s.tl(f"tl.set('#{seg}',{{opacity:1}},{t:.3f}).to('#{seg}',{{attr:{{'stroke-dasharray':'{ln:.1f} {C-ln:.1f}'}},duration:.5,ease:'power2.out'}},{t:.3f});")
        s.hits.append(t + .3)
        a = (acc + ln / 2) / C * 2 * math.pi - math.pi / 2
        lab = s.text(cx + math.cos(a) * r, cy + math.sin(a) * r + 20, f"{pct}%", 56, '#fff' if col != YELLOW else INK)
        s.pop(lab, t + .3, .25, .5, hit=False)
        y = 1130 + k * 92
        row = s.raw(f"<rect x='150' y='{y-44}' width='56' height='56' rx='12' fill='{col}' stroke='{INK}' stroke-width='4'/><text x='236' y='{y}' font-size='50' fill='{INK}' {FONT}>{name}</text>")
        s.pop(row, t + .2, .25, .6, hit=False)
        acc += ln
        s.tl(f"tl.to('#{seg}',{{attr:{{'stroke-width':{sw+26}}},duration:.45,yoyo:true,repeat:{int((t1-t-.9)/.45)},ease:'sine.inOut'}},{t+.9:.3f});")
        s.bob(row, 12, .5, t + .9, t1)
    c = s.text(cx, cy + 22, b['center'], 62, INK); s.pop(c, t0 + .3)
    return []


def scene_formula(s, b, t0, t1, brand):
    d = t1 - t0
    title(s, b['title'], t0, 300, 58, ORANGE)
    bf = s.raw(f"<rect x='70' y='480' width='400' height='300' rx='28' fill='{CARD}' stroke='{INK}' stroke-width='6' stroke-dasharray='18 12'/><text x='270' y='560' text-anchor='middle' font-size='44' fill='{GREY}' {FONT}>trước</text><text x='270' y='680' text-anchor='middle' font-size='74' fill='{INK}' {FONT}>{b['before']}</text>")
    af = s.raw(f"<rect x='610' y='480' width='400' height='300' rx='28' fill='{CARD}' stroke='{INK}' stroke-width='6' stroke-dasharray='18 12'/><text x='810' y='560' text-anchor='middle' font-size='44' fill='{GREY}' {FONT}>bây giờ</text><text x='810' y='680' text-anchor='middle' font-size='74' fill='{GREEN}' {FONT}>{b['after']}</text>")
    ar = s.path("M490 630 H590 M560 590 L600 630 L560 670", INK, 12)
    s.pop(bf, t0 + .3); s.draw(ar, t0 + d * .3, .4); s.pop(af, t0 + d * .38)
    s.bob(bf, 8, .8, t0 + .6, t1); s.bob(af, 8, .8, t0 + d * .45, t1)
    mk = s.raw(f"<rect x='80' y='930' width='920' height='130' rx='20' fill='{YELLOW}'/>")
    s.tl(f"tl.set('#{mk}',{{opacity:.95}},{t0+d*.5:.3f}).fromTo('#{mk}',{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1,duration:.5}},{t0+d*.5:.3f});")
    f = s.text(CX, 1025, b['formula'], 76, INK); s.pop(f, t0 + d * .5)
    r = s.text(CX, 1250, b['result'], 170, RED); s.slam(r, t0 + d * .72)
    s.tl(f"tl.to('#{r}',{{scale:1.05,transformOrigin:'50% 50%',duration:.5,yoyo:true,repeat:{int((t1-t0)/.5)},ease:'sine.inOut'}},{t0+d*.8:.3f});")
    return []


def scene_debate(s, b, t0, t1, brand):
    d = t1 - t0
    t = s.text(CX, 380, b['title'], 150, ORANGE); s.slam(t, t0 + .2)
    for k, (key, col, y) in enumerate(((b['left'], BLUE, 560), (b['right'], GREEN, 1020))):
        chip = s.raw(f"<rect x='{CX-230}' y='{y}' width='460' height='100' rx='50' fill='{col}' stroke='{INK}' stroke-width='5'/><text x='{CX}' y='{y+68}' text-anchor='middle' font-size='54' fill='#fff' {FONT}>{key[0]}</text>")
        card = s.raw(f"<rect x='110' y='{y+130}' width='860' height='210' rx='30' fill='{CARD}' stroke='{INK}' stroke-width='6'/><text x='{CX}' y='{y+250}' text-anchor='middle' font-size='56' fill='{INK}' {FONT}>{key[1]}</text>")
        tt = t0 + d * (.3 + .32 * k)
        s.pop(chip, tt, .28); s.pop(card, tt + .25, .3, .8)
        s.bob(card, 7, .8, tt + .6, t1)
    vs = s.raw(f"<circle cx='{CX}' cy='900' r='58' fill='{YELLOW}' stroke='{INK}' stroke-width='6'/><text x='{CX}' y='922' text-anchor='middle' font-size='58' fill='{INK}' {FONT}>VS</text>")
    s.pop(vs, t0 + d * .62)
    return []


def scene_tips(s, b, t0, t1, brand):
    d = t1 - t0
    title(s, b['title'], t0, 300, 64)
    for k, (num, head, sub) in enumerate(b['items']):
        y = 480 + k * 330
        card = s.raw(f"<rect x='70' y='{y}' width='940' height='290' rx='36' fill='{CARD}' stroke='{BLUE}' stroke-width='7'/><circle cx='150' cy='{y+75}' r='46' fill='{ORANGE}' stroke='{INK}' stroke-width='5'/>"
                     f"<text x='150' y='{y+94}' text-anchor='middle' font-size='60' fill='#fff' {FONT}>{num}</text>"
                     f"<text x='235' y='{y+110}' font-size='54' fill='{INK}' {FONT}>{head}</text><text x='235' y='{y+190}' font-size='42' fill='{GREY}' font-weight='600' font-family='Inter,Arial,sans-serif'>{sub}</text>")
        tt = t0 + d * (.07 + .26 * k)
        s.tl(f"tl.set('#{card}',{{opacity:1}},{tt:.3f}).fromTo('#{card}',{{x:1100}},{{x:0,duration:.4,ease:'power3.out'}},{tt:.3f});")
        s.hits.append(tt + .3)
        s.bob(card, 16, .55, tt + .5, t1)
    return []


def scene_outro(s, b, t0, t1, brand):
    d = t1 - t0
    lg = s.raw(logo(CX, 640, 190)); s.pop(lg, t0 + .15, .4, .5)
    s.bob(lg, 26, .55, t0 + .6, t1)
    s.tl(f"tl.to('#{lg}',{{rotation:6,transformOrigin:'50% 50%',duration:.5,yoyo:true,repeat:{int((t1-t0)/.5)},ease:'sine.inOut'}},{t0+.6:.3f});")
    h = s.text(CX, 1000, f"{b['title']} <tspan fill='{ORANGE}'>{brand}</tspan>", 64, INK); s.pop(h, t0 + .5, .3, .8, hit=False)
    if b.get('sub'):
        h2 = s.text(CX, 1070, b['sub'], 42, GREY, weight=600); s.pop(h2, t0 + .7, .3, .8, hit=False)
    btn = s.raw(f"<rect x='260' y='1120' width='560' height='130' rx='65' fill='{RED}' stroke='{INK}' stroke-width='6'/><text x='{CX}' y='1205' text-anchor='middle' font-size='62' fill='#fff' {FONT}>{b['cta']}</text>")
    s.pop(btn, t0 + d * .45, .3, .5)
    s.bob(btn, 18, .4, t0 + d * .6, t1)
    ft = s.text(CX, 1560, b['foot'], 30, GREY, weight=600); s.pop(ft, t0 + d * .6, .3, .9, hit=False)
    return []


SC = {'broll_coins': scene_broll_coins, 'broll_number': scene_broll_number, 'broll_pho': scene_broll_pho, 'donut': scene_donut, 'formula': scene_formula,
      'debate': scene_debate, 'tips': scene_tips, 'outro': scene_outro}


def build(script, timing, voice_wav, out, gsap):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(gsap, out / 'gsap.min.js')
    s = B.S()
    brand = script.get('brand', 'Kênh tài chính')
    DUR = timing['duration'] + .6
    rnd = random.Random(8)
    s.add(f"<rect width='{W}' height='{H}' fill='{CREAM}'/>")
    cols = ('#f7c6a8', '#c6e7cf', '#cfe0f5', '#f9e29b', '#e8cdf0')
    for k in range(26):   # pastel specks like the reference, drifting upward and pulsing
        s.add(f"<circle class='sp' cx='{rnd.randint(0, W)}' cy='{rnd.randint(0, H)}' r='{rnd.choice((10, 14, 20, 26))}' fill='{rnd.choice(cols)}' opacity='.55'/>")
    s.tl(f"tl.fromTo('.sp',{{y:0,scale:1,transformOrigin:'50% 50%'}},{{y:-70,scale:1.25,duration:2.6,yoyo:true,repeat:{int(DUR/2.6)+1},ease:'sine.inOut',stagger:.11}},0);")
    s.add("<g class='stage'>")
    beats = script['beats']
    for i, (b, ln) in enumerate(zip(beats, timing['lines'])):
        t0 = ln['start']
        t1 = ln['end'] if i + 1 < len(beats) else DUR
        nxt = timing['lines'][i + 1]['start'] if i + 1 < len(beats) else DUR
        s.add(f"<g id='sc{i}' opacity='0'>")
        if b['scene'] not in ('broll_number', 'broll_pho', 'broll_coins'):
            lg = top_logo(s, t0, t1)
        SC[b['scene']](s, b, t0, t1, brand)
        s.add('</g>')
        s.tl(f"tl.set('#sc{i}',{{opacity:1}},{t0-.05:.3f}).set('#sc{i}',{{opacity:0}},{nxt-.03:.3f});")
        s.tl(f"tl.fromTo('#sc{i}',{{y:0,rotation:-.3,svgOrigin:'540 900'}},{{y:-8,rotation:.3,duration:1.1,yoyo:true,repeat:{int((nxt-t0)/1.1)+1},ease:'sine.inOut'}},{t0:.3f});")
    s.add("</g>")
    s.tl(f"tl.fromTo('.stage',{{scale:1,svgOrigin:'540 900'}},{{scale:1.03,duration:{DUR},ease:'none'}},0);")
    doc = (f"<!doctype html><html><meta charset='utf-8'><script src='gsap.min.js'></script><style>html,body{{margin:0;background:{CREAM};overflow:hidden}}svg{{display:block}}</style><body>"
           f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{''.join(s.svg)}</svg>"
           f"<script>const tl=gsap.timeline({{paused:true}});{''.join(s.js)}window.__timelines={{trending:tl}};</script></body></html>")
    (out / 'index.html').write_text(doc, encoding='utf-8')
    (out / 'proof.json').write_text(json.dumps({'duration': round(DUR, 2), 'width': W, 'height': H}))
    B.mix(out / 'mix.wav', voice_wav, s.hits, DUR)
    return {'out': str(out), 'duration': round(DUR, 2), 'sfx': len(s.hits)}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--script', type=Path, required=True); ap.add_argument('--timing', type=Path, required=True)
    ap.add_argument('--voice-wav', type=Path, required=True); ap.add_argument('--out', required=True); ap.add_argument('--gsap', required=True)
    a = ap.parse_args()
    print(json.dumps(build(json.loads(a.script.read_text(encoding='utf-8')), json.loads(a.timing.read_text()), a.voice_wav, a.out, a.gsap)))
