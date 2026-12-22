#!/usr/bin/env python3
"""Extract actual rendered shot midpoints and ending frames for visual review."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess
from PIL import Image,ImageDraw
from retention import check_project


def review(project):
    check_project(project)
    source=project/'output.mp4';plan=project/'edit-plan.json'
    shots=json.loads(plan.read_text())['shots'];timing=json.loads((project/'timeline.json').read_text())
    out=project/'review/edits';out.mkdir(parents=True,exist_ok=True);thumbs=[];records=[]
    def extract(seconds,path,width=270):
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(seconds),'-i',str(source),
                        '-frames:v','1','-vf',f'scale={width}:-2',str(path)],check=True)
    for i,shot in enumerate(shots):
        seconds=(shot['startMs']+shot['endMs'])/2000;frame=out/f'shot-{i+1:03d}.jpg'
        extract(seconds,frame);im=Image.open(frame).convert('RGB');tile=Image.new('RGB',(270,im.height+32),'#202020')
        tile.paste(im,(0,32));ImageDraw.Draw(tile).text((5,8),f'{i+1}: {shot["asset"]} {seconds:.1f}s',fill='white')
        thumbs.append(tile);records.append({'seconds':seconds,'file':frame.name,'shot':i+1})
    cols=6;tile_h=thumbs[0].height;sheet=Image.new('RGB',(270*cols,tile_h*math.ceil(len(thumbs)/cols)),'#202020')
    for i,tile in enumerate(thumbs):sheet.paste(tile,((i%cols)*270,(i//cols)*tile_h))
    sheet.save(out/'all-cuts.jpg')
    end_times=[shots[-1]['startMs']/1000+.05,timing['cues'][-1]['endMs']/1000,timing['durationMs']/1000-.2]
    for i,t in enumerate(end_times):extract(t,out/f'ending-{i+1}.jpg',540)
    report={'video_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'edit_plan_sha256':hashlib.sha256(plan.read_bytes()).hexdigest(),
            'cut_midpoints':records,'ending_seconds':end_times,'sheet':'all-cuts.jpg',
            'note':'Frames extracted; a person/agent must view them. Extraction is not visual approval or human listening.'}
    (out/'frames.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('Review actual rendered cuts:',out/'all-cuts.jpg')
    if (project/'direction-check.json').exists():
        import sys
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'trending'))
        from review_direction import review as review_direction
        review_direction(project)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=Path,required=True);a=p.parse_args();review(a.project)
