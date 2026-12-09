"""New original deep-space/crystal cue: low airy harmonic bed, sparse soft resonances.
No piano, percussion, sampled recordings, existing songs or asserted planetary sound.
"""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import mix,digest
STYLE='deep-interior-crystalline-ambient-diamond-v1'
def compose(master):
 voice,sr=sf.read(master/'voiceover.wav',dtype='float32');n=len(voice);t=np.arange(n,dtype=np.float64)/sr;timing=json.loads((master/'timeline.json').read_text());cues=timing['cues'];duration=n/sr;music=np.zeros((n,2),np.float32)
 # Slow open fifths in a low, soft register. No beat, sentimental chord cadence or horror glissando.
 for j,hz in enumerate([82.4069,123.4708,246.9417]):
  amp=(.65+.17*np.sin(math_tau*(.018+j*.007)*t+j*1.7))/(1+j*1.1)
  for c in (0,1):
   phase=math_tau*(hz+c*.012)*t+j*.71;music[:,c]+=(amp*(np.sin(phase)+.075*np.sin(phase*2))).astype(np.float32)
 # Cue-dependent texture opens during crystal assembly, tightens for apparatus/evidence,
 # and softens at the qualified conclusion. These are music, never diegetic physics.
 anchors=[0,cues[4]['startMs']/1000,cues[7]['startMs']/1000,cues[8]['startMs']/1000,cues[11]['startMs']/1000,cues[14]['startMs']/1000,duration]
 levels=[.70,.85,.75,.60,.68,.48,.35];music*=np.interp(t,anchors,levels).astype(np.float32)[:,None]
 events=[]
 for beat,hz,length in [(0,493.883,4.2),(5,739.989,3.1),(6,987.767,3.8),(9,554.365,2.7),(10,830.609,3.4),(15,493.883,4.5)]:
  onset=cues[beat]['startMs']/1000+.65;a=round(onset*sr);count=min(n-a,round(length*sr));u=np.arange(count)/sr;env=(1-np.exp(-u/.42))*np.exp(-u/1.35)*np.clip((length-u)/.7,0,1)
  resonance=(np.sin(math_tau*hz*u)+.11*np.sin(math_tau*hz*1.997*u))*env*.105
  music[a:a+count,0]+=resonance.astype(np.float32);music[a:a+count,1]+=(resonance*.83).astype(np.float32);events.append({'beat':beat,'time':onset,'frequency_hz':hz,'duration':length,'intent':'soft crystal-like musical resonance; not a planetary sound recording'})
 vrms=float(np.sqrt(np.mean(voice**2)));music*=vrms*.12/max(float(np.sqrt(np.mean(music**2))),1e-9)
 return music,sr,{'style':STYLE,'composition':'Original low airy fifths and six sparse soft crystalline resonances; no piano, drums, lead melody, horror effect or existing music','provenance':'Original deterministic additive synthesis, no external recordings or samples','generator_sha256':digest(Path(__file__)),'events':events,'sections':[{'start':a,'intensity':v} for a,v in zip(anchors,levels)],'direction':'Cold depth and investigative curiosity, lower intensity during evidence and qualified conclusion. Acoustic suitability remains for human audition; no listening claim.'}
math_tau=2*np.pi
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master)
 if cut!='youtube':
  a,b=(0,8) if cut.endswith('01') else (8,16);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert vsr==sr;out=np.zeros((len(voice),2),np.float32);count=min(end-start,len(voice));out[:count]=music[start:start+count];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 q=argparse.ArgumentParser();q.add_argument('--root',type=Path,default=Path('outputs/diamond-rain'));q.add_argument('--language',required=True);q.add_argument('--edition',required=True);a=q.parse_args();apply(a.root,a.language,a.edition)
