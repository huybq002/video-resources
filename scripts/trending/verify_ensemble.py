#!/usr/bin/env python3
"""Check each actual browser wrist against its own authored actor, then capture stills."""
import argparse,json,subprocess,hashlib
from pathlib import Path
from performance import pose

def verify(project):
    project=Path(project).resolve();plan=json.loads((project/'edit-plan.json').read_text());expected={}
    for i,shot in enumerate(plan['shots']):
        for actor in shot.get('ensemble',[]):
            for fraction in (.55,.22,.82,.4,.9):
                state=pose(actor['performance'],fraction)
                expected[f'{i}:{actor["id"]}:{fraction}']={hand:state[hand] for hand in ('left','right')}
    out=project/'review/browser';out.mkdir(parents=True,exist_ok=True)
    (out/'expected.json').write_text(json.dumps(expected))
    subprocess.run(['node',str(Path(__file__).with_name('review_ensemble.cjs')),str(project)],check=True)
    report=json.loads((out/'checks.json').read_text())
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    report['bindings']={name:sha(project/name) for name in ('index.html','edit-plan.json','direction-check.json','review/browser/expected.json')}
    for image in report['images']:image['sha256']=sha(out/image['file'])
    (out/'checks.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('project',type=Path);a=p.parse_args();verify(a.project)
