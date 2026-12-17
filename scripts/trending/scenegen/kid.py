"""'kid' figure: a round-headed cartoon person drawn like the MoneyChoices-style Shorts
(learned from frame analysis, see data/ref-moneychoices.md): thick dark outline, big head, white eyes with
pupil + highlight, pink cheeks, hoodie with pocket and drawstrings, dark trousers, white shoes, tapered
arms with round hands. Local origin = feet (0,0), y up is negative, about 270 units tall.
Each pose is one group (class ps ps-<name>) holding arms + brows + pupils + mouth, so the existing 'pose' anim just swaps groups.
Original drawing code: no pixels or shapes copied from any channel."""
SKIN_DEFAULT, SHOE = '#efb98c', '#f4f4f4'
SKINS = {'light': '#f6cfa8', 'tan': '#efb98c', 'brown': '#b9794c', 'deep': '#7a4a2e'}
HOODIES = {'green': ('#1faa59', '#16813f'), 'red': ('#e5483b', '#b1281f'), 'blue': ('#2f6fe0', '#1f4fa8'),
           'purple': ('#7a45c8', '#552f96'), 'yellow': ('#f2bf1b', '#c08f00'), 'teal': ('#17a2a2', '#0e7474'), 'navy': ('#2c3a78', '#1d2753')}
HAIR = {'spiky': 'M-44 -226 L-38 -262 L-24 -240 L-14 -270 L-2 -244 L10 -272 L20 -242 L34 -264 L40 -232 Q0 -214 -44 -226 Z',
        'flat': 'M-44 -216 L-40 -262 L0 -274 L40 -262 L44 -216 Q0 -240 -44 -216 Z',
        'bowl': 'M-46 -210 Q-50 -266 0 -266 Q50 -266 46 -210 Q30 -236 0 -232 Q-30 -236 -46 -210 Z'}
# pose -> (left hand, right hand, left elbow, right elbow) as (x,y); brows, mouth, pupil offset, eye openness
POSES = {
    'idle':  dict(L=(-44, -98), R=(44, -98), eb=(0, 0), mouth='smile'),
    'cheer': dict(L=(-70, -258), R=(70, -258), eb=(-4, 0), mouth='open'),
    'shrug': dict(L=(-74, -132), R=(74, -132), eb=(-5, 3), mouth='flat'),
    'sad':   dict(L=(-40, -90), R=(40, -90), eb=(4, -5), mouth='frown', py=3),
    'point': dict(L=(-44, -98), R=(118, -170), eb=(0, 0), mouth='smile', px=3),
    'think': dict(L=(-44, -98), R=(16, -192), eb=(-3, 3), mouth='flat', px=3, py=-3),
    'shock': dict(L=(-62, -214), R=(62, -214), eb=(-7, 0), mouth='o', big=1),
    'wide':  dict(L=(-110, -156), R=(110, -156), eb=(-2, 0), mouth='open'),
    'hold':  dict(L=(-44, -98), R=(66, -150), eb=(0, 0), mouth='smile'),
}


def mouth(kind, ink, red):
    if kind == 'open':
        return f"<path d='M-14 -196 Q0 -170 14 -196 Z' fill='{red}' stroke='{ink}' stroke-width='4' stroke-linejoin='round'/><path d='M-9 -193 Q0 -187 9 -193' stroke='#fff' stroke-width='4' fill='none'/>"
    if kind == 'o':
        return f"<ellipse cx='0' cy='-186' rx='9' ry='12' fill='{red}' stroke='{ink}' stroke-width='4'/>"
    if kind == 'frown':
        return f"<path d='M-11 -184 Q0 -194 11 -184' stroke='{ink}' stroke-width='4.5' fill='none' stroke-linecap='round'/>"
    if kind == 'flat':
        return f"<path d='M-9 -187 L9 -187' stroke='{ink}' stroke-width='4.5' fill='none' stroke-linecap='round'/>"
    return f"<path d='M-12 -189 Q0 -176 12 -189' stroke='{ink}' stroke-width='4.5' fill='none' stroke-linecap='round'/>"


def kid(it, P, ink):
    SKIN = SKINS.get(it.get('skin'), it.get('skin') or SKIN_DEFAULT)
    pose = it.get('pose', 'idle')
    hood, dark = HOODIES.get(it.get('hoodie', 'green'), HOODIES['green'])
    hair = HAIR.get(it.get('hairstyle', 'spiky'), HAIR['spiky'])
    hairc = it.get('hair', '#1b1b24')
    pants = it.get('pants', '#232a45')
    red = P['RED']
    groups = ''
    for name, p in POSES.items():
        arms = ''
        for sx, (hx, hy) in ((-33, p['L']), (33, p['R'])):
            mx, my = (sx + hx) / 2 + (6 if sx > 0 else -6), (-156 + hy) / 2 + 8
            path = f"M{sx} -154 Q{mx:.0f} {my:.0f} {hx} {hy}"
            arms += (f"<path d='{path}' stroke='{ink}' stroke-width='26' fill='none' stroke-linecap='round'/>"
                     f"<path d='{path}' stroke='{hood}' stroke-width='17' fill='none' stroke-linecap='round'/>"
                     f"<circle cx='{hx}' cy='{hy}' r='11' fill='{SKIN}' stroke='{ink}' stroke-width='4'/>")
        b0, b1 = p['eb']
        px, py = p.get('px', 0), p.get('py', 0)
        big = p.get('big', 0)
        eyes = ''
        for ex in (-17, 17):
            eyes += (f"<ellipse cx='{ex}' cy='-216' rx='{12 + big * 2}' ry='{13 + big * 3}' fill='#fff' stroke='{ink}' stroke-width='3.5'/>"
                     f"<circle cx='{ex + px}' cy='{-216 + py}' r='{5.6 - big * 1.4}' fill='{ink}'/><circle cx='{ex + px + 2}' cy='{-219 + py}' r='2' fill='#fff'/>")
        brows = (f"<path d='M-27 {-236 + b0} L-9 {-238 - b1 + b0}' stroke='{ink}' stroke-width='4' stroke-linecap='round'/>"
                 f"<path d='M27 {-236 + b0} L9 {-238 - b1 + b0}' stroke='{ink}' stroke-width='4' stroke-linecap='round'/>")
        groups += (f"<g class='ps ps-{name}' opacity='{1 if name == pose else 0}'><g fill='none'>{arms}</g>"
                   f"<g>{eyes}</g>{brows}<g>{mouth(p['mouth'], ink, red)}</g></g>")
    head = (f"<circle cx='0' cy='-214' r='46' fill='{SKIN}' stroke='{ink}' stroke-width='4.5'/>"
            f"<circle cx='-46' cy='-212' r='8' fill='{SKIN}' stroke='{ink}' stroke-width='4'/><circle cx='46' cy='-212' r='8' fill='{SKIN}' stroke='{ink}' stroke-width='4'/>")
    return (f"<g stroke-linecap='round' stroke-linejoin='round'>"
            f"<rect x='-27' y='-92' width='22' height='86' rx='6' fill='{pants}' stroke='{ink}' stroke-width='4'/><rect x='5' y='-92' width='22' height='86' rx='6' fill='{pants}' stroke='{ink}' stroke-width='4'/>"
            f"<ellipse cx='-17' cy='-6' rx='19' ry='9' fill='{SHOE}' stroke='{ink}' stroke-width='4'/><ellipse cx='17' cy='-6' rx='19' ry='9' fill='{SHOE}' stroke='{ink}' stroke-width='4'/>"
            f"<rect x='-40' y='-170' width='80' height='84' rx='26' fill='{hood}' stroke='{ink}' stroke-width='4.5'/>"
            f"<rect x='-40' y='-98' width='80' height='12' rx='6' fill='{dark}' stroke='{ink}' stroke-width='4'/>"
            f"<rect x='-22' y='-134' width='44' height='24' rx='9' fill='{dark}' stroke='{ink}' stroke-width='3.5'/>"
            f"<ellipse cx='0' cy='-170' rx='24' ry='9' fill='{dark}' stroke='{ink}' stroke-width='4'/>"
            f"<path d='M-9 -164 L-9 -142 M9 -164 L9 -142' stroke='#fff' stroke-width='3.5'/><circle cx='-9' cy='-140' r='3.5' fill='#fff' stroke='{ink}' stroke-width='2'/><circle cx='9' cy='-140' r='3.5' fill='#fff' stroke='{ink}' stroke-width='2'/>"
            f"{head}<path d='{hair}' transform='translate(0 -9)' fill='{hairc}' stroke='{ink}' stroke-width='4'/>"
            f"<ellipse cx='-27' cy='-200' rx='8' ry='5' fill='#ff7f8f' opacity='.55'/><ellipse cx='27' cy='-200' rx='8' ry='5' fill='#ff7f8f' opacity='.55'/>"
            f"{groups}</g>")
