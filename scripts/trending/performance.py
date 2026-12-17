"""Authored articulated cutout performance; local feet coordinates, no inferred acting.

IK is baked at 60 Hz (at least 240 intervals per cut) into seekable GSAP attribute tweens. No callback or wall clock.
This is an opt-in drawing/animation engine, not a universal shot or story template.
"""
import json
import math
import re

INK='#243e42'
MOODS={'neutral':(0,0),'curious':(-5,-2),'worried':(7,-6),'shock':(-9,7),'sad':(8,-7),'joy':(-3,8),'resolved':(-4,3)}
DEFAULT={'lean':0,'head_tilt':0,'right':[82,-258],'left':[-65,-260],
         'gaze':[180,-420],'brow':0,'mouth':0,'eye_open':1}


def finite(v,lo,hi,label):
    if type(v) not in (int,float) or not math.isfinite(v) or not lo<=v<=hi:
        raise ValueError(f'Performance {label} outside {lo}..{hi}')


def ik(root,target,a,b,bend):
    dx,dy=target[0]-root[0],target[1]-root[1];d=math.hypot(dx,dy)
    if not abs(a-b)+.5<=d<=a+b-.5:
        raise ValueError('Performance limb target unreachable; author a reachable action instead of stretching a bone')
    along=(a*a-b*b+d*d)/(2*d);height=math.sqrt(max(0,a*a-along*along))
    return (root[0]+along*dx/d-bend*height*dy/d,root[1]+along*dy/d+bend*height*dx/d)


def rotate(p,angle):
    r=math.radians(angle);c,s=math.cos(r),math.sin(r)
    return (p[0]*c-p[1]*s,p[0]*s+p[1]*c)


def pose(spec,t):
    keys=spec['keys'];a=keys[0];b=a
    for nxt in keys[1:]:
        b=nxt
        if t<=b['at']:break
        a=b
    q=0 if a['at']==b['at'] else max(0,min(1,(t-a['at'])/(b['at']-a['at'])))
    q=q*q*(3-2*q)  # smooth intention-to-contact; explicit repeated keys create holds
    states=[]
    for key in (a,b):
        base={**DEFAULT}
        if spec['stance']=='seated':base.update(left=[-65,-160],right=[82,-180],gaze=[180,-330])
        state={**base,**key};states.append(state)
    value={}
    for k in DEFAULT:
        x,y=states[0][k],states[1][k]
        value[k]=[v+(y[i]-v)*q for i,v in enumerate(x)] if isinstance(x,list) else x+(y-x)*q
    # Contact is a constraint, not a coincidentally named pose. Targets never slide.
    for c in spec.get('contacts',[]):
        if c['start']<=t<=c['end']:value[c['hand']]=c['target'][:]
    for blink in spec.get('blinks',[]):
        q=(t-blink['at'])/blink['duration']
        if 0<=q<=1:value['eye_open']*=max(.06,abs(2*q-1))
    return value


def geometry(spec,t):
    p=pose(spec,t);hip=(0,-270 if spec['stance']=='standing' else -145)
    def body(v):
        x,y=rotate(v,p['lean']);return (x+hip[0],y+hip[1])
    shoulders={'left':body((-40,-150)),'right':body((40,-150))}
    elbows={hand:ik(s,p[hand],96,90,spec.get('arm_bend',{}).get(hand,1 if hand=='right' else -1)) for hand,s in shoulders.items()}
    feet=spec.get('feet',{'left':[-32,-12],'right':[32,-12]} if spec['stance']=='standing' else {'left':[100,-12],'right':[155,-12]})
    hips={'left':(-22,hip[1]),'right':(22,hip[1])}
    # Both legs belong to a profile figure. Opposite knee bends made a standing
    # person bow-legged; facing is mirrored by the containing actor, not by one knee.
    knees={hand:ik(hips[hand],feet[hand],130,130,-1) for hand in hips}
    return {'pose':p,'hip':hip,'shoulders':shoulders,'elbows':elbows,'hips':hips,'knees':knees,'feet':feet,'head':body((0,-239))}


def validate(spec):
    if not isinstance(spec,dict) or type(spec.get('version')) is not int or spec['version']!=1:raise ValueError('Performance version=1 required')
    if set(spec)-{'version','stance','facing','keys','contacts','blinks','supports','prop','feet','actor','arm_bend'}:
        raise ValueError('Unsupported performance field; author supported motion instead of silently ignoring it')
    if spec.get('stance') not in ('standing','seated'):raise ValueError('Performance needs standing/seated stance')
    if spec.get('facing') not in ('left','right'):raise ValueError('Performance facing must be left/right')
    if 'arm_bend' in spec and (not isinstance(spec['arm_bend'],dict) or set(spec['arm_bend'])-{'left','right'} or any(type(v) is not int or v not in (-1,1) for v in spec['arm_bend'].values())):
        raise ValueError('Performance arm_bend requires left/right signs -1 or 1')
    keys=spec.get('keys')
    if not isinstance(keys,list) or not 2<=len(keys)<=24:raise ValueError('Performance needs 2..24 authored keys')
    prev=-1
    for key in keys:
        if not isinstance(key,dict) or set(key)-set(DEFAULT)-{'at','intent'}:raise ValueError('Unsupported performance key field')
        finite(key.get('at'),0,1,'key time')
        if key['at']<=prev:raise ValueError('Performance keys must increase')
        prev=key['at']
        if not isinstance(key.get('intent'),str) or not key['intent'].strip():raise ValueError('Performance key needs intent')
        for k in ('lean','head_tilt','brow','mouth','eye_open'):
            if k in key:finite(key[k],0 if k=='eye_open' else -18,1 if k=='eye_open' else 18,k)
        for k in ('left','right','gaze'):
            if k in key:
                if not isinstance(key[k],list) or len(key[k])!=2:raise ValueError('Performance point needs two coordinates')
                for v in key[k]:finite(v,-900,900,k)
    if keys[0]['at']!=0 or keys[-1]['at']!=1:raise ValueError('Performance keys cover 0..1')
    for name in ('contacts','blinks'):
        if not isinstance(spec.get(name,[]),list) or len(spec.get(name,[]))>12:raise ValueError('Performance invalid event list')
    supports={}
    if not isinstance(spec.get('supports',[]),list) or len(spec.get('supports',[]))>12:raise ValueError('Performance supports must be a bounded list')
    for item in spec.get('supports',[]):
        if item.get('kind') not in ('desk','lever','surface') or not isinstance(item.get('id'),str) or item['id'] in supports:
            raise ValueError('Performance support needs a unique id and supported drawing')
        point=item.get('point')
        if not isinstance(point,list) or len(point)!=2:raise ValueError('Performance support needs a point')
        for v in point:finite(v,-900,900,'support point')
        supports[item['id']]=point
    for c in spec.get('contacts',[]):
        if c.get('hand') not in ('left','right'):raise ValueError('Performance contact hand invalid')
        finite(c.get('start'),0,1,'contact start');finite(c.get('end'),0,1,'contact end')
        if c['start']>=c['end']:raise ValueError('Performance contact interval invalid')
        if not isinstance(c.get('target'),list) or len(c['target'])!=2:raise ValueError('Performance contact target invalid')
        for v in c['target']:finite(v,-900,900,'contact target')
        if not c.get('reason'):raise ValueError('Performance contact needs reason')
        if c.get('support') not in supports or supports[c['support']]!=c['target']:
            raise ValueError('Performance contact must match a visible support point')
        # Require actual entry/exit poses at exact constraint boundaries, no snapping.
        for at in (c['start'],c['end']):
            k=next((k for k in keys if k['at']==at),None)
            if not k or c['hand'] not in k or k[c['hand']]!=c['target']:
                raise ValueError('Performance contact boundaries require matching authored hand keys')
    for i,a in enumerate(spec.get('contacts',[])):
        for b in spec['contacts'][i+1:]:
            if a['hand']==b['hand'] and max(a['start'],b['start'])<=min(a['end'],b['end']) and a['target']!=b['target']:
                raise ValueError('Performance contacts conflict for the same hand')
    for b in spec.get('blinks',[]):
        finite(b.get('at'),0,1,'blink time');finite(b.get('duration'),.015,.15,'blink duration')
        if b['at']+b['duration']>1:raise ValueError('Performance blink exceeds shot')
    prop=spec.get('prop')
    if prop and (prop.get('kind') not in ('phone','card','ball','cup','letter') or prop.get('hand') not in ('left','right')):
        raise ValueError('Performance requires a supported prop in one hand')
    if spec.get('feet'):
        if set(spec['feet'])!={'left','right'}:raise ValueError('Performance requires both floor anchors')
        for xy in spec['feet'].values():
            if not isinstance(xy,list) or len(xy)!=2 or xy[1]!=-12:raise ValueError('Performance ankles must keep shoes on local floor')
            finite(xy[0],-180,180,'foot anchor')
    for i in range(121):geometry(spec,i/120)
    return spec


def state(spec,t):
    g=geometry(spec,t);p=g['pose'];out={}
    def line(points):return 'M'+'L'.join(f'{x:.3f} {y:.3f}' for x,y in points)
    for hand in ('left','right'):
        out['arm-'+hand]={'d':line([g['shoulders'][hand],g['elbows'][hand],p[hand]])}
        out['leg-'+hand]={'d':line([g['hips'][hand],g['knees'][hand],g['feet'][hand]])}
        out['hand-'+hand]={'transform':f'translate({p[hand][0]:.3f} {p[hand][1]:.3f})'}
    hip=g['hip'];out['torso']={'transform':f'translate(0 {hip[1]}) rotate({p["lean"]:.3f})'}
    hx,hy=g['head'];out['head']={'transform':f'translate({hx:.3f} {hy:.3f}) rotate({p["head_tilt"]+p["lean"]:.3f})'}
    # Convert world eye-line target into head-local coordinates, with bounded pupils.
    dx,dy=rotate((p['gaze'][0]-hx,p['gaze'][1]-hy),-p['head_tilt']-p['lean'])
    d=max(1,math.hypot(dx,dy));out['pupil']={'cx':26+dx/d*4,'cy':-7+dy/d*4}
    out['eye']={'ry':max(.6,5*p['eye_open'])};out['pupil']['ry']=max(.4,3.5*p['eye_open'])
    out['brow']={'d':f'M15 {-20-p["brow"]*.45:.3f}Q27 {-23-p["brow"]:.3f} 38 {-20+p["brow"]*.45:.3f}'}
    out['mouth']={'d':f'M23 27Q34 {27+p["mouth"]:.3f} 44 24'}
    return out


def drawing(spec,color,design=None):
    validate(spec);design=design or {}
    for k in ('skin','hair','trousers','shirt'):
        if k in design and not re.fullmatch('#[0-9a-fA-F]{6}',design[k]):raise ValueError('Performance design requires hex colors')
    if design.get('hair_style','wave') not in ('wave','cropped','curls','bob'):raise ValueError('Unsupported authored hair silhouette')
    if design.get('outfit','sleeveless') not in ('sleeveless','cardigan','collared-shirt'):raise ValueError('Unsupported authored outfit')
    color=design.get('shirt',color)
    skin=design.get('skin','#e6b18b');hair=design.get('hair','#283c40');pants=design.get('trousers','#50676b')
    s=state(spec,0)
    def attrs(name):return ' '.join(f'{k}="{v}"' for k,v in s[name].items())
    def limb(kind,hand,c,width):return f'<path class="rig-{kind}-{hand}" {attrs(kind+"-"+hand)} stroke="{c}" stroke-width="{width}" fill="none"/>'
    b=f'<g class="rig" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
    b+='<ellipse cx="55" cy="9" rx="145" ry="15" fill="#173e3920" stroke="none"/>'
    if spec['stance']=='seated':
        b+='<path d="M-52 -145H55M-42 -145V0M47 -145V0M-51 -145V-280" stroke="#76918d" stroke-width="12" fill="none"/>'
    # Furniture remains behind the seated body. Its near support is beyond the
    # shins, so a vertical desk leg cannot read as the person's third leg.
    for item in spec.get('supports',[]):
        x,y=item['point']
        if item['kind']=='desk':
            b+=f'<path d="M{x-65} {y+12}H{x+140}M{x+65} {y+12}V0M{x+125} {y+12}V0" fill="none" stroke="#947255" stroke-width="13"/>'
            b+=f'<path d="M{x+15} {y+4}h80m-70 -6h60" stroke="#4d7875" stroke-width="2"/>'
        elif item['kind']=='surface':
            b+=f'<path d="M{x-65} {y+12}H{x+140}" fill="none" stroke="#283d48" stroke-width="13"/>'
        else:
            b+=f'<path d="M{x} {y}L{x-40} {y+95}M{x-40} {y+95}V0M{x-80} 0H{x+5}" fill="none" stroke="#748c8c" stroke-width="13"/><circle cx="{x}" cy="{y}" r="10" fill="#dfa851"/>'
    for hand in ('left','right'):
        far_pants='#'+''.join(f'{round(int(pants[i:i+2],16)*.82):02x}' for i in (1,3,5))
        b+=limb('leg',hand,far_pants if hand=='left' else pants,29)
        fx,fy=geometry(spec,0)['feet'][hand]
        # Ankle y=-12 places this flat sole exactly on local y=0.
        b+=f'<path class="rig-shoe-{hand}" d="M{fx-14} {fy-7}h26l24 13q4 6 -9 6h-41Z" fill="{INK}" stroke="none"/>'
    b+=limb('arm','left',color if design.get('outfit') in ('cardigan','collared-shirt') else skin,26 if design.get('outfit') in ('cardigan','collared-shirt') else 22)
    b+=f'<g class="rig-torso" {attrs("torso")}><path d="M-43 -153Q0 -174 43 -153L48 0Q0 16 -48 0Z" fill="{color}"/><path d="M-14 -155V-202H14V-155" fill="{skin}"/><path d="M-19 -151Q0 -132 19 -151" fill="none" stroke="#ffffff55"/>'
    if design.get('outfit')=='cardigan':
        b+=f'<g><path d="M-20 -151L0 -98L20 -151L17 0H-17Z" fill="#f4e9d8"/><path d="M-21 -151L-12 -5M21 -151L12 -5" stroke="#754b50" stroke-width="3"/><path d="M-38 -44H-22V-18H-39M25 -44H40V-18H25" fill="none" stroke="#754b50" stroke-width="2"/></g>'
    elif design.get('outfit')=='collared-shirt':
        b+=f'<g><path d="M-20 -153L0 -132L-12 -113L-30 -144M20 -153L0 -132L13 -113L31 -144" fill="#c4d6d0"/><path d="M0 -130V4M20 -91H38V-66H20Z" fill="none" stroke="#c4d6d0" stroke-width="2"/><circle cx="3" cy="-82" r="2" fill="#eae9db"/><circle cx="3" cy="-40" r="2" fill="#eae9db"/></g>'
    b+='</g>'
    b+=f'<g class="rig-head" {attrs("head")}><path d="M-45 -16Q-48 -69 5 -64Q43 -62 44 -20L58 -1L44 7Q46 51 4 54Q-43 48 -45 -16Z" fill="{skin}"/>'
    hair_path={'wave':'M-44 0Q-65 -61 -14 -73Q35 -84 47 -39L21 -44L3 -23L-18 -39L-29 3Z',
               'cropped':'M-44 0Q-55 -56 -12 -69Q29 -77 44 -40L17 -43L-17 -35L-29 3Z',
               'curls':'M-43 5Q-64 -5 -53 -23Q-68 -43 -45 -53Q-47 -77 -23 -69Q-11 -91 9 -76Q35 -84 40 -61Q62 -53 46 -35L19 -36Q3 -20 -17 -33L-28 6Z',
               'bob':'M-44 30Q-69 -63 -14 -73Q35 -84 47 -39L21 -44L3 -23L-18 -39L-25 58L-51 58Z'}[design.get('hair_style','wave')]
    b+=f'<path d="{hair_path}" fill="{hair}"/>'
    b+=f'<ellipse cx="-26" cy="3" rx="13" ry="18" fill="{skin}"/><path d="M-30 -1Q-18 -5 -21 9" stroke="#a7745b" fill="none"/>'
    b+=f'<ellipse class="rig-eye" cx="26" cy="-7" rx="8" {attrs("eye")} fill="#fdf6e9" stroke="none"/><ellipse class="rig-pupil" rx="3.5" {attrs("pupil")} fill="{INK}" stroke="none"/>'
    b+=f'<path class="rig-brow" {attrs("brow")} fill="none"/><path class="rig-mouth" {attrs("mouth")} fill="none"/></g>'
    b+=limb('arm','right',color if design.get('outfit') in ('cardigan','collared-shirt') else skin,26 if design.get('outfit') in ('cardigan','collared-shirt') else 22)
    for hand in ('left','right'):
        b+=f'<g class="rig-hand-{hand}" {attrs("hand-"+hand)}>'
        prop=spec.get('prop',{})
        if prop.get('hand')==hand:
            if prop['kind']=='phone':b+='<rect x="-14" y="-42" width="28" height="55" rx="5" fill="#263d45"/><rect x="-9" y="-34" width="18" height="34" rx="2" fill="#c3ded1"/>'
            elif prop['kind']=='card':b+='<rect x="-27" y="-30" width="54" height="34" rx="4" fill="#edbd62"/><path d="M-18 -19H18M-18 -10H-3" stroke-width="2"/>'
            elif prop['kind']=='cup':b+='<path d="M15 -28Q42 -32 36 -8Q32 2 15 -3" fill="none" stroke-width="6"/><path d="M-22 -37H19L14 8H-16Z" fill="#fff4df"/><ellipse cy="-37" rx="21" ry="5" fill="#805c48"/>'
            elif prop['kind']=='letter':b+='<path d="M-35 -64H34V4H-35Z" fill="#fff4df"/><path d="M-25 -48H23M-25 -37H12M-25 -26H23" stroke="#947960" stroke-width="3"/>'
            else:b+='<circle cy="-10" r="20" fill="#d57b59"/>'
        b+=f'<ellipse cx="0" cy="4" rx="10" ry="9" fill="{skin}"/><path d="M-5 1L6 -1M-4 6L6 4" stroke="#b68062" stroke-width="1.5"/></g>'
    return b+'</g>'


def compile_animation(spec,selector,start,duration):
    validate(spec);n=max(240,math.ceil(duration*60));out=[]
    # Key/contact boundaries are included exactly; ordinary samples cover interpolation.
    times=sorted({i/n for i in range(n+1)}|{k['at'] for k in spec['keys']}|{b['at'] for b in spec.get('blinks',[])}|{b['at']+b['duration']/2 for b in spec.get('blinks',[])})
    previous=times[0];last_attributes={}
    for i,t in enumerate(times):
        for name,attributes in state(spec,t).items():
            attributes={k:round(v,6) if isinstance(v,float) else v for k,v in attributes.items()}
            if i and attributes==last_attributes[name]:continue
            last_attributes[name]=attributes
            params={'attr':attributes}
            if i:params.update(duration=round((t-previous)*duration,5),ease='none')
            out.append(f'tl.{"to" if i else "set"}({json.dumps(selector+" .rig-"+name)},{json.dumps(params,separators=(",",":"))},{round(start+previous*duration,5)});')
        previous=t
    return out
