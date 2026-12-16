"""Sound design for the Bell episode: events mirror the animation windows in scenes_bell.tsx."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'media'))
import sound_design as sd
INTENSITY=[.4,.45,.4,.5,.65,.55,.9,.4]
def events(beats):
    S=[b['startMs']/1000 for b in beats];D=[(b['endMs']-b['startMs'])/1000 for b in beats];E=[]
    def ev(t,k,g=0,**a):E.append({'t':t,'sfx':k,'gain':g,'args':a})
    # 0 hook: signal pulses (ticks) that stop at the cross, then a low hit
    for i in range(3):ev(S[0]+.9+i*2.4,'blip',-7,f=900+i*100,p=-.4)
    ev(S[0]+1.8,'chime',-6,f=330,dur=2.4);ev(S[0]+D[0]*.45,'shimmer',-6,dur=2.0,f0=1800)
    # 1 pair: spread whoosh, then a tick per revealed bit
    ev(S[1]+.7,'whoosh',-5,dur=1.2,up=True,bright=.7,seed=4,p0=0,p1=0);n=14
    for i in range(n):ev(S[1]+1.5+i*7/30,'tick',-9,f=1500+(i%4)*150,p=-.5 if i%2 else .5)
    ev(S[1]+D[1]*.55,'chime',-5,f=587,dur=2.4)
    # 2 gloves: question tick, open reveal
    ev(S[2]+.7,'blip',-8,f=700);ev(S[2]+D[2]*.45,'swell',-6,dur=1.2,f=261);ev(S[2]+D[2]*.5,'chime',-5,f=784,dur=2.0)
    # 3 Bell: year hit, two cards
    ev(S[3]+.2,'chime',-5,f=294,dur=3.0);ev(S[3]+1.5,'blip',-6,f=800,p=-.5);ev(S[3]+3.3,'blip',-6,f=1100,p=.5);ev(S[3]+D[3]*.7,'chime',-6,f=659,dur=2.2)
    # 4 CHSH: bands fill, bound lines, sweep marker
    ev(S[4]+1.0,'whoosh',-7,dur=1.2,up=True,bright=.6,seed=6,p0=-.5,p1=.5);ev(S[4]+2.2,'blip',-6,f=950);ev(S[4]+3.0,'chime',-5,f=880,dur=2.4)
    ev(S[4]+D[4]*.55,'riser',-5,dur=max(1.0,D[4]*.25),f0=300,f1=2400)
    # 5 history: one pluck per date, last one lower
    for k,fr in enumerate((.04,.2,.4,.66)):ev(S[5]+D[5]*fr,'chime',-8,f=(440*2**(k*3/12) if k<3 else 220),dur=1.8,amp=.35)
    # 6 Delft: trial counter ticks (accelerating), then result chime
    t0=S[6]+2.0;t1=S[6]+D[6]*.6;t=t0;i=0
    while t<t1:ev(t,'tick',-11,f=1800+i*6,p=0);t+=max(.05,.16-i*.0012);i+=1
    ev(t1,'whoosh',-6,dur=.8,up=True,bright=.8,seed=8,p0=0,p1=0);ev(S[6]+D[6]*.62,'chime',-4,f=523,dur=3.0);ev(S[6]+D[6]*.8,'chime',-6,f=392,dur=3.0)
    # 7 outro: warm bells
    ev(S[7]+1.4,'swell',-6,dur=1.5,f=196);ev(S[7]+3.0,'chime',-6,f=440,dur=4.0)
    return E
def apply(p):
    p=Path(p);pr=json.loads((p/'remotion-props.json').read_text())
    sd.build(p,pr['beats'],pr['transitions'],events(pr['beats']),intensity=INTENSITY,bpm=84,riser_before=(3,5),style='bell-sound-design-v1',chords=[['A2','E3','A3','C4','E4'],['F2','C3','F3','A3','C4'],['D2','A2','D3','F3','A3'],['E2','B2','E3','G#3','B3']])
if __name__=='__main__':apply(sys.argv[1])
