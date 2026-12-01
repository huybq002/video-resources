#!/usr/bin/env python3
"""Expose repeated visual grammar; deliberately never issues artistic approval."""
import argparse
from collections import Counter
import json
from pathlib import Path


def audit(plan):
    shots=plan.get('shots',[]);n=len(shots)
    if not n:raise ValueError('Need actual compiled edit-plan shots')
    sets=Counter(s.get('set') for s in shots)
    # IDs/asset filenames are intentionally excluded: renaming a shot is not new action.
    presets=Counter(tuple((p['pose'],p['emotion'],p.get('gaze')) for p in s.get('acting',{}).get('phases',[]))
                    for s in shots if s['framing'] not in ('insert','diagram') and not s.get('svg_asset'))
    declared=Counter(tuple(p['pose'] for p in s.get('acting',{}).get('phases',[]))
                     for s in shots if s['framing'] not in ('insert','diagram'))
    families=Counter(s.get('visual_family',s['framing']) for s in shots)
    findings=[]
    if sets.most_common(1)[0][1]/n>.7:findings.append('More than 70% of shots reuse one declared set; check whether the action/location changes are real.')
    if declared and declared.most_common(1)[0][1]>max(3,n*.4):findings.append('The same declared pose triplet dominates; inspect actual drawings instead of counting phase labels.')
    if presets and presets.most_common(1)[0][1]>3:findings.append('A repeated preset performance appears more than three times.')
    if max(families.values())/n>.5:findings.append('One visual family dominates; demonstrate why each return earns its place.')
    missing=[s['id'] for s in shots if not s.get('new_information')]
    return {'status':'requires-viewer-director-review','shot_count':n,'sets':dict(sets),'visual_families':dict(families),
            'dominant_declared_pose_count':declared.most_common(1)[0][1] if declared else 0,
            'findings':findings,'missing_new_information':missing,
            'questions':['What does this shot let a viewer see that the previous one did not?',
                         'Does the silent action show cause, choice and consequence?',
                         'Would the same shot still fit an unrelated topic after replacing labels? If yes, redesign it.',
                         'Are repeated images deliberate setup/payoff with an observable state change?',
                         'Does the camera reveal information, or merely zoom an idle illustration?'],
            'limits':'Counts flag risk. Different SVGs, scene IDs, motion and zero findings do not prove originality, good acting or viewer engagement.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=Path,required=True);a=p.parse_args()
    report=audit(json.loads((a.project/'edit-plan.json').read_text()));(a.project/'editorial-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
