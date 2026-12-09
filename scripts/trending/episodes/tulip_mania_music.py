"""Original plucked chamber documentary score, not an authentic period recording."""
import sys,json
from pathlib import Path
import numpy as np,soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import mix,digest
STYLE='tulip-mania-original-plucked-chamber-v1'
def apply(p):
 voice,sr=sf.read(p/'voiceover.wav',dtype='float32');n=len(voice);music=np.zeros((n,2),np.float32);cues=json.loads((p/'timeline.json').read_text())['cues'];events=[]
 # Original sparse plucked figure; no tune, samples or score reused from another episode.
 pitches=[146.832,220.,293.665,329.628,261.626,196.]
 for beat,cue in enumerate(cues):
  start=cue['startMs']/1000;end=(cues[beat+1]['startMs']/1000 if beat+1<len(cues) else n/sr);step=1.55 if beat in [2,5] else 2.6 if beat<6 else 4.1
  for j,on in enumerate(np.arange(start+.2,end-.2,step)):
   hz=pitches[(beat*2+j)%len(pitches)];length=min(2.1,n/sr-on);a=round(on*sr);nn=min(n-a,round(length*sr));t=np.arange(nn)/sr
   # Short attack and decaying harmonic excitation evoke plucked strings, without sampling an instrument.
   env=(1-np.exp(-t/.006))*np.exp(-t/(.48 if beat<6 else .72))*np.clip((length-t)/.3,0,1)
   note=sum(np.sin(2*np.pi*hz*k*t)/(k**1.55) for k in range(1,7))*env
   strength=.6 if beat in [6,7,8,10,11] else 1
   music[a:a+nn,0]+=(note*.07*strength).astype(np.float32);music[a:a+nn,1]+=(note*.062*strength).astype(np.float32)
   events.append({'beat':beat,'seconds':float(on),'hz':hz,'intent':'Original chamber pluck; sparse after buyer withdrawal, measured historical closing.'})
 vrms=float(np.sqrt(np.mean(voice**2)));music*=vrms*.14/max(float(np.sqrt(np.mean(music**2))),1e-8)
 mix(p,music,sr,{'style':STYLE,'generator_sha256':digest(Path(__file__)),'provenance':'Original deterministic additive plucked synthesis, no samples, external recordings or reused musical composition. Historical evocation, not authentic period performance.','events':events,'sections':['collector curiosity','quicker trading anticipation','sparse reversal','quiet documentary qualification'],'limits':'No continuous listening or acoustic approval claimed.'})
if __name__=='__main__':apply(Path(sys.argv[1]))
