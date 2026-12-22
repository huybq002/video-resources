"""Sun / quantum-tunnelling score: warm A-based drone (the Sun), a tense minor-second cluster in the hook, wall-like low pulses at the barrier,
sparse pentatonic bells for the history, a 'pass-through' sweep that dips and re-emerges for the tunnelling beat, two converging arpeggios for the
Gamow peak, ticking staccato blips and a long waiting pad for the rare collisions, a rising shimmer for the scale beat and a warm A major close.
Original additive synthesis, no samples. Apply AFTER the picture render."""
import sys,math
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).parent))
from bermuda_piano import mix,digest
import json
STYLE='sun-tunneling-warm-drone-v1'
A1,E2,A2,B2f,A3,C4s,E4,A4,B4,D5,E5,A5=55.0,82.41,110.0,116.54,220.0,277.18,329.63,440.0,493.88,587.33,659.25,880.0
def apply(p):
 voice,sr=sf.read(p/'voiceover.wav',dtype='float32');tl=json.loads((p/'timeline.json').read_text());cues=tl['cues'];n=len(voice);dur=n/sr;N=len(cues)
 t=np.arange(n)/sr;music=np.zeros((n,2),np.float32);events=[];sections=[]
 starts=[c['startMs']/1000 for c in cues]+[dur]
 def put(sig,pan,at=0):
  ang=(np.asarray(pan)+1)*math.pi/4;l=np.cos(ang);r=np.sin(ang);k=min(len(sig),n-at)
  if k<=0:return
  music[at:at+k,0]+=sig[:k]*(l if np.ndim(l)==0 else l[:k]);music[at:at+k,1]+=sig[:k]*(r if np.ndim(r)==0 else r[:k])
 def env(a,b,v):return v
 # 1) the Sun: warm drone A1/E2/A2 with a slow breathing swell that follows the story
 xs=[0]+starts[1:N]+[dur];vals=[.5,.55,.5,.6,.8,.55,.9,.75,.45][:N+1] if N==8 else [.6]*(N+1)
 swell=np.interp(t,xs,vals)*(1+.12*np.sin(2*np.pi*.17*t))
 drone=(np.sin(2*np.pi*A1*t)+.7*np.sin(2*np.pi*E2*t+.3)+.5*np.sin(2*np.pi*A2*t)+.25*np.sin(2*np.pi*A2*1.502*t))*swell
 put(drone*.2,.25*np.sin(2*np.pi*t/14.0));events.append({'kind':'drone','hz':[A1,E2,A2],'breath':'0.17 Hz'})
 # 2) hook: tense A2/B-flat cluster that swells for 2.4 s, then clears
 k=int(2.4*sr);th=np.arange(k)/sr;cl=(np.sin(2*np.pi*A2*th)+np.sin(2*np.pi*B2f*th))*np.minimum(th/1.8,1)*np.minimum((2.4-th)/.25,1)*.16
 put(cl,np.linspace(-.5,.5,k));sections.append({'beat':0,'start':0,'end':starts[1],'intent':'Hook: a minor-second cluster, protons thrown back'})
 for j in range(2):
  at=int((.95+j*2.0)*sr);kk=int(.5*sr);tt=np.arange(kk)/sr;put(np.sin(2*np.pi*55*tt)*np.exp(-tt*9)*.5,0,at)
 def bell(at,hz,amp,pan):
  kk=int(min(4.0,dur-at)*sr)
  if kk<=0:return
  tb=np.arange(kk)/sr;sig=(np.sin(2*np.pi*hz*tb)+.3*np.sin(2*np.pi*hz*2.76*tb)+.1*np.sin(2*np.pi*hz*5.4*tb))*np.exp(-tb*1.25)*np.minimum(tb/.01,1)
  put(sig*amp,pan,int(at*sr));events.append({'kind':'bell','time':round(at,2),'hz':hz})
 if N==8:
  # 3) barrier: heavy wall-like low pulses every 1.6 s
  a,b=starts[1],starts[2];j=0
  while a+j*1.6<b-.6:
   at=int((a+j*1.6)*sr);kk=int(1.3*sr);tt=np.arange(kk)/sr;put((np.sin(2*np.pi*A1*tt)+.5*np.sin(2*np.pi*A1*2*tt))*np.exp(-tt*2.4)*.45,0,at);j+=1
  sections.append({'beat':1,'start':a,'end':b,'intent':'Barrier: low wall pulses, the proton climbs and falls back'});events.append({'kind':'wall-pulse','every_s':1.6})
  # 4) history: sparse A-minor-pentatonic bells
  a,b=starts[2],starts[3];seq=[A4,E4*1.0,C4s,E5,A4,D5]
  for j,hz in enumerate(seq):bell(a+.6+j*(b-a-1.8)/(len(seq)-1),hz,.1,((-1)**j)*.5)
  sections.append({'beat':2,'start':a,'end':b,'intent':'History: sparse pentatonic bells, an old idea returning'})
  # 5) tunnelling: tone climbs, dips as it enters the barrier, re-emerges quieter on the far side
  a,b=starts[3],starts[4];k=int((b-a)*.8*sr);tt=np.arange(k)/sr;L=k/sr
  fr=A3*(1+tt/L*1.0);ph=2*np.pi*np.cumsum(fr)/sr;amp=np.interp(tt/L,[0,.3,.5,.62,.75,1],[.0,.9,.12,.12,.35,.0])
  put(np.sin(ph)*amp*.16,np.linspace(-.8,.8,k),int(a*sr));events.append({'kind':'pass-through-sweep','beat':3})
  sections.append({'beat':3,'start':a,'end':b,'intent':'Tunnelling: a rising tone fades inside the barrier and re-emerges weaker'})
  # 6) Gamow: a rising and a falling arpeggio meet on the peak note
  a,b=starts[4],starts[5];up=[A3,C4s,E4,A4];dn=[E5,D5,B4,A4]
  for j in range(4):
   at=a+.8+j*(b-a-3.2)/3;bell(at,up[j],.09,-.6);bell(at+.35,dn[j],.08,.6)
  bell(b-2.2,A4*2,.13,0);sections.append({'beat':4,'start':a,'end':b,'intent':'Gamow peak: two lines converge on one bright note'})
  # 7) rare: dry staccato blips thinning out, then a long waiting pad
  a,b=starts[5],starts[6];rng=np.random.default_rng(11)
  for j in range(int((b-a)*3)):
   at=a+.4+j*.33*(1+j*.012)
   if at>=b-3:break
   kk=int(.09*sr);tt=np.arange(kk)/sr;put(np.sin(2*np.pi*(A5 if j%5 else E5)*tt)*np.exp(-tt*40)*.06,rng.uniform(-.8,.8),int(at*sr))
  kk=int((b-a)*sr*.55);tt=np.arange(kk)/sr;put((np.sin(2*np.pi*A2*tt)+np.sin(2*np.pi*E2*2*tt))*np.minimum(tt/2.0,1)*np.minimum((kk/sr-tt)/1.5,1)*.1,0,int((b-(kk/sr)-.3)*sr))
  sections.append({'beat':5,'start':a,'end':b,'intent':'Rare success: staccato failures, then a long waiting pad (nine billion years)'})
  # 8) scale: rising shimmer on A major add9
  a,b=starts[6],starts[7];kk=int((b-a)*sr);tt=np.arange(kk)/sr;L=kk/sr;rise=np.minimum(tt/(L*.8),1)
  ch=(np.sin(2*np.pi*A3*tt)+.8*np.sin(2*np.pi*C4s*tt)+.8*np.sin(2*np.pi*E4*tt)+.5*np.sin(2*np.pi*B4*tt))*rise*np.minimum((L-tt)/.8,1)*.09
  put(ch,np.sin(2*np.pi*tt/6.0)*.6,int(a*sr));sections.append({'beat':6,'start':a,'end':b,'intent':'Scale: a warm major shimmer builds with the numbers'})
  # 9) close: A major chord resolves, bell
  a=starts[7];kk=min(int(8*sr),n-int(a*sr));tt=np.arange(kk)/sr
  put((np.sin(2*np.pi*A2*tt)+.8*np.sin(2*np.pi*(A2*1.5)*tt)+.7*np.sin(2*np.pi*(A2*2.52)*tt))*np.minimum(tt/1.0,1)*np.minimum((kk/sr-tt)/3.0,1)*.11,0,int(a*sr))
  bell(a+.4,A4,.12,0);bell(a+2.2,A5,.1,0);sections.append({'beat':7,'start':a,'end':dur,'intent':'Close: warm A major, two bells settle'})
 vrms=np.sqrt(np.mean(voice**2));music*=vrms*.30/max(np.sqrt(np.mean(music**2)),1e-9)
 mix(p,music,sr,{'style':STYLE,'composition':'Warm drone, hook cluster, wall pulses, pentatonic bells, pass-through sweep, converging arpeggios, staccato blips, major shimmer; no piano, no drums, no samples','sections':sections,'events':events,'generator_sha256':digest(Path(__file__)),'provenance':'Original additive synthesis written for this episode; no external samples, song or paid service.'})
if __name__=='__main__':apply(Path(sys.argv[1]))
