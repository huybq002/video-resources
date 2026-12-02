#!/usr/bin/env python3
"""Apply the reusable articulated actor to this episode's existing original sets.

Picture-only revision: every source summary, cue and narration byte is preserved.
"""
import argparse,json,re,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'scripts/trending'))
from compose import compose
from performance import drawing,validate
from episodes.notification_attention import room,background,phone,rect,text,path,TEAL,INK,PAPER


def acting(kind):
    base={'right':[175,-235],'left':[-65,-160],'gaze':[225,-235]}
    def k(at,intent,**kwargs):return {**base,'at':at,'intent':intent,**kwargs}
    if kind=='pause-reaction':
        keys=[k(0,'Keep reading'),k(.22,'Locate the unexpected sound',gaze=[290,-310],head_tilt=-3,brow=-5),k(.48,'Register uncertainty without touching the phone',gaze=[290,-310],lean=6,brow=7,mouth=-5),k(.75,'Pause before resuming',gaze=[225,-235],lean=2,brow=4),k(1,'Keep the phone on the table',gaze=[225,-235],brow=2)]
    elif kind=='closing-room':
        keys=[k(0,'Find the original line',lean=4,brow=4,mouth=-2),k(.28,'Direct eyes back to the document',head_tilt=4),k(.65,'Settle into reading',lean=-2,head_tilt=2,mouth=2),k(1,'Continue the same task',mouth=2)]
    else:
        keys=[k(0,'Attend to the task'),k(.25,'Inspect the displayed stimulus',gaze=[300,-310],head_tilt=-3,brow=-4),k(.55,'Consider the next response',lean=4,gaze=[300,-310],brow=3),k(.8,'Return to the work',head_tilt=3),k(1,'Remain engaged',mouth=1)]
    return validate({'version':1,'stance':'seated','facing':'right','keys':keys,
      'supports':[{'id':'desk','kind':'desk','point':[175,-235]}],
      'contacts':[{'hand':'right','start':0,'end':1,'target':[175,-235],'support':'desk','reason':'The reading hand rests on the desk; the other hand stays at the lap, away from the phone'}],
      'blinks':[{'at':.6,'duration':.035}]})


def scene(key,w,h,lang,spec):
    W,H=w/1.2,h/1.2;p=h>w
    b=room(W,H,p) if key!='attention-task' else background(W,H,'evidence')+rect(0,H*.82,W,H*.18,'#a7b7a3')
    x=W*.30 if p else W*.40;y=H*.82;scale=1.45 if p else 1.1
    actor=drawing(spec,TEAL,{'skin':'#e6b18b','hair':'#263c40','hair_style':'cropped','trousers':'#405e61'})
    # The phone stays on the visible tabletop and is not attached to either hand.
    actor+=phone(270,-311,43,75,True,cl='resting-phone')
    if key=='attention-task':
        actor+=rect(285,-375,135,92,INK,9)+rect(293,-367,119,72,PAPER,4)
        actor+=path('M350 -283v35m-28 0h56',INK,7)
        b+=text(W*.55,300 if p else 100,'Minh họa nhiệm vụ chú ý' if lang=='vi' else 'Attention task illustration',28,INK,'middle')
    b+=f'<g transform="translate({x} {y}) scale({scale})">{actor}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><g transform="scale(1.2)">{b}</g></svg>'


def build(source,out,gsap,formats=('youtube','tiktok')):
    for lang in ('vi','en'):
        for fmt in formats:
            original=source/lang/fmt/'project';p=out/lang/fmt/'project';p.mkdir(parents=True,exist_ok=True)
            for name in ('summary.json','timeline.json','voiceover.wav','voice.json','script.txt'):
                if (original/name).exists():shutil.copyfile(original/name,p/name)
            plan=json.loads((original/'shot-plan.json').read_text());resources=p/'resources';resources.mkdir(exist_ok=True)
            # Compiled asset names bind the exact earlier native drawings.
            for index,shot in enumerate(s for beat in plan['editions'][fmt] for s in beat):
                for j,obj in enumerate([shot]+shot.get('acting',{}).get('phases',[])):
                    if obj.get('svg_asset'):
                        n=0 if j==0 else j-1;asset=original/'assets'/f'shot-{index+1:03d}-phase-{n+1}.svg'
                        dest=resources/f'{shot["id"]}-{n}.svg'
                        # Reapply lighting once. Copying the compiled overlay would also
                        # duplicate its gradient IDs and change SVG URL resolution.
                        svg=re.sub(r'<defs><radialGradient id="light-.*?</radialGradient></defs><rect class="light-pool"[^>]*/>','',asset.read_text(),flags=re.S)
                        dest.write_text(svg);obj['svg_asset']=str(dest.relative_to(p))
                if shot['id'] in ('mute-switch','emergency-switch') and len(shot['motion'])==2:
                    start={'x':-25,'y':-65} if shot['id']=='mute-switch' else {'x':-20,'y':75}
                    shot['motion'].append({'target':'.settings-hand','from':start,'to':{'x':280,'y':280},'start':.65,'end':.85,'reason':'Withdraw after contact so the viewer can see the resulting switch state','origin':'50% 50%','ease':'sine.inOut'})
                if shot['id'] not in ('pause-reaction','attention-task','closing-room'):
                    continue
                spec=acting(shot['id']);shot['performance']=spec;shot['motion']=[];shot['camera']['view']='profile'
                w,h=(1920,1080) if fmt=='youtube' else (1080,1920)
                rel=f'resources/rig-{shot["id"]}.svg';(p/rel).write_text(scene(shot['id'],w,h,lang,spec))
                shot['svg_asset']=rel
                for phase in shot['acting']['phases']:phase['svg_asset']=rel
                shot['provenance']='Original episode setting + reusable scripts/trending/performance.py articulated actor; authored action keys, no competitor assets.'
            # Only the local edition is compiled; no unstaged cross-format asset references.
            plan['editions']={fmt:plan['editions'][fmt]}
            (p/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2))
            compose(p/'summary.json',p,p/'input-plan.json',gsap)
            print('COMPOSED real narration character revision',lang,fmt,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--gsap',type=Path,required=True);p.add_argument('--format',choices=('youtube','tiktok'));a=p.parse_args();build(a.source,a.out,a.gsap,(a.format,) if a.format else ('youtube','tiktok'))
