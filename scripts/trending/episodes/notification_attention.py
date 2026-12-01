#!/usr/bin/env python3
"""Original authored picture for the notification-attention episode, not a topic template.

Reuses measured approved narration only. All illustrations are project-authored SVG;
the task/evidence scenes are conceptual, not reconstructions or quantitative results.
"""
import argparse
import copy
import html
import json
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'scripts/trending'))
from compose import compose

INK='#203e40';TEAL='#307b75';AMBER='#e9ae49';CORAL='#d76b54';PAPER='#fff8e8';MUTED='#597171';BG='#ece4d5'

def rect(x,y,w,h,fill,rx=0,stroke=None,cl=''):
    return f'<rect class="{cl}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="4"' if stroke else '')+'/>'

def path(d,stroke=INK,width=5,fill='none',cl=''):
    return f'<path class="{cl}" d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'

def circle(x,y,r,fill,cl=''):
    return f'<circle class="{cl}" cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'

def text(x,y,value,size=40,fill=INK,anchor='start',weight=600):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{html.escape(value)}</text>'

def group(body,cl='',transform=''):
    return f'<g class="{cl}"'+(f' transform="{transform}"' if transform else '')+'>'+body+'</g>'

def words(vi,en,lang):return vi if lang=='vi' else en

def paper(x,y,w=520,h=550,lost=False,cl=''):
    b=rect(x+10,y+12,w,h,'#243c3b20',16)+rect(x,y,w,h,PAPER,12)
    b+=rect(x+36,y+36,w*.42,14,TEAL,7)+rect(x+36,y+64,w*.65,7,'#c7c7ad',3)
    for i in range(8):
        yy=y+h*(.215+i*.078)
        b+=rect(x+38,yy,w-76-(i%3)*28,8,'#8a9b92',4)
    b+=rect(x+30,y+h*.355,w-60,h*.062,AMBER,8,cl='read-line')
    b+=rect(x+30,y+h*.355,w-60,h*.062,PAPER,8,cl='lost-line') if lost else ''
    return group(b,cl)

def phone(x,y,w=190,h=340,on=True,cl='handset',label=None):
    b=rect(x+10,y+13,w,h,'#162f342a',min(30,w*.12))+rect(x,y,w,h,INK,min(28,w*.11))
    b+=rect(x+10,y+12,w-20,h-24,'#b9d4ca' if on else '#2d4c51',min(21,w*.08))
    b+=rect(x+w*.32,y+14,w*.36,7,INK,4)
    if on:
        b+=group(rect(x+w*.08,y+h*.3,w*.84,h*.25,PAPER,12)+circle(x+w*.18,y+h*.425,w*.038,AMBER),'screen-glow')
        b+=path(f'M{x+w*.32} {y+h*.38}h{w*.49}m{-w*.49} {h*.055}h{w*.40}',TEAL,max(2,w*.025))
    if label:b+=text(x+w/2,y+h*.81,label,22,PAPER,'middle')
    return group(b,cl)

def envelope(x,y,s=1,fill=PAPER):
    return group(rect(0,0,100,70,fill,10,TEAL)+path('M4 8L50 43L96 8',TEAL,5),transform=f'translate({x},{y}) scale({s})')

def alert_icon(x,y,cl='alert',s=1):
    b=circle(0,0,44,AMBER)+path('M-18 9V-9Q-18 -29 0 -29Q18 -29 18 -9V9L25 17H-25ZM-7 27Q0 34 7 27',INK,5)
    return group(group(b,transform=f'translate({x},{y}) scale({s})'),cl)

def profile(x,y,s=1,phase=0,look='page'):
    # Seated three-quarter/profile reader. Pencil and fingers share the forearm group.
    b=rect(270,410,75,295,'#53736f',25)+rect(240,600,340,55,'#648b80',18)
    b+=path('M282 650L260 818M545 650L580 818',INK,15)
    b+=path('M360 580L520 650L570 758L647 770',INK,46)
    b+=path('M338 592L435 697L450 800L523 808','#37635f',45)
    b+=path('M562 762L650 775M445 806L532 817',INK,25)
    upper=path('M312 410Q372 370 429 422L484 592Q401 642 307 596Z',INK,4,TEAL)
    upper+=path('M345 435L392 515L460 559','#e5ae84',32)
    upper+=group(path('M423 455L506 520L635 552','#efbc94',36)+circle(638,552,20,'#efbc94')+path('M650 548L680 592',INK,8)+path('M680 592L684 600',CORAL,6),'pen-hand')
    upper+=path('M361 380L367 423','#efbc94',35)
    # Visible profile nose, ear and directed pupil, rather than a front presenter.
    face=path('M306 266Q335 196 409 226Q457 246 451 296L478 325L453 340Q454 389 410 400L348 385Q301 354 306 266Z',INK,4,'#efbc94')
    face+=path('M303 293Q275 206 351 189Q436 175 452 255L419 246L393 276L357 257L342 315Z',INK,4,'#243c3c')
    face+=circle(343,320,24,'#efbc94')+path('M338 315Q356 308 351 329','#b87e61',4)
    face+=path('M410 287L442 '+('281' if phase==1 else '289'),INK,6)
    face+=circle(435 if look=='phone' else 426,309 if look=='phone' else 318,6,INK)
    face+=path('M421 365Q439 '+('359' if phase==2 else '369')+' 450 357',INK,4)
    upper+=group(face,'reader-head')
    b+=group(upper,'reader-upper',f'rotate({(0,5,-2)[phase]} 680 600)')
    b+=rect(490,587,500,24,'#936d50',10)+path('M521 613L510 833M941 613L954 833','#6c5849',18)
    b+=path('M610 585L865 580L902 597L640 602Z','#b6b79e',2,PAPER)
    b+=path('M651 590L838 586M670 595L864 590',TEAL,3)
    b+=phone(897,480,62,105,True,cl='desk-phone')
    return group(b,transform=f'translate({x},{y}) scale({s})')

def room(W,H,p):
    floor=H*.82
    b=rect(0,0,W,H,BG)+rect(0,floor,W,H-floor,'#b6b59e')
    b+=path(f'M0 {floor}H{W}', '#d6cebb',5)
    wx,wy,ww,wh=(80,120,420,420) if not p else (62,210,300,470)
    b+=rect(wx-15,wy-15,ww+30,wh+30,'#4c7777',5)+rect(wx,wy,ww,wh,'#bdd3c5',3)
    b+=path(f'M{wx+ww*.5} {wy}v{wh}M{wx} {wy+wh*.55}h{ww}',PAPER,13)
    b+=path(f'M{wx+ww} {wy+wh*.55}L{W*.9} {floor}H{W*.35}Z','#fff3c333',0,'#fff3c333')
    b+=rect(W-320,H*.21,230,17,'#638379',4)
    for i,c in enumerate((CORAL,TEAL,AMBER,'#c8d8c6')):b+=rect(W-300+i*48,H*.21-95,32,95-i%2*20,c,4)
    b+=path(f'M{W-110} {floor-80}q-80 -140 -45 -190q82 36 45 190',TEAL,0,TEAL)
    b+=path(f'M{W-110} {floor-80}q-20 -220 45 -230q50 120 -45 230','#5d9373',0,'#5d9373')
    b+=path(f'M{W-160} {floor-80}h100l-18 95h-64Z',INK,3,'#b67b57')
    return b

def background(W,H,kind='paper'):
    color={'paper':PAPER,'mind':'#163d42','evidence':'#dce6df','device':'#d5dfd2'}[kind]
    b=rect(0,0,W,H,color)
    # Quiet material grain and a clear light/value hierarchy; never a grey global filter.
    for i in range(16):b+=path(f'M{W*.06} {H*.10+i*H*.05}h{W*.88}', '#6e8b7a09' if kind!='mind' else '#cce5d90a',1)
    return b

def motion(target,a,b,start,end,reason,origin='50% 50%'):
    return {'target':'.'+target,'from':a,'to':b,'start':start,'end':end,'reason':reason,'origin':origin,'ease':'sine.inOut'}

def draw_scene(key,W,H,lang,phase):
    if key=='untouched-answer':return draw_scene('evidence-result',W,H,lang,phase)
    p=H>W;cx=W/2;cy=H*.46;M=[]
    def tr(vi,en):return words(vi,en,lang)
    def move(t,a,b,s=.08,e=.85,r='Reveal the next causal action',o='50% 50%'):M.append(motion(t,a,b,s,e,r,o))
    if key in ('read-establish','pause-reaction','return-room','closing-room'):
        b=room(W,H,p)
        xx,yy,ss=(-120,260,1.02) if p else (280,-36,.98)
        b+=profile(xx,yy,ss,phase,'phone' if key=='pause-reaction' else 'page')
        if key=='pause-reaction':move('reader-head',{'rotation':0},{'rotation':-6},.12,.45,'Head turns toward the sound while both hands remain off the phone','50% 100%')
        else:move('pen-hand',{'rotation':-2},{'rotation':2},.1,.9,'Pencil advances along the reading line; arm and prop remain connected','0% 0%')
        if key=='closing-room':b+=group(path(f'M{W*.56} {H*.67}l20 24l48 -62',TEAL,12),'choice');move('choice',{'opacity':0},{'opacity':1},.10,.40,'Resolve the opening with the return to reading')
        return b,M
    if key in ('read-page','lost-page','resume-page'):
        b=background(W,H,'paper');px,py=(160,300) if p else (460,115);pw,ph=(580,720) if p else (680,610)
        b+=paper(px,py,pw,ph,key=='lost-page')
        ty=py+ph*.355+ph*.031;tx=px+85
        b+=group(rect(tx-15,ty-25,12,32,TEAL,4),'cursor')
        b+=group(path(f'M{tx+260} {ty+360}L{tx+120} {ty+160}L{tx+22} {ty+12}Q{tx+4} {ty-14} {tx-10} {ty}Q{tx-22} {ty+18} {tx} {ty+35}L{tx+60} {ty+140}L{tx+5} {ty+120}Q{tx-20} {ty+115} {tx-22} {ty+140}L{tx+90} {ty+275}L{tx+155} {ty+410}Z',INK,4,'#efbc94'),'page-hand')
        if key=='lost-page':
            b+=group(text(px+pw-55,py+235,'?',90,CORAL,'middle'),'question');move('lost-line',{'opacity':0},{'opacity':1},.08,.35,'The remembered reading marker disappears, showing loss of place');move('cursor',{'y':0},{'y':132},.25,.72,'The reader searches the wrong line');move('question',{'opacity':0},{'opacity':1},.3,.6,'The missed location becomes visible')
            move('page-hand',{'y':0},{'y':132},.25,.72,'Finger searches down the same page with the displaced reading marker')
        else:
            move('cursor',{'x':0},{'x':pw*.62},.08,.85,'Track the exact reading line on the visible document')
            move('page-hand',{'x':0},{'x':pw*.62},.08,.85,'Finger and reading marker advance together along the same text line')
        if key=='resume-page':b+=group(rect(px+pw-40,py-12,28,130,CORAL,5),'bookmark');move('bookmark',{'y':-100,'opacity':0},{'y':0,'opacity':1},.05,.45,'A bookmark anchors the resolved return to the same page')
        return b,M
    if key in ('phone-buzz','phone-again'):
        b=background(W,H,'device');px,py=(265,390) if p else (720,240)
        b+=paper(50,220 if p else 50,340,380)
        b+=rect(px-70,py+370,380,22,'#9eae99',11)
        b+=phone(px,py,240,410,True)
        b+=group(circle(px+120,py+200,180,'#e9ae4924'),'ripple')
        b+=alert_icon(px+250,py+20)
        move('handset',{'rotation':-2},{'rotation':2},.05,.20,'A brief vibration arrives on a phone resting on the desk')
        M.append(motion('handset',{'rotation':2},{'rotation':0},.20,.35,'The phone settles on the same surface'))
        move('ripple',{'scale':.6,'opacity':.8},{'scale':1.35,'opacity':0},.1,.55,'A short visual pulse marks the sound, not a physical brain signal')
        move('alert',{'y':20,'opacity':0},{'y':0,'opacity':1},.08,.30,'Notification appears without a hand entering')
        return b,M
    if key in ('sender-question','urgent-question','unfinished-page'):
        b=background(W,H,'mind');x=cx;y=cy
        b+=circle(x,y+160,180,'#31595a')
        b+=path(f'M{x-125} {y+310}q-10 -140 70 -180v-120q-70 -70 0 -150q80 -60 150 0q55 60 -5 110v50l75 50l-75 20v100q80 20 90 170Z',PAPER,0,PAPER)
        if key=='sender-question':
            b+=group(envelope(x-90,y-110,1.8)+text(x+140,y-20,'?',100,AMBER,'middle'),'thought')
            b+=text(x,y-240,tr('Ai vừa nhắn?','Who sent it?'),46,PAPER,'middle')
            move('thought',{'y':30,'opacity':0},{'y':-20,'opacity':1},.06,.6,'The message becomes an unanswered social question')
        elif key=='urgent-question':
            b+=group(rect(x-160,y-130,320,240,PAPER,20)+rect(x-160,y-130,320,48,CORAL,20)+text(x,y+35,'?',110,CORAL,'middle'),'calendar')
            b+=text(x,y-240,tr('Có việc gấp?','Is it urgent?'),46,PAPER,'middle')
            move('calendar',{'rotation':-6,'scale':.7},{'rotation':0,'scale':1},.06,.7,'The next thought concerns possible urgency, distinct from sender identity')
        else:
            b=background(W,H,'mind')
            b+=group(paper(x-230,y-240,460,410)+text(x,y+260,tr('Trang vẫn chờ','The page waits'),40,PAPER,'middle'),'waiting-page')
            move('waiting-page',{'x':80,'opacity':.3},{'x':0,'opacity':1},.05,.8,'The unfinished document displaces the imagined message')
        return b,M
    if key=='study-paper':
        b=background(W,H,'evidence');px,py=(150,320) if p else (420,90)
        b+=group(rect(px+16,py+16,600,620,'#31595a20',18)+rect(px,py,600,620,PAPER,16)+text(px+52,py+115,'2015',92,TEAL)+text(px+52,py+185,'Stothart et al.',40)+path(f'M{px+52} {py+235}h496',TEAL,5)+text(px+52,py+300,tr('Thông báo điện thoại','Phone notifications'),32)+text(px+52,py+355,tr('và sự chú ý','and attention'),40)+envelope(px+60,py+425,1.2)+path(f'M{px+250} {py+435}h260m-260 40h220m-220 40h250','#a5b4a5',10),'paper-study')
        move('paper-study',{'y':45,'rotation':-3},{'y':0,'rotation':0},.05,.65,'Introduce the actual cited publication, without invented data or apparatus')
        return b,M
    if key in ('attention-task','task-disruption','evidence-result'):
        b=background(W,H,'evidence');px,py=(110,360) if p else (270,170);ww=680 if p else 1060
        if key=='attention-task':
            # Establish a person engaged with a task, rather than three identical screens.
            b+=rect(0,H*.82,W,H*.18,'#a7b7a3')
            b+=profile(-130 if p else 40,250 if p else -40,1.04,phase)
            mx,my=(590,570) if p else (1040,260)
            b+=rect(mx,my,235,180,INK,15)+rect(mx+14,my+14,207,145,PAPER,8)
            for i in range(3):b+=circle(mx+55+i*62,my+85,12,TEAL if i==1 else '#b3c5b2')
            b+=path(f'M{mx+120} {my+180}v60m-55 0h110',INK,12)
            b+=text(cx,290 if p else 95,tr('Minh họa nhiệm vụ chú ý','Attention task illustration'),32,MUTED,'middle')
            move('pen-hand',{'rotation':-2},{'rotation':1},.08,.85,'Establish task engagement before introducing the alert','0% 0%')
            return b,M
        if key=='evidence-result':
            # An overhead desk proves the relevant visual condition: untouched phone.
            b=background(W,H,'device');px,py=(110,400) if p else (280,180)
            b+=paper(px,py,410,440)+phone(px+470,py+65,150,260,True)
            b+=group(path(f'M{px-50} {py+510}l120 -180l90 -65q25 -15 33 5q7 12 -12 28l-80 90l-80 180Z',INK,4,'#efbc94'),'working-hand')
            b+=group(path(f'M{px+440} {py+70}v280',CORAL,9),'separation')
            b+=text(cx,py-70,tr('Không trực tiếp dùng máy','No direct device interaction'),34,INK,'middle')
            move('working-hand',{'y':20},{'y':-15},.08,.8,'The visible hand stays on the task side of the desk')
            move('separation',{'opacity':0},{'opacity':1},.12,.4,'Emphasize the gap between the working hand and resting phone')
            return b,M
        b+=text(cx,py-55,tr('Minh họa nhiệm vụ chú ý','Attention task illustration'),32,MUTED,'middle')
        b+=rect(px,py,ww,420,INK,24)+rect(px+22,py+22,ww-44,376,'#f0f0db',14)
        for i in range(5):b+=circle(px+ww*(i+1)/6,py+180,25,TEAL if i==2 else '#bdcfc0')
        b+=group(circle(px+ww*.5,py+180,44,'#e9ae4955')+path(f'M{px+ww*.5-35} {py+180}h70M{px+ww*.5} {py+145}v70',AMBER,5),'focus-target')
        b+=group(path(f'M{px+70} {py+310}h{ww-140}',TEAL,10),'task-path')
        if key!='attention-task':
            b+=group(rect(px+40,py+60,ww-80,130,PAPER,18)+envelope(px+70,py+88,.9)+text(px+200,py+143,tr('Tín hiệu đến','Incoming signal'),38),'task-notice')
            move('task-notice',{'y':-190,'opacity':0},{'y':0,'opacity':1},.12,.32,'The incoming notification visibly covers the established task region')
            move('task-notice',{'y':0,'opacity':1},{'y':-190,'opacity':0},.62,.82,'The alert is brief; remove it while the displaced target remains')
            b+=alert_icon(px+ww-40,py+10)
            move('alert',{'opacity':0,'scale':.5},{'opacity':1,'scale':1},.05,.35,'Alert interrupts an already visible attention task')
            move('focus-target',{'x':0},{'x':80,'opacity':.25},.30,.7,'Focus becomes displaced; conceptual illustration, not measured gaze')
        else:move('focus-target',{'scale':.7},{'scale':1.1},.08,.80,'Establish the target before any interruption')
        if key=='evidence-result':
            b+=group(rect(cx-220,py+490,440,100,TEAL,15)+text(cx,py+555,tr('Máy chưa chạm','Phone untouched'),36,PAPER,'middle'),'untouched')
            move('untouched',{'opacity':0,'y':30},{'opacity':1,'y':0},.2,.65,'Reveal the key study finding without a fabricated effect size')
        return b,M
    if key in ('thought-route','eyes-versus-thought','route-summary'):
        b=background(W,H,'mind');yy=cy
        if p:
            b+=paper(135,yy-270,290,390,cl='focus-task')+phone(560,yy-90,150,260,cl='focus-phone')
            route=f'M280 {yy+180}L450 {yy+250}L620 {yy+100}'
            dotx,doty=280,yy+180;dx,dy=340,-80
            b+=path(f'M280 {yy-90}v510', '#63948a',22)
        else:
            b+=paper(160,yy-220,330,440,cl='focus-task')+phone(1200,yy-130,170,300,cl='focus-phone')
            route=f'M490 {yy}L835 {yy-150}L1180 {yy}'
            dotx,doty=490,yy;dx,dy=690,0
            b+=path(f'M220 {yy+260}H1380','#63948a',22)
        b+=path(route,AMBER,14)+group(circle(dotx,doty,23,AMBER),'attention-token')
        b+=text(cx,yy-360,tr('Ý nghĩ ngoài nhiệm vụ','Task-unrelated thought'),40,PAPER,'middle')
        midx,midy=(170,70) if p else (345,-150)
        move('attention-token',{'x':0,'y':0},{'x':midx,'y':midy},.1,.45,'Trace the first actual segment of the conceptual route')
        move('attention-token',{'x':midx,'y':midy},{'x':dx,'y':dy},.45,.8,'Continue along the same drawn route toward the competing thought')
        for m in M:m['ease']='none'
        if key!='eyes-versus-thought':
            move('focus-task',{'scale':1,'opacity':1},{'scale':.72,'opacity':.35},.1,.3,'The unfinished task recedes in this conceptual thought model')
            move('focus-phone',{'scale':.65},{'scale':1.3},.35,.55,'The competing message gains visual salience as attention reaches it')
            move('focus-task',{'scale':.72,'opacity':.35},{'scale':1,'opacity':1},.72,.9,'Restore the task as the model returns to its reference state')
        if key=='eyes-versus-thought':
            b+=group(path(f'M{cx-100} {yy+260}q100 -85 200 0q-100 85 -200 0Z',PAPER,4,PAPER)+circle(cx,yy+260,25,TEAL),'eye')
            move('eye',{'opacity':0},{'opacity':1},.05,.4,'Contrast eyes remaining on the task with the illustrated thought route')
            move('focus-task',{'scale':1},{'scale':1.25},.55,.75,'Enlarge the still-visible reading task to emphasize where the eyes remain, while the thought marker travels elsewhere')
        return b,M
    if key in ('active-tap','two-paths'):
        if key=='two-paths':
            b=background(W,H,'device')
            positions=[(cx-90,350),(cx-90,900)] if p else [(390,240),(1010,240)]
            for i,(x,y) in enumerate(positions):
                b+=phone(x,y,180,305,True,cl=f'comparison-phone-{i}')
                b+=text(x+90,y-55,tr('Nhận tín hiệu','Receiving an alert') if i==0 else tr('Chủ động mở','Deliberate use'),32,INK,'middle')
                if i==0:b+=alert_icon(x+180,y+20,cl='comparison-alert',s=.8)
                else:b+=group(path(f'M{x+280} {y+400}L{x+150} {y+205}L{x+90} {y+165}Q{x+60} {y+130} {x+60} {y+165}L{x+100} {y+245}L{x+180} {y+410}Z',INK,4,'#efbc94'),'comparison-hand')
            move('comparison-alert',{'scale':.5,'opacity':0},{'scale':1,'opacity':1},.08,.45,'Received signal appears with no touching hand')
            move('comparison-hand',{'x':55},{'x':0},.25,.7,'A separate hand demonstrates deliberate device use')
            return b,M
        b=background(W,H,'device');px,py=(275,370) if p else (700,210)
        b+=phone(px,py,240,410,True)
        b+=group(path(f'M{px+440} {py+560}L{px+315} {py+365}L{px+165} {py+230}Q{px+145} {py+197} {px+130} {py+220}Q{px+118} {py+237} {px+138} {py+258}L{px+204} {py+350}L{px+150} {py+323}Q{px+118} {py+310} {px+112} {py+339}L{px+235} {py+475}L{px+290} {py+610}Z',INK,4,'#efbc94'),'tap-hand')
        b+=group(circle(px+135,py+220,33,'#e9ae4980'),'touch-ring')
        move('tap-hand',{'x':90,'y':70},{'x':0,'y':0},.08,.48,'Show deliberate screen contact as a different action from a received alert')
        move('touch-ring',{'opacity':0,'scale':.2},{'opacity':1,'scale':1.3},.47,.72,'Contact appears only after the fingertip reaches the screen')
        b+=text(cx,py-80,tr('Mở ứng dụng','Opening an app'),46,INK,'middle')
        if key=='two-paths':
            b+=group(alert_icon(px-130,py+210,s=1.0)+path(f'M{px-160} {py+330}q-80 80 -160 0',CORAL,8),'other-path')
            move('other-path',{'opacity':0},{'opacity':1},.15,.65,'Distinguish notification and active-use routes; do not imply equal measured effects')
        return b,M
    if key=='scope-window':
        b=background(W,H,'evidence');xx,yy=(130,400) if p else (350,150);ww=640 if p else 900
        b+=rect(xx-35,yy-35,ww+70,490,'#6b8b7d',25)+rect(xx,yy,ww,420,PAPER,14)
        b+=group(circle(xx+ww/2,yy+180,65,TEAL)+path(f'M{xx+ww/2-100} {yy+310}q100 -110 200 0',TEAL,12),'sample-focus')
        b+=text(cx,yy-100,tr('Trong phạm vi đã kiểm tra','Within the tested setting'),38,INK,'middle')
        b+=group(path(f'M{xx+ww+35} {yy+200}h85m-25 -20l25 20l-25 20',CORAL,9),'outside-arrow')
        move('outside-arrow',{'x':0,'opacity':1},{'x':-35,'opacity':.15},.1,.75,'The evidence boundary blocks an unsupported leap to all situations')
        move('sample-focus',{'scale':.9},{'scale':1},.12,.65,'Keep attention on the bounded tested setting')
        move('sample-focus',{'x':-ww*.27,'opacity':0},{'x':0,'opacity':1},.08,.28,'Place one studied participant inside the evidence boundary')
        b+=group(rect(xx+40,yy+340,ww-80,50,TEAL,12),'scope-limit')
        move('scope-limit',{'scaleX':0},{'scaleX':1},.55,.78,'Underline the tested sample rather than extrapolating beyond the frame','0% 50%')
        return b,M
    if key=='different-contexts':
        b=background(W,H,'evidence')
        positions=[(cx,470),(cx,790),(cx,1110)] if p else [(350,400),(800,400),(1250,400)]
        for i,(x,y) in enumerate(positions):
            # Three materially different contexts, not costume recolours.
            if i==0:
                b+=rect(x-160,y-145,320,300,'#d4d9bc',16)+rect(x-145,y-132,288,90,'#a4c4bb',5)
                b+=path(f'M{x-140} {y+148}h280', '#806a4d',14)
                b+=rect(x+65,y+85,38,55,PAPER,8)+path(f'M{x+104} {y+94}q35 0 0 30',PAPER,7)
            elif i==1:
                b+=rect(x-160,y-145,320,300,'#c3d8d4',16)+rect(x-142,y-125,284,108,'#e7f0db',12)
                b+=path(f'M{x-120} {y-20}h240M{x+115} {y-135}v80', '#668b83',10)
                b+=circle(x+115,y-39,19,'#d6b06d')
            else:
                b+=rect(x-160,y-145,320,300,'#e0d0b4',16)+rect(x-140,y-125,140,75,'#a7c6bb',5)
                b+=path(f'M{x-145} {y+145}h290', '#856f4c',14)+rect(x+75,y+65,65,65,INK,6)
            body=circle(x,y-45,55,('#a86442','#d5aa80','#9c6b50')[i])+path(f'M{x-100} {y+130}q0 -130 100 -130q100 0 100 130Z',INK,0,(TEAL,CORAL,'#b18a43')[i])
            body+=path(f'M{x-50} {y-70}q50 -50 100 0',INK,20)
            body+=circle(x-16,y-40,5,INK)+circle(x+18,y-40,5,INK)
            body+=phone(x+88,y-5,65,110,True,cl=f'context-phone-{i}')
            b+=group(body,f'person-{i}')
            move(f'person-{i}',{'opacity':.3,'y':30},{'opacity':1,'y':0},.06+i*.12,.45+i*.12,'Different people and settings prevent universal inference')
        b+=text(cx,260 if p else 160,tr('Mọi người không giống nhau','People do not all respond alike'),36,INK,'middle')
        return b,M
    if key=='no-diagnosis':
        b=background(W,H,'paper');xx,yy=cx-240,cy-200
        b+=phone(xx-40,yy-30,180,310,True)
        b+=group(rect(xx+210,yy+40,300,220,'#e2b8a8',20)+text(xx+360,yy+135,tr('NGHIỆN?','ADDICTION?'),32,INK,'middle')+path(f'M{xx+250} {yy+205}l220 -125',CORAL,14),'diagnosis')
        b+=text(cx,yy+430,tr('Một lần kiểm tra ≠ chẩn đoán','One check ≠ a diagnosis'),34,INK,'middle')
        move('diagnosis',{'opacity':0,'rotation':-12},{'opacity':1,'rotation':0},.1,.65,'Explicitly reject a diagnostic label inferred from one phone check')
        return b,M
    if key in ('mute-switch','emergency-switch'):
        b=background(W,H,'device');xx,yy=(150,330) if p else (450,100);ww=600
        b+=rect(xx+12,yy+16,ww,620,'#203e4020',36)+rect(xx,yy,ww,620,INK,36)+rect(xx+18,yy+25,ww-36,570,PAPER,23)
        b+=text(xx+50,yy+110,tr('Thông báo','Notifications'),46)
        b+=text(xx+50,yy+215,tr('Không cần thiết','Nonessential'),30)
        b+=text(xx+50,yy+365,tr('Liên lạc khẩn','Urgent contact'),30)
        for i in range(2):b+=rect(xx+410,yy+170+i*150,120,60,'#bfccc0' if i==0 else TEAL,30)
        b+=group(circle(xx+500,yy+200,25,PAPER),'mute-knob')
        b+=group(circle(xx+500,yy+350,25,PAPER),'urgent-knob')
        b+=group(path(f'M{xx+640} {yy+610}l-80 -160l-60 -180q-9 -30 -31 -20q-21 10 -11 39l40 130l-55 -30q-25 -12 -33 12l65 100l30 125Z',INK,4,'#efbc94'),'settings-hand')
        if key=='mute-switch':
            move('mute-knob',{'x':0},{'x':-60},.3,.65,'The nonessential notification switch visibly turns off')
            move('settings-hand',{'x':50,'y':-65},{'x':-25,'y':-65},.08,.35,'Finger reaches the same nonessential switch before it changes')
            move('settings-hand',{'x':-25,'y':-65},{'x':250,'y':220},.65,.85,'Withdraw the hand after disabling the nonessential switch so its final state is visible')
        else:
            move('settings-hand',{'x':30,'y':60},{'x':-20,'y':75},.08,.45,'Point to the separate urgent-contact route instead of disabling everything')
            move('urgent-knob',{'scale':.9},{'scale':1.12},.3,.65,'Urgent-contact switch stays enabled')
            move('settings-hand',{'x':-20,'y':75},{'x':280,'y':280},.65,.85,'Withdraw the pointing hand to reveal the urgent-contact switch still enabled')
        return b,M
    if key=='no-guarantee':
        b=background(W,H,'paper');yy=cy
        b+=group(rect(cx-250,yy-200,500,340,'#dce5d8',20)+path(f'M{cx-160} {yy+50}h330m-330 0v-170',MUTED,8)+path(f'M{cx-130} {yy+20}l95 -45l90 -80l80 -10',CORAL,9)+text(cx,yy+240,tr('Không hứa một tỷ lệ','No percentage promise'),32 if p else 38,INK,'middle'),'promise')
        b+=group(path(f'M{cx-210} {yy-170}L{cx+200} {yy+130}',CORAL,18),'cross')
        move('cross',{'opacity':0},{'opacity':1},.1,.6,'Cross out an unmeasured productivity promise, without showing fabricated values')
        move('promise',{'opacity':1},{'opacity':.2},.65,.85,'The unsupported productivity chart recedes after being rejected; the rejection mark remains')
        return b,M
    if key=='recognize-pull':
        b=background(W,H,'mind');yy=cy
        b+=paper(cx-290,yy-250,400,480,cl='return-task' if p else '')+alert_icon(cx+220,yy-90)
        b+=path(f'M{cx-80} {yy+40}L{cx+160} {yy-100}L{cx+220} {yy-90}',AMBER,12)
        b+=group(circle(cx+220,yy-90,22,AMBER),'thought-dot')
        b+=group(path(f'M{cx+80} {yy-170}v190',CORAL,18),'recognition-stop')
        move('thought-dot',{'x':0,'y':0},{'x':-60,'y':-10},.2,.4,'Retrace the first drawn segment away from the alert')
        move('thought-dot',{'x':-60,'y':-10},{'x':-300,'y':130},.4,.85,'Return along the actual drawn route to the document')
        for m in M:m['ease']='none'
        if p:
            move('return-task',{'scale':.72,'opacity':.35},{'scale':1,'opacity':1},.1,.85,'The unfinished task progressively regains salience throughout the marker returning to its reading line')
            M[-1]['ease']='none'
        move('recognition-stop',{'opacity':0},{'opacity':1},.05,.3,'Make the interruption visible before redirecting attention')
        return b,M
    if key=='bounded-ending':
        b=background(W,H,'evidence');yy=cy
        b+=paper(cx-250,yy-260,500,430,cl='end-evidence')
        move('end-evidence',{'scale':.55,'opacity':.1},{'scale':1,'opacity':1},.08,.30,'Place the evidence inside its visible boundary, distinct from a universal claim')
        b+=rect(cx-280,yy-290,560,490,'none',20,TEAL)
        b+=group(text(cx,yy+285,tr('Bằng chứng có phạm vi','Evidence has a scope'),36,INK,'middle'),'scope-end')
        move('scope-end',{'y':135,'opacity':0},{'y':0,'opacity':1},.55,.75,'Close with the evidence boundary rather than a new unresolved question')
        return b,M
    raise ValueError('No authored visual for '+key)

# Each shot introduces a different visible operation, not a new ID on the same pose.
BEATS=[
 [('read-page','hook','Follow the current reading line'),('phone-buzz','b-roll','A resting phone receives an alert'),('lost-page','reaction','The reader loses the line'),('pause-reaction','reaction','The reader glances away, hands off the phone')],
 [('sender-question','action','Imagine who sent the message'),('urgent-question','action','Imagine an urgent obligation'),('unfinished-page','b-roll','The unfinished document is still waiting')],
 [('study-paper','b-roll','Introduce the actual cited paper'),('attention-task','action','Establish a conceptual attention task'),('task-disruption','action','Introduce an alert during the task'),('evidence-result','b-roll','Show that disruption does not require touching the device')],
 [('thought-route','b-roll','Show a competing thought route'),('eyes-versus-thought','action','Distinguish eyes on work from thoughts elsewhere'),('active-tap','action','Contrast deliberate screen contact'),('two-paths','b-roll','Distinguish the two kinds of distraction')],
 [('scope-window','b-roll','Keep the evidence inside its tested boundary'),('different-contexts','action','Different people limit universal inference'),('no-diagnosis','reaction','Reject a diagnosis from a single observation')],
 [('mute-switch','action','Disable the nonessential notification switch'),('emergency-switch','action','Keep urgent contact enabled'),('no-guarantee','reaction','Reject an invented productivity guarantee')],
 [('phone-again','b-roll','A later alert arrives on the same desk'),('recognize-pull','payoff','Recognize the interruption and redirect attention'),('resume-page','payoff','Find the original line and mark the page')],
 [('untouched-answer','payoff','Answer the opening: the phone remains untouched'),('route-summary','b-roll','Reconnect the signal with the competing thought'),('closing-room','payoff','Show the reader actually returning to reading'),('bounded-ending','ending','Close on the limit of the evidence')]
]
ACTORS={'pause-reaction','closing-room','read-establish','return-room','attention-task'}


def build(source,out,gsap):
    for lang in ('vi','en'):
        base=out/lang;base.mkdir(parents=True,exist_ok=True)
        plan=json.loads((source/lang/'shot-plan.json').read_text());plan['captions']={'phrase_layout':True}
        plan['cast']={'hero_color':TEAL,'listener_color':CORAL,'identity':'Original seated profile reader Minh, teal shirt, charcoal hair, attached hand and pencil'}
        plan['direction']['palettes']={
            'paper':{'wall':PAPER,'floor':BG,'sky':'#bdd3c5','trim':TEAL,'meaning':'Warm physical page and grounded reading room'},
            'mind':{'wall':'#163d42','floor':'#31595a','sky':'#163d42','trim':AMBER,'meaning':'Dark conceptual thought space; amber marks the competing alert'},
            'evidence':{'wall':'#dce6df','floor':'#a7b7a3','sky':'#dce6df','trim':TEAL,'meaning':'Cool bounded evidence, explicitly conceptual tasks'},
            'device':{'wall':'#d5dfd2','floor':'#9eae99','sky':'#d5dfd2','trim':TEAL,'meaning':'Visible device state and distinct deliberate-use actions'}}
        plan['editions']={};plan['direction']['sets']={}
        for fmt in ('youtube','tiktok'):
            proj=base/fmt/'project';proj.mkdir(parents=True,exist_ok=True)
            original=source/lang/fmt/'project'
            for name in ('voiceover.wav','voice.json','timeline.json','script.txt','summary.json'):shutil.copyfile(original/name,proj/name)
            W,H=(1600,900) if fmt=='youtube' else (900,1600);w,h=round(W*1.2),round(H*1.2)
            beats=[]
            for bi,items in enumerate(BEATS):
                shots=[]
                for si,(key,role,action) in enumerate(items):
                    phases=[];paths=[]
                    for phase in range(3 if key in ACTORS else 1):
                        art,motions=draw_scene(key,W,H,lang,phase)
                        rel=f'resources/{fmt}/{key}-p{phase}.svg';dest=base/rel;dest.parent.mkdir(parents=True,exist_ok=True)
                        dest.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><g transform="scale(1.2)">{art}</g></svg>')
                        paths.append(rel)
                        phases.append({'stage':('anticipation','contact','reaction')[phase],'at':(0,.32,.70)[phase],
                            'pose':'rest','emotion':('curious','worried','resolved')[phase],
                            'gaze':'down' if phase!=1 else 'right','description':action+': '+('establish intention','perform action','show consequence')[phase],'svg_asset':rel})
                    setid=key;plan['direction']['sets'][setid]={'kind':'custom','identity':'Original episode drawing: '+key,
                        'continuity':action+'; the same amber alert and teal task identify the same variables across models.',
                        'layers':['Original background and grounded surface','Authored subject, physical object or conceptual model','Foreground action, pointer or evidence boundary']}
                    is_actor=key in ACTORS
                    # Clause-length weights align picture with localized estimated
                    # cue words. They are editorial estimates, not forced alignment.
                    weights=({0:[10,5,22,15],3:[25,18,10,9],6:[6,19,25],7:[22,13,7,19]} if lang=='vi'
                             else {0:[5,5,18,14],3:[16,13,7,6],6:[7,19,19],7:[14,10,7,15]})
                    shot={'id':key,'role':role,'subject':key,'action':action,'motivation':action,
                        'weight':weights.get(bi,[1]*len(items))[si],'set':setid,'light':'day','palette':('mind' if key in ('sender-question','urgent-question','unfinished-page','thought-route','eyes-versus-thought','route-summary','recognize-pull') else 'evidence' if key in ('study-paper','attention-task','task-disruption','scope-window','different-contexts','bounded-ending') else 'device' if key in ('phone-buzz','phone-again','evidence-result','untouched-answer','active-tap','two-paths','mute-switch','emergency-switch') else 'paper'),
                        'emotion':'curious','pose':'rest','framing':'medium' if is_actor else 'insert','held_prop':'none','svg_asset':paths[0],
                        'provenance':'Original hand-authored SVG, scripts/trending/episodes/notification_attention.py. Conceptual models, not experimental apparatus or measured data.',
                        'transition':'cut','transition_reason':'Cut when the subject, action or explanatory question changes: '+action,
                        'lighting':{'source':'window' if is_actor else 'ambient','side':'left','color':'#fff0c7','intensity':.035,'reason':'Keep authored warm-paper / cool-task value separation without a global grey wash'},
                        'camera':{'view':'three-quarter' if is_actor else 'front','axis':'left','reason':'Native composition shows '+action.lower()},
                        'acting':{'intent':action,'eyeline':'Reading line / identified causal object, never the viewer','continuity':'Desk phone remains on its surface; screen contact occurs only in deliberate-use/settings shots','object_action':action},
                        'motion':motions,'visual_family':key.split('-')[0],'new_information':action}
                    if is_actor:shot['acting']['phases']=phases
                    shots.append(shot)
                beats.append(shots)
            plan['editions'][fmt]=beats
        for i,beat in enumerate(plan['direction']['script']['beats']):beat['visual_evidence']='; '.join(s[2] for s in BEATS[i])
        (base/'shot-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
        for fmt in ('youtube','tiktok'):
            proj=base/fmt/'project';compose(proj/'summary.json',proj,base/'shot-plan.json',gsap)
            print('COMPOSED',lang,fmt,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,default=ROOT/'outputs/behavior-checking');p.add_argument('--out',type=Path,default=ROOT/'outputs/behavior-checking-v2');p.add_argument('--gsap',type=Path);a=p.parse_args();build(a.source,a.out,a.gsap)
