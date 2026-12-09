"""24-second silent visual proof. Original fiction, not a narrated production.

Uses the production scene_graph/materialize + motion compiler, with a paused,
seekable GSAP timeline. All footage/figures are original; reference files stay out.
"""
import argparse
import html
import json
import math
import shutil
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'scripts/trending'))
from whiteboard import WhiteboardStage,INK,CORAL,YELLOW,BLUE,GREEN,caption_css,label
from stagecraft import rect,path,circle
from scene_graph import materialize
from motion import compile_motion


def scene(i,fmt):
    titles=['TIN NHẮN CHƯA ĐẾN','MƯỜI PHÚT… DÀI ĐẾN THẾ?','CÔ MỞ MỘT CUỐN SÁCH','TIN NHẮN ĐÃ ĐẾN']
    captions=['Mai nhìn màn hình. Chưa có tin nhắn mới.','Mười phút trôi qua. Cô lại nhìn đồng hồ.',
              'Cô úp điện thoại xuống và mở cuốn sách.','Khi tin nhắn tới, cô đã đọc hết một chương.']
    s=WhiteboardStage(fmt,titles[i]);w,h=s.w,s.h;p=s.p
    x=w*(.48 if p else .60);y=h*(.48 if p else .49);k=1.28 if p else 1.0
    if i==0:
        s.person('mai',w*(.25 if p else .27),h*.72,1.15 if p else 1.25,hair='bob',pose='point')
        px=x+35 if p else x;py=y-160*k
        s.stroke('phone',f'M{px-95*k} {py}h{190*k}v{340*k}h{-190*k}Z',.03,.30,'Show the object Mai is waiting for.',width=6)
        s.stroke('screen',f'M{px-60*k} {py+65*k}h{120*k}M{px-45*k} {py+265*k}h{90*k}',.27,.40,'Establish a screen with no message.')
        s.reveal('ellipsis',''.join(circle(px+(j-1)*30*k,py+165*k,7*k,CORAL) for j in range(3)),.42,.49,'The waiting state becomes legible.')
        s.reveal('no-reply',label(px,py+415*k,'chưa có hồi âm',29,col=INK,width=w*.54),.52,.59,'Name the empty message state, without a speech box.')
    elif i==1:
        r=150*k;cy=y-30
        s.stroke('clock',f'M{x+r} {cy}a{r} {r} 0 1 0 {-2*r} 0a{r} {r} 0 1 0 {2*r} 0',.02,.25,'Move attention from the phone to elapsed time.')
        ticks=''
        for j in range(12):
            a=j*math.pi/6
            ticks+=f'M{x+math.sin(a)*r*.84} {cy-math.cos(a)*r*.84}L{x+math.sin(a)*r*.92} {cy-math.cos(a)*r*.92}'
        s.stroke('ticks',ticks,.22,.38,'Make this a recognizable clock, not an unexplained circle.',width=4)
        s.stroke('hands',f'M{x} {cy-95*k}V{cy}L{x+73*k} {cy+37*k}',.35,.51,'The clock remains the same reference for the wait.',color=CORAL,width=7)
        s.reveal('minutes',label(x,cy+r+90,'10 PHÚT',46,col=CORAL,width=w*.60),.54,.63,'An explicit fictional interval resolves the time cue.')
        s.person('mai',w*.23,h*.73,1 if p else 1.18,hair='bob',start=.10,end=.42,expression='concerned')
    elif i==2:
        bx=w*.49;by=h*.47;bw=w*(.65 if p else .43);bh=220*k
        outline=f'M{bx} {by}Q{bx-bw*.26} {by-75*k} {bx-bw/2} {by-15*k}V{by+bh}Q{bx-bw*.23} {by+bh-50*k} {bx} {by+bh+25*k}Q{bx+bw*.23} {by+bh-50*k} {bx+bw/2} {by+bh}V{by-15*k}Q{bx+bw*.26} {by-75*k} {bx} {by}V{by+bh+25*k}'
        s.reveal('paper-pages',path(outline,YELLOW,'none',0),.02,.16,'The book has warm paper pages, not a caption panel.')
        s.stroke('book',outline,.02,.31,'Replace waiting with a visible new activity, reading.',width=7)
        lines=''
        for side in (-1,1):
            for j in range(4):
                yy=by+45*k+j*35*k
                lines+=f'M{bx+side*35*k} {yy}L{bx+side*(bw/2-35*k)} {yy-12*k}'
        s.stroke('page-lines',lines,.27,.50,'Reading has actual page structure rather than a renamed phone.',width=3)
        s.reveal('bookmark',path(f'M{bx+70*k} {by-34*k}v{100*k}l{20*k} -18l{20*k} 18v{-100*k}Z',CORAL,CORAL,2),.50,.57,'The same coral identifies the marked page.')
        s.stroke('phone-back',f'M{bx-bw*.46} {by-160*k}h{105*k}v{64*k}h{-105*k}ZM{bx-bw*.46+13*k} {by-145*k}h{12*k}',.15,.31,'A face-down phone has a camera mark and no message screen.',width=5)
    else:
        s.person('mai',w*(.28 if p else .30),h*.72,1.15 if p else 1.3,hair='bob',pose='open',expression='warm')
        bx=w*(.66 if p else .63);by=h*.45;bw=180*k
        s.stroke('reply-phone',f'M{bx-bw/2} {by-140*k}h{bw}v{300*k}h{-bw}Z',.03,.28,'Return to the same phone with a changed message state.')
        s.stroke('message-lines',f'M{bx-55*k} {by-50*k}h{110*k}M{bx-55*k} {by-12*k}h{75*k}',.28,.44,'A message now occupies the previously empty screen.',color=BLUE,width=6)
        s.stroke('reply-check',f'M{bx-30*k} {by+60*k}l{22*k} {23*k}l{48*k} {-54*k}',.44,.58,'Complete the message reveal and resolve the wait.',color=GREEN,width=8)
        s.reveal('chapter',label(w*.48,h*.79,'ĐỌC XONG MỘT CHƯƠNG',32,col=INK,width=w*.73),.61,.69,'Close the original fictional action rather than end mid-explanation.')
    return s,captions[i]


def build(out,gsap):
    records=[]
    for fmt in ('youtube','tiktok'):
        root=out/fmt;root.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(gsap,root/'gsap.min.js');parts=[];anim=[];shots=[]
        for i in range(4):
            s,caption=scene(i,fmt);sid='s'+str(i)
            graph=s.write(root,sid,'Before this fictional action','After the illustrated fictional action',caption)
            svg,assets=materialize(graph,root,s.w,s.h,sid)
            parts.append(f'<section id="{sid}" class="scene">{svg}<div class="caption">{html.escape(caption)}</div></section>')
            anim.extend([f'tl.set("#{sid}",{{opacity:1}},{i*6});',f'tl.set("#{sid}",{{opacity:0}},{(i+1)*6});'])
            anim.extend(compile_motion(s.motions,sid,i*6,6,[svg]))
            shots.append({'id':sid,'start':i*6,'duration':6,'graph':graph,'motion':s.motions,'assets':assets})
        w,h=s.w,s.h
        css=f'''html,body{{margin:0}}.scene{{position:absolute;inset:0;opacity:0}}svg{{width:{w}px;height:{h}px}}.caption{{position:absolute;bottom:{220 if s.p else 70}px;left:12%;width:76%;font:600 {40 if s.p else 42}px/1.35 "DejaVu Sans",sans-serif;text-align:center}}'''+caption_css('paper-ink')
        doc=f'''<!doctype html><html lang="vi"><meta charset="utf-8"><script src="gsap.min.js"></script><style>{css}</style><body>{''.join(parts)}<script>const tl=gsap.timeline({{paused:true}});{''.join(anim)}window.__timelines={{trending:tl}};</script></body></html>'''
        (root/'index.html').write_text(doc)
        (root/'proof.json').write_text(json.dumps({'status':'silent-fiction-style-fixture-not-production','width':w,'height':h,'duration':24,'shots':shots},ensure_ascii=False,indent=2))
        records.append({'format':fmt,'width':w,'height':h,'duration':24})
    (out/'index.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True);parser.add_argument('--gsap',type=Path,required=True)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True);build(args.out,args.gsap)
