#!/usr/bin/env python3
"""Original, cue-directed acoustic piano score; preserve picture and narration.

Instrument samples: Alexander Holm, Salamander Grand Piano, CC BY 3.0.
The fetched files and license are hashed in outputs/bermuda/music/sample-license.json.
No existing song is used. This is an authored episode score, not a genre template.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import numpy as np
import soundfile as sf

ROOT=Path(__file__).resolve().parents[3]
ATTRIBUTION=('Piano instrument: Salamander Grand Piano by Alexander Holm, CC BY 3.0 '
             '(https://creativecommons.org/licenses/by/3.0/), hosted by Tonejs/audio. '
             'Samples decoded/resampled and arranged into an original score for this video; '
             'no existing song reused.')
SECTIONS=[
    (0,6,'curiosity',68,[[50,57,65],[46,53,62],[55,62,69],[45,52,64]],
     [[74,76,69,77],[74,72,69],[77,76,74,69],[76,73,69]],.88),
    (6,14,'clear maritime explanation',72,[[50,57,65],[53,60,69],[48,55,64],[55,62,69]],
     [[74,69,72],[72,69,65],[76,74,69],[74,72,69]],.72),
    (14,19,'careful laboratory question',66,[[50,57,64],[46,53,62],[55,62,69],[45,52,64]],
     [[74,76,69],[72,69],[77,76,74],[73,69]],.76),
    (19,24,'wave energy without horror',72,[[50,57,65],[46,53,62],[55,62,69],[45,52,64]],
     [[74,77,76,69],[72,74,69],[77,76,74,72],[76,73,69]],.84),
    (24,28,'evidence and quiet resolution',68,[[53,60,69],[48,55,64],[46,53,62],[50,57,65]],
     [[77,76,74],[76,72,69],[74,69,65],[69,65,62]],.66),
]


def digest(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def video_payload(path):
    return subprocess.run(['ffmpeg','-v','error','-i',str(path),'-map','0:v:0',
        '-c:v','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True).stdout.strip()


def instrument(sample_root,sr):
    license=json.loads((sample_root.parent/'sample-license.json').read_text())
    bank={}
    for item in license['files']:
        path=sample_root/item['file'];assert digest(path)==item['sha256']
        if path.suffix!='.mp3':continue
        name=path.stem;pitch={'A':9,'C':0,'Ds':3,'Fs':6}[name[:-1]]+12*(int(name[-1])+1)
        pcm=subprocess.run(['ffmpeg','-v','error','-i',str(path),'-ar',str(sr),'-ac','2',
            '-f','f32le','-'],capture_output=True,check=True).stdout
        a=np.frombuffer(pcm,dtype='<f4').reshape(-1,2).copy()
        active=np.flatnonzero(np.max(np.abs(a),axis=1)>.001)
        if len(active):a=a[max(0,int(active[0])-int(sr*.003)):]
        bank[pitch]=a
    cache={}
    def sample(midi):
        if midi not in cache:
            nearest=min(bank,key=lambda x:abs(x-midi));assert abs(nearest-midi)<=1
            a=bank[nearest];positions=np.arange(0,len(a)-1,2**((midi-nearest)/12))
            source=np.arange(len(a))
            cache[midi]=np.stack([np.interp(positions,source,a[:,c]) for c in range(2)],axis=1).astype(np.float32)
        return cache[midi]
    return sample


def compose(master,sample,sections=None,closing_pitches=None):
    voice,sr=sf.read(master/'voiceover.wav',dtype='float32');assert voice.ndim==1
    timing=json.loads((master/'timeline.json').read_text());cues=timing['cues']
    music=np.zeros((len(voice),2),np.float32);events=[];section_records=[]
    def note(pitch,start,hold,gain,pan=0):
        at=round(start*sr);raw=sample(pitch);n=min(len(raw),round((hold+1.1)*sr),len(voice)-at)
        if n<=0:return
        a=raw[:n].copy();t=np.arange(n)/sr
        # Keep the sampled hammer/transient; release the virtual key naturally.
        release=np.exp(-np.maximum(0,t-hold)/.34)
        attack=np.minimum(t/.003,1);a*=np.asarray(release*attack*gain,np.float32)[:,None]
        a[:,0]*=1-pan*.16;a[:,1]*=1+pan*.16;music[at:at+n]+=a
        events.append({'midi':pitch,'seconds':round(start,4),'key_hold':hold,'gain':gain})
    for first,last,name,bpm,chords,melodies,dynamic in (SECTIONS if sections is None else sections):
        begin=cues[first]['startMs']/1000+.12
        end=cues[last]['startMs']/1000 if last<len(cues) else cues[-1]['endMs']/1000
        beat=60/bpm;section_records.append({'first_beat':first,'end_beat':last,'start_s':begin,'end_s':end,'intent':name,'bpm':bpm})
        phrase=0;start=begin
        while start<end-1.6:
            chord=chords[phrase%len(chords)];melody=melodies[phrase%len(melodies)]
            note(chord[0],start,min(beat*3,end-start-.2),.62*dynamic,-.3)
            for k,pitch in enumerate(chord[1:]):
                pos=start+(k+1)*beat*.55
                if pos<end-.9:note(pitch,pos,min(beat*2.3,end-pos-.2),.30*dynamic,.1)
            offsets=[0,1.5,3.5,5.5]
            for k,pitch in enumerate(melody):
                pos=start+beat*(1+offsets[k])
                if pos<end-1:note(pitch,pos,min(beat*1.65,end-pos-.2),dynamic*(.48 if k%2 else .58),.25)
            if name=='wave energy without horror' and start+beat*4<end-1:
                note(chord[0]+12,start+beat*4,beat*1.4,.27,-.2)
            phrase+=1;start=begin+phrase*beat*8
    # Settle the opening question with the supplied closing voicing (D minor by default).
    end=cues[-1]['endMs']/1000
    for k,pitch in enumerate([50,57,65,74] if closing_pitches is None else closing_pitches):note(pitch,max(0,end-3.4)+k*.09,2.8,.32-k*.025)
    # Only quiet short room reflections, no synth pad, percussion or horror effect.
    dry=music.copy()
    for delay,gain in [(.071,.045),(.113,.03)]:
        n=round(delay*sr);music[n:]+=dry[:-n,::-1]*gain
    rms=float(np.sqrt(np.mean(music**2)));vrms=float(np.sqrt(np.mean(voice**2)))
    music*=vrms*.22/max(rms,1e-8)
    return music,sr,{'composition':'Original cue-directed solo acoustic piano','instrument_attribution':ATTRIBUTION,'sections':section_records,'events':events,'narration_rms_db':20*np.log10(max(vrms,1e-8))}


def mix(project,music,sr,metadata):
    voice,vsr=sf.read(project/'voiceover.wav',dtype='float32');assert sr==vsr and len(music)==len(voice)
    before_voice=digest(project/'voiceover.wav');video=project/'output.mp4'
    picture=video_payload(video)
    backup=project/'review/before-piano';backup.mkdir(exist_ok=True)
    for name in ['mix.json','delivery.json','editorial-observations.json']:
        source=project/name if name!='editorial-observations.json' else project/'review'/name
        if source.exists() and not (backup/name).exists():shutil.copyfile(source,backup/name)
    hop=max(1,round(sr*.02));points=[];gains=[];g=.45;voice_blocks=[]
    for a in range(0,len(voice),hop):
        talking=float(np.sqrt(np.mean(voice[a:a+hop]**2)))>.008
        target=.42 if talking else 1
        g+=(target-g)*(.4 if target<g else .035)
        points.append(a+hop/2);gains.append(g);voice_blocks.append(talking)
    envelope=np.interp(np.arange(len(voice)),points,gains).astype(np.float32)
    t=np.arange(len(voice))/sr;duration=len(voice)/sr
    fade=np.minimum(np.clip(t/.65,0,1),np.clip((duration-t)/1.6,0,1)).astype(np.float32)
    music=music*fade[:,None];bed=music*envelope[:,None];combined=voice[:,None]+bed
    master=min(1,.97/max(float(np.max(np.abs(combined))),1e-8));combined*=master
    sf.write(project/'score.wav',music,sr,subtype='PCM_16');sf.write(project/'mix.wav',combined,sr,subtype='PCM_16')
    temporary=project/'output-piano.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(video),'-i',str(project/'mix.wav'),
        '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',
        '-disposition:a:0','default','-movflags','+faststart',str(temporary)],check=True)
    assert video_payload(temporary)==picture,'Piano remix changed encoded picture'
    assert digest(project/'voiceover.wav')==before_voice,'Piano remix changed narration'
    temporary.replace(video)
    bed_rms=float(np.sqrt(np.mean(bed**2)));vrms=float(np.sqrt(np.mean(voice**2)))
    record={**metadata,'style':metadata.get('style','acoustic-piano-maritime'),'duration':duration,'voice_sha256':before_voice,
        'video_payload_before':picture,'video_payload_after':picture,'picture_stream_unchanged':True,
        'voice_file_unchanged':True,'master_gain':master,'score_sha256':digest(project/'score.wav'),
        'mix_sha256':digest(project/'mix.wav'),'peak_dbfs':20*np.log10(max(float(np.max(np.abs(combined))),1e-8)),
        'voice_rms_db':20*np.log10(max(vrms,1e-8)),'music_bed_rms_db':20*np.log10(max(bed_rms,1e-8)),
        'music_below_voice_db':20*np.log10(max(vrms,1e-8)/max(bed_rms,1e-8)),
        'ducking':'20 ms voice RMS blocks; fast attack and gradual release; no voice regeneration',
        'video_sha256':digest(video),'limits':'No continuous listening or acoustic approval is claimed.'}
    (project/'mix.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print('PIANO MIXED',project,'music below speech RMS:',round(record['music_below_voice_db'],1),'dB',flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT/'outputs/bermuda');a=p.parse_args();root=a.root.resolve()
    for lang in ('vi','en'):
        master=root/lang/'youtube/project'
        sample=instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate)
        music,sr,metadata=compose(master,sample)
        mix(master,music,sr,metadata)
        cues=json.loads((master/'timeline.json').read_text())['cues']
        for part,(first,last) in enumerate(((0,14),(14,28)),1):
            project=root/lang/f'shorts/part-{part:02d}/project';voice,vsr=sf.read(project/'voiceover.wav');assert vsr==sr
            at=round(cues[first]['startMs']*sr/1000);end=round(cues[last-1]['endMs']*sr/1000)
            excerpt=np.zeros((len(voice),2),np.float32);n=min(end-at,len(voice));excerpt[:n]=music[at:at+n]
            mix(project,excerpt,sr,{**metadata,'source_master':str(master.relative_to(root)),
                'source_score_sha256':digest(master/'score.wav'),'source_beat_range':[first,last],
                'music_excerpt':'Master composition excerpt with native part fades; ending hold may be silent.'})


if __name__=='__main__':main()
