#!/usr/bin/env python3
"""Illustrated, seekable portrait book composition driven by actual VieNeu cue times."""
import argparse
import html
import json
from pathlib import Path
import urllib.request


def illustration(kind):
    if kind == 'church':
        return '<path d="M150 580V280L330 100L510 280V580" fill="#ab845a"/><path d="M280 580V360Q330 290 380 360V580" fill="#17323c"/><path d="M600 600V200M600 340L490 250M600 290L730 140" stroke="#b08b60" stroke-width="35"/><g fill="#7b9d88"><ellipse cx="610" cy="150" rx="160" ry="100"/><ellipse cx="480" cy="245" rx="100" ry="70"/><ellipse cx="740" cy="130" rx="105" ry="70"/></g>'
    if kind == 'sheep':
        return ''.join(f'<g transform="translate({x} {y})"><path d="M-45 40V100M35 40V100" stroke="#cfb583" stroke-width="13"/><ellipse rx="85" ry="55" fill="#e5dac0"/><ellipse cx="75" cy="0" rx="32" ry="39" fill="#8b7257"/><circle cx="85" cy="-8" r="5" fill="#122b35"/></g>' for x,y in [(300,270),(650,350),(400,470)])
    if kind == 'king':
        return '<path d="M330 640L370 350Q500 270 630 350L670 640Z" fill="#b38b53"/><circle cx="500" cy="240" r="90" fill="#d7b78b"/><path d="M410 170L380 70L460 120L500 40L540 120L620 70L590 170Z" fill="#eac57c"/><path d="M450 270Q500 420 550 270" fill="#ddd7bf"/><path d="M300 260V680" stroke="#d5b378" stroke-width="18"/>'
    if kind == 'stones':
        return '<path d="M200 420Q500 570 800 420L710 650H290Z" fill="#b48b5c"/><ellipse cx="360" cy="340" rx="95" ry="130" fill="#e8dfcc" transform="rotate(-20 360 340)"/><ellipse cx="635" cy="340" rx="95" ry="130" fill="#10212d" stroke="#a1bbb7" stroke-width="4" transform="rotate(20 635 340)"/><path d="M330 270L350 220M610 260L630 210" stroke="#a5b5ad" stroke-width="7" stroke-linecap="round"/>'
    if kind == 'tea':
        return '<path d="M270 270H650L600 550Q460 620 320 550Z" fill="#a6d4cf" fill-opacity=".6" stroke="#dfebd3" stroke-width="5"/><path d="M640 300Q850 300 770 450Q740 490 620 470" fill="none" stroke="#b3d8d0" stroke-width="18"/><path d="M285 345H635L600 550Q460 620 320 550Z" fill="#c29657" fill-opacity=".85"/><path d="M380 220Q320 150 390 90M490 220Q430 150 500 90M600 220Q540 150 610 90" fill="none" stroke="#e8dfc3" stroke-width="7" stroke-linecap="round"/><ellipse cx="470" cy="615" rx="260" ry="25" fill="#ad895e"/>'
    if kind == 'merchant':
        return '<path d="M180 640V260H420V640Z" fill="#b08c60"/><path d="M180 260Q300 70 420 260" fill="#d6b483"/><path d="M250 640V420Q300 350 350 420V640" fill="#122b35"/><path d="M470 600Q650 450 800 350" stroke="#d6b483" stroke-width="7" stroke-dasharray="15 15" fill="none"/><path d="M670 300L750 180L830 300L750 420Z" fill="#ddc087"/><circle cx="750" cy="300" r="25" fill="#142f3a"/>'
    if kind == 'map':
        return '<path d="M100 180L350 120L650 200L900 130V640L650 710L350 630L100 690Z" fill="#bb986c"/><path d="M350 120V630M650 200V710" stroke="#856747" stroke-width="5"/><path d="M180 550Q330 250 500 440T800 300" stroke="#f1dfab" stroke-width="9" stroke-dasharray="18 14" fill="none"/><circle cx="180" cy="550" r="18" fill="#17323c"/><path d="M770 270L830 330M830 270L770 330" stroke="#17323c" stroke-width="10"/>'
    pyramids = '<path d="M80 520L350 150L620 520Z" fill="#c89c62"/><path d="M350 150L450 520H620Z" fill="#846344"/><path d="M450 520L700 230L940 520Z" fill="#d7b27b"/>'
    person = '<g fill="#192a30"><circle cx="495" cy="305" r="27"/><path d="M470 333Q500 315 521 340L552 470H450Z"/><path d="M470 460L455 520H480L500 470L520 520H545L528 455Z"/><path d="M525 345L565 405L550 418L510 380Z"/></g><path d="M576 325L565 525" stroke="#192a30" stroke-width="12" stroke-linecap="round"/>'
    if kind in ('dream', 'journey'):
        return pyramids + '<path d="M530 560Q300 610 470 690T500 850" fill="none" stroke="#ffe3a6" stroke-width="7" stroke-dasharray="16 14"/>' + person
    if kind == 'book':
        return '<g transform="translate(280 100) rotate(-8 220 260)"><rect x="-18" y="20" width="470" height="570" rx="12" fill="#0a161e"/><rect width="450" height="570" rx="10" fill="#ad7948"/><rect x="28" y="25" width="390" height="520" rx="4" fill="none" stroke="#ffe4b3" stroke-width="3"/><path d="M50 430L220 200L400 430Z" fill="#efcc8f"/><circle cx="225" cy="145" r="44" fill="#ffe4b3"/><path d="M24 0V570" stroke="#714b35" stroke-width="10"/></g>'
    if kind in ('shop', 'crystal'):
        return '<path d="M160 520H850V550H160Z" fill="#9a704c"/><path d="M200 150Q500 -80 810 150V520H740V180Q500 0 270 180V520H200Z" fill="#b18b60"/>' + ''.join(f'<g transform="translate({x} {y})"><path d="M0 0L-45 75L0 130L45 75Z" fill="#a9d5d0" fill-opacity=".78" stroke="#e7f4dc" stroke-width="3"/><path d="M0 0V130M-45 75H45" fill="none" stroke="#efffee" stroke-width="2"/></g>' for x,y in [(350,280),(510,230),(680,285)])
    if kind == 'loss':
        return '<path d="M360 220Q500 290 640 220L680 450Q500 560 320 450Z" fill="#b98b56"/><path d="M370 220L340 120H650L630 220" fill="#cfa771"/><path d="M310 290L690 470M690 290L310 470" stroke="#ed9776" stroke-width="12"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="24" fill="#ebc77d"/>' for x,y in [(310,560),(590,610),(730,530)])
    if kind in ('compass','stars'):
        return '<circle cx="500" cy="340" r="230" fill="#122a35" stroke="#dbb47a" stroke-width="4"/><circle cx="500" cy="340" r="185" fill="none" stroke="#dbb47a" stroke-width="2" stroke-dasharray="2 22"/><path d="M500 130L550 340L500 550L450 340Z" fill="#e8c48c"/><path d="M290 340L500 290L710 340L500 390Z" fill="#9ab7b4"/><circle cx="500" cy="340" r="22" fill="#112630"/>'
    return '<path d="M500 600V440Q500 350 240 180M500 440Q500 350 770 180" fill="none" stroke="#dbb47a" stroke-width="28" stroke-linecap="round"/><path d="M240 280V180H340M670 180H770V280" fill="none" stroke="#dbb47a" stroke-width="22" stroke-linecap="round"/>' + '<circle cx="500" cy="630" r="45" fill="#e7c58e"/>'


def compose(summary_path, project, visual_plan=None):
    data = json.loads(summary_path.read_text(encoding='utf-8'))
    if data.get('genre', 'book-summary') != 'book-summary':
        raise ValueError('Book composer only: storytelling needs a full-frame authored composition; see .github/prompts/storytelling.md')
    timing = json.loads((project / 'timeline.json').read_text())
    cues = timing['cues']
    plans = None
    if visual_plan:
        from scenic import scene, actions
        plans = json.loads(visual_plan.read_text(encoding='utf-8'))['beats']
        if len(plans) != len(cues):
            raise ValueError('Visual plan must cover every narration cue')
    if len(cues) != len(data['beats']):
        raise ValueError('Narration and cue count differ')
    duration = timing['durationMs'] / 1000
    series = data.get('series', {})
    part, total = series.get('part', 1), series.get('total', 1)
    assets = project / 'assets'
    assets.mkdir(exist_ok=True)
    urllib.request.urlretrieve('https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js', assets / 'gsap.min.js')
    scenes, animations, edit_shots = [], [], []
    for i, (beat, cue) in enumerate(zip(data['beats'], cues)):
        start = cue['startMs'] / 1000
        end = cues[i+1]['startMs'] / 1000 if i+1 < len(cues) else duration
        length = end - start
        words = cue['text'].split()
        chunks = [' '.join(words[j:j+9]) for j in range(0,len(words),9)]
        captions = ''.join(f'<div class="caption" id="cap{i}-{j}">{html.escape(chunk)}</div>' for j,chunk in enumerate(chunks))
        subshots=plans[i].get('shots') if plans else None
        if subshots:
            # Keep the approved book frame/narration; cut the illustration independently.
            if any(not isinstance(s.get('weight'),(int,float)) or s['weight']<=0 for s in subshots):
                raise ValueError('Every authored book shot needs a positive weight')
            total_weight=sum(s['weight'] for s in subshots);cursor=cue['startMs'];elapsed=0;parts=[]
            end_ms=round(end*1000)
            for j,shot in enumerate(subshots):
                elapsed+=shot['weight'];stop=round(cue['startMs']+(end_ms-cue['startMs'])*elapsed/total_weight)
                sid=f'bookshot-{i}-{j}';a=cursor/1000;span=(stop-cursor)/1000
                parts.append(f'<g id="{sid}" opacity="0">{scene(shot,sid)}</g>')
                animations.extend([f'tl.set("#{sid}",{{opacity:1}},{a});',f'tl.set("#{sid}",{{opacity:0}},{stop/1000});'])
                animations.extend(actions(shot,f'#{sid}',a,span))
                edit_shots.append(dict(startMs=cursor,endMs=stop,role=shot.get('role'),
                                       asset=shot['set'],subject=shot.get('subject'),action=shot.get('action'),
                                       **({'hold_reason':shot['hold_reason']} if shot.get('hold_reason') else {})))
                cursor=stop
            art=''.join(parts)
        else:
            art = scene(plans[i], f'scenic-{i}') if plans else illustration(beat.get('visual', 'compass'))
        artbox = '0 0 1080 1080' if plans else '0 0 1000 900'
        scenes.append(f'<section id="scene{i}" class="scene clip" data-start="{start}" data-duration="{length}"><div class="eyebrow">{html.escape(beat.get("label", ""))}</div><h1>{html.escape(beat.get("heading", data["title"]))}</h1><svg class="art" viewBox="{artbox}" aria-label="Minh họa gốc cho ý chính">{art}</svg>{captions}</section>')
        animations.extend([f'tl.set("#scene{i}",{{opacity:1}},{start});', f'tl.fromTo("#scene{i} .art",{{y:18,scale:.96}},{{y:-12,scale:1.025,duration:{length},ease:"none"}},{start});', f'tl.fromTo("#scene{i} h1",{{y:28,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"power2.out"}},{start});'])
        if plans and not subshots:
            animations.extend(actions(plans[i], f'#scene{i}', start, length))
        if i+1 < len(cues):
            animations.append(f'tl.set("#scene{i}",{{opacity:0}},{end});')
        for j in range(len(chunks)):
            t = start + length * j/len(chunks)
            stop = start + length * (j+1)/len(chunks)
            animations.append(f'tl.set("#cap{i}-{j}",{{opacity:1}},{t});tl.set("#cap{i}-{j}",{{opacity:0}},{stop});')
    document = '''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Nhà giả kim · phần 1</title>
<script src="assets/gsap.min.js"></script><style>
*{box-sizing:border-box}html,body{margin:0;background:#0c1d28;color:#f6e4c7;font-family:"DejaVu Sans",sans-serif}
#root{width:1080px;height:1920px;position:relative;overflow:hidden;background:#102a37}
.background{position:absolute;inset:0;width:1080px;height:1920px}.brand{position:absolute;left:96px;top:130px;font-size:23px;letter-spacing:5px;color:#d6ba8b}
.series{position:absolute;right:160px;top:130px;font-size:23px;color:#d6ba8b}.scene{position:absolute;inset:0;opacity:0}
.eyebrow{position:absolute;left:96px;top:250px;width:800px;font-size:24px;letter-spacing:3px;color:#d6ba8b}
h1{position:absolute;left:90px;top:300px;width:800px;margin:0;font-size:76px;line-height:1.18;font-weight:700;letter-spacing:-2px}
.art{position:absolute;left:30px;top:570px;width:960px;height:840px;transform-origin:center}
.caption{position:absolute;left:96px;top:1370px;width:785px;min-height:180px;opacity:0;font-size:48px;line-height:1.45;text-align:left;color:#fff3df;font-weight:500;text-shadow:0 2px 14px #10222b}
</style></head><body><div id="root" data-composition-id="book" data-width="1080" data-height="1920" data-start="0" data-duration="DURATION">
<svg class="background" viewBox="0 0 1080 1920"><defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0b202d"/><stop offset="1" stop-color="#24444b"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sky)"/><circle cx="830" cy="800" r="180" fill="#ecc68a" opacity=".11"/><path d="M0 1150Q280 950 700 1170T1080 1100V1920H0Z" fill="#b38759" opacity=".14"/><path d="M0 1280Q480 1050 1080 1330V1920H0Z" fill="#d9ae74" opacity=".09"/></svg>
<div class="brand">BOOK_CREDIT</div>SERIES_LABEL
SCENES
<audio id="voice" src="voiceover.wav" data-start="0" data-duration="DURATION" data-track-index="0"></audio>
<script>const tl=gsap.timeline({paused:true});ANIMATIONS
window.__timelines={book:tl};</script></div></body></html>'''
    if plans:
        scenic_css = '<style>h1{top:285px;font-size:52px;line-height:1.2;width:800px;letter-spacing:-1px}.eyebrow{top:233px;font-size:23px}.art{left:0;top:450px;width:1080px;height:1080px;overflow:hidden}.caption{top:1490px;left:88px;width:800px;font-size:43px;line-height:1.35;padding:16px 20px;background:#15303c;border-radius:12px;min-height:145px}.world{transform-box:view-box}</style>'
        document = document.replace('</head>', scenic_css+'</head>')
    if data.get('video_format') == 'youtube':
        if not plans:
            raise ValueError('YouTube requires an authored scenic plan')
        landscape_css = '<style>#root{width:1920px;height:1080px}.background{width:1920px;height:1080px}.art{left:0;top:0;width:1080px;height:1080px}.brand{left:1150px;top:75px;width:650px;font-size:23px;letter-spacing:2px}.series{display:none}.eyebrow{left:1150px;top:180px;width:650px;font-size:23px}h1{left:1150px;top:240px;width:650px;font-size:58px;line-height:1.2}.caption{left:1130px;top:540px;width:650px;min-height:210px;font-size:48px;padding:25px;line-height:1.5}</style>'
        document = document.replace('</head>', landscape_css+'</head>').replace('data-width="1080" data-height="1920"', 'data-width="1920" data-height="1080"')
    document = document.replace('Nhà giả kim · phần 1', html.escape(data['title']) + f' · phần {part}')
    document = document.replace('BOOK_CREDIT', html.escape(data['title'].upper() + ' · ' + data['author'].upper()))
    document = document.replace('SERIES_LABEL', f'<div class="series">{part:02d} / {total:02d}</div>' if total > 1 else '')
    document = document.replace('DURATION', str(duration)).replace('SCENES', '\n'.join(scenes)).replace('ANIMATIONS','\n'.join(animations))
    for stale in ('verified.json','delivery.json'):
        (project / stale).unlink(missing_ok=True)
    from caption_layout import bottom_captions
    document=bottom_captions(document,data.get('video_format','tiktok'))
    (project / 'index.html').write_text(document,encoding='utf-8')
    (project / 'hyperframes.json').write_text(json.dumps({'$schema':'https://hyperframes.heygen.com/schema/hyperframes.json','paths':{'assets':'assets','compositions':'compositions'}}))
    if data.get('retention'):
        from retention import check_project
        (project/'edit-plan.json').write_text(json.dumps({'timing':'Estimated cuts inside measured narration cues','shots':edit_shots},ensure_ascii=False,indent=2)+'\n')
        print(check_project(project))
    print(f'Composed {len(cues)} illustrated beats, {duration:.2f}s')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--summary',type=Path,required=True)
    parser.add_argument('--project',type=Path,required=True)
    parser.add_argument('--visual-plan',type=Path,help='Authored scene/action plan, one entry per cue')
    args=parser.parse_args()
    compose(args.summary,args.project,args.visual_plan)
