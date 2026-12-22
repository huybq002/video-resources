"""Sound design for the accelerating-universe teaser Short: dense SFX, rising tension, cliffhanger."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'media'))
import sound_design as sd
INTENSITY=[.7,.65,.8,.9,.6]
def events(beats):
    S=[b['startMs']/1000 for b in beats];D=[(b['endMs']-b['startMs'])/1000 for b in beats];E=[]
    def ev(t,k,g=0,**a):E.append({'t':t,'sfx':k,'gain':g,'args':a})
    ev(S[0]+.05,'impact',-6,dur=1.2,f=60,weight=.6)
    for i in range(5):ev(S[0]+.8+i*.2,'tick',-10,f=1900-i*170,p=-.3)
    ev(S[0]+D[0]*.55,'riser',-4,dur=1.8,f0=300,f1=3000);ev(S[0]+D[0]*.55+1.8,'chime',-4,f=659,dur=2.0)
    ev(S[1]+.3,'whoosh',-7,dur=1.4,up=True,bright=.6,seed=2,p0=-.4,p1=.4)
    ev(S[1]+1.4,'blip',-7,f=800,p=-.5);ev(S[1]+2.0,'blip',-7,f=800,p=.5);ev(S[1]+2.6,'shimmer',-7,dur=1.4,f0=1800)
    n=14
    for i in range(n):ev(S[2]+1.0+i*.1,'tick',-10,f=1300+i*70,p=-.5+i/n)
    ev(S[2]+D[2]*.7,'riser',-5,dur=1.6,f0=350,f1=2800);ev(S[2]+D[2]*.7+1.6,'chime',-4,f=784,dur=2.0)
    for fr,f_ in ((.1,392),(.4,330),(.7,523)):ev(S[3]+D[3]*fr,'blip',-6,f=f_*2);ev(S[3]+D[3]*fr+.05,'chime',-8,f=f_,dur=1.6,amp=.4)
    ev(S[3]+D[3]*.7,'swell',-5,dur=1.4,f=196)
    ev(S[4]+.2,'impact',-8,dur=1.4,f=55,weight=.6);ev(S[4]+D[4]*.5,'swell',-6,dur=1.6,f=220);ev(S[4]+D[4]*.7,'chime',-6,f=440,dur=3.0)
    return E
def apply(p):
    p=Path(p);pr=json.loads((p/'remotion-props.json').read_text())
    sd.build(p,pr['beats'],pr['transitions'],events(pr['beats']),intensity=INTENSITY,bpm=96,riser_before=(2,3),style='accel-teaser-sound-v1',chords=[['D2','A2','D3','F3','A3'],['Bb1','F2','Bb2','D3','F3'],['G2','D3','G3','B3','D4'],['A1','E2','A2','C#3','E3']])
if __name__=='__main__':apply(sys.argv[1])
