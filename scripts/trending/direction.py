"""Seven-axis directing contract and artifact integrity gate for original trending films.

Checks completeness, reference integrity and render support. It does not establish
scientific truth, expressive quality or semantic causality; review actual frames.
"""
import hashlib
import json
import math
from pathlib import Path
import re

STYLE = 'layered-cutout-explainer-v1'
AXES = ('acting','setting','lighting','palette','camera','transition','script')


def text(obj, key):
    if not isinstance(obj.get(key), str) or not obj[key].strip():
        raise ValueError(f'Direction requires {key}')


def number(value, low, high, name):
    if type(value) not in (int,float) or not math.isfinite(value) or not low<=value<=high:
        raise ValueError(f'{name} must be between {low} and {high}')


def color(value):
    if not isinstance(value,str) or not re.fullmatch(r'#[0-9a-fA-F]{6}',value):
        raise ValueError('Palette/light colors require six-digit hex')


def validate_direction(summary, plan, fmt, emotions, poses):
    editions=plan.get('editions',{})
    shots_by_beat=editions.get(fmt) if isinstance(editions,dict) else None
    if (not isinstance(shots_by_beat,list) or len(shots_by_beat)!=len(summary['beats'])
            or not shots_by_beat or any(not isinstance(beat,list) or not beat
            or any(not isinstance(shot,dict) for shot in beat) for beat in shots_by_beat)):
        raise ValueError('Direction requires a nonempty native shot list for every local beat')
    d=plan.get('direction',{})
    if not isinstance(d,dict) or d.get('version')!=1:
        raise ValueError('Seven-axis direction.version=1 required')
    script=d.get('script',{})
    for key in ('opening_question','contradiction','mechanism','payoff','limits'):
        text(script,key)
    beats=script.get('beats',[])
    if len(beats)!=len(summary['beats']):raise ValueError('Script direction must cover every local beat')
    claims={}
    for claim in d.get('claims',[]):
        for key in ('id','text','source'):text(claim,key)
        if claim['id'] in claims or claim['source'] not in summary.get('sources',[]):
            raise ValueError('Claim IDs must be unique and sources bound to approved summary')
        claims[claim['id']]=claim
    if (summary['genre']=='explainer' or summary.get('sources')) and not claims:
        raise ValueError('Factual explanation or sourced behavioral mechanism requires mapped claims')
    used_claims=set()
    for i,beat in enumerate(beats):
        text(beat,'purpose');text(beat,'visual_evidence')
        links=beat.get('cause_from')
        if not isinstance(links,list) or any(type(j) is not int or not 0<=j<i for j in links) or (i and not links):
            raise ValueError('Script cause_from must link earlier local beats')
        ids=beat.get('claim_ids')
        if not isinstance(ids,list) or any(not isinstance(c,str) or c not in claims for c in ids):
            raise ValueError('Script claim_ids must resolve to the approved ledger')
        used_claims.update(ids)
    if used_claims!=set(claims):raise ValueError('Every sourced claim must map to a script beat')
    for location,entry in d.get('sets',{}).items():
        for key in ('identity','continuity'):text(entry,key)
        if entry.get('kind') not in ('room','lab','street','custom'):
            raise ValueError('Unknown set kind')
        if not isinstance(entry.get('layers'),list) or len(entry['layers'])<3 or any(not isinstance(x,str) or not x.strip() for x in entry['layers']):
            raise ValueError('Set needs foreground/middle/background layer descriptions')
    for name,palette in d.get('palettes',{}).items():
        text(palette,'meaning')
        for key in ('wall','floor','sky','trim'):color(palette.get(key))
    if 'scene_contract' in summary and (type(summary['scene_contract']) is not int or summary['scene_contract']!=1):
        raise ValueError('Unsupported scene_contract version')
    for beat_index,shot in ((i,s) for i,beat in enumerate(shots_by_beat) for s in beat):
        if summary.get('scene_contract') == 1 and not shot.get('scene_graph'):
            raise ValueError('scene_contract=1 requires authored native scene_graph resources for every shot')
        from motion import validate as validate_motion
        validate_motion(shot.get('motion',[]))
        if shot.get('framing') not in ('wide','medium','close-up','reverse','insert','diagram'):
            raise ValueError('Unsupported framing in direction preflight')
        if shot.get('set') not in d.get('sets',{}) or shot.get('palette') not in d.get('palettes',{}):
            raise ValueError('Shot must reference authored set and palette states')
        if d['sets'][shot['set']]['kind']=='custom' and not (shot.get('svg_asset') or shot.get('scene_graph')):
            raise ValueError('Custom location requires its actual native SVG resource')
        if shot.get('scene_graph'):
            from scene_graph import validate as validate_scene_graph
            validate_scene_graph(shot['scene_graph'])
            if shot['scene_graph']['narration_link'] != summary['beats'][beat_index]['narration']:
                raise ValueError('Scene graph narration_link must match the actual local spoken beat')
            embedded = shot['scene_graph'].get('embedded_ensemble') is True
            if shot.get('svg_asset') or shot.get('performance') or (shot.get('ensemble') and not embedded):
                raise ValueError('Scene graph cannot be mixed with a second drawing/actor compiler')
            if embedded and not shot.get('ensemble'):
                raise ValueError('Embedded ensemble requires its actual authored actor bindings')
            if not shot.get('motion') and not (embedded and shot.get('ensemble')):
                raise ValueError('Stateful scene graph requires authored object motion')
        light=shot.get('lighting',{})
        if light.get('source') not in ('window','lamp','moon','ambient') or light.get('side') not in ('left','right'):
            raise ValueError('Lighting needs supported source and direction')
        color(light.get('color'));number(light.get('intensity'),0,.65,'Light intensity');text(light,'reason')
        camera=shot.get('camera',{})
        if camera.get('view') not in ('front','three-quarter','back','profile'):
            raise ValueError('Camera needs supported character view')
        if 'ensemble' in shot:
            from ensemble import validate_ensemble
            validate_ensemble(shot['ensemble'],plan.get('cast',{}))
            native = shot.get('svg_asset') or shot.get('scene_graph',{}).get('embedded_ensemble') is True
            if shot.get('performance') or not native or camera['view']!='profile' or shot['framing'] in ('insert','diagram','reverse'):
                raise ValueError('Ensemble requires a native custom profile actor shot, without a second performance')
        elif shot.get('performance'):
            from performance import validate as validate_performance
            validate_performance(shot['performance'])
            actor=shot['performance'].get('actor')
            if actor and actor not in plan.get('cast',{}).get('characters',{}):
                raise ValueError('Performance actor must resolve in cast.characters')
            if camera['view']!='profile' or shot['framing'] in ('insert','diagram','reverse'):
                raise ValueError('Performance requires a profile actor shot without insert/diagram/reverse')
        elif camera['view']=='profile':
            raise ValueError('Profile camera requires an authored performance')
        if camera.get('axis') not in ('left','right','neutral'):raise ValueError('Camera axis required')
        text(camera,'reason')
        for key,lo,hi in [('x',.1,.9),('floor',.5,2.1),('scale',.4,4.5)]:
            if key in camera:number(camera[key],lo,hi,'Camera '+key)
        if 'move' in camera:
            move=camera['move'];text(move,'reason')
            number(move.get('x',0),-.12,.12,'Camera travel');number(move.get('push',1),1,1.12,'Camera push')
        acting=shot.get('acting',{})
        for key in ('intent','eyeline','continuity'):text(acting,key)
        if shot['framing'] in ('insert','diagram') or shot.get('scene_graph'):
            text(acting,'object_action')
            if shot['framing']=='insert' and not (shot.get('svg_asset') or shot.get('scene_graph')):
                labels=shot.get('labels',[])
                if len(labels)!=3 or any(not isinstance(x,str) or not x or len(x)>14 for x in labels):
                    raise ValueError('Phone insert needs three short localized labels')
        else:
            phases=acting.get('phases',[])
            if len(phases)!=3 or [p.get('stage') for p in phases]!=['anticipation','contact','reaction']:
                raise ValueError('Acting needs anticipation/contact/reaction phases')
            previous=-1
            for phase in phases:
                number(phase.get('at'),0,.85,'Acting phase fraction')
                if phase['at']<=previous:raise ValueError('Acting phases must increase')
                previous=phase['at'];text(phase,'description')
                if phase.get('gaze') not in ('forward','right','left','down'):
                    raise ValueError('Acting phase needs a supported gaze direction')
                if phase.get('emotion') not in emotions or phase.get('pose') not in poses:
                    raise ValueError('Acting phase needs supported pose/emotion')
            if phases[0]['at']!=0:raise ValueError('Anticipation starts at the shot boundary')
            if len({(p['pose'],p['emotion']) for p in phases})<2:
                raise ValueError('Acting must visibly change; three labels are not a performance')
            if camera['view']=='back' and len({p['pose'] for p in phases})<2:
                raise ValueError('Back-view acting needs a visible pose change')
            if shot.get('svg_asset') and any(not isinstance(p.get('svg_asset'),str) or not p['svg_asset'] for p in phases):
                raise ValueError('Custom character acting requires an actual SVG asset per phase')
            if shot.get('held_prop','none') not in ('phone','none'):
                raise ValueError('Unsupported hand prop')
        transition=shot.get('transition','cut')
        if transition not in ('cut','dissolve','wipe'):raise ValueError('Unsupported transition')
        text(shot,'transition_reason')
        if transition!='cut':number(shot.get('transition_ms'),150,600,'Transition milliseconds')
    return {'version':1,'criteria':list(AXES),'status':'structural-contract-checked',
            'limitations':'Source mapping and causal links are author assertions; review facts, acting, framing and actual edit images.'}


def digest(path):
    result=hashlib.sha256()
    with Path(path).open('rb') as source:
        for chunk in iter(lambda:source.read(1024*1024),b''):
            result.update(chunk)
    return result.hexdigest()


def record(project, criteria, paths):
    receipt={**criteria,'files':{name:digest(project/name) for name in sorted(set(paths))}}
    (project/'direction-check.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')


def verify_project(project):
    project=Path(project)
    receipt=json.loads((project/'direction-check.json').read_text())
    if receipt.get('criteria')!=list(AXES) or receipt.get('status')!='structural-contract-checked':
        raise ValueError('Seven-axis directing receipt missing or incomplete')
    files=receipt.get('files',{})
    required={'index.html','summary.json','timeline.json','voiceover.wav','shot-plan.json','edit-plan.json','visual-bible.json','assets/gsap.min.js'}
    bible=json.loads((project/'visual-bible.json').read_text())
    required.update(a['file'] for a in bible.get('original_asset_manifest',[]))
    if not required<=files.keys():raise ValueError('Direction receipt lacks required rendered resources')
    for name,expected in files.items():
        path=(project/name).resolve()
        if not path.is_relative_to(project.resolve()) or not path.is_file() or digest(path)!=expected:
            raise ValueError(f'Direction artifacts changed; recompose/review: {name}')
    return receipt


if __name__=='__main__':
    import argparse
    import sys
    p=argparse.ArgumentParser(description='Validate all seven directing criteria before narration/render')
    p.add_argument('--summary',type=Path,required=True);p.add_argument('--plan',type=Path,required=True)
    a=p.parse_args()
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'books'))
    from video import load_summary
    from visuals import EMOTIONS,POSES
    summary=load_summary(a.summary);plan=json.loads(a.plan.read_text())
    if plan.get('style_id')!=STYLE or plan.get('content_id')!=summary.get('content_id') or plan.get('language')!=summary.get('language','vi'):
        raise ValueError('Direction identity does not match approved summary')
    print(json.dumps(validate_direction(summary,plan,summary.get('video_format','tiktok'),EMOTIONS,POSES),indent=2))
