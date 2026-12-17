"""Frame-dragging score: a low drone whose stereo image circulates (the 'dragged frame'), sparse inharmonic bell tones,
a rising shimmer under the hook, a swirl swell in the ergosphere and a calm open-fifth resolution at the measurement.
Original additive synthesis, no samples. Apply AFTER the picture render (the render step otherwise has no custom score)."""
import sys,json,math
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).parent))
from bermuda_piano import mix,digest
STYLE='frame-dragging-circulating-drone-v1'
D2,A2,D3,E3,A3,D4,F4s,A4=73.416,110.0,146.832,164.814,220.0,293.665,369.994,440.0
def apply(p):
 voice,sr=sf.read(p/'voiceover.wav',dtype='float32');tl=json.loads((p/'timeline.json').read_text());cues=tl['cues'];n=len(voice);dur=n/sr
 t=np.arange(n)/sr;music=np.zeros((n,2),np.float32);events=[];sections=[]
 def put(sig,pan,at=0):
  # pan: scalar or array in [-1,1]; equal-power
  ang=(np.asarray(pan)+1)*math.pi/4;l=np.cos(ang);r=np.sin(ang)
  k=len(sig);music[at:at+k,0]+=sig*l;music[at:at+k,1]+=sig*r
 # 1) circulating drone: slow beating pair, pan sweeps a full circle every 9 s, depth rises into the ergosphere beat
 starts=[c['startMs']/1000 for c in cues]+[dur];N=len(cues);swell=np.interp(t,[0]+starts[1:N]+[dur],[.55,.65,1.0,.5,.35] if N==4 else [.55,.65,1.0,.9,.8,.5,.4,.3])
 drone=(np.sin(2*np.pi*D2*t)+.6*np.sin(2*np.pi*(D2*1.004)*t)+.35*np.sin(2*np.pi*A2*t+.8*np.sin(2*np.pi*.11*t)))*swell
 put(drone*.22,.85*np.sin(2*np.pi*t/9.0))
 events.append({'kind':'drone','pan':'circular 9s','hz':[D2,A2]})
 # 2) hook: rising shimmer 0-2.4 s with a sub hit at 0
 h=int(2.4*sr);th=np.arange(h)/sr;glide=np.sin(2*np.pi*(220*th+ (440-220)/(2*2.4)*th**2));shimmer=glide*np.minimum(th/.6,1)*np.minimum((2.4-th)/.5,1)*.16
 put(shimmer,np.linspace(-.9,.9,h));hit=np.sin(2*np.pi*55*th[:int(1.2*sr)])*np.exp(-th[:int(1.2*sr)]*3.2)*.5;put(hit,0)
 sections.append({'beat':0,'start':0,'end':starts[1],'intent':'Hook: rising shimmer and a sub hit while the ship is swept round'})
 # 3) bells: inharmonic partials, ring and decay
 def bell(at,hz,amp,pan):
  k=int(min(4.0,dur-at)*sr)
  if k<=0:return
  tb=np.arange(k)/sr;sig=(np.sin(2*np.pi*hz*tb)+.35*np.sin(2*np.pi*hz*2.76*tb)+.12*np.sin(2*np.pi*hz*5.4*tb))*np.exp(-tb*1.15)*np.minimum(tb/.01,1)
  put(sig*amp,pan,int(at*sr));events.append({'kind':'bell','time':at,'hz':hz})
 plan={1:([D4,A4,F4s,E3*2,A4,D4],.11,'Orbit precession: slow bells turn like the node'),2:([D4,F4s,A4,D4*2,A4,F4s],.09,'Ergosphere: bells thin out under the swirl'),3:([A4,D4*2,F4s*2,A4*2],.10,'Measurement: clear high tones, resolve')}
 if N==7:
  plan={1:plan[1],2:plan[2],3:([F4s,A4,D4*2],.07,'Penrose: sparse bells under the rising shimmer, a bright bell at release'),4:([D4,A4,F4s,A4],.08,'Jets: slow bells over the pulse'),5:plan[3],6:([A4,D4*2],.08,'Closing: two bells settle')}
  # Penrose: rising shimmer through the middle of the beat, release hit at 80%
  a,b=starts[3],starts[4];k=int((b-a)*.8*sr);th=np.arange(k)/sr;g=np.sin(2*np.pi*(180*th+(520-180)/(2*(k/sr))*th**2))*np.minimum(th/.8,1)*np.minimum(((k/sr)-th)/.3,1)*.14
  put(g,np.sin(2*np.pi*th/2.4),int(a*sr));events.append({'kind':'rising-shimmer','beat':3})
  # Jets: a soft sub pulse every 2.4 s with a slow circulating hiss
  a,b=starts[4],starts[5];j=0
  while a+j*2.4<b-.8:
   at=int((a+j*2.4)*sr);kk=int(1.6*sr);tt=np.arange(kk)/sr;pu=np.sin(2*np.pi*65*tt)*np.exp(-tt*2.6)*.36;put(pu,0,at);j+=1
  events.append({'kind':'jet-pulse','beat':4,'every_s':2.4})
 for i,(notes,amp,why) in plan.items():
  a,b=starts[i],starts[i+1];sections.append({'beat':i,'start':a,'end':b,'intent':why})
  for j,hz in enumerate(notes):
   at=a+.5+j*(b-a-1.6)/max(1,len(notes)-1);bell(at,hz,amp,((-1)**j)*.55)
 # 4) swirl noise whoosh through the ergosphere beat, panned in circles
 a,b=int(starts[2]*sr),int(starts[3]*sr);k=b-a;rng=np.random.default_rng(7);noise=rng.standard_normal(k).astype(np.float32)
 lp=np.convolve(noise,np.ones(60)/60,mode='same');env=np.sin(np.pi*np.arange(k)/k)**1.5
 put(lp*env*1.1,np.sin(2*np.pi*np.arange(k)/sr/3.0),a);events.append({'kind':'swirl-noise','beat':2})
 # 5) resolution: open fifth under the last beat
 a=int(starts[N-1]*sr);k=min(int(7*sr),n-a);tr=np.arange(k)/sr;res=(np.sin(2*np.pi*D3*tr)+.8*np.sin(2*np.pi*A3*tr))*np.minimum(tr/1.2,1)*np.minimum((k/sr-tr)/2.5,1)*.1
 put(res,0,a)
 vrms=np.sqrt(np.mean(voice**2));music*=vrms*.30/max(np.sqrt(np.mean(music**2)),1e-9)
 mix(p,music,sr,{'style':STYLE,'composition':'Circulating-pan low drone, hook shimmer, sparse inharmonic bells, ergosphere swirl, open-fifth resolution; no piano, no drums, no samples','sections':sections,'events':events,'generator_sha256':digest(Path(__file__)),'provenance':'Original additive synthesis written for this episode; no external samples, song or paid service.'})
if __name__=='__main__':apply(Path(sys.argv[1]))
