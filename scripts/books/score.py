#!/usr/bin/env python3
"""Synthesize an original instrumental score and duck it under approved VieNeu speech."""
import argparse
import json
from pathlib import Path
import subprocess

import numpy as np
import soundfile as sf


def fade_at(indices,length,sr):
    # Float64 matters for long videos: descending float32 arange loses single-sample
    # precision above 2**24 and can produce a negative, massively amplified tail.
    indices=np.asarray(indices,dtype=np.float64)
    return (np.clip(indices/(sr*2.5),0,1)*
            np.clip((length-1-indices)/(sr*3.5),0,1)).astype(np.float32)


def score(project,style=None):
    summary=json.loads((project/'summary.json').read_text())
    style=style or summary.get('score_style') or ('comedy' if summary.get('genre')=='storytelling' else 'book')
    if style not in ('book','comedy','drama'):raise ValueError('Unknown score style')
    voice,sr=sf.read(project/'voiceover.wav',dtype='float32')
    if voice.ndim!=1: raise ValueError('Expected mono approved narration')
    length=len(voice);duration=length/sr;music=np.zeros((length,2),dtype=np.float32)
    bpm=108 if style=='comedy' else 66 if style=='drama' else 76;beat=60/bpm
    chords=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]] if style=='comedy' else [[50,57,62,65],[46,53,58,62],[53,60,65,69],[48,55,60,64]]
    cues=json.loads((project/'timeline.json').read_text())['cues'] if style=='drama' else None
    direction=summary.get('score_direction',{})
    quiet_index=direction.get('quiet_beat');warm_index=direction.get('warm_from_beat')
    for index in (quiet_index,warm_index):
        if index is not None and (type(index) is not int or cues is None or not 0<=index<len(cues)):
            raise ValueError('Score direction needs a valid zero-based beat index in a drama')
    confession=cues[quiet_index] if quiet_index is not None else None
    def note(midi,start,seconds,gain,pan=0,pluck=True):
        a=round(start*sr);n=min(round(seconds*sr),length-a)
        if n<=0:return
        t=np.arange(n,dtype=np.float32)/sr;freq=440*2**((midi-69)/12)
        wave=np.sin(2*np.pi*freq*t)+.22*np.sin(4*np.pi*freq*t)+.07*np.sin(6*np.pi*freq*t)
        env=np.minimum(t/.025,1)*np.minimum((seconds-t)/.18,1)
        env*=np.exp(-t/(.45 if style=='comedy' else 1.2)) if pluck else .5+.5*np.sin(np.pi*np.clip(t/seconds,0,1))
        signal=(wave*env*gain).astype(np.float32)
        music[a:a+n,0]+=signal*(1-pan*.35);music[a:a+n,1]+=signal*(1+pan*.35)
    bars=int(duration/(beat*4))+1
    for bar in range(bars):
        chord=chords[bar%4];start=bar*beat*4
        # Dramatic arc: tense sparse minor harmony, near-silence at the confession,
        # then a warmer final return. Cue times follow the actual narration.
        if style=='drama':
            if confession and confession['startMs']/1000 <= start < confession['endMs']/1000:continue
            if warm_index is not None and start >= cues[warm_index]['startMs']/1000:
                chord=[[48,55,60,64],[53,60,65,69]][bar%2]
        for k,midi in enumerate(chord):
            note(midi,start+k*.035,beat*4+.4,.035,pan=(k-1.5)/2,pluck=False)
        note(chord[0]-12,start,beat*1.8,.10)
        for k in range(8 if style=='comedy' else 4):
            spacing=beat*.5 if style=='comedy' else beat
            note(chord[[0,2,1,3,2,1,3,2][k]]+12,start+k*spacing,beat*1.5,.095 if style=='comedy' else .07,pan=(-1 if k%2 else 1)*.7)
    rms=float(np.sqrt(np.mean(music**2)))
    music*=.035/max(rms,1e-8)
    if confession:
        a=confession['startMs']/1000;b=confession['endMs']/1000
        points=[max(0,a-.25),a,b,b+.5]
        music*=np.interp(np.arange(length)/sr,points,[1,.12,.12,1]).astype(np.float32)[:,None]
    # Smooth voice-driven ducking on 100 ms blocks; no external music or paid service.
    hop=max(1,int(sr*.1));centres=[];gains=[];gain=.55
    for a in range(0,length,hop):
        speech=float(np.sqrt(np.mean(voice[a:a+hop]**2)))>.008
        target=.5 if speech else 1.0
        gain+= (target-gain)*(.75 if target<gain else .2)
        centres.append(a+hop/2);gains.append(gain)
    envelope=np.interp(np.arange(length),centres,gains).astype(np.float32)
    fade=fade_at(np.arange(length),length,sr)
    bed=music*(envelope*fade)[:,None]
    mix=voice[:,None]+bed
    peak=float(np.max(np.abs(mix)));master=min(1,.97/max(peak,1e-8));mix*=master
    sf.write(project/'score.wav',music*fade[:,None],sr,subtype='PCM_16')
    sf.write(project/'mix.wav',mix,sr,subtype='PCM_16')
    # If picture already exists, replace audio by stream copy; never rerender the picture.
    video=project/'output.mp4'
    if video.exists():
        temporary=project/'output-scored.mp4'
        subprocess.run(['ffmpeg','-y','-v','error','-i',str(video),'-i',str(project/'mix.wav'),
                        '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k',
                        '-ar','48000','-ac','2','-disposition:a:0','default','-movflags','+faststart',str(temporary)],check=True)
        temporary.replace(video)
    (project/'mix.json').write_text(json.dumps({'style':style,'bpm':bpm,'duration':duration,
          'music':'Original procedural composition; synthesized locally, no sampled recording',
          'ducking':'Voice RMS on 100 ms windows with smoothed gain','master_gain':master,
          'voice_rms_db':float(20*np.log10(max(float(np.sqrt(np.mean(voice**2))),1e-8))),
          'music_bed_rms_db':float(20*np.log10(max(float(np.sqrt(np.mean(bed**2))),1e-8))),
          'mix_peak_db':float(20*np.log10(max(float(np.max(np.abs(mix))),1e-8)))},indent=2))
    print(f'Original {style} score mixed for {duration:.2f}s')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=Path,required=True);p.add_argument('--style',choices=['book','comedy','drama']);a=p.parse_args();score(a.project,a.style)
