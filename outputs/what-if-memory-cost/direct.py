"""What if every lie erased one memory? A 24-second, voiced visual proof."""
import json
import pathlib
import sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'motion'))
from director import Film
import worlds as W

BASE = ROOT / 'outputs/what-if-memory-cost'
f = Film(ROOT / 'stories/what-if-memory-cost.json', BASE / 'voice', fps=24)
f.look('eli', shirt='#d65b48', bottom='shorts', bottomColor='#334a70', hair='#4a3024')
f.look('mira', shirt='#508d86', bottom='skirt', bottomColor='#6a4b88', hairStyle='long', hair='#382e27')
# Shared locations carry the scenery/ambient fixes into other stories too.
f.place('study', W.room(wall='#e5dbc6', floor='#aa845d', accent='#798c7a'))
f.place('street', W.street('overcast', modern=True))
f.place('yard', W.courtyard('dusk'))

# Use continuous cut boundaries, including the natural pauses in the narration.
t2 = f.line(2,0)[0] - 0.25
t3 = f.line(3,0)[0] - 0.30
s1=f.scene('denial','study',0,t2,cast={'eli':dict(x=810,y=920,s=0.96),'mira':dict(x=1160,y=920,s=1.0,facing=-1)})
f.prop_on(s1,'bag','bag','desk',s=0.62,offset=-65,bottom=0.85)
f.gaze(s1,'eli','bag',.15,2.6)
f.gaze(s1,'mira','eli',.15,t2)
f.gaze(s1,'eli','mira',2.65,t2)
a,b=f.line(1,0)
f.shot(s1,0,1.35,'wide',push=0.05)
f.shot(s1,1.35,f.line(1,1)[0],'detail',on=(1550,690),push=0.05)
a,b=f.line(1,1)
f.act(s1,'eli','shake',a,b,emotion='doubt');f.sfx(a,'tick',0.14)
f.shot(s1,a,f.line(1,2)[0],'medium',on='eli',hide=['mira'],push=0.04)
a,b=f.line(1,2)
f.act(s1,'eli','look',a,t2,emotion='confused');f.sfx(a+0.4,'whoosh',0.16)
f.shot(s1,a,t2,'close',on='eli',hide=['mira'],push=0.05)
f.card(0.15,a+0.25,'FRIEND: MIRA',size=46)
f.card(a+0.35,t2,'FRIEND: ?',size=52)
f.section(0,a+0.20,mood='calm',bpm=74,scale='major',instruments=['lute','pad'],energy=0.20)
f.section(a+0.20,a+0.55,silence=True)
f.section(a+0.55,t2,mood='tense',bpm=62,scale='minor',instruments=['pad','bell'],energy=0.20)
f.hit(a+0.35,'sting')

s2=f.scene('stranger','street',t2,t3,cast={'eli':dict(x=790,y=930,s=0.96),'mira':dict(x=1170,y=930,s=1,facing=-1)})
f.gaze(s2,'mira','eli',t2,t3)
f.gaze(s2,'eli','mira',t2,f.line(2,1)[0])
f.gaze(s2,'eli',[650,790],f.line(2,1)[0],t3)
a,b=f.line(2,0)
f.act(s2,'mira','give',a,b,emotion='worried');f.sfx(a,'swoosh',0.08)
f.shot(s2,t2,a+0.55,'two',on=('eli','mira'),push=0.02)
f.shot(s2,a+0.55,f.line(2,1)[0],'close',on='mira',hide=['eli'],push=0.03)
a,b=f.line(2,1)
f.act(s2,'eli','nod',a,b,emotion='doubt');f.sfx(a,'tick',0.13)
f.shot(s2,a,f.line(2,2)[0],'medium',on='eli',hide=['mira'],push=0.03)
a,b=f.line(2,2)
f.act(s2,'eli','look',a,t3,emotion='worried')
f.act(s2,'mira','look',a,t3,emotion='sad')
f.shot(s2,a,a+1.25,'close',on='eli',hide=['mira'],push=0.03)
f.shot(s2,a+1.25,t3,'reveal',cx=980,cy=680)
f.card(t2,a+0.55,'HOME: REMEMBERED',size=46)
f.card(a+0.65,t3,'HOME: ?',size=52)
f.sfx(a+0.60,'whoosh',0.18);f.hit(a+0.65,'sting')
f.section(t2,t3,mood='tense',bpm=62,scale='minor',instruments=['pad','bell'],energy=0.20)

s3=f.scene('return','yard',t3,f.duration,cast={'eli':dict(x=850,y=930,s=0.96),'mira':dict(x=1080,y=930,s=1,facing=-1)})
a,b=f.line(3,0)
pass_t = a+.95
f.act(s3,'eli','give',a,b,emotion='sad');f.act(s3,'mira','take',a+0.5,b+0.30,emotion='sad')
f.prop(s3,'bag','bag',965,780,s=0.52)
f.handoff(s3,'bag','eli','mira',a,b+.3,contact=pass_t,point=[965,710])
f.gaze(s3,'eli','bag',t3,b+.3);f.gaze(s3,'mira','bag',t3,b+.3)
f.gaze(s3,'eli','mira',b+.3,f.duration);f.gaze(s3,'mira','eli',b+.3,f.duration)
f.sfx(pass_t,'tap',0.15)
f.shot(s3,t3,f.line(3,1)[0],'two',on=('eli','mira'),push=0.02)
a,b=f.line(3,1)
f.act(s3,'eli','look',a,b,emotion='sad');f.act(s3,'mira','look',a,b,emotion='sad')
f.shot(s3,a,a+1.8,'close',on='eli',hide=['mira'],push=0.02)
f.shot(s3,a+1.8,f.line(3,2)[0],'two',on=('eli','mira'),push=0.02)
a,b=f.line(3,2)
f.act(s3,'mira','look',a,b,emotion='worried',hold=f.duration,reaction_delay=.12)
f.shot(s3,a,f.line(3,3)[0],'close',on='mira',hide=['eli'],push=0.02)
a,b=f.line(3,3)
f.act(s3,'eli','look',a,f.duration,emotion='sad')
f.shot(s3,a,f.duration,'two',on=('eli','mira'),push=0.02)
f.card(t3,f.duration,'FRIEND: ?',size=48)
f.section(t3,a,mood='sad',bpm=60,scale='minor',instruments=['pad','lute'],energy=0.12)
f.section(a,f.duration,mood='sad',bpm=60,scale='minor',instruments=['pad'],energy=0.10)
f.save()
