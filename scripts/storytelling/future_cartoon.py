"""Original time-loop office cartoon; shared rig, independently authored staging and props."""
import html
import json
from pathlib import Path
import shutil
import urllib.request


def compose(data,project,character,room):
    timing=json.loads((project/'timeline.json').read_text());cues=timing['cues'];duration=timing['durationMs']/1000
    if len(cues)!=len(data['beats']):raise ValueError('Cue/shot count mismatch')
    assets=project/'assets';assets.mkdir(exist_ok=True)
    local=Path(__file__).resolve().parents[2]/'outputs/publish/san-sale/project/assets/gsap.min.js'
    if local.exists():shutil.copy2(local,assets/'gsap.min.js')
    else:urllib.request.urlretrieve('https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js',assets/'gsap.min.js')
    def cast(x,y=1740,s=.9,role='hero',mood='happy',cup=False):
        body=character(x,y,s,mood,role='hero' if role=='hero' else 'courier')
        if role!='hero':
            body=body.replace('class="courier"',f'class="{role}"')
            glasses='<path d="M-108 -872H-15V-803H-108ZM16 -872H109V-803H16ZM-15 -838H16" stroke="#344b59" stroke-width="10" fill="#bed4d0" fill-opacity=".22"/>'
            body=body.replace('<path d="M-6 -815',glasses+'<path d="M-6 -815')
        if role=='elder':body=body.replace('#68544c','#b6b5aa').replace('#5d8792','#939a88')
        if cup:
            # Keep the cup inside the right-arm transform, attached to the animated hand.
            mug='<path d="M102 -355H172V-275H102Z" fill="#d0b785" stroke="#405156" stroke-width="7"/><path d="M172 -342Q218 -342 202 -300Q193 -287 172 -298" stroke="#405156" stroke-width="7" fill="none"/>'
            at=body.index('</g><g class="head">')
            body=body[:at]+mug+body[at:]
        return body
    def portal(x=760,y=850,s=1):
        return f'<g class="portal" transform="translate({x} {y}) scale({s})"><ellipse rx="210" ry="515" fill="#698d9d" fill-opacity=".15" stroke="#769caa" stroke-width="20"/><ellipse class="portal-glow" rx="175" ry="480" fill="#b0d5c6" fill-opacity=".24" stroke="#c8dec0" stroke-width="9"/><path d="M-150 215Q50 -75 100 -290M-130 315Q120 75 135 -150" stroke="#d8e5bf" stroke-width="7" fill="none" opacity=".7"/></g>'
    def desk():
        return '<g class="office-desk"><path d="M190 1260H900V1310H190Z" fill="#a38667" stroke="#596368" stroke-width="8"/><path d="M235 1310V1770M855 1310V1770" stroke="#7f7866" stroke-width="24"/><rect x="590" y="1000" width="270" height="230" rx="15" fill="#415c6b" stroke="#314c59" stroke-width="12"/><path d="M720 1230V1260M660 1260H800" stroke="#354d59" stroke-width="15"/><path d="M620 1060H825M620 1100H810M620 1140H805" stroke="#b9cdb6" stroke-width="10"/></g>'
    def paper(x=620,y=360,long=False):
        h=740 if long else 450
        body=f'<g class="paper" transform="translate({x} {y})"><rect width="280" height="{h}" rx="15" fill="#f7edcf" stroke="#8e8b78" stroke-width="6"/>'
        for j in range(11 if long else 5):body+=f'<path d="M35 {70+j*52}H230" stroke="#a0a390" stroke-width="7"/>'
        return body+'</g>'
    def screen(index):
        body='<rect width="1080" height="1920" fill="#dfd8c8"/><rect x="150" y="300" width="760" height="960" rx="35" fill="#f6ecd5" stroke="#405760" stroke-width="14"/>'
        labels=['XÁC NHẬN HỦY','CẦN ĐỦ CHỮ KÝ'] if index==6 else ['HỢP ĐỒNG MỚI','NGÀY MAI · CÒN 5 PHÚT']
        body+=f'<text x="530" y="425" text-anchor="middle" font-size="48" font-weight="bold" fill="#405760">{labels[0]}</text>'
        if index==6:
            for j in range(5):
                y=540+j*110
                body+=f'<rect x="230" y="{y}" width="540" height="80" rx="12" fill="#dedfcd"/><rect x="790" y="{y+12}" width="45" height="45" fill="none" stroke="#758d89" stroke-width="5"/>'
        else:
            body+='<circle cx="530" cy="740" r="160" fill="#acc6bd"/><path d="M530 610V740L620 800" stroke="#486675" stroke-width="16" fill="none" stroke-linecap="round"/>'
        body+=f'<text x="530" y="1160" text-anchor="middle" font-size="42" fill="#405760">{labels[1]}</text>'
        return body
    def drawing(i):
        if i==6:return screen(i)
        body=room(0)
        if i in (0,1,2,3,4,5,8,9):body+=portal(800 if i!=9 else 700,850,.9)
        if i in (3,4):body+=portal(190,790,.55)
        if i in (5,8):
            body+=cast(470,2750,2.25,mood='sad' if i==5 else 'shock',cup=False)
            if i==5:body+=cast(895,1710,.7,role='elder')+paper(700,430,long=True)
            else:
                body+='<g class="notification"><rect x="155" y="350" width="730" height="160" rx="20" fill="#f0e7cc" stroke="#6a8787" stroke-width="7"/><text x="520" y="445" text-anchor="middle" font-size="45" fill="#405760">BẠN CÓ MỘT CA LÀM MỚI</text></g>'
            return body
        if i in (0,9):body+=cast(500 if i==0 else 610,1750,.97,role='hero' if i==0 else 'future',cup=i==9)
        elif i in (1,2):body+=cast(300,1730,.82,mood='shock')+cast(810,1730,.82,role='future',mood='sad',cup=i==1)
        elif i==3:body+=cast(210,1720,.75,mood='shock')+cast(560,1720,.75,role='future')+cast(900,1720,.68,role='later')+paper(640,500)
        elif i==4:
            for j,(x,s) in enumerate([(140,.62),(370,.7),(640,.7),(920,.62)]):body+=cast(x,1740,s,role='hero' if j==0 else f'future{j}',mood='sad' if j==0 else 'happy')
            body+=paper(480,450)
        elif i==7:
            body+=cast(170,1720,.68,role='future')+cast(880,1720,.68,role='elder')+cast(410,1830,.94,mood='sad')+desk()
        if i==2:
            body+='<g class="lock"><rect x="260" y="860" width="210" height="160" rx="22" fill="#d2b67e" stroke="#536c74" stroke-width="8"/><path d="M300 860V790Q365 720 430 790V860" fill="none" stroke="#536c74" stroke-width="18"/><circle cx="365" cy="933" r="18" fill="#536c74"/></g>'
        return body
    scenes=[];anim=[]
    def tween(sel,a,b,start):anim.append(f'tl.fromTo({json.dumps(sel)},{json.dumps(a)},{json.dumps(b)},{start});')
    for i,(beat,cue) in enumerate(zip(data['beats'],cues)):
        start=cue['startMs']/1000;end=cues[i+1]['startMs']/1000 if i+1<len(cues) else duration;length=end-start
        captions=beat['captions'];caps=''.join(f'<div class="caption" id="cap{i}-{j}">{html.escape(t)}</div>' for j,t in enumerate(captions))
        scenes.append(f'<section class="scene" id="s{i}"><svg viewBox="0 0 1080 1920"><g class="camera">{drawing(i)}</g></svg>{caps}</section>')
        anim.extend([f'tl.set("#s{i}",{{opacity:1}},{start});',f'tl.set("#s{i}",{{opacity:0}},{end});'])
        tween(f'#s{i} .camera',{'scale':1,'svgOrigin':'540 1050'},{'scale':1.025,'duration':length,'ease':'none'},start)
        tween(f'#s{i} .portal-glow',{'opacity':.4},{'opacity':1,'duration':1.5,'repeat':int(length/3),'yoyo':True,'ease':'sine.inOut'},start)
        tween(f'#s{i} .head',{'rotation':-2,'transformOrigin':'50% 90%'},{'rotation':3,'duration':.7,'repeat':1,'yoyo':True,'repeatDelay':1},start+length*.3)
        tween(f'#s{i} .eyes',{'scaleY':1,'transformOrigin':'50% 50%'},{'scaleY':.04,'duration':.12,'repeat':1,'yoyo':True},start+length*.5)
        tween(f'#s{i} .arm-right',{'rotation':0,'transformOrigin':'10% 0%'},{'rotation':-15,'duration':.7,'repeat':1,'yoyo':True,'repeatDelay':length*.15},start+length*.25)
        for j in range(int(length/.4)):
            anim.append(f'tl.set("#s{i} .hero .talk",{{opacity:{0 if j%3==0 else 1}}},{start+j*.4});')
        if i in (1,3,4):tween(f'#s{i} .future',{'x':80,'opacity':0},{'x':0,'opacity':1,'duration':1.2},start+.4)
        if i==9:tween(f'#s{i} .future',{'x':-100},{'x':160,'duration':length*.55,'ease':'power1.in'},start+length*.4)
        if i==5:tween(f'#s{i} .paper',{'y':-100},{'y':60,'duration':length*.8},start+.3)
        for j in range(len(captions)):
            a=start+length*j/len(captions);b=start+length*(j+1)/len(captions)
            anim.extend([f'tl.set("#cap{i}-{j}",{{opacity:1}},{a});',f'tl.set("#cap{i}-{j}",{{opacity:0}},{b});'])
    anim.append(f'tl.set("#s{len(cues)-1}",{{opacity:1}},{duration-.02});')
    doc='''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Tôi thuê chính mình của ngày mai</title><script src="assets/gsap.min.js"></script><style>*{box-sizing:border-box}html,body{margin:0;background:#e7dfcc;font-family:"DejaVu Sans",sans-serif}#root{width:1080px;height:1920px;position:relative;overflow:hidden}.scene{position:absolute;inset:0;opacity:0}.scene svg{position:absolute;inset:0;width:1080px;height:1920px}.caption{position:absolute;left:125px;top:1360px;width:640px;padding:12px 20px;line-height:1.3;font-size:48px;font-weight:bold;color:#fff5dd;background:#344c4bf2;border-radius:12px;text-align:center;opacity:0}</style></head><body><div id="root" data-composition-id="future" data-width="1080" data-height="1920" data-start="0" data-duration="DURATION">SCENES<audio id="voice" src="voiceover.wav" data-start="0" data-duration="DURATION" data-track-index="0"></audio><script>const tl=gsap.timeline({paused:true});ANIMATIONS window.__timelines={future:tl};</script></div></body></html>'''
    doc=doc.replace('DURATION',str(duration)).replace('SCENES',''.join(scenes)).replace('ANIMATIONS','\n'.join(anim))
    from caption_layout import bottom_captions
    doc=bottom_captions(doc)
    (project/'index.html').write_text(doc,encoding='utf-8');(project/'hyperframes.json').write_text(json.dumps({'paths':{'assets':'assets','compositions':'compositions'}}))
    print('Authored original future cartoon:',len(cues),'scenes',duration,'seconds')
