"""Sound design for the accelerating-universe episode (events mirror scenes_accel.tsx)."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'media'))
import sound_design as sd
INTENSITY=[.45,.4,.45,.55,.8,.7,.6,.45]
def events(beats):
    S=[b['startMs']/1000 for b in beats];D=[(b['endMs']-b['startMs'])/1000 for b in beats];E=[]
    def ev(t,k,g=0,**a):E.append({'t':t,'sfx':k,'gain':g,'args':a})
    # 0 gauge: needle falls (descending tick run), then flips and rises with a riser
    for i in range(6):ev(S[0]+1.2+i*.22,'tick',-10,f=1900-i*160,p=-.3)
    ev(S[0]+2.9,'swell',-5,dur=1.0,f=330);ev(S[0]+3.0,'riser',-4,dur=2.0,f0=300,f1=3000);ev(S[0]+4.9,'chime',-4,f=659,dur=2.6)
    # 1 expansion: slow whoosh as galaxies recede, curve reveal chime
    ev(S[1]+.6,'whoosh',-7,dur=min(4.0,D[1]*.6),up=True,bright=.5,seed=3,p0=0,p1=0);ev(S[1]+2.4,'blip',-7,f=600);ev(S[1]+5.0,'chime',-7,f=494,dur=2.2)
    # 2 candle: flash then fade
    ev(S[2]+.4,'blip',-7,f=800,p=-.5);ev(S[2]+.9,'blip',-7,f=800,p=.5);ev(S[2]+1.2,'impact',-9,dur=1.4,f=70,weight=.5);ev(S[2]+2.8,'shimmer',-7,dur=1.6,f0=1800);ev(S[2]+D[2]*.62,'chime',-5,f=587,dur=2.2)
    # 3 data points: a tick per point, rising
    n=18
    for i in range(n):ev(S[3]+2.2+i*3/30,'tick',-10,f=1300+i*70,p=-.5+i/n)
    ev(S[3]+D[3]*.65,'chime',-4,f=784,dur=2.6)
    # 4 curves: three draws then the winning curve
    ev(S[4]+.7,'whoosh',-8,dur=2.6,up=True,bright=.6,seed=5,p0=-.5,p1=.5);ev(S[4]+3.6,'riser',-5,dur=1.4,f0=350,f1=2800);ev(S[4]+5.0,'chime',-4,f=880,dur=3.0)
    # 5 donut segments
    for fr,f_ in ((.1,392),(.45,330),(.7,523)):ev(S[5]+D[5]*fr,'blip',-6,f=f_*2);ev(S[5]+D[5]*fr+.05,'chime',-8,f=f_,dur=2.0,amp=.4)
    # 6 Nobel: three names then the question
    for i in range(3):ev(S[6]+1.2+i*14/30,'chime',-7,f=440*2**(i*4/12),dur=1.6,amp=.4)
    ev(S[6]+D[6]*.6,'swell',-5,dur=1.4,f=196);ev(S[6]+D[6]*.62,'chime',-5,f=220,dur=3.4)
    # 7 close
    ev(S[7]+.3,'impact',-9,dur=1.6,f=55,weight=.6);ev(S[7]+2.4,'swell',-6,dur=2.0,f=220);ev(S[7]+4.4,'chime',-6,f=440,dur=4.0)
    return E
def apply(p):
    p=Path(p);pr=json.loads((p/'remotion-props.json').read_text())
    sd.build(p,pr['beats'],pr['transitions'],events(pr['beats']),intensity=INTENSITY,bpm=78,riser_before=(3,4),style='accel-sound-design-v1',chords=[['D2','A2','D3','F3','A3'],['Bb1','F2','Bb2','D3','F3'],['G2','D3','G3','Bb3','D4'],['A2','E3','A3','C#4','E4']])
if __name__=='__main__':apply(sys.argv[1])
