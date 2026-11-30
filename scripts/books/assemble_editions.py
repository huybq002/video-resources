#!/usr/bin/env python3
"""Assemble approved narration cues into posting episodes and a native YouTube edition."""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil


def dump(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def assemble(pieces,summary,destination):
    import numpy as np
    import soundfile as sf
    destination.mkdir(parents=True,exist_ok=True)
    cache={};clips=[];cues=[];provenance=[];cursor=0;rate=None
    for source,index in pieces:
        source=Path(source)
        if source not in cache:
            timeline=json.loads((source/'timeline.json').read_text())
            audio,sr=sf.read(source/'voiceover.wav',dtype='float32')
            cache[source]=(timeline,audio,sr)
        timeline,audio,sr=cache[source]
        if rate is None: rate=sr
        if sr!=rate or audio.ndim!=1: raise ValueError('Narration must share a mono sample rate')
        original=timeline['cues'][index];last=index+1==len(timeline['cues'])
        a=round(original['startMs']*sr/1000)
        b=len(audio) if last else round(timeline['cues'][index+1]['startMs']*sr/1000)
        clip=audio[a:b]
        if not len(clip): raise ValueError('Empty source cue')
        start=round(cursor*1000/sr);delta=start-original['startMs'];cue=deepcopy(original)
        cue.update(index=len(cues)+1,startMs=start,endMs=original['endMs']+delta,requestedStartMs=start)
        cue['durMs']=cue['endMs']-cue['startMs']
        for word in cue.get('words',[]):
            word['startMs']+=delta;word['endMs']+=delta
        expected=summary['beats'][len(cues)]['narration']
        if cue['text']!=expected: raise ValueError(f'Cue text does not match summary: {source} cue {index}')
        clips.append(clip);cues.append(cue)
        provenance.append({'source':str(source),'cue_index':index,'source_start_sample':a,
                           'source_end_sample':b,'output_start_sample':cursor,
                           'source_audio_sha256':hashlib.sha256((source/'voiceover.wav').read_bytes()).hexdigest()})
        cursor+=len(clip)
    sf.write(destination/'voiceover.wav',np.concatenate(clips),rate,subtype='PCM_16')
    dump(destination/'timeline.json',{'audio':'voiceover.wav','durationMs':round(cursor*1000/rate),
         'sampleRate':rate,'language':summary.get('language', 'vi'),'cues':cues,'scenes':[]})
    dump(destination/'summary.json',summary);dump(destination/'audio_provenance.json',provenance)
    (destination/'script.txt').write_text('\n'.join(b['narration'] for b in summary['beats']),encoding='utf-8')
    print(destination,round(cursor/rate,2),'seconds',len(cues),'measured narration cues')


def build(root,source):
    patches=root/'voice-patches';patchdata=json.loads((patches/'summary.json').read_text())
    patchids={b['patch_id']:i for i,b in enumerate(patchdata['beats'])}
    def patch(key): return patches,patchids[key]
    # Backup before reassembling, so repeat invocations never cut from already edited audio.
    originals={}
    for n in (3,4):
        p=root/f'tiktok-{n:02d}'/'project';backup=root/f'voice-original-{n:02d}'
        if not backup.exists():
            backup.mkdir()
            for name in ('voiceover.wav','timeline.json','summary.json'): shutil.copy2(p/name,backup/name)
        originals[n]=backup
    old3=json.loads((originals[3]/'summary.json').read_text());oldplan=json.loads((source/'visuals-03.json').read_text())
    # Drop two redundant episode recaps left over from the earlier three-part outline.
    keep=[i for i in range(len(old3['beats'])) if i not in (4,5)]
    current3=deepcopy(old3);current3['beats']=[old3['beats'][i] for i in keep]
    if len(oldplan['beats'])!=len(keep):
        oldplan['beats']=[oldplan['beats'][i] for i in keep]
        dump(source/'visuals-03.json',oldplan)
    dump(source/'part-03.json',current3)
    assemble([(originals[3],i) for i in keep],current3,root/'tiktok-03/project')
    current4=json.loads((source/'part-04.json').read_text())
    assemble([(originals[4],i) if i<len(current4['beats'])-1 else patch('tiktok-04-final')
              for i in range(len(current4['beats']))],current4,root/'tiktok-04/project')
    allbeats=[];allplans=[];pieces=[];chapters=[]
    for n in range(1,5):
        project=root/f'tiktok-{n:02d}'/'project';d=json.loads((project/'summary.json').read_text())
        plan=json.loads((source/('visuals.json' if n==1 else f'visuals-{n:02d}.json')).read_text())
        chapters.append({'beat_index':len(allbeats),'title':d['series']['title']})
        for i,beat in enumerate(d['beats']):
            key=None
            if n==1 and i==len(d['beats'])-1: key='youtube-part1-end'
            if n in (2,3,4) and i==0: key=f'youtube-part{n}-start'
            if n==4 and i==len(d['beats'])-1: key='youtube-final'
            beat=deepcopy(beat)
            if key:
                where=patch(key);beat['narration']=patchdata['beats'][where[1]]['narration']
            else: where=(project,i)
            allbeats.append(beat);pieces.append(where);allplans.append(plan['beats'][i])
    book=json.loads((source/'part-01.json').read_text())
    summary={k:book[k] for k in ('title','author','sources')}
    summary.update(video_format='youtube',caption='Nhà giả kim — tóm tắt trọn hành trình và bình luận. Có tiết lộ nội dung; không phải sách nói. Kịch bản và minh họa nguyên bản; giọng đọc AI (VieNeu).',beats=allbeats)
    dest=root/'youtube/project';assemble(pieces,summary,dest)
    dump(source/'youtube.json',summary);dump(source/'visuals-youtube.json',{'book':'nha-gia-kim','beats':allplans})
    timing=json.loads((dest/'timeline.json').read_text())
    for chapter in chapters: chapter['startMs']=timing['cues'][chapter['beat_index']]['startMs']
    dump(root/'youtube/chapters.json',chapters)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True);p.add_argument('--source',type=Path,required=True);a=p.parse_args();build(a.root,a.source)
