"""Independent authored actors in the same native shot, with scoped rig targets."""
import re
import xml.etree.ElementTree as ET
from performance import validate, drawing, compile_animation

TARGETS=('head','torso','arm-left','arm-right','hand-left','hand-right','eye','pupil','brow','mouth','leg-left','leg-right')

def validate_ensemble(actors,cast):
    if not isinstance(actors,list) or not 1<=len(actors)<=4:
        raise ValueError('Ensemble requires one to four independently authored actors')
    names=set()
    for actor in actors:
        if not isinstance(actor,dict) or set(actor)-{'id','performance','x','floor','scale'}:
            raise ValueError('Ensemble actor needs only supported placement and performance fields')
        name=actor.get('id')
        if not isinstance(name,str) or not re.fullmatch('[a-z][a-z0-9-]*',name) or name in names:
            raise ValueError('Ensemble actor IDs must be unique CSS-safe names')
        names.add(name);validate(actor.get('performance'))
        if actor['performance'].get('actor') not in cast.get('characters',{}):
            raise ValueError('Ensemble actor design must resolve in cast.characters')
        for key,lo,hi in [('x',.05,.95),('floor',.4,1.2),('scale',.3,4)]:
            value=actor.get(key)
            if type(value) not in (float,int) or not lo<=value<=hi:
                raise ValueError('Ensemble placement requires bounded '+key)
    return actors

def draw_ensemble(actors,cast,w,h):
    validate_ensemble(actors,cast);out=[]
    for actor in actors:
        spec=actor['performance'];mirror=-1 if spec['facing']=='left' else 1
        out.append(f'<g class="actor-{actor["id"]}" transform="translate({actor["x"]*w} {actor["floor"]*h}) scale({actor["scale"]*mirror} {actor["scale"]})">'+drawing(spec,cast['hero_color'],cast['characters'][spec['actor']])+'</g>')
    return ''.join(out)

def compile_ensemble(actors,svg,selector,start,duration):
    tree=ET.fromstring(svg);out=[]
    for actor in actors:
        name='actor-'+actor['id']
        scopes=[node for node in tree.iter() if name in node.attrib.get('class','').split()]
        if len(scopes)!=1:raise ValueError('Ensemble needs exactly one SVG actor scope '+name)
        for target in TARGETS:
            matches=[node for node in scopes[0].iter() if 'rig-'+target in node.attrib.get('class','').split()]
            if len(matches)!=1:raise ValueError('Ensemble actor needs one independent rig target '+target)
        out.extend(compile_animation(actor['performance'],selector+' .'+name,start,duration))
    return out
