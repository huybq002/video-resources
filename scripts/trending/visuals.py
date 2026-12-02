"""Original code-drawn cutout assets. No reference-channel media is embedded."""
import html

INK = '#293a46'
EMOTIONS = ('neutral', 'curious', 'joy', 'worried', 'shock', 'sad', 'resolved')
POSES = ('rest', 'point', 'think', 'phone', 'open', 'call')
PALETTES = {
    'day': ('#eadfc9', '#b7a58b', '#b6d9df', '#6d8c88'),
    'night': ('#293550', '#41445d', '#14253f', '#667998'),
    'warm': ('#e6d5b8', '#b69677', '#dbab68', '#785843'),
}


def character(x, y, scale, color, emotion='neutral', pose='rest', view='front', held_prop=None, gaze='forward'):
    # Coordinates are local to the feet. Head is 39% of full standing height.
    gx,gy={'forward':(0,0),'right':(8,0),'left':(-8,0),'down':(0,9)}[gaze]
    eyes = f'<ellipse cx="{-42+gx}" cy="{-462+gy}" rx="9" ry="13"/><ellipse cx="{42+gx}" cy="{-462+gy}" rx="9" ry="13"/>'
    brows = {'neutral': 'M-62 -490H-24M24 -490H62',
             'curious': 'M-62 -500L-24 -493M24 -484L62 -489',
             'joy': 'M-62 -492Q-42 -510 -24 -492M24 -492Q42 -510 62 -492',
             'worried': 'M-62 -486L-24 -500M24 -500L62 -486',
             'shock': 'M-62 -510H-24M24 -510H62',
             'sad': 'M-62 -480L-24 -497M24 -497L62 -480',
             'resolved': 'M-62 -499L-24 -488M24 -488L62 -499'}[emotion]
    mouths = {'neutral': 'M-21 -407H21', 'curious': 'M-20 -407Q0 -415 20 -407',
              'joy': 'M-28 -416Q0 -378 28 -416Z', 'worried': 'M-25 -401Q0 -420 25 -401',
              'shock': 'M-15 -416Q-28 -380 0 -380Q28 -380 15 -416Z',
              'sad': 'M-23 -395Q0 -420 23 -395', 'resolved': 'M-23 -407Q0 -399 23 -410'}[emotion]
    # Hand prop is a child of the forearm group, so contact survives rotation.
    elbow, hand = {'rest': ((112, -235), (100, -157)), 'point': ((132, -320), (207, -345)),
                   'think': ((128, -281), (60, -389)), 'phone': ((139, -277), (143, -365)),
                   'open': ((132, -280), (194, -264)), 'call': ((139, -300), (112, -455))}[pose]
    ex, ey = elbow; hx, hy = hand
    prop = (f'<rect x="{hx-19}" y="{hy-52}" width="38" height="76" rx="7" fill="#253b50"/>'
            f'<rect x="{hx-13}" y="{hy-42}" width="26" height="49" rx="3" fill="#acd5dd"/>') if held_prop=='phone' or (held_prop is None and pose in ('phone','call')) else ''
    face = f'<g class="brows"><path d="{brows}" fill="none" stroke-width="6"/></g><g class="eyes" fill="{INK}" stroke="none">{eyes}</g><path d="M1 -451L-7 -428H5" fill="none" stroke="#b58c74" stroke-width="3"/><g class="mouth"><path d="{mouths}" fill="none" stroke-width="5"/></g>'
    if view == 'three-quarter':
        face = f'<g transform="translate(18 0) scale(.82 1)">{face}</g>'
    if view == 'back': face = ''
    hair = 'M-99 -467L-105 -536Q-82 -601 5 -591Q104 -582 105 -512L97 -466L69 -528L24 -516L-8 -547L-53 -521L-70 -534Z'
    if view == 'back': hair = 'M-99 -467L-105 -536Q-82 -601 5 -591Q104 -582 105 -512L99 -395Q0 -351 -99 -395Z'
    return f'''<g transform="translate({x} {y}) scale({scale})"><g class="actor" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <ellipse cy="5" rx="95" ry="17" fill="#101c2b" opacity=".2" stroke="none"/>
    <path d="M-44 -134L-49 -26M44 -134L49 -26" stroke="#e6bd9d" stroke-width="29"/>
    <path d="M-51 -29L-82 -15Q-86 1 -66 1H-24V-25ZM49 -29L80 -15Q84 1 64 1H24V-25Z" fill="#344957"/>
    <path d="M-73 -209H73L68 -120H12V-167H-12V-120H-68Z" fill="#596b78"/>
    <path d="M-63 -348Q0 -372 63 -348L78 -202H-78Z" fill="{color}"/>
    <path d="M-21 -358L0 -326L21 -358" fill="#edc5a5"/>
    <g class="arm-left"><path d="M-65 -329L-112 -250L-102 -178" fill="none" stroke="#edc5a5" stroke-width="26"/><circle cx="-102" cy="-173" r="17" fill="#edc5a5"/></g>
    <g class="head"><ellipse cy="-467" rx="103" ry="121" fill="#f2cfad"/><path d="{hair}" fill="#45404a"/>{face}</g>
    <g class="arm-right"><path d="M65 -329L{ex} {ey}" fill="none" stroke="#edc5a5" stroke-width="27"/><g class="forearm"><path d="M{ex} {ey}L{hx} {hy}" fill="none" stroke="#edc5a5" stroke-width="25"/>{prop}<circle cx="{hx}" cy="{hy}" r="15" fill="#edc5a5"/></g></g>
    </g></g>'''


def setting(kind, light, w, h, palette=None):
    wall, floor, sky, trim = PALETTES[light]
    if palette:wall,floor,sky,trim=(palette[k] for k in ('wall','floor','sky','trim'))
    horizon = h * (.70 if h > w else .71)
    # Sets are drawn afresh in the target canvas; the finished landscape is never cropped.
    b = f'<rect width="{w}" height="{h}" fill="{wall}"/><path d="M0 {horizon}H{w}V{h}H0Z" fill="{floor}"/>'
    for x in (.12, .46, .82):
        b += f'<path d="M{w*.5} {horizon}L{w*x} {h}" stroke="{trim}" opacity=".25" stroke-width="3"/>'
    if kind == 'street':
        for i in range(5):
            x=i*w/4-w*.08; top=h*(.21+(i%3)*.07)
            b += f'<rect x="{x}" y="{top}" width="{w*.23}" height="{horizon-top}" fill="{trim}" stroke="{INK}" stroke-width="4"/>'
            for j in range(3):
                b += f'<rect x="{x+w*.04}" y="{top+40+j*95}" width="{w*.065}" height="55" fill="{sky}"/>'
        b += f'<path d="M0 {h*.85}H{w}" stroke="#f0d6a1" stroke-width="9" stroke-dasharray="90 70"/>'
    else:
        wx, wy, ww, wh = w*.07, h*.12, w*.30, h*.34
        b += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{sky}" stroke="{trim}" stroke-width="14"/><path d="M{wx+ww/2} {wy}V{wy+wh}M{wx} {wy+wh/2}H{wx+ww}" stroke="{wall}" stroke-width="10"/>'
        b += f'<path d="M{wx} {wy+wh}L{wx+ww} {wy+wh}L{w*.72} {horizon}H{w*.23}Z" fill="#ffe5a7" opacity=".09"/>'
        # Shelf, individually colored books, wall clock and practical lamp establish scale.
        b += f'<path d="M{w*.57} {h*.33}H{w*.92}" stroke="{trim}" stroke-width="18"/>'
        for i, c in enumerate(('#769998','#b77c61','#d0a456','#8e8aaf','#7993ac')):
            b += f'<rect x="{w*(.60+i*.047)}" y="{h*.22-(i%2)*15}" width="{w*.035}" height="{h*.11+(i%2)*15}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
        b += f'<circle cx="{w*.80}" cy="{h*.47}" r="{min(w,h)*.065}" fill="#f4ead7" stroke="{trim}" stroke-width="7"/><path d="M{w*.80} {h*.42}V{h*.47}L{w*.83} {h*.49}" stroke="{INK}" stroke-width="5" fill="none"/>'
        if kind == 'lab':
            b += f'<rect x="{w*.09}" y="{h*.56}" width="{w*.34}" height="{h*.13}" rx="10" fill="#d8e4de" stroke="{trim}" stroke-width="7"/>'
            for i in range(3):
                cx=w*(.15+i*.10);cy=h*.60
                b += f'<path d="M{cx-12} {cy-40}V{cy}L{cx-38} {cy+45}Q{cx} {cy+63} {cx+38} {cy+45}L{cx+12} {cy}V{cy-40}Z" fill="#91bdc0" stroke="{INK}" stroke-width="4"/>'
        else:
            b += f'<path d="M{w*.08} {h*.66}H{w*.40}M{w*.11} {h*.66}V{h*.82}M{w*.37} {h*.66}V{h*.82}" stroke="{trim}" stroke-width="20"/>'
            b += f'<path d="M{w*.24} {h*.65}V{h*.51}L{w*.30} {h*.47}" fill="none" stroke="{INK}" stroke-width="10"/><path d="M{w*.26} {h*.44}L{w*.34} {h*.45}L{w*.33} {h*.51}H{w*.25}Z" fill="#d5a451"/>'
    if kind != 'street':
        # Foreground plant and skirting separate near, middle and far planes.
        px=w*.94; py=h*.77
        b += f'<path d="M0 {horizon}H{w}" stroke="{trim}" stroke-width="10"/>'
        b += f'<ellipse cx="{px}" cy="{py+95}" rx="{w*.055}" ry="13" fill="#142337" opacity=".18"/><path d="M{px-34} {py}H{px+34}L{px+24} {py+90}H{px-24}Z" fill="#a27159" stroke="{INK}" stroke-width="4"/><path d="M{px} {py}V{py-180}" stroke="#557466" stroke-width="8"/>'
        for side, yy in [(-1,py-60),(1,py-110),(-1,py-150)]:
            b += f'<path d="M{px} {yy}Q{px+side*100} {yy-80} {px+side*75} {yy-115}Q{px+side*8} {yy-100} {px} {yy}Z" fill="#6d927b" stroke="#527764" stroke-width="3"/>'
    return b


def insert(kind, w, h, labels):
    cx, cy = w*.5, h*.45
    if kind == 'phone':
        pw=min(w*.58,440);ph=min(h*.55,640)
        b=f'<rect x="{cx-pw/2}" y="{cy-ph/2}" width="{pw}" height="{ph}" rx="40" fill="#263c50" stroke="#152735" stroke-width="12"/><rect x="{cx-pw/2+20}" y="{cy-ph/2+35}" width="{pw-40}" height="{ph-80}" rx="18" fill="#e9e8d7"/>'
        for i in range(3):
            yy=cy-ph*.25+i*ph*.2
            b+=f'<g class="notice n{i}"><rect x="{cx-pw*.38}" y="{yy}" width="{pw*.76}" height="{ph*.14}" rx="14" fill="{("#d3ab65","#9dbeb8","#b6c7d7")[i]}"/>'
            if labels:b+=f'<text x="{cx}" y="{yy+ph*.09}" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="32" fill="{INK}">{html.escape(labels[i])}</text>'
            b+='</g>'
        return b
    # A causal chain with stable color variables; authored localized labels required.
    b='';vertical=h>w
    for i, label in enumerate(labels):
        x=cx if vertical else w*(.20+i*.30)
        y=h*(.23+i*.21) if vertical else cy
        b+=f'<g class="node n{i}"><rect x="{x-150}" y="{y-65}" width="300" height="130" rx="24" fill="{("#d3ab65","#89b6b5","#c2a4b8")[i]}" stroke="{INK}" stroke-width="5"/><text x="{x}" y="{y+16}" fill="{INK}" font-family="DejaVu Sans,sans-serif" text-anchor="middle" font-size="40">{html.escape(label)}</text></g>'
        if i<2:
            path=f'M{x} {y+78}v{h*.21-160}l-12 -16m12 16l12 -16' if vertical else f'M{x+163} {y}h{w*.30-326}l-16 -12m16 12l-16 12'
            b+=f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="7"/>'
    return b
