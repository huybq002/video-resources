"""Explicit per-layer color direction; no global filter or automatic palette cycling.

Apply only authored color correspondences. Narration, geometry, timings and text
content stay unchanged. A color receipt is not a contrast or artistic approval.
"""
import re
from copy import deepcopy

HEX = re.compile(r'^#[0-9a-fA-F]{6}$')
ATTR = re.compile(r'((?:fill|stroke|stop-color)=[\"\'])(#[0-9a-fA-F]{6})([\"\'])')
ROLES = ('background', 'action', 'foreground', 'overlay')
FIELDS = dict(zip(ROLES, ('bg', 'action', 'fg', 'overlay')))


def validate(plan):
    if not isinstance(plan, dict) or plan.get('version') != 1:
        raise ValueError('color_direction.version=1 required')
    for key in ('name', 'reason', 'continuity'):
        if not isinstance(plan.get(key), str) or not plan[key].strip():
            raise ValueError('Author color direction ' + key)
    if not isinstance(plan.get('roles'), dict) or set(plan['roles']) - set(ROLES):
        raise ValueError('Use explicit background/action/foreground/overlay roles')
    context=plan.get('context',{})
    if context.get('mode') not in ('physical','diagram') or context.get('time') not in ('day','night','dawn','dusk','not-applicable'):
        raise ValueError('Declare physical/diagram mode and time of day')
    if not isinstance(context.get('light_source'),str) or not context['light_source'].strip():
        raise ValueError('Color direction requires an actual or explicit diagram light source')
    if context['mode']=='physical' and context['time']=='not-applicable':
        raise ValueError('Physical locations require time of day')
    skies=context.get('sky_colors',[])
    if not isinstance(skies,list) or any(not isinstance(c,str) or not HEX.fullmatch(c) for c in skies):
        raise ValueError('Declare actual sky colors as hex values')
    if context['mode']=='physical' and context['time']=='night':
        def luminance(c):
            rgb=[int(c[i:i+2],16)/255 for i in (1,3,5)]
            lin=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb]
            return sum(a*b for a,b in zip(lin,(.2126,.7152,.0722)))
        if any(luminance(c)>.18 for c in skies) and not context.get('bright_sky_reason','').strip():
            raise ValueError('Bright night sky needs a specific luminous event/source reason')
    protected = plan.get('protected', [])
    if not isinstance(protected, list) or any(not HEX.fullmatch(c) for c in protected):
        raise ValueError('Protected semantic colors must be hex values')
    for role, mapping in plan['roles'].items():
        if not isinstance(mapping, dict) or any(not HEX.fullmatch(a) or not isinstance(b,str) or not HEX.fullmatch(b) for a,b in mapping.items()):
            raise ValueError('Color maps require six-digit source/target hex')
        if {x.lower() for x in mapping} & {x.lower() for x in protected}:
            raise ValueError('Cannot remap protected evidence/character colors')
    return plan


def remap(svg, mapping):
    mapping = {k.lower(): v for k,v in mapping.items()}
    # One pass prevents A→B→C cascading; never replace prose or IDs.
    return ATTR.sub(lambda m: m[1] + mapping.get(m[2].lower(), m[2]) + m[3], svg)


def apply(stage, plan):
    """Return independently graded layer strings without mutating the stage."""
    validate(plan)
    return {role: remap(getattr(stage, field), plan['roles'].get(role, {})) for role,field in FIELDS.items()}


def paper_evidence(reason):
    """Starting look for a bright explanatory desk; author a reason per scene.

    Diagram accents are deliberately preserved. Never apply this to a night scene
    just to make a batch look different. Extend correspondences for new drawings.
    """
    return deepcopy({'version':1, 'name':'warm-paper-evidence', 'reason':reason,
        'continuity':'Ivory surfaces and charcoal framing distinguish analysis from outdoor observation; teal/gold keep their causal meaning.',
        'context':{'mode':'diagram','time':'not-applicable','light_source':'Explicit neutral analytical illustration, separate from the outdoor scene','sky_colors':[]},
        'protected':['#86d7d0','#efbf75'],
        'roles':{
            'background':{'#527e96':'#f6f3eb','#325c75':'#f6f3eb','#263f50':'#f6f3eb','#36586a':'#ece6d9','#456c7a':'#d3c9b8', '#1b3448':'#e5dfd4','#547c87':'#cec7ba','#4f6e75':'#ded5c6','#426476':'#e7dfd1','#8ca8ab':'#b9ac97','#172e43':'#252b31','#294e63':'#343d44','#6c8993':'#b9ac97','#635d55':'#74624f','#b1b29a':'#e9e0cb','#1c3d50':'#d1c7b6','#456874':'#e0d8ca'},
            'foreground':{'#153e55':'#c7ba9f','#233a40':'#bcad93','#132d3a':'#d7cbb6','#182f40':'#c8bba3','#728d96':'#a59375'},
            'action':{}, 'overlay':{}}})
