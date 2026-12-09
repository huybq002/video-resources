"""Bounded, authored object motion for native SVG illustrations; no inferred acting."""
import json
import math
import re

PROPERTIES = {'x','y','rotation','scale','scaleX','scaleY','opacity','strokeDashoffset'}
EASES = {'none','sine.inOut','sine.out','power2.inOut','power2.out','power3.out','back.out(1.2)'}


def validate(motions):
    if not isinstance(motions,list) or len(motions)>40:
        raise ValueError('Object motion must be an authored list, at most 40 tweens')
    for m in motions:
        if not isinstance(m,dict) or not re.fullmatch(r'\.[A-Za-z_][\w-]*',m.get('target','')):
            raise ValueError('Object motion target must be a single SVG class')
        a,b=m.get('start'),m.get('end')
        if any(type(v) not in (int,float) or not math.isfinite(v) for v in (a,b)) or not 0<=a<b<=1:
            raise ValueError('Object motion fractions must satisfy 0 <= start < end <= 1')
        if m.get('ease','sine.inOut') not in EASES:raise ValueError('Unsupported object motion easing')
        for state in ('from','to'):
            value=m.get(state)
            if not isinstance(value,dict) or not value or not value.keys()<=PROPERTIES:
                raise ValueError('Object motion needs supported from/to properties')
            for k,v in value.items():
                if type(v) not in (int,float) or not math.isfinite(v) or abs(v)>4000:
                    raise ValueError('Object motion values must be finite and bounded')
                if k=='opacity' and not 0<=v<=1:raise ValueError('Object motion opacity outside 0..1')
                if k=='strokeDashoffset' and not 0<=v<=1000:raise ValueError('Normalized ink reveal offset outside 0..1000')
                if k.startswith('scale') and not 0<=v<=4:raise ValueError('Object motion scale outside 0..4')
        if not isinstance(m.get('reason'),str) or not m['reason'].strip():
            raise ValueError('Object motion requires a visible narrative reason')
        if 'pivot' in m and (not isinstance(m['pivot'],list) or len(m['pivot'])!=2 or any(type(v) not in (int,float) or not math.isfinite(v) or abs(v)>4000 for v in m['pivot'])):
            raise ValueError('Object pivot needs two finite native SVG coordinates')
        if m.get('origin','50% 50%') not in ('0% 0%','0% 50%','50% 50%','50% 100%','100% 50%'):
            raise ValueError('Unsupported object motion origin')
    return motions


def compile_motion(motions, sid, start, duration, svgs):
    validate(motions)
    out=[];seen=set()
    for m in motions:
        name=m['target'][1:]
        # Every phase must carry the same named physical object. A typo must fail.
        for svg in svgs:
            classes=re.findall(r'class=[\"\']([^\"\']*)[\"\']',svg)
            if not any(name in c.split() for c in classes):
                raise ValueError(f'Object motion target {name} missing from a phase resource')
            if 'strokeDashoffset' in m['from'] or 'strokeDashoffset' in m['to']:
                import xml.etree.ElementTree as ET
                matched=[el for el in ET.fromstring(svg).iter() if name in el.get('class','').split()]
                if not matched or any(el.tag.rsplit('}',1)[-1]!='path' or el.get('pathLength')!='1000' or el.get('stroke-dasharray')!='1000' or el.get('fill','none')!='none' for el in matched):
                    raise ValueError('Ink reveal requires unfilled paths with pathLength and stroke-dasharray 1000')
        target=f'#{sid} {m["target"]}'
        before={**m['from'],**({'svgOrigin':' '.join(str(v) for v in m['pivot']),'smoothOrigin':False} if 'pivot' in m else {'transformOrigin':m.get('origin','50% 50%')})}
        after={**m['to'],'duration':duration*(m['end']-m['start']),'ease':m.get('ease','sine.inOut'),'immediateRender':False}
        # Explicit initial state, rather than relying on GSAP's future fromTo side effects.
        first={k:v for k,v in before.items() if k in ('transformOrigin','svgOrigin') or (target,k) not in seen}
        later={k:v for k,v in before.items() if k not in ('transformOrigin','svgOrigin') and (target,k) in seen}
        if first:out.append(f'tl.set({json.dumps(target)},{json.dumps(first)},{start});')
        if later:out.append(f'tl.set({json.dumps(target)},{json.dumps(later)},{start+duration*m["start"]});')
        seen.update((target,k) for k in m['from'])
        out.append(f'tl.to({json.dumps(target)},{json.dumps(after)},{start+duration*m["start"]});')
    return out
