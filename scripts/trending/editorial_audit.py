#!/usr/bin/env python3
"""Expose repeated visual grammar; deliberately never issues artistic approval."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


def performance_pattern(spec):
    # Editorial prose/actor/resource names must not conceal identical physical action.
    return json.dumps({'stance':spec['stance'],'facing':spec['facing'],
      'keys':[{k:v for k,v in key.items() if k!='intent'} for key in spec['keys']],
      'contacts':[{k:v for k,v in c.items() if k not in ('reason','support')} for c in spec.get('contacts',[])],
      'arm_bend':spec.get('arm_bend'),'prop':spec.get('prop'),'feet':spec.get('feet'),'blinks':spec.get('blinks',[])},sort_keys=True)


def audit(plan, project=None):
    shots=plan.get('shots',[]);n=len(shots)
    if not n:raise ValueError('Need actual compiled edit-plan shots')
    sets=Counter(s.get('set') for s in shots)
    # IDs/asset filenames are intentionally excluded: renaming a shot is not new action.
    presets=Counter(tuple((p['pose'],p['emotion'],p.get('gaze')) for p in s.get('acting',{}).get('phases',[]))
                    for s in shots if s['framing'] not in ('insert','diagram') and not s.get('svg_asset') and not s.get('scene_graph'))
    declared=Counter(tuple(p['pose'] for p in s.get('acting',{}).get('phases',[]))
                     for s in shots if s['framing'] not in ('insert','diagram') and not s.get('performance') and not s.get('ensemble') and not s.get('scene_graph'))
    families=Counter(s.get('visual_family',s['framing']) for s in shots)
    findings=[]
    adjacent_drawings=[]
    if project is not None:
        root=Path(project).resolve();previous_drawing=None
        for shot in shots:
            resource=shot.get('svg_asset')
            drawing=None
            if resource:
                source=(root/resource).resolve()
                if not source.is_relative_to(root) or not source.is_file():
                    raise ValueError('Audit SVG must be an existing project resource')
                drawing=hashlib.sha256(source.read_bytes()).hexdigest()
            if drawing and drawing==previous_drawing:
                adjacent_drawings.append(shot['id'])
            previous_drawing=drawing
    background_usage=Counter();action_usage=Counter();layered=0
    for shot in shots:
        layers=shot.get('scene_layers',[])
        if layers:layered+=1
        backgrounds=tuple(x['geometry_sha256'] for x in layers if x['role']=='background')
        actions=tuple(x['geometry_sha256'] for x in layers if x['role']=='action')
        if backgrounds:background_usage[backgrounds]+=shot.get('endMs',1)-shot.get('startMs',0)
        if actions:action_usage[actions]+=1
    total_ms=sum(s.get('endMs',1)-s.get('startMs',0) for s in shots)
    if background_usage and max(background_usage.values())/total_ms>.5:
        findings.append('More than half the running time shares actual background geometry, ignoring names, labels and color changes; review whether continuity is justified.')
    if action_usage and max(action_usage.values())>2:
        findings.append('The same action geometry returns more than twice; a new heading or ID is not a new illustration.')
    if adjacent_drawings:
        findings.append('Adjacent shots use byte-identical SVG drawings despite different IDs; inspect whether motion adds information or simply restarts the same insert.')
    if sets.most_common(1)[0][1]/n>.7:findings.append('More than 70% of shots reuse one declared set; check whether the action/location changes are real.')
    if declared and declared.most_common(1)[0][1]>max(3,n*.4):findings.append('The same declared pose triplet dominates; inspect actual drawings instead of counting phase labels.')
    if presets and presets.most_common(1)[0][1]>3:findings.append('A repeated preset performance appears more than three times.')
    if max(families.values())/n>.5:findings.append('One visual family dominates; demonstrate why each return earns its place.')
    missing=[s['id'] for s in shots if not s.get('new_information')]
    performances=Counter(performance_pattern(spec) for s in shots
        for spec in ([s['performance']] if s.get('performance') else
                     [actor['performance'] for actor in s.get('ensemble',[])]))
    if performances and performances.most_common(1)[0][1]>3:
        findings.append('The same authored performance repeats more than three times; inspect whether the intention and visible response actually change.')
    return {'status':'requires-viewer-director-review','shot_count':n,'sets':dict(sets),'visual_families':dict(families),
            'dominant_declared_pose_count':declared.most_common(1)[0][1] if declared else 0,
            'articulated_actor_count':sum(performances.values()),
            'articulated_shot_count':sum(bool(s.get('performance') or s.get('ensemble')) for s in shots),
            'adjacent_identical_drawing_shots':adjacent_drawings,
            'layered_scene_count':layered,'background_geometry_count':len(background_usage),
            'largest_background_duration_fraction':max(background_usage.values())/total_ms if background_usage else None,
            'largest_action_geometry_reuse':max(action_usage.values()) if action_usage else None,
            'findings':findings,'missing_new_information':missing,
            'questions':['What does this shot let a viewer see that the previous one did not?',
                         'Does the silent action show cause, choice and consequence?',
                         'Would the same shot still fit an unrelated topic after replacing labels? If yes, redesign it.',
                         'Are repeated images deliberate setup/payoff with an observable state change?',
                         'Does the camera reveal information, or merely zoom an idle illustration?'],
            'limits':'Counts flag risk. Different SVGs, scene IDs, motion and zero findings do not prove originality, good acting or viewer engagement.'}

def compare_recent(plan, references):
    """Compare actual action geometry across other topics; names/labels are not novelty.

    references is an explicit list of prior project directories, never a fabricated
    market sample. Same content_id (other language/ratio/revision) is excluded.
    This is a review signal; matching supporting architecture can be continuity.
    """
    current={h:[] for shot in plan['shots'] for h in [tuple(x['geometry_sha256'] for x in shot.get('scene_layers',[]) if x['role']=='action')] if h}
    for shot in plan['shots']:
        h=tuple(x['geometry_sha256'] for x in shot.get('scene_layers',[]) if x['role']=='action')
        if h:current[h].append(shot['id'])
    records=[];matches=[]
    for directory in references:
        p=Path(directory);summary=json.loads((p/'summary.json').read_text())
        if summary.get('content_id')==plan.get('content_id'):continue
        edit=p/'edit-plan.json';prior=json.loads(edit.read_text())
        records.append({'project':str(p),'content_id':summary.get('content_id'),'edit_sha256':hashlib.sha256(edit.read_bytes()).hexdigest(),'layered_action_shots':sum(any(x['role']=='action' for x in s.get('scene_layers',[])) for s in prior['shots'])})
        for shot in prior['shots']:
            h=tuple(x['geometry_sha256'] for x in shot.get('scene_layers',[]) if x['role']=='action')
            if h and h in current:matches.append({'project':str(p),'previous_shot':shot['id'],'current_shots':current[h],'status':'review-cross-topic-action-reuse'})
    return {'status':'requires-editorial-comparison','references':records,'matching_action_geometry':matches,'uncomparable_legacy_projects':[r['project'] for r in records if not r['layered_action_shots']],
            'limits':'Only explicit references with scene_layers can expose isolated action reuse; legacy flat drawings are not decomposed. A different hash is not proof of originality.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=Path,required=True);p.add_argument('--compare-project',type=Path,action='append',default=[]);a=p.parse_args()
    plan=json.loads((a.project/'edit-plan.json').read_text());plan['content_id']=json.loads((a.project/'summary.json').read_text()).get('content_id');report=audit(plan,a.project);report['recent_comparison']=compare_recent(plan,a.compare_project);(a.project/'editorial-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
