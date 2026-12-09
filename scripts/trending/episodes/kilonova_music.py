"""Seeds of Heavy Light: new sparse bowed-harmonic and metallic-overtone score."""
import sys,json,math
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).parent))
from bermuda_piano import mix,digest
STYLE='kilonova-seeds-of-heavy-light-v1'
def apply(p):
 voice,sr=sf.read(p/'voiceover.wav',dtype='float32');cues=json.loads((p/'timeline.json').read_text())['cues'];music=np.zeros((len(voice),2),np.float32);events=[];sections=[]
 def tone(at,hz,dur,amp,kind):
  pos=round(at*sr);n=min(round(dur*sr),len(voice)-pos)
  if n<=0:return
  t=np.arange(n)/sr;d=n/sr;env=np.minimum(t/.7,1)*np.minimum((d-t)/1.4,1);env=np.clip(env,0,1)**1.6
  if kind=='bowed':
   wave=sum((1/(j*j))*np.sin(2*np.pi*hz*j*t+.009*j*np.sin(2*np.pi*4.1*t)) for j in range(1,6));wave*=env*(.9+.1*np.sin(2*np.pi*.16*t))
  else:
   wave=(np.sin(2*np.pi*hz*t)+.22*np.sin(2*np.pi*hz*2.76*t)+.08*np.sin(2*np.pi*hz*5.4*t))*np.exp(-t*.85)*np.minimum(t/.035,1)*np.minimum((d-t)/.4,1)
  music[pos:pos+n,0]+=wave*amp;music[pos:pos+n,1]+=wave*amp*(.96 if kind=='bowed' else .88)
  events.append({'time':at,'duration':d,'frequency':hz,'kind':kind,'gain':amp})
 for i,c in enumerate(cues):
  start=c['startMs']/1000;end=cues[i+1]['startMs']/1000 if i+1<len(cues) else len(voice)/sr;dur=end-start
  intent=['Question on material origins','Fusion boundary with restrained tension','Slow rise into orbital energy loss','Near-silent capture explanation','Near-silent beta explanation','Low swell into radioactive ejecta','Sparse evidence reading without percussion','Mixing and a later generation','Warm return to the familiar metal'][i]
  sections.append({'beat':i,'start':start,'end':end,'intent':intent})
  if i in (3,4):
   # Deliberate acoustic space for neutron versus proton distinction.
   tone(start+.6,146.832,3,.10,'bowed');continue
  level=[.32,.25,.39,.1,.1,.30,.13,.27,.33][i]
  root=[146.832,130.813,164.814,146.832,146.832,146.832,146.832,174.614,146.832][i]
  tone(start+.35,root,min(dur-1.0,8.5),level,'bowed')
  if dur>7:tone(start+dur*.46,root*1.5,min(dur*.48,7.2),level*.48,'bowed')
  if i not in (1,6):
   for j,f in enumerate([293.665,349.228,440,329.628,293.665]):
    at=start+1.3+j*max(1.9,(dur-4)/5)
    if at<end-1.6:tone(at,f,2.4,level*.22,'metallic-overtone')
 vrms=np.sqrt(np.mean(voice**2));music*=vrms*.105/max(np.sqrt(np.mean(music**2)),1e-9)
 mix(p,music,sr,{'style':STYLE,'composition':'Seeds of Heavy Light: new five-note material motif, sparse bowed harmonic-like tones and soft metallic overtones; no piano or drums; separate near-silent mechanism cues','sections':sections,'events':events,'generator_sha256':digest(Path(__file__)),'provenance':'Original additive synthesis for this episode; no external samples, existing song, NASA source audio or Killer Tracks recording. Instrument descriptions are timbral intentions, not recorded cello or vibraphone.','limits':'No continuous listening or acoustic aesthetic approval; actual isolated and mixed previews exported.'})
if __name__=='__main__':apply(Path(sys.argv[1]))
