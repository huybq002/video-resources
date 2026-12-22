"""Sound design for the Olbers episode: scene events are placed from the beat boundaries in remotion-props.json so each
animated reveal in scenes_olbers.tsx has a matching sound (timings mirror the prog() windows in the scenes)."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'media'))
import sound_design as sd
INTENSITY=[.4,.5,.55,.45,.7,.85,.7,.35]
def events(beats):
    S=[b['startMs']/1000 for b in beats];D=[(b['endMs']-b['startMs'])/1000 for b in beats];E=[]
    def ev(t,k,g=0,**a):E.append({'t':t,'sfx':k,'gain':g,'args':a})
    # 0 hook: sparkle as stars multiply, riser into the glow, chime at the flash
    ev(S[0]+1.4,'shimmer',-4,dur=2.6,f0=2200);ev(S[0]+D[0]*.42-.6,'riser',-2,dur=2.4,f0=250,f1=2600);ev(S[0]+D[0]*.62,'chime',-5,f=523,dur=2.6)
    # 1 rays: a tick per ray, pitch rising as the sky fills
    n=14;a=S[1]+1.4;b=S[1]+D[1]*.8
    for i in range(n):ev(a+(b-a)*i/n,'tick',-9,f=1400+i*110,p=(-.6 if i%2 else .6))
    ev(S[1]+D[1]*.55,'chime',-8,f=392,dur=2.4)
    # 2 shells: circle blips, stacked bars climbing, infinity chime
    ev(S[2]+.9,'blip',-6,f=700);ev(S[2]+2.3,'blip',-6,f=1000)
    for i in range(8):ev(S[2]+D[2]*.5+i*7/30,'blip',-8,f=520+i*70,p=.5)
    ev(S[2]+D[2]*.8,'chime',-5,f=659,dur=2.6)
    # 3 history: one pluck per date
    for k,fr in enumerate((.04,.2,.4,.64)):ev(S[3]+D[3]*fr,'chime',-8,f=440*2**(k*3/12),dur=1.6,amp=.35)
    # 4 horizon: slow rising sweep while the ring grows, chime at completion
    t0=S[4]+1.5;t1=S[4]+D[4]*.78;ev(t0,'whoosh',-6,dur=max(1.0,t1-t0),up=True,bright=.6,seed=9,p0=0,p1=0);ev(t1,'chime',-4,f=784,dur=3.0)
    # 5 redshift: ticks that slow as the wave stretches, then a low fading tone
    t0=S[5]+1.5;t1=S[5]+D[5]*.78;t=t0;i=0
    while t<t1:ev(t,'tick',-10,f=2200-i*18,p=0);t+=.09+.5*((t-t0)/(t1-t0))**2;i+=1
    ev(t1,'swell',-6,dur=1.4,f=196);ev(S[5]+D[5]*.8,'chime',-9,f=262,dur=3.0)
    # 6 cards then the heating bar
    ev(S[6]+16/30,'blip',-6,f=800,p=-.5);ev(S[6]+1.0,'blip',-6,f=1000,p=.5)
    ev(S[6]+D[6]*.45,'shimmer',-5,dur=D[6]*.45,f0=1500,rising=True);ev(S[6]+D[6]*.8,'chime',-4,f=880,dur=3.0)
    # 7 close: slow swell as the invisible glow appears, then a warm bell
    ev(S[7]+2.2,'swell',-5,dur=2.4,f=220);ev(S[7]+4.8,'chime',-6,f=440,dur=4.0)
    return E
def apply(p,lang='vi'):
    p=Path(p);pr=json.loads((p/'remotion-props.json').read_text())
    sd.build(p,pr['beats'],pr['transitions'],events(pr['beats']),intensity=INTENSITY,bpm=80,riser_before=(2,4,5),style='olbers-sound-design-v1')
if __name__=='__main__':apply(sys.argv[1])
