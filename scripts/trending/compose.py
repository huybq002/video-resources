#!/usr/bin/env python3
"""Compile an authored, bilingual/native cutout shot plan against measured narration."""
import argparse
import hashlib
import html
import json
import math
from pathlib import Path
import re
import shutil
import sys
import urllib.request
import copy

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts/books'))
from video import load_summary
from caption_layout import bottom_captions
from retention import validate_plan
from visuals import character, setting, insert, EMOTIONS, POSES, PALETTES
from direction import validate_direction, record
from motion import compile_motion
from editorial_audit import audit

STYLE = 'layered-cutout-explainer-v1'
FRAMINGS = ('wide', 'medium', 'close-up', 'reverse', 'insert', 'diagram')


def compile_shots(summary, timing, plan):
    """Resolve weighted editorial cuts to real cue times; never alter speech."""
    fmt = summary.get('video_format', 'tiktok')
    if (plan.get('style_id') != STYLE or plan.get('content_id') != summary.get('content_id')
            or plan.get('language') != summary.get('language', 'vi')):
        raise ValueError('Visual plan style/content/language identity mismatch')
    cues = timing['cues']
    if not cues or cues[0]['startMs'] != 0 or len(cues) != len(summary['beats']):
        raise ValueError('Measured cue coverage mismatch')
    duration=timing.get('durationMs')
    if type(duration) is not int or duration<=0:
        raise ValueError('Measured timeline needs a positive integer duration')
    previous_end=0
    for cue in cues:
        start,end=cue.get('startMs'),cue.get('endMs')
        if (type(start) is not int or type(end) is not int
                or not previous_end<=start<end<=duration):
            raise ValueError('Measured cues must be ordered, nonoverlapping and inside the timeline')
        previous_end=end
    beats = plan.get('editions', {}).get(fmt)
    if not isinstance(beats, list) or len(beats) != len(cues):
        raise ValueError('Author a separate native shot list for every beat in this format')
    criteria=validate_direction(summary,plan,fmt,EMOTIONS,POSES)
    shots = []
    for i, (cue, authored) in enumerate(zip(cues, beats)):
        start = cue['startMs']; end = cues[i+1]['startMs'] if i+1<len(cues) else timing['durationMs']
        if not isinstance(authored, list) or not authored:
            raise ValueError('Each beat needs authored cuts')
        weights = [s.get('weight', 1) for s in authored]
        if any(type(v) not in (int, float) or not math.isfinite(v) or v <= 0 for v in weights):
            raise ValueError('Cut weights must be finite and positive')
        cursor = start; accumulated = 0
        for s, weight in zip(authored, weights):
            accumulated += weight
            stop = start+round((end-start)*accumulated/sum(weights))
            for key in ('id','subject','action','motivation'):
                if not isinstance(s.get(key),str) or not s[key].strip():
                    raise ValueError(f'Shot requires {key}')
            if s.get('framing') not in FRAMINGS:
                raise ValueError('Unsupported framing/set; author an explicit native SVG asset for new visuals')
            if s.get('light') not in PALETTES or s.get('emotion') not in EMOTIONS or s.get('pose') not in POSES:
                raise ValueError('Unknown light/emotion/pose')
            if s['framing']=='diagram' and (len(s.get('labels', []))!=3 or any(not isinstance(v,str) or not v or len(v)>14 for v in s['labels'])):
                raise ValueError('Diagram needs three short, localized labels (max 14 characters)')
            shots.append({**copy.deepcopy(s), 'startMs':cursor, 'endMs':stop, 'asset':s['id'], 'beat':i,
                          'set_kind':plan['direction']['sets'][s['set']]['kind'],
                          'palette_colors':plan['direction']['palettes'][s['palette']]})
            cursor=stop
    if len({s['id'] for s in shots}) != len(shots):
        raise ValueError('Shot IDs must be unique')
    for i,shot in enumerate(shots):
        if shot.get('transition','cut')!='cut':
            if not i or shot['transition_ms']>min(shot['endMs']-shot['startMs'],shots[i-1]['endMs']-shots[i-1]['startMs'])/3:
                raise ValueError('Transition requires an outgoing shot and enough readable hold')
    result={'timing':'Editorial cuts resolved against measured cue boundaries; captions within cues are estimated', 'shots':shots,
            'direction':criteria,'transitions':[{'type':s['transition'],'startMs':s['startMs'],
            'endMs':s['startMs']+s['transition_ms'],'reason':s['transition_reason']}
            for s in shots if s.get('transition','cut')!='cut']}
    validate_plan(result, timing, summary)
    return result


def draw(shot, w, h, cast):
    portrait = h>w
    body=setting(shot.get('set_kind',shot['set']),shot['light'],w,h,shot.get('palette_colors'))
    frame=shot['framing']
    if frame in ('insert','diagram'):
        if frame=='diagram':
            # Keep changing causal variables clear of clocks/props in the establishing set.
            body+=f'<rect width="{w}" height="{h}" fill="#e9e3d2" opacity=".97"/>'
        return body+insert('phone' if frame=='insert' else 'diagram',w,h,shot.get('labels', []))
    scale, x, floor = ((1.25,w*.53,h*.79) if portrait else (1.05,w*.59,h*.86))
    if frame=='medium': scale,x,floor = (2.0,w*.52,h*1.04) if portrait else (1.7,w*.57,h*1.13)
    if frame=='close-up': scale,x,floor = (3.6,w*.49,h*1.40) if portrait else (3.0,w*.54,h*1.81)
    if frame=='reverse':
        body+=character(w*.83,h*1.04,1.65 if portrait else 1.35,cast['listener_color'],'neutral','rest','back')
        x=w*.38;scale=.95 if portrait else 1.05;floor=h*.76 if portrait else h*.88
    camera=shot.get('camera',{})
    x=camera.get('x',x/w)*w;floor=camera.get('floor',floor/h)*h;scale=camera.get('scale',scale)
    if shot.get('performance'):
        from performance import drawing
        mirror=-1 if shot['performance']['facing']=='left' else 1
        actor=shot['performance'].get('actor')
        if actor and actor not in cast.get('characters',{}):raise ValueError('Performance actor missing from cast.characters')
        design=cast['characters'][actor] if actor else cast.get('hero_design')
        return body+f'<g transform="translate({x} {floor}) scale({scale*mirror} {scale})">'+drawing(shot['performance'],cast['hero_color'],design)+'</g>'
    body+=character(x,floor,scale,cast['hero_color'],shot['emotion'],shot['pose'],
                    camera.get('view','three-quarter' if frame in ('medium','reverse') else 'front'),shot.get('held_prop'),shot.get('gaze','forward'))
    return body


def light_overlay(shot,w,h,ident):
    """An authored source creates an actual directional glow, separate from palette."""
    light=shot.get('lighting')
    if not light:return ''
    x=w*(.12 if light['side']=='left' else .88);y=h*(.20 if light['source'] in ('moon','window') else .48)
    return (f'<defs><radialGradient id="light-{ident}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{w*.85}">'
            f'<stop stop-color="{light["color"]}" stop-opacity="{light["intensity"]}"/><stop offset="1" stop-color="{light["color"]}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect class="light-pool" width="{w}" height="{h}" fill="url(#light-{ident})" pointer-events="none"/>')


def caption_chunks(text, limit=26):
    chunks=[];current=[]
    for word in text.split():
        if len(word)>limit:
            raise ValueError('Caption word too long; author a readable localized narration')
        if current and len(' '.join(current+[word]))>limit:
            chunks.append(' '.join(current));current=[]
        current.append(word)
    if current:chunks.append(' '.join(current))
    return chunks


def compose(summary_path, project, plan_path, gsap_path=None):
    summary=load_summary(summary_path)
    if summary.get('genre') not in ('storytelling','explainer'):
        raise ValueError('Trending composer accepts storytelling/explainer only')
    timing=json.loads((project/'timeline.json').read_text())
    plan=json.loads(plan_path.read_text())
    if plan.get('character_research_version') == 1 or any(
        shot.get('licensed_people') for beats in plan.get('editions',{}).values()
        for beat in beats for shot in beat
    ):
        from character_research import verify as verify_character_research
        verify_character_research(project)
    if not (project/'voiceover.wav').is_file():
        raise ValueError('Prepare real narration first; this composer never fabricates audio')
    if json.loads((project/'summary.json').read_text()) != summary:
        raise ValueError('Prepared project summary differs; restage before composing')
    edit=compile_shots(summary,timing,plan)
    cast=plan.get('cast',{})
    if any(not re.fullmatch(r'#[0-9a-fA-F]{6}',cast.get(k,'')) for k in ('hero_color','listener_color')) or cast['hero_color']==cast['listener_color']:
        raise ValueError('Cast needs distinct six-digit hero/listener colors')
    fmt=summary.get('video_format','tiktok');w,h=(1920,1080) if fmt=='youtube' else (1080,1920)
    assets=project/'assets';assets.mkdir(exist_ok=True)
    if gsap_path: shutil.copyfile(gsap_path,assets/'gsap.min.js')
    elif not (assets/'gsap.min.js').exists():
        urllib.request.urlretrieve('https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js',assets/'gsap.min.js')
    scenes=[];anim=[];manifest=[]
    def native_svg(resource_name,provenance):
        resource=(plan_path.parent/resource_name).resolve()
        if not resource.is_relative_to(plan_path.parent.resolve()) or resource.suffix!='.svg':
            raise ValueError('SVG resource must remain inside the visual-plan directory')
        svg=resource.read_text()
        if not re.search(fr'viewBox=[\"\']0 0 {w} {h}[\"\']',svg):
            raise ValueError('SVG resource must have the native viewBox')
        if not provenance:raise ValueError('Authored SVG requires provenance')
        return svg
    for i,shot in enumerate(edit['shots']):
        sid=f's{i}';a=shot['startMs']/1000;b=shot['endMs']/1000;length=b-a
        phases=shot['acting'].get('phases') if shot['framing'] not in ('insert','diagram') else None
        phases=phases or [{'at':0,'pose':shot['pose'],'emotion':shot['emotion']}]
        if shot.get('performance') or shot.get('ensemble') or shot.get('scene_graph'):
            phases=[{'at':0,'pose':shot['pose'],'emotion':shot['emotion']}]
        performances=[];phase_svgs=[]
        if shot.get("scene_graph"):
            from scene_graph import materialize
            graph_svg,layer_records=materialize(shot["scene_graph"],plan_path.parent,w,h,sid)
            if 'data-person=' in graph_svg:
                from character_research import verify as verify_character_research
                verify_character_research(project)
            shot["scene_layers"]=layer_records
            for item in layer_records:
                manifest.append({"file":item["file"],"sha256":item["sha256"],"provenance":item["provenance"]})
                for raster in item.get('raster_assets',[]):
                    manifest.append({k:raster[k] for k in ('file','sha256','provenance')})
        for j,phase in enumerate(phases):
            pid=f'{sid}-p{j}';pose_shot={**shot,'pose':phase['pose'],'emotion':phase['emotion'],'gaze':phase.get('gaze','forward')}
            if shot.get('scene_graph'):
                svg=graph_svg.replace('</svg>',light_overlay(shot,w,h,pid)+'</svg>')
            elif shot.get('svg_asset'):
                svg=native_svg(phase.get('svg_asset',shot['svg_asset']),shot.get('provenance'))
                if '</svg>' not in svg:raise ValueError('Native SVG resource needs a closed root')
                before,after=svg.rsplit('</svg>',1)
                svg=before+light_overlay(shot,w,h,pid)+'</svg>'+after
            else:
                svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{draw(pose_shot,w,h,cast)}{light_overlay(shot,w,h,pid)}</svg>'
            asset=f'shot-{i+1:03d}-phase-{j+1}.svg';(assets/asset).write_text(svg)
            phase_svgs.append(svg)
            manifest.append({'file':'assets/'+asset,'sha256':hashlib.sha256(svg.encode()).hexdigest(),
                             'provenance':shot.get('provenance','Original authored scene-graph geometry; see hashed source layers.' if shot.get('scene_graph') else 'Original Python/SVG drawing: scripts/trending/visuals.py')})
            performances.append(f'<div class="performance" id="{pid}"><div class="camera">{svg}</div></div>')
            t=a+length*phase['at'];end=a+length*phases[j+1]['at'] if j+1<len(phases) else b
            anim.append(f'tl.set("#{pid}",{{opacity:1}},{t});')
            if j:anim.append(f'tl.set("#{sid}-p{j-1}",{{opacity:0}},{t});')
            if shot.get('ensemble'):
                from ensemble import compile_ensemble
                anim.extend(compile_ensemble(shot['ensemble'],svg,f'#{pid}',a,length))
            elif shot.get('performance'):
                from performance import compile_animation
                for target in ('rig-head','rig-torso','rig-arm-left','rig-arm-right','rig-hand-left','rig-hand-right','rig-eye','rig-pupil','rig-brow','rig-mouth','rig-leg-left','rig-leg-right'):
                    if not any(target in c.split() for c in re.findall(r'class=[\"\']([^\"\']*)[\"\']',svg)):
                        raise ValueError('Performance SVG missing required articulated target '+target)
                anim.extend(compile_animation(shot['performance'],f'#{pid}',a,length))
            elif not shot.get('svg_asset') and not shot.get('scene_graph') and shot['framing'] not in ('insert','diagram'):
                segment=end-t
                # Pose, face and held prop change together; the prop remains on its hand socket.
                anim.append(f'tl.fromTo("#{pid} .head",{{rotation:-2,transformOrigin:"50% 80%"}},{{rotation:0,duration:{min(.3,segment*.2)},ease:"sine.out"}},{t});')
                if shot['camera']['view']!='back':
                    anim.append(f'tl.fromTo("#{pid} .eyes",{{scaleY:1,transformOrigin:"50% 50%"}},{{scaleY:.05,duration:.1,repeat:1,yoyo:true}},{t+segment*.55});')
                if phase['pose']!='rest':
                    anim.append(f'tl.fromTo("#{pid} .arm-right",{{rotation:6,transformOrigin:"0% 0%"}},{{rotation:0,duration:{min(.25,segment*.2)},ease:"sine.out"}},{t});')
        if shot.get('scene_graph'):
            from scene_graph import compile_camera
            anim.extend(compile_camera(shot['scene_graph'],sid,a,length,w,h))
        anim.extend(compile_motion(shot.get('motion',[]),sid,a,length,phase_svgs))
        scenes.append(f'<section class="scene" id="{sid}" aria-label="{html.escape(shot["action"],quote=True)}">{"".join(performances)}</section>')
        incoming=shot.get('transition','cut');duration_ms=shot.get('transition_ms',0) if incoming!='cut' else 0
        if incoming=='dissolve':
            anim.append(f'tl.fromTo("#{sid}",{{opacity:0}},{{opacity:1,duration:{duration_ms/1000},ease:"none"}},{a});')
        else:
            anim.append(f'tl.set("#{sid}",{{opacity:1}},{a});')
            if incoming=='wipe':anim.append(f'tl.fromTo("#{sid}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{duration_ms/1000},ease:"sine.inOut"}},{a});')
        next_shot=edit['shots'][i+1] if i+1<len(edit['shots']) else {}
        overlap=next_shot.get('transition_ms',0)/1000 if next_shot.get('transition','cut')!='cut' else 0
        if i+1<len(edit['shots']):anim.append(f'tl.set("#{sid}",{{opacity:0}},{b+overlap});')
        move=shot['camera'].get('move')
        if move:
            anim.append(f'tl.fromTo("#{sid} .camera",{{x:0,scale:1,transformOrigin:"50% 45%"}},{{x:{move.get("x",0)*w},scale:{move.get("push",1)},duration:{length},ease:"sine.inOut"}},{a});')
        if not shot.get('svg_asset') and not shot.get('scene_graph') and shot['framing'] in ('insert','diagram'):
            for n in range(3):
                anim.append(f'tl.fromTo("#{sid} .n{n}",{{opacity:.25}},{{opacity:1,duration:{min(.35,length*.12)}}},{a+length*(.12+n*.20)});')
    # Global verbatim chunks span shot changes; no manually invented summary captions.
    for i,cue in enumerate(timing['cues'] if not plan.get('captions',{}).get('phrase_layout') else []):
        chunks=caption_chunks(summary['beats'][i]['narration'])
        for j,text in enumerate(chunks):
            ident=f'c{i}-{j}';start=(cue['startMs']+(cue['endMs']-cue['startMs'])*j/len(chunks))/1000
            end=(cue['startMs']+(cue['endMs']-cue['startMs'])*(j+1)/len(chunks))/1000
            scenes.append(f'<div class="caption" id="{ident}">{html.escape(text)}</div>')
            anim.extend([f'tl.set("#{ident}",{{opacity:1}},{start});',f'tl.set("#{ident}",{{opacity:0}},{end});'])
    if plan.get('captions',{}).get('phrase_layout'):
        from captions import layout
        for i,cue in enumerate(layout(summary,timing,1324 if fmt=='youtube' else 724)):
            ident=f'phrase-{i}'
            scenes.append(f'<div class="caption" id="{ident}">'+ '<br>'.join(html.escape(line) for line in cue['lines'])+'</div>')
            anim.extend([f'tl.set("#{ident}",{{opacity:1}},{cue["startMs"]/1000});',f'tl.set("#{ident}",{{opacity:0}},{cue["endMs"]/1000});'])
    duration=timing['durationMs']/1000
    # Keep closing picture through the full silent ending hold (including final frame).
    anim.append(f'tl.set("#s{len(edit["shots"])-1}",{{opacity:1}},{duration});')
    left,width=(280,1360) if fmt=='youtube' else (110,760)
    doc=f'''<!doctype html><html lang="{summary.get('language','vi')}"><head><meta charset="utf-8"><title>{html.escape(summary['title'])}</title>
<script src="assets/gsap.min.js"></script><style>*{{box-sizing:border-box}}html,body{{margin:0;font-family:"DejaVu Sans",sans-serif}}#root{{position:relative;width:{w}px;height:{h}px;overflow:hidden}}.scene{{position:absolute;inset:0;opacity:0}}.scene svg{{width:{w}px;height:{h}px}}.performance{{position:absolute;inset:0;opacity:0}}.camera{{position:absolute;inset:0}}.caption{{position:absolute;left:{left}px;width:{width}px;opacity:0;text-align:center;font-size:48px;line-height:1.3;font-weight:700;color:#fff7e4;background:none;padding:12px 18px;border-radius:0;text-shadow:0 2px 4px #000,0 0 2px #000}}</style></head><body>
<div id="root" data-composition-id="trending" data-start="0" data-width="{w}" data-height="{h}" data-duration="{duration}">{''.join(scenes)}<audio id="voice" src="voiceover.wav" data-start="0" data-duration="{duration}" data-track-index="0"></audio></div>
<script>const tl=gsap.timeline({{paused:true}});{''.join(anim)}window.__timelines={{trending:tl}};</script></body></html>'''
    for stale in ('verified.json','delivery.json','retention-review.json'):(project/stale).unlink(missing_ok=True)
    doc=bottom_captions(doc,fmt)
    if plan.get('captions',{}).get('theme') is not None:
        from whiteboard import caption_css
        doc=doc.replace('</head>','<style>'+caption_css(plan['captions']['theme'])+'</style></head>',1)
    if plan.get('captions',{}).get('phrase_layout'):
        # Short phrases do not need a full-width box. Explicit measured line breaks
        # still cap narration at two lines, with the owner's bottom placement.
        override=f'<style>.caption{{left:50%;width:max-content;max-width:{width}px;transform:translateX(-50%);border-radius:0;background:none}}</style>'
        doc=doc.replace('</head>',override+'</head>',1)
    (project/'index.html').write_text(doc)
    (project/'shot-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
    (project/'editorial-audit.json').write_text(json.dumps(audit(edit,project),ensure_ascii=False,indent=2)+'\n')
    for name,value in [('edit-plan.json',edit),('visual-bible.json',{'style_id':STYLE,'cast':cast,'sets':plan['direction']['sets'],'palettes':plan['direction']['palettes'],'script':plan['direction']['script'],'original_asset_manifest':manifest,'limitations':'Legacy actors use staged poses. Opt-in performance uses authored profile IK sampled at 30 Hz; no walk cycles, automatic story acting or phoneme alignment. Custom SVG performances remain independent.'}),('hyperframes.json',{'paths':{'assets':'assets','compositions':'compositions'}})]:
        (project/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
    record(project,edit['direction'],['summary.json','timeline.json','voiceover.wav','index.html','shot-plan.json','edit-plan.json','visual-bible.json','assets/gsap.min.js']+[item['file'] for item in manifest])
    return edit


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('summary','project','plan'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--gsap',type=Path,help='Use an existing local GSAP distribution')
    a=p.parse_args();result=compose(a.summary,a.project,a.plan,a.gsap)
    print(f'Authored {len(result["shots"])} native shots; inspect rendered snapshots before approval.')
