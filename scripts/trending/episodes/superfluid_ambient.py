"""Original restrained cold-lab ambient bed, replacing owner-rejected piano.

Pure additive synthesis: slow soft pads, sparse glass-like accents, no tune/drums,
external recordings or sampled instruments. Preserve encoded picture and narration.
"""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import mix,digest

STYLE='cold-lab-ambient-superfluid-v2'
SECTIONS=[(0,3,'cold apparatus and discovery',.8),(3,6,'magnified surface flow',1.0),(6,9,'finite liquid transfer',.8),(9,12,'limits and quiet resolution',.7)]

def compose(master):
 voice,sr=sf.read(master/'voiceover.wav',dtype='float32');n=len(voice);t=np.arange(n,dtype=np.float64)/sr
 timing=json.loads((master/'timeline.json').read_text());cues=timing['cues'];duration=n/sr
 music=np.zeros((n,2),np.float32);sections=[];events=[]
 # One stable open voicing: no emotive chord progression or recurring melody.
 for j,hz in enumerate([146.832,220.0,329.628]):
  soft=(.72+.18*np.sin(2*np.pi*(.045+j*.009)*t+j))
  harmonic=np.sin(2*np.pi*hz*t+j*.6)+.12*np.sin(2*np.pi*hz*2*t+j*.2)
  left=harmonic*soft/(j+1);right=(np.sin(2*np.pi*(hz+.025)*t+j*.6)+.12*np.sin(2*np.pi*(hz*2+.03)*t+j*.2))*soft/(j+1)
  music[:,0]+=left.astype(np.float32);music[:,1]+=right.astype(np.float32)
 gain=np.ones(n,np.float32)
 for a,b,name,strength in SECTIONS:
  start=cues[a]['startMs']/1000;end=cues[b]['startMs']/1000 if b<len(cues) else duration
  sections.append({'start':start,'end':end,'name':name,'intensity':strength});gain[round(start*sr):round(end*sr)]=strength
 # Smooth cue-state intensity so scene boundaries do not click or pump.
 anchors=[0]+[s['start'] for s in sections[1:]]+[duration]
 levels=[sections[0]['intensity']]+[s['intensity'] for s in sections[1:]]+[sections[-1]['intensity']]
 gain=np.interp(t,anchors,levels).astype(np.float32);music*=gain[:,None]
 for k,beat in enumerate([0,4,5,7,9,11]):
  onset=cues[beat]['startMs']/1000+.35;length=min(2.8,duration-onset);a=round(onset*sr);count=min(n-a,round(length*sr));u=np.arange(count,dtype=np.float64)/sr
  # Soft attack/short decay, band-limited harmonics below 2 kHz. Illustrative music,
  # not purported sound from microscopic film, cooling apparatus or real droplets.
  envelope=(1-np.exp(-u/.24))*np.exp(-u/1.0)*np.clip((length-u)/.5,0,1)
  hz=587.33 if beat in (0,5,11) else 440.0
  tone=(np.sin(2*np.pi*hz*u)+.16*np.sin(2*np.pi*hz*2.01*u))*envelope*.18
  music[a:a+count,0]+=tone.astype(np.float32);music[a:a+count,1]+=tone.astype(np.float32)*.94
  events.append({'beat':beat,'time':onset,'duration':length,'kind':'soft glass-like accent','frequency_hz':hz})
 vrms=float(np.sqrt(np.mean(voice**2)));rms=float(np.sqrt(np.mean(music**2)));music*=vrms*.13/max(rms,1e-9)
 return music,sr,{'style':STYLE,'composition':'Original cold-lab additive ambient bed: stable soft open pad, six sparse glass-like accents, no piano/drums/lead melody','sections':sections,'events':events,'provenance':'Entirely original deterministic additive synthesis; no external samples or recordings.','generator_sha256':digest(Path(__file__)),'direction':'Low, steady support under explanation; subtle accents at discovery, film route, droplet and resolution. No claim of acoustic listening approval.'}

def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master)
 if cut!='youtube':
  a,b=(0,6) if cut.endswith('01') else (6,12);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000)
  voice,vsr=sf.read(p/'voiceover.wav');assert vsr==sr;out=np.zeros((len(voice),2),np.float32);count=min(end-start,len(voice));out[:count]=music[start:start+count];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/superfluid'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
