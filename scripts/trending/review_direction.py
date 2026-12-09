#!/usr/bin/env python3
"""Extract acting phases and transition samples from the ACTUAL rendered video.

Extraction is evidence to inspect, not visual approval or a claim of human listening.
"""
import argparse
import json
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw
from direction import digest, verify_project


def expected_samples(plan, version=2):
    if version not in (1,2):raise ValueError('Unsupported direction sampling version')
    samples=[]
    for shot in plan['shots']:
        phases=shot['acting'].get('phases',[]) if shot['framing'] not in ('insert','diagram') else []
        if phases:
            points=[((phase['at']+(phases[j+1]['at'] if j+1<len(phases) else 1))/2,phase['stage'])
                    for j,phase in enumerate(phases)]
        else:
            # Sample an actual before state, not the midpoint of the old .1–.8
            # interval (which was already 45% through the action).
            points=[(.05,'object-before'),(.5,'object-middle'),(.95,'object-after')]
        for m in shot.get('motion',[]):
            if not any(abs(f-m['end'])<.015 for f,_ in points):
                points.append((m['end'],'contact '+m['target']))
        for contact in shot.get('scene_graph',{}).get('contacts',[]):
            points.append((contact['at'],'rest '+contact['target']+' on '+contact['support']))
        performance=shot.get('performance',{})
        for key in performance.get('keys',[]):
            fraction=min(key['at'],.995)
            points.append((fraction,'performance '+key['intent']))
        for contact in performance.get('contacts',[]):
            points.append(((contact['start']+contact['end'])/2,'pinned '+contact['hand']))
        for actor in shot.get('ensemble',[]):
            for key in actor['performance']['keys']:
                points.append((min(key['at'],.995),'actor '+actor['id']+' '+key['intent']))
            for contact in actor['performance'].get('contacts',[]):
                points.append(((contact['start']+contact['end'])/2,'actor '+actor['id']+' pinned '+contact['hand']))
        for fraction,label in sorted(points):
            milliseconds=shot['startMs']+(shot['endMs']-shot['startMs'])*fraction
            if version>=2:
                # A 30fps decode seeks to a frame at/after the requested time.
                # Leave >one frame before the cut, including motion.end=1.
                margin=min(40,(shot['endMs']-shot['startMs'])/2)
                milliseconds=min(milliseconds,shot['endMs']-margin)
            samples.append({'seconds':milliseconds/1000,'label':shot['id']+' '+label})
    for t in plan.get('transitions',[]):
        for f in (.05,.5,.95):
            samples.append({'seconds':(t['startMs']+(t['endMs']-t['startMs'])*f)/1000,'label':t['type']+' '+str(f)})
    return samples


def review(project, source=None):
    project=Path(project);verify_project(project)
    source=Path(source) if source else project/'output.mp4'
    plan=json.loads((project/'edit-plan.json').read_text())
    out=project/'review/direction';out.mkdir(parents=True,exist_ok=True)
    samples=expected_samples(plan)
    sheets=[];tiles=[];tile_w=384;tile_h=None
    def flush():
        if not tiles:return
        sheet=Image.new('RGB',(tile_w*3,tile_h*((len(tiles)+2)//3)),'#203040')
        for i,tile in enumerate(tiles):sheet.paste(tile,((i%3)*tile_w,(i//3)*tile_h))
        name=f'sheet-{len(sheets)+1:03d}.jpg';sheet.save(out/name);sheets.append(name);tiles.clear()
    for i,sample in enumerate(samples):
        file=f'frame-{i+1:04d}.jpg'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(sample['seconds']),'-i',str(source),
                        '-frames:v','1',str(out/file)],check=True)
        # Keep the evidence at encoded resolution. A small sheet can hide a
        # clipped page heading or late moving-object/text collision; only the
        # sheet thumbnail should be downscaled, never the saved source frame.
        im=Image.open(out/file).convert('RGB')
        sample['dimensions']=list(im.size)
        im=im.resize((tile_w,round(im.height*tile_w/im.width)))
        tile_h=im.height+36
        tile=Image.new('RGB',(tile_w,tile_h),'#203040');tile.paste(im,(0,36))
        ImageDraw.Draw(tile).text((5,10),f'{sample["seconds"]:.2f}s {sample["label"]}',fill='white')
        tiles.append(tile);sample.update(file=file,sha256=digest(out/file))
        if len(tiles)==18:flush()
    flush()
    (out/'frames.json').write_text(json.dumps({'status':'extracted-not-visually-approved',
      'sampling_version':2,'frame_resolution':'native','video_sha256':digest(source),'direction_sha256':digest(project/'direction-check.json'),
      'samples':samples,'sheets':sheets,'sheet_sha256':{name:digest(out/name) for name in sheets},
      'limitations':'View images and verify story/facts; frame extraction does not prove good acting or scientific accuracy.'},ensure_ascii=False,indent=2)+'\n')
    print(f'Actual directing samples: {len(samples)} frames, {len(sheets)} sheets at {out}')


def verify_review(project):
    project=Path(project);out=project/'review/direction'
    report=json.loads((out/'frames.json').read_text())
    if report.get('video_sha256')!=digest(project/'output.mp4') or report.get('direction_sha256')!=digest(project/'direction-check.json'):
        raise ValueError('Direction review is stale; extract frames from the current video')
    if not report.get('samples') or not report.get('sheets'):raise ValueError('Missing actual direction snapshots')
    expected=expected_samples(json.loads((project/'edit-plan.json').read_text()),report.get('sampling_version',1))
    actual=report['samples']
    if (len(actual)!=len(expected) or any(a.get('label')!=e['label']
            or type(a.get('seconds')) not in (int,float) or a['seconds']!=e['seconds']
            for a,e in zip(actual,expected))):
        raise ValueError('Direction snapshots must cover every planned acting phase and transition')
    if len({(out/s['file']).resolve() for s in actual})!=len(actual):
        raise ValueError('Direction snapshots must use distinct frame files')
    for name in report['sheets']:
        path=(out/name).resolve()
        if not path.is_relative_to(out.resolve()) or not path.is_file() or digest(path)!=report.get('sheet_sha256',{}).get(name):
            raise ValueError('Missing or changed direction contact sheet')
    native_size=None
    if report.get('frame_resolution')=='native':
        streams=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0',
            '-show_entries','stream=width,height','-of','json',str(project/'output.mp4')],
            capture_output=True,text=True,check=True).stdout)['streams']
        native_size=[streams[0]['width'],streams[0]['height']]
    for item in report['samples']:
        path=(out/item['file']).resolve()
        if not path.is_relative_to(out.resolve()) or not path.is_file() or digest(path)!=item['sha256']:
            raise ValueError('Missing or changed direction snapshot')
        if report.get('frame_resolution')=='native':
            with Image.open(path) as im:
                if list(im.size)!=item.get('dimensions') or list(im.size)!=native_size:
                    raise ValueError('Direction snapshot dimensions changed')
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=Path,required=True)
    p.add_argument('--source',type=Path,help='Optional explicit silent-preview source; never production approval')
    a=p.parse_args();review(a.project,a.source)
