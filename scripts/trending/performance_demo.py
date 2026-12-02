#!/usr/bin/env python3
"""Cross-topic SILENT acting fixtures in both native formats; never narrated production."""
import argparse,copy,json,wave
from pathlib import Path
from compose import compose
from performance import validate


def performances():
    def key(at,intent,**kwargs):return {'at':at,'intent':intent,**kwargs}
    return [
      {'version':1,'stance':'standing','facing':'right','actor':'buyer','prop':{'kind':'card','hand':'right'},
       'keys':[key(0,'Notice an appealing offer',right=[100,-290],gaze=[220,-400],brow=-5),
               key(.25,'Reach with the card',right=[185,-355],lean=8,gaze=[185,-355]),
               key(.45,'Hesitate before paying',right=[185,-355],lean=8,gaze=[200,-480],brow=7,mouth=-6),
               key(.72,'Withdraw the card',right=[100,-300],lean=-4,gaze=[100,-300],mouth=1),
               key(1,'Keep the decision',right=[100,-300],gaze=[220,-400],mouth=4)],
       'blinks':[{'at':.52,'duration':.04}]},
      {'version':1,'stance':'standing','facing':'right','actor':'tester',
       'keys':[key(0,'Observe the lever',right=[100,-290],gaze=[190,-335]),
               key(.25,'Reach the lever handle',right=[180,-340],lean=5,gaze=[180,-340]),
               key(.55,'Brace while checking the result',right=[180,-340],lean=-3,gaze=[250,-470],brow=-8,mouth=5),
               key(.75,'Release the same handle',right=[100,-280],gaze=[250,-470],mouth=4),
               key(1,'Compare with the initial state',right=[100,-280],gaze=[190,-335])],
       'supports':[{'id':'lever','kind':'lever','point':[180,-340]}],
       'contacts':[{'hand':'right','start':.25,'end':.55,'target':[180,-340],'support':'lever','reason':'The hand remains on the handle while the body reacts'}]},
      {'version':1,'stance':'seated','facing':'left','actor':'listener','prop':{'kind':'phone','hand':'right'},
       'keys':[key(0,'Listen with the phone beside the ear',right=[-28,-360],gaze=[250,-380]),
               key(.25,'Register a difficult answer',right=[-7,-361],lean=3,head_tilt=-7,gaze=[250,-380],brow=8,mouth=-7),
               key(.6,'Lower the phone before replying',right=[100,-250],lean=-5,gaze=[100,-250],brow=7,mouth=-4),
               key(.8,'Look toward the other person',right=[100,-250],head_tilt=5,gaze=[250,-380],brow=-2,mouth=2),
               key(1,'Listen rather than gesture',right=[100,-250],gaze=[250,-380],mouth=3)],
       'blinks':[{'at':.43,'duration':.04}]},
      {'version':1,'stance':'seated','facing':'right',
       'keys':[key(0,'Follow the line',right=[175,-235],gaze=[210,-235]),
               key(.3,'Notice something to the side',right=[175,-235],lean=6,gaze=[300,-400],brow=-6),
               key(.65,'React without losing hand contact',right=[175,-235],lean=-5,gaze=[300,-400],head_tilt=-5,brow=7,mouth=-4),
               key(.82,'Return gaze before resuming',right=[175,-235],gaze=[210,-235],mouth=1),
               key(1,'Resume the original task',right=[175,-235],gaze=[210,-235],mouth=3)],
       'supports':[{'id':'desk','kind':'desk','point':[175,-235]}],
       'contacts':[{'hand':'right','start':0,'end':1,'target':[175,-235],'support':'desk','reason':'Wrist stays on the desk while eyes/head/torso react'}]}
    ]


def build(out,gsap):
    examples=Path(__file__).parent/'examples/call-back'
    specs=performances()
    for spec in specs:validate(spec)
    names=['Choice — hesitate before payment','Science — hold and inspect a lever','Dialogue — receive and process an answer','Task — supported hands and feet']
    for fmt in ('youtube','tiktok'):
        p=out/fmt;p.mkdir(parents=True,exist_ok=True)
        s=json.loads((examples/'summary-en.json').read_text());s['video_format']=fmt
        s.update(title='Silent cross-topic character test',caption='Synthetic silent acting test. Not a narrated production.',content_id='cross-topic-performance-fixture')
        plan=json.loads((examples/'plan-en.json').read_text());plan['content_id']=s['content_id']
        plan['cast']['characters']={'buyer':{'skin':'#e6b18b','hair':'#263c40','shirt':'#307b75','hair_style':'cropped'},'tester':{'skin':'#a87150','hair':'#292f38','shirt':'#88729f','hair_style':'curls'},'listener':{'skin':'#d6a178','hair':'#514548','shirt':'#607ea0','hair_style':'wave'}}
        plan['cast']['hero_design']={'skin':'#d6a178','hair':'#293d43','trousers':'#52666c'}
        shotbase=copy.deepcopy(plan['editions'][fmt][0][0]);beats=[]
        for i,spec in enumerate(specs):
            s['beats'][i]['narration']=names[i]+'. Silent authored fixture.'
            shot=copy.deepcopy(shotbase)
            shot.update(id=f'acting-{i}',performance=spec,role='hook' if i==0 else 'ending' if i==3 else 'b-roll' if i==1 else 'action',framing='wide',weight=1,pose='rest',held_prop='none',action=names[i],new_information=names[i],visual_family=['choice','experiment','dialogue','physical-task'][i],transition='cut')
            shot['camera'].update(view='profile',scale=1.25 if fmt=='youtube' else 1.45,x=.42 if fmt=='youtube' else .48,floor=.87 if fmt=='youtube' else .80)
            beats.append([shot])
        plan['editions'][fmt]=beats
        timing={'durationMs':24000,'narrationEndMs':22000,'endingHoldMs':2000,'test_fixture':'Synthetic silence, not speech','cues':[{'index':i,'startMs':a,'endMs':b} for i,(a,b) in enumerate(((0,3000),(3000,10000),(10000,17000),(17000,22000)))]}
        for name,obj in [('summary.json',s),('timeline.json',timing),('input-plan.json',plan)]:
            (p/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
        with wave.open(str(p/'voiceover.wav'),'wb') as f:
            f.setnchannels(1);f.setsampwidth(2);f.setframerate(8000);f.writeframes(b'\0\0'*8000*24)
        compose(p/'summary.json',p,p/'input-plan.json',gsap)
        (p/'SILENT-TEST-FIXTURE.txt').write_text('Silent synthetic technical/visual fixture; not a completed narrated video. Do not publish.')
    print('COMPOSED silent cross-topic fixtures, both native formats')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--gsap',type=Path,required=True);a=p.parse_args();build(a.out,a.gsap)
