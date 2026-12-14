"""Original spacious, nonrhythmic rogue-planet score; synthetic instruments only.

One slowly opening harmony rather than a tune. Thermal section adds warmth,
observational section thins the texture, conclusion lets the reserve fade away.
No sampled recording, percussion, horror riser, or purported space sound.
"""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import mix,digest
STYLE='interstellar-thermal-ambient-v1'
SECTIONS=[(0,3,'isolated wandering world',[130.8128,195.9977],.68),(3,6,'stored internal warmth',[130.8128,164.8138,195.9977],.83),(6,10,'careful observational evidence',[130.8128,195.9977],.50),(10,12,'conditional model and finite-heat resolution',[130.8128,195.9977,261.6256],.58)]
def compose(master):
 voice,sr=sf.read(master/'voiceover.wav',dtype='float32');n=len(voice);t=np.arange(n,dtype=np.float64)/sr;music=np.zeros((n,2),np.float32);cues=json.loads((master/'timeline.json').read_text())['cues'];duration=n/sr;sections=[];events=[]
 for a,b,name,frequencies,strength in SECTIONS:
  begin=cues[a]['startMs']/1000;end=cues[b]['startMs']/1000 if b<len(cues) else duration
  # Crossfade four seconds across harmonic changes, no transient or drum pulse.
  env=np.clip((t-begin+1.6)/3.2,0,1)*np.clip((end+1.6-t)/3.2,0,1)*strength
  for j,hz in enumerate(frequencies):
   shimmer=.9+.08*np.sin(2*np.pi*.029*t+j)
   for channel,detune in [(0,-.012),(1,.012)]:
    tone=np.sin(2*np.pi*(hz+detune)*t+j*.4)+.10*np.sin(2*np.pi*hz*2*t+j)
    music[:,channel]+=(tone*env*shimmer/(len(frequencies)*(1+j*.28))).astype(np.float32)
  sections.append({'start':begin,'end':end,'name':name,'frequencies_hz':frequencies,'intensity':strength})
 for beat,hz in [(0,391.995),(3,329.628),(4,261.626),(6,391.995),(9,523.251),(11,261.626)]:
  at=cues[beat]['startMs']/1000+.5;length=min(4.5,duration-at);a=round(at*sr);count=min(n-a,round(length*sr));u=np.arange(count,dtype=np.float64)/sr
  env=np.sin(np.pi*np.clip(u/length,0,1))**2*np.exp(-u/3.5)
  for c in range(2):music[a:a+count,c]+=(np.sin(2*np.pi*(hz+c*.018)*u)*env*.13).astype(np.float32)
  events.append({'beat':beat,'time':at,'duration':length,'frequency_hz':hz,'kind':'long-attack harmonic swell; non-diegetic score'})
 vrms=float(np.sqrt(np.mean(voice**2)));rms=float(np.sqrt(np.mean(music**2)));music*=vrms*.105/max(rms,1e-9)
 return music,sr,{'style':STYLE,'composition':'Original spacious additive instrumental; isolated open fifth, warmer internal-heat third, thinner evidence bed and releasing conclusion','sections':sections,'events':events,'provenance':'Entirely original additive synthesis; no external samples, recordings or existing song.','generator_sha256':digest(Path(__file__)),'direction':'Four measured narration-cue sections, no horror/drums/bright tune; deliberately subdued below speech. No acoustic listening approval claimed.'}
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master)
 if cut!='youtube':
  a,b=(0,6) if cut.endswith('01') else (6,12);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000)
  voice,vsr=sf.read(p/'voiceover.wav');assert vsr==sr;out=np.zeros((len(voice),2),np.float32);count=min(end-start,len(voice));out[:count]=music[start:start+count];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/rogue-planets'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
