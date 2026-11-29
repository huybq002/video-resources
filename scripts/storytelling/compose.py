#!/usr/bin/env python3
"""Original full-frame situational-comedy cartoons, timed to measured VieNeu narration."""
import argparse
import html
import json
from pathlib import Path
import shutil
import sys
import urllib.request

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts/books'))
from video import load_summary

# Readable story captions summarise spoken phrases; the publishing pack also includes
# a complete verbatim SRT. Timing here is estimated inside measured narration cues.
CAPTIONS = [
    ['Chỉ mua một cái đèn','Sắp tiết kiệm nhiều?','Nghe rất có lý!'],
    ['Đã chọn đèn xong','Thêm chút, miễn ship','Phí ship thật lãng phí'],
    ['Thêm một chiếc cốc','Lại tặng mã giảm giá','Không thể bỏ phí mã'],
    ['Mua hộp đựng đồ','Chưa có đồ để đựng?','Đang mua thêm mà!'],
    ['Ba hôm sau…','Lại giao hàng nữa','Anh biết chỗ đặt rồi'],
    ['Phòng bắt đầu chật','Mua thêm một cái kệ','Xếp đồ săn sale!'],
    ['Tiền đi đâu hết?','À, vẫn ở đây…','Trong cốc, hộp và kệ'],
    ['Bán bớt để sửa sai','Lần này rất tỉnh táo','Chụp ảnh rồi bán'],
    ['Chụp ảnh cần đèn','Gửi hàng cần hộp','In đơn cần máy','Còn cần khóa học…'],
    ['Giỏ hàng lại đầy','Lại thiếu một chút…','Để được miễn ship!'],
]


def box(x,y,w=170,h=130):
    return f'<g transform="translate({x} {y})"><path d="M0 0H{w}V{h}H0Z" fill="#c99e70" stroke="#49453f" stroke-width="5"/><path d="M{w*.45} 0V{h}M0 25H{w}" stroke="#ead2a5" stroke-width="15"/><path d="M15 65H55V95H15Z" fill="#eee3ce"/></g>'


def character(x=510,floor=1740,scale=1,mood='happy',role='hero',holding_phone=False):
    shirt='#b26c58' if role=='hero' else '#5d8792'
    brow='M-92 -872L-30 -884M30 -884L92 -872' if mood in ('shock','sad') else 'M-92 -880Q-60 -900 -30 -881M30 -881Q60 -900 92 -880'
    mouth='M-34 -730Q0 -756 34 -730' if mood=='sad' else 'M-40 -755Q0 -700 40 -755'
    body=f'<ellipse cy="5" rx="140" ry="22" fill="#777568" opacity=".24"/><g stroke="#303b3d" stroke-width="13" fill="none" stroke-linecap="round"><path class="leg-left" d="M-50 -225L-70 -15H-105"/><path class="leg-right" d="M50 -225L70 -15H105"/></g><path d="M-100 -295H100V-190H10V-240H-10V-190H-100Z" fill="#5c6060" stroke="#303b3d" stroke-width="7"/>'
    body+=f'<path d="M-105 -590Q0 -635 105 -590L125 -285H-125Z" fill="{shirt}" stroke="#303b3d" stroke-width="8"/><path d="M-45 -615L0 -575L45 -615" fill="#f4dbb9" stroke="#303b3d" stroke-width="7"/>'
    body+='<g class="arm-left" stroke="#303b3d" stroke-width="13" stroke-linecap="round" fill="none"><path d="M-105 -565L-170 -395L-130 -300"/><circle cx="-130" cy="-295" r="19" fill="#f4dbb9"/></g><g class="arm-right" stroke="#303b3d" stroke-width="13" stroke-linecap="round" fill="none"><path d="M105 -565L165 -410L125 -290"/><circle cx="125" cy="-285" r="19" fill="#f4dbb9"/></g>'
    if holding_phone:
        phone='<rect x="85" y="-440" width="100" height="170" rx="16" fill="#e6d4ae" stroke="#374b50" stroke-width="7"/><rect x="98" y="-420" width="74" height="115" fill="#a6c6bf" stroke="none"/>'
        # Place the prop inside the animated arm, so it follows the hand exactly.
        body=body[:-4]+phone+'</g>'
    body+='<g class="head"><path d="M-150 -850Q-180 -1050 0 -1070Q185 -1055 155 -840L140 -745Q100 -625 0 -610Q-110 -635 -145 -755Z" fill="#fff4dc" stroke="#303b3d" stroke-width="8"/><path d="M-151 -855L-167 -950L-130 -1015L-65 -1053L30 -1068L130 -1018L162 -925L150 -853L112 -950L65 -925L14 -970L-40 -930L-75 -962L-124 -913Z" fill="#68544c" stroke="#303b3d" stroke-width="8"/>'
    body+=f'<path d="{brow}" fill="none" stroke="#303b3d" stroke-width="10" stroke-linecap="round"/><g class="eyes" fill="#303b3d"><ellipse cx="-59" cy="-840" rx="13" ry="18"/><ellipse cx="59" cy="-840" rx="13" ry="18"/></g><path d="M-6 -815L-14 -782H8" fill="none" stroke="#b89073" stroke-width="5"/>'
    body+=f'<path d="{mouth}" fill="none" stroke="#303b3d" stroke-width="8" stroke-linecap="round"/><ellipse class="talk" cy="-740" rx="19" ry="25" fill="#6f4f4b" stroke="#303b3d" stroke-width="4" opacity="0"/></g>'
    return f'<g class="{role}"><g transform="translate({x} {floor}) scale({scale})">{body}</g></g>'


def room(clutter=0):
    body='<rect width="1080" height="1920" fill="#e7dfcc"/><path d="M0 1340H1080V1920H0Z" fill="#c3b49d"/><path d="M0 1340H1080M0 1700H1080M340 1340L100 1920M800 1340L1040 1920" stroke="#a49a86" stroke-width="4"/>'
    body+='<path d="M55 220H430V650H55Z" fill="#b4d1d1" stroke="#58696a" stroke-width="8"/><path d="M65 560H420V640H65Z" fill="#91afb4"/><path d="M95 600V470H165V600M200 600V400H265V600M300 600V455H380V600" fill="#86a3ab"/><path d="M240 220V650M55 435H430" stroke="#e8eee1" stroke-width="10"/><path d="M30 205V660H90V205M405 205V660H455V205" fill="#9dafa6"/>'
    body+='<path d="M650 335H1010V355H650Z" fill="#967a60" stroke="#655e53" stroke-width="4"/>'
    for i,c in enumerate(['#ae735b','#c3a35f','#7a9692','#b6a487','#6f828a']):
        body+=f'<path d="M{675+i*45} 335V245H{705+i*45}V335Z" fill="{c}" stroke="#655e53" stroke-width="3"/>'
    body+='<circle cx="840" cy="560" r="70" fill="#f2ead7" stroke="#5b6560" stroke-width="7"/><path d="M840 510V560L880 585" stroke="#5b6560" stroke-width="6" fill="none"/><path d="M45 1230H545V1270H45Z" fill="#9f8062" stroke="#5e5d52" stroke-width="7"/><path d="M80 1270V1620M510 1270V1620" stroke="#826c55" stroke-width="18"/>'
    body+='<path d="M110 1200V1030H390V1200Z" fill="#718b8c" stroke="#465557" stroke-width="9"/><path d="M250 1200V1230M200 1230H300" stroke="#465557" stroke-width="13"/><path d="M150 1065H335M150 1100H290M150 1135H320" stroke="#bfd2b9" stroke-width="7"/>'
    body+='<path d="M920 1450V1310H1020V1450Z" fill="#a87c5d" stroke="#645e50" stroke-width="6"/><path d="M970 1310V1100M970 1210Q890 1090 900 1070M970 1190Q1050 1090 1030 1050" fill="none" stroke="#78916d" stroke-width="22"/>'
    for i in range(clutter):
        body+=box(10+(i%3)*195,1460-(i//3)*145,180,135)
    return body


def phone(mode):
    title='TỦ ĐỒ NHỎ' if mode=='sell' else 'GIỎ HÀNG'
    body='<rect width="1080" height="1920" fill="#ded6c4"/><path d="M180 170Q180 110 245 110H835Q900 110 900 170V1690Q900 1750 835 1750H245Q180 1750 180 1690Z" fill="#f7f1df" stroke="#37494d" stroke-width="22"/>'
    body+=f'<text x="540" y="350" text-anchor="middle" font-size="54" fill="#37494d" font-weight="bold">{title}</text>'
    names=['Đèn bàn','Cốc gốm','Hộp đựng đồ'] if mode!='final' else ['Máy in đơn','Hộp đóng hàng','Đèn chụp ảnh']
    for i,name in enumerate(names):
        y=430+i*165
        body+=f'<rect x="235" y="{y}" width="600" height="150" rx="20" fill="#e2e5d4"/><rect x="260" y="{y+20}" width="115" height="110" rx="15" fill="{["#ceae71","#9ab5ab","#c0a083"][i]}"/><text x="410" y="{y+85}" font-size="36" fill="#394d50">{name}</text><path d="M700 {y+85}H790M745 {y+40}V{y+130}" stroke="#7c948b" stroke-width="7"/>'
    body+='<g class="coupon"><rect x="240" y="920" width="600" height="205" rx="20" fill="#eac386"/><text x="540" y="985" text-anchor="middle" font-size="40" fill="#544d3e">THÊM MỘT CHÚT NỮA</text><text x="540" y="1045" text-anchor="middle" font-size="42" fill="#544d3e" font-weight="bold">MIỄN PHÍ GIAO HÀNG</text><rect x="280" y="1080" width="510" height="18" rx="9" fill="#f8e9bc"/><rect class="meter" x="280" y="1080" width="370" height="18" rx="9" fill="#a77d54"/></g>'
    body+='<rect x="260" y="1430" width="560" height="125" rx="25" fill="#ad6f57"/><path d="M470 1490H610M570 1460L610 1490L570 1520" fill="none" stroke="#fff3db" stroke-width="10"/><g class="finger"><path d="M765 1920L705 1620Q680 1560 710 1545Q740 1535 765 1590L785 1640L805 1530Q810 1480 840 1490Q870 1500 858 1550L845 1690L945 1770L985 1920Z" fill="#f4d9b8" stroke="#39494b" stroke-width="8"/></g>'
    return body


def drawing(index,shot):
    close=index in (3,6)
    if index in (1,2,9): return phone('final' if index==9 else 'cart')
    body=room(7 if index in (5,6,7,8) else 0)
    if index==4:
        body+='<path d="M765 730H1070V1340H765Z" fill="#b4bab0" stroke="#5f6b64" stroke-width="9"/><path d="M810 1280V790H1060V1280" fill="#8e9e98"/>'
        body+=character(860,1620,.62,role='courier')+box(690,1510,240,180)+box(700,1340,190,165)
    mood='sad' if index==6 else 'shock' if index==4 else 'happy'
    body+=character(550 if close else 660,2800 if close else 1780,2.35 if close else .92,mood,holding_phone=index in (0,3,6))
    if index==0:
        body+='<g class="lamp"><path d="M145 1200H275M210 1198V950L300 900" stroke="#6c7d78" stroke-width="15" fill="none"/><path d="M255 855L350 875L330 955L240 930Z" fill="#ccae76" stroke="#4f605e" stroke-width="6"/></g>'
    if index==5:
        body+='<g class="shelf"><path d="M770 880V1680M1010 880V1680M770 1050H1010M770 1300H1010M770 1550H1010" stroke="#7d7966" stroke-width="18"/></g>'
    if index in (7,8):
        body+='<path d="M60 1220Q200 790 460 1220Z" fill="#f3ead6"/><ellipse cx="270" cy="1190" rx="45" ry="17" fill="#9db3a6"/><path d="M225 1190V1090H310V1190" fill="#b1c7b8" stroke="#51675f" stroke-width="6"/>'
    if index==8:
        body+='<g class="shopping-list"><rect x="130" y="520" width="760" height="650" rx="15" fill="#f8f0da" stroke="#52635f" stroke-width="7"/>'
        for i,word in enumerate(['ĐÈN CHỤP','HỘP ĐÓNG HÀNG','MÁY IN ĐƠN','KHÓA HỌC']):
            y=640+i*140
            body+=f'<text x="240" y="{y}" font-size="44" fill="#435854">{word}</text><path class="tick tick-{i}" d="M175 {y-25}L190 {y-5}L225 {y-45}" fill="none" stroke="#ab7658" stroke-width="9"/>'
        body+='</g>'
    return body


def compose(summary,project):
    data=load_summary(summary,'storytelling');timing=json.loads((project/'timeline.json').read_text())
    for stale in ('verified.json','delivery.json'):
        (project/stale).unlink(missing_ok=True)
    if data.get('topic_id')=='ngay-mai-cai-gia':
        from emotional_cartoon import compose as compose_emotional
        return compose_emotional(data,project,character,room)
    if data.get('topic_id')=='ban-than-ngay-mai':
        from future_cartoon import compose as compose_future
        return compose_future(data,project,character,room)
    if data.get('topic_id')!='san-sale': raise ValueError('This authored cartoon is the san-sale example; adapt drawings for a new story')
    cues=timing['cues'];duration=timing['durationMs']/1000
    if len(cues)!=len(data['beats']): raise ValueError('Narration cue coverage mismatch')
    assets=project/'assets';assets.mkdir(exist_ok=True)
    local=ROOT/'outputs/books/nha-gia-kim-01-v6/project/assets/gsap.min.js'
    if local.exists(): shutil.copy2(local,assets/'gsap.min.js')
    else: urllib.request.urlretrieve('https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js',assets/'gsap.min.js')
    scenes=[];anim=[]
    def tween(selector,before,after,start):
        anim.append(f'tl.fromTo({json.dumps(selector)},{json.dumps(before)},{json.dumps(after)},{start});')
    for i,(beat,cue) in enumerate(zip(data['beats'],cues)):
        start=cue['startMs']/1000;stop=cues[i+1]['startMs']/1000 if i+1<len(cues) else duration;length=stop-start
        # Several camera/acting beats inside a narration cue, rather than one long still.
        chunks=CAPTIONS[i]
        caps=''.join(f'<div class="caption" id="c{i}-{j}">{html.escape(s)}</div>' for j,s in enumerate(chunks))
        scenes.append(f'<section id="s{i}" class="scene"><svg viewBox="0 0 1080 1920"><g class="camera">{drawing(i,beat["shot"])}</g></svg>{caps}</section>')
        anim.append(f'tl.set("#s{i}",{{opacity:1}},{start});tl.set("#s{i}",{{opacity:0}},{stop});')
        tween(f'#s{i} .camera',{'scale':1,'svgOrigin':'540 1050'},{'scale':1.035,'duration':length,'ease':'none'},start)
        if i not in (1,2,9):
            tween(f'#s{i} .hero .head',{'rotation':0,'transformOrigin':'50% 90%'},{'rotation':-5 if i==6 else 4,'duration':.6,'repeat':1,'yoyo':True,'repeatDelay':.3},start+length*.32)
            tween(f'#s{i} .hero .eyes',{'scaleY':1,'transformOrigin':'50% 50%'},{'scaleY':.04,'duration':.1,'repeat':1,'yoyo':True},start+length*.47)
            tween(f'#s{i} .hero .arm-right',{'rotation':0,'transformOrigin':'10% 0%'},{'rotation':-30,'duration':.7,'repeat':1,'yoyo':True,'repeatDelay':length*.24},start+length*.18)
            # Cue-estimated speech activity: visible mouth changes, not phoneme alignment.
            for j in range(int(length/.36)):
                t=start+j*.36
                anim.append(f'tl.set("#s{i} .hero .talk",{{opacity:{1 if j%3 else 0},scaleY:{.6 if j%2 else 1}}},{t});')
        if i in (1,2,9):
            tween(f'#s{i} .finger',{'y':130},{'y':0,'duration':.6,'repeat':1,'yoyo':True,'repeatDelay':.7},start+length*.35)
            tween(f'#s{i} .meter',{'scaleX':.45,'transformOrigin':'0% 50%'},{'scaleX':1,'duration':1.1},start+length*.25)
            if i==9:
                tween(f'#s{i} .coupon',{'scale':1,'svgOrigin':'540 1230'},{'scale':1.04,'duration':.25,'repeat':3,'yoyo':True},start+length*.68)
        if i==4: tween(f'#s{i} .courier',{'x':130},{'x':0,'duration':1.4},start+.3)
        if i==8:
            for j in range(4): tween(f'#s{i} .tick-{j}',{'opacity':0},{'opacity':1,'duration':.15},start+length*(.1+j*.19))
        for j in range(len(chunks)):
            a=start+length*j/len(chunks);b=start+length*(j+1)/len(chunks)
            anim.append(f'tl.set("#c{i}-{j}",{{opacity:1}},{a});tl.set("#c{i}-{j}",{{opacity:0}},{b});')
    doc='''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Săn sale đến hết tiền</title><script src="assets/gsap.min.js"></script><style>*{box-sizing:border-box}html,body{margin:0;background:#e7dfcc;font-family:"DejaVu Sans",sans-serif}#root{position:relative;width:1080px;height:1920px;overflow:hidden}.scene{position:absolute;inset:0;opacity:0}.scene svg{width:1080px;height:1920px;position:absolute;inset:0}.caption{position:absolute;left:95px;top:1430px;width:780px;text-align:center;font-size:49px;line-height:1.4;font-weight:700;color:#fff5dd;background:#344c4be8;border-radius:12px;padding:12px 20px;opacity:0}</style></head><body><div id="root" data-composition-id="story" data-start="0" data-width="1080" data-height="1920" data-duration="DURATION">SCENES<audio id="voice" src="voiceover.wav" data-start="0" data-duration="DURATION" data-track-index="0"></audio><script>const tl=gsap.timeline({paused:true});ANIMATIONS window.__timelines={story:tl};</script></div></body></html>'''
    # Last section remains visible through the final half-second of narration tail.
    anim.append(f'tl.set("#s{len(cues)-1}",{{opacity:1}},{duration-.02});')
    doc=doc.replace('left:95px;top:1430px;width:780px','left:125px;top:1140px;width:640px').replace('font-size:49px','font-size:48px')
    doc=doc.replace('DURATION',str(duration)).replace('SCENES',''.join(scenes)).replace('ANIMATIONS','\n'.join(anim))
    from caption_layout import bottom_captions
    doc=bottom_captions(doc)
    (project/'index.html').write_text(doc,encoding='utf-8')
    (project/'hyperframes.json').write_text(json.dumps({'paths':{'assets':'assets','compositions':'compositions'}}))
    print(f'Authored {len(cues)} cartoon scenes, {duration:.2f}s')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--summary',type=Path,required=True);p.add_argument('--project',type=Path,required=True);a=p.parse_args();compose(a.summary,a.project)
