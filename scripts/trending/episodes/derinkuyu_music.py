"""Original restrained chamber plucks/wooden pulse for archaeological inspection."""
import sys,json
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).parent))
from bermuda_piano import mix,digest
STYLE='derinkuyu-carved-chamber-v1'
def apply(p):
 voice,sr=sf.read(p/'voiceover.wav',dtype='float32');music=np.zeros((len(voice),2),np.float32);cues=json.loads((p/'timeline.json').read_text())['cues'];events=[];sections=[]
 for a,b,name,level in [(0,3,'separated plucks for discovery',.6),(3,6,'measured infrastructure inspection',.75),(6,7,'quiet stone closure',.18),(7,9,'connected refuge and grounded resolution',.55)]:
  start=cues[a]['startMs']/1000;end=cues[b]['startMs']/1000 if b<len(cues) else len(voice)/sr;sections.append({'start':start,'end':end,'intent':name})
  for j,at in enumerate(np.arange(start+.25,end-1,60/56*2)):
   hz=[146.832,220,261.626,195.998][j%4];n=min(round(sr*2.2),len(voice)-round(at*sr));t=np.arange(n)/sr
   # Deliberately damped string-like tone, no borrowed recording or period-authentic claim.
   tone=(np.sin(2*np.pi*hz*t)+.3*np.sin(2*np.pi*hz*2*t)+.12*np.sin(2*np.pi*hz*3*t))*np.exp(-t*2.3)*np.minimum(t/.012,1)*level
   if a==3:tone+=.045*np.sin(2*np.pi*82*t)*np.exp(-t*28)*np.minimum(t/.006,1)
   pos=round(at*sr);music[pos:pos+n,0]+=tone;music[pos:pos+n,1]+=tone*.93;events.append({'time':float(at),'hz':hz,'kind':'original damped pluck and subtle wood-like pulse'})
 vrms=np.sqrt(np.mean(voice**2));music*=vrms*.12/max(np.sqrt(np.mean(music**2)),1e-9)
 mix(p,music,sr,{'style':STYLE,'composition':'Original Carved Refuge: damped chamber plucks, sparse56bpm wooden pulse, near-silent stone closure, releasing final interval','sections':sections,'events':events,'generator_sha256':digest(Path(__file__)),'provenance':'Original additive synthesis; no external samples or existing song. Instruments are illustrative, not historical reconstruction.','limits':'No listening or acoustic suitability approval claimed.'})
if __name__=='__main__':apply(Path(sys.argv[1]))
