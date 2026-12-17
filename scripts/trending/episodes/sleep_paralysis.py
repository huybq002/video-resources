#!/usr/bin/env python3
"""Original bedroom actions and bounded REM explanations, not patient recordings."""
import argparse
import html
import json
import math
from pathlib import Path
import shutil
import sys

from PIL import ImageFont

ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt

INK='#142235';DEEP='#1d3045';PAPER='#edf0e9';MINT='#8cddc4';LILAC='#b8adf0'
AMBER='#efc77d';CORAL='#efaa94';SKIN='#e9bda0';WOOD='#756462'
HEAD=[('Tỉnh, nhưng tay vẫn yên','Awake, but still'),('Căn phòng quen thuộc','The familiar bedroom'),('Cảm giác có ai đó','A sensed presence'),('Bóng đè là gì?','What is sleep paralysis?'),('Không phải một công tắc','More than one switch'),('REM trong chu kỳ ngủ','REM in a sleep cycle'),('Giảm trương lực cơ','REM muscle atonia'),('Mơ chạy ≠ chân chạy','Dream movement ≠ movement'),('Hai trạng thái chồng lấn','Two states overlap'),('Ý muốn chưa thành cử động','Intention without movement'),('Hô hấp vẫn tiếp diễn','Breathing continues'),('Cơn thường ngắn','Usually a brief episode'),('Đã tỉnh, còn trạng thái REM','Awareness with REM atonia'),('Bóng người đến từ đâu?','Where does the figure come from?'),('Trải nghiệm giống giấc mơ','Dream-like experiences'),('Cảm nhận ≠ người thật','Perception ≠ an actual visitor'),('Một hướng giải thích','A proposed explanation'),('Cơ chế còn được nghiên cứu','Mechanisms still under study'),('Không chỉ là ác mộng','More than a nightmare'),('Yếu tố có liên quan','Associated factors'),('Bảo vệ nhịp ngủ','Protect a regular routine'),('Không có mẹo bảo đảm','No guaranteed shortcut'),('Khi nào cần trao đổi?','When to seek assessment'),('Không tự chẩn đoán','An episode is not a diagnosis'),('Bàn tay cử động trở lại','Movement returns'),('Hiểu ranh giới ngủ và thức','Understanding the boundary')]
PURPOSE=[
 'Show a supported hand remaining still despite an illustrated movement intention',
 'Establish the same lamp, clock, door and sleeper in a recognizable original bedroom',
 'Keep a perceived presence separate from actual physical room contents and chest contact',
 'Locate episodes at sleep onset or waking; hallucinations are optional',
 'Separate awareness, movement and dream experience rather than one whole-brain switch',
 'Alternate labeled non-REM and REM stages without pretending this is recorded polysomnography',
 'Reveal strong REM-related inhibition of voluntary muscle activity in a conceptual motor path',
 'Contrast running in a dream with physically supported legs remaining under a blanket',
 'Let waking awareness precede the end of REM-related motor inhibition on separate tracks',
 'A motor-intention marker stops at the conceptual inhibition gate, while the hand remains still',
 'Move a diaphragm schematic with the chest while preserving breathing and separating felt pressure',
 'Show a bounded conceptual time passage rather than a measured patient episode',
 'Resolve the first part by comparing awareness present and movement temporarily inhibited',
 'Open a distinct question with a translucent perceived outline beside the unchanged physical room',
 'Show separate visual, auditory and felt-presence channels without claiming every person has them',
 'Remove only the subjective overlay, preserving the coat, lamp and physical bedroom',
 'Connect abstract perception, threat and emotion nodes with a persistent hypothesis qualifier',
 'Keep possible interacting systems and an unresolved mechanism visibly distinct from direct brain evidence',
 'Compare nightmare experience with awareness-plus-immobility at a sleep-wake boundary',
 'Show irregular sleep and short sleep as associations, not deterministic causes',
 'Place stable bedtime and wake-time anchors around an adult sleep opportunity',
 'Illustrate a side-rest position and a question mark rather than a guaranteed cure',
 'Show a sleep diary being shared in a calm consultation; no diagnosis or medication invented',
 'Compare one episode with the additional assessment needed for a possible associated condition',
 'Resolve the opening action with one forearm lifting after the episode ends, with no external touch',
 'Reunite awareness, movement and dream-state explanation while the room enters gentle dawn light']
CLAIMS=[('definition',3,0,'Immobility at sleep onset or awakening; hallucinations are not required.'),
 ('sleep-states',4,3,'Sleep paralysis is a dissociated state, with REM atonia persisting into wakefulness.'),
 ('rem',5,1,'REM and non-REM recur through the night; vivid dreaming is common in REM.'),
 ('atonia',6,2,'REM-related atonia can coexist with conscious awareness during sleep paralysis.'),
 ('dream-movement',7,1,'REM muscle immobility differs from movement imagined in a dream; the body is not wholly switched off.'),
 ('overlap',8,3,'REM atonia can persist into wakefulness; the tracks are a conceptual explanation, not measured timing.'),
 ('inhibition',9,2,'A conceptual gate illustrates REM atonia, not a literal anatomical lock.'),
 ('breathing',10,3,'The diaphragm is spared while accessory respiratory muscles can be affected; chest pressure is reported.'),
 ('brief',11,0,'Episodes can last several minutes; official guidance also describes seconds to minutes.'),
 ('summary',12,2,'Awareness combined with persistent REM atonia explains temporary inability to move.'),
 ('perceptions',14,3,'Visual, auditory, tactile and sensed-presence experiences may accompany episodes.'),
 ('subjective',15,2,'Waking dream-like hallucinations are subjective experiences, not proof of an external intruder.'),
 ('amygdala-hypothesis',16,4,'Threat/emotion and amygdala involvement are proposed within explanatory models; not direct universal causation.'),
 ('mechanism-limits',17,4,'Multiple systems and mechanisms may interact; the neuropharmacological account is hypothetical.'),
 ('nightmare',18,2,'Differential diagnosis distinguishes nightmares from awareness with paralysis at sleep transitions.'),
 ('sleep-risk',19,1,'Insufficient sleep and irregular schedules are associated factors, not deterministic predictions.'),
 ('routine',20,0,'NHS suggests regular 7–9 hours of sleep and consistent bedtime/waking hours.'),
 ('position',21,0,'Back sleeping can make episodes more likely; habits may help prevent them, without guaranteed cure.'),
 ('seek-help',22,0,'Repeated episodes with sleep fear or persistent tiredness warrant discussing care.'),
 ('narcolepsy',23,1,'Sleep paralysis can be associated with narcolepsy; other symptoms and clinical assessment matter.')]

def rect(x,y,w,h,c,r=0,stroke='none',sw=2):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def path(d,c='none',stroke=PAPER,sw=4):
 return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def line(x,y,a,b,c=PAPER,sw=4):return path(f'M{x} {y}L{a} {b}',stroke=c,sw=sw)
def group(body,name):return f'<g class="{name}">{body}</g>'
def circle(x,y,r,c,stroke='none',sw=3):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def arrow(x,y,a,b,c=MINT):
 angle=math.atan2(b-y,a-x);q=18
 return line(x,y,a,b,c,6)+line(a,b,a-q*math.cos(angle-.5),b-q*math.sin(angle-.5),c,6)+line(a,b,a-q*math.cos(angle+.5),b-q*math.sin(angle+.5),c,6)

def artwork(index,fmt,lang):
 p=fmt=='tiktok';W,H=(1080,1920) if p else (1920,1080);L=lang=='en'
 x0,x1=(130,790) if p else (160,1760);span=x1-x0;cx=(x0+x1)/2
 top,bot=(465,1150) if p else (185,780);mid=(top+bot)/2
 motions=[];b=rect(0,0,W,H,INK)
 def text(x,y,value,size=32,color=PAPER,width=None,anchor='middle'):
  value=value[int(L)] if isinstance(value,tuple) else value;width=width or span
  font=ImageFont.truetype('DejaVuSans-Bold.ttf',size);rows=['']
  for word in value.split():
   candidate=(rows[-1]+' '+word).strip()
   if font.getlength(candidate)>width-24 and rows[-1]:rows.append(word)
   else:rows[-1]=candidate
  if len(rows)>3:raise ValueError(('Reauthor label',value,width))
  return ''.join(f'<text x="{x}" y="{y+j*size*1.32}" fill="{color}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="600" text-anchor="{anchor}">{html.escape(row)}</text>' for j,row in enumerate(rows))
 def anim(name,a,z,start=0,end=1,reason=None,ease='none',origin='50% 50%'):
  motions.append({'target':'.'+name,'start':start,'end':end,'from':a,'to':z,'reason':reason or PURPOSE[index],'ease':ease,'origin':origin})
 def oscillate(name,prop,low,high,cycles=3,reason=None):
  for k in range(cycles*2):
   a,z=(low,high) if k%2==0 else (high,low)
   anim(name,{prop:a},{prop:z},k/(cycles*2),(k+1)/(cycles*2),reason,ease='sine.inOut')
 def note(value):
  nonlocal b
  b+=text(cx,(1240 if index in (2,13,15) else 1195) if p else 845,value,30,MINT)
 b+=text(cx,340 if p else 100,HEAD[index],36 if p else 44)

 def bedroom(shadow=False,dawn=False,movement=False):
  nonlocal b
  # Authored room in fixed local coordinates. Unanimated wrapper owns placement.
  scale=min(span/1000,(bot-top)/520);y0=top
  scene_x=cx-500*scale
  scene=rect(0,0,1000,520,'#26324d',16)+rect(0,420,1000,100,'#3e3c49')
  scene+=rect(85,55,190,190,'#647b96',6)+rect(100,70,160,160,'#172b43',3)
  scene+=line(180,70,180,230,'#647b96',8)+line(100,150,260,150,'#647b96',8)
  scene+=circle(225,105,25,'#dce3df')+rect(875,90,105,310,'#1d273a',8,'#53637b',4)
  scene+=circle(890,260,5,AMBER)+line(825,135,825,295,WOOD,8)
  scene+=path('M790 185Q825 145 860 185L870 300L785 300Z','#536176','#a2b1bd',3)
  scene+=rect(55,325,95,100,WOOD,6)+line(105,325,105,270,AMBER,7)
  scene+=path('M63 270L78 225L132 225L148 270Z',AMBER,AMBER,3)
  scene+=path('M105 260L210 385L0 385Z','#be9457','none').replace('fill="#be9457"','fill="#be9457" fill-opacity=".12"')
  scene+=rect(140,380,695,95,'#47566c',16)+rect(130,398,720,38,PAPER,14)
  scene+=rect(145,440,25,60,WOOD,5)+rect(800,440,25,60,WOOD,5)
  scene+=rect(175,340,170,65,'#b5bbc9',28)
  scene+=path('M205 354Q175 300 225 288Q282 277 301 337L291 380L219 384Z','#3e3240','none')
  scene+=f'<ellipse cx="252" cy="345" rx="51" ry="44" fill="{SKIN}"/>'
  scene+=path('M202 337Q194 278 248 286Q288 286 302 329L279 321L271 302Q251 333 202 337Z','#3e3240','none')
  scene+=f'<ellipse cx="273" cy="338" rx="13" ry="8" fill="{PAPER}"/>'+circle(278,338,5,INK)
  scene+=path('M268 322L287 318',stroke=CORAL,sw=4)+path('M283 362Q290 358 296 362',stroke='#815f5c',sw=3)
  blanket=path('M314 349Q400 318 485 354Q660 329 800 365L830 414L308 414Z','#857fbc','#bdb6df',4)
  scene+=group(blanket,'blanket')
  arm=path('M336 360L407 365',stroke=LILAC,sw=28)+path('M405 365L441 365',stroke=SKIN,sw=19)+circle(447,365,14,SKIN)
  scene+=group(arm,'forearm')
  # Plain clock, no fabricated timestamp; the sweeping hand indicates passage.
  scene+=circle(635,100,45,DEEP,'#71819b',4)+line(635,100,635,75,PAPER,4)
  scene+='<g transform="translate(635 100)">'+group(line(0,0,26,-13,AMBER,4)+rect(-30,-30,60,60,'none'),'clock-hand')+'</g>'
  anim('clock-hand',{'rotation':0},{'rotation':100},reason='The wall clock continues while the supported body cannot make voluntary movements')
  oscillate('blanket','scaleY',1,1.12,3,'The chest portion of the blanket rises and settles with ongoing breathing; not voluntary limb movement')
  if movement:
   anim('forearm',{'rotation':0},{'rotation':-22},.05,.85,'Only after the episode ends does the supported forearm lift from its fixed elbow',origin='0% 50%')
  if shadow:
   outline=path('M891 360Q874 291 890 225Q905 202 924 225Q946 286 930 360',stroke=AMBER,sw=8)+circle(911,205,24,'none',AMBER,5)
   scene+=group(outline,'perceived-presence')
   if movement or dawn or index==15:anim('perceived-presence',{'opacity':.6},{'opacity':0},0,.6,'Only the perceived overlay fades; no physical visitor exits the room')
   else:anim('perceived-presence',{'opacity':.15},{'opacity':.7},0,1,'A translucent contour represents a sensed presence, never a solid intruder or object pressing the chest')
  if dawn:
   scene+=group(rect(100,70,160,160,AMBER),'dawn-window')
   anim('dawn-window',{'opacity':.12},{'opacity':.7},0,1,'The established window slowly admits warm dawn light during the closing; not an asserted treatment')
  if p:
   # Native portrait staging looks from the foot of the bed; the room anchors
   # stay on the same sides, with a larger supported face and a vertical quilt.
   scene=rect(0,0,1000,950,'#26324d',16)+rect(0,740,1000,210,'#3e3c49')
   scene+=rect(60,65,210,220,'#647b96',8)+rect(76,81,178,188,'#172b43',4)
   scene+=line(165,81,165,269,'#647b96',8)+line(76,175,254,175,'#647b96',8)+circle(215,120,27,'#dce3df')
   scene+=rect(825,75,135,430,'#1d273a',8,'#53637b',4)+circle(845,310,7,AMBER)
   scene+=line(755,130,755,390,WOOD,8)+path('M712 200Q755 145 800 200L808 410L705 410Z','#536176','#a2b1bd',4)
   scene+=rect(45,540,135,190,WOOD,8)+line(112,540,112,440,AMBER,8)+path('M55 440L75 375L150 375L174 440Z',AMBER,AMBER,3)
   scene+=path('M220 400L680 400L815 825L165 825Z','#47566c',PAPER,13)+rect(240,330,410,130,'#b5bbc9',45)
   scene+=path('M337 400Q274 325 352 282Q449 237 505 350L488 420Z','#3e3240','none')
   scene+=f'<ellipse cx="415" cy="355" rx="83" ry="72" fill="{SKIN}"/>'
   scene+=path('M333 351Q301 283 381 268Q466 245 500 337L464 325L450 285Q398 346 333 351Z','#3e3240','none')
   scene+=f'<ellipse cx="451" cy="345" rx="18" ry="12" fill="{PAPER}"/>'+circle(458,345,7,INK)
   scene+=path('M437 318L468 311',stroke=CORAL,sw=5)+path('M458 384Q471 376 482 382',stroke='#815f5c',sw=5)
   quilt=path('M302 430Q468 393 648 444L775 785Q473 855 200 785Z','#857fbc','#bdb6df',5)
   scene+=group(quilt,'blanket')
   arm=path('M337 448L405 482',stroke=LILAC,sw=39)+path('M405 482L485 480',stroke=SKIN,sw=27)+circle(500,480,21,SKIN)
   scene+=group(arm,'forearm')+circle(535,120,54,DEEP,'#71819b',5)+line(535,120,535,86,PAPER,4)
   scene+='<g transform="translate(535 120)">'+group(line(0,0,34,-18,AMBER,5)+rect(-38,-38,76,76,'none'),'clock-hand')+'</g>'
   if shadow:scene+=group(path('M840 565Q815 415 851 295Q878 257 901 300Q943 430 910 565',stroke=AMBER,sw=9)+circle(877,257,32,'none',AMBER,6),'perceived-presence')
   if dawn:scene+=group(rect(76,81,178,188,AMBER),'dawn-window')
   scale=.88;scene_x=cx-500*scale;y0=365
  # Broad, contrasting quilt seams make the already-authored breathing visible.
  # They belong to the same moving fabric, not a free-floating effect.
  if p:
   seams=''.join(path(f'M{260+j*20} {515+j*80}Q475 {470+j*80} {690+j*15} {515+j*80}',stroke='#c9c1e8',sw=12) for j in range(3))
  else:
   seams=''.join(path(f'M{355+j*10} {368+j*13}Q550 {345+j*13} 760 {368+j*13}',stroke='#c9c1e8',sw=8) for j in range(3))
  scene=scene.replace('</g>',seams+'</g>',1)
  room_height=950 if p else 520
  camera_pairs={1:(1,1.22),2:(1.22,1),13:(1,1.18),15:(1.18,1),24:(1,1.22),25:(1.22,1)}
  first,last=camera_pairs[index]
  reason={1:'Move from room context toward the aware face and supported, still hand',
          2:'Widen from the bedside to reveal the perceived presence beside the fixed door',
          13:'Approach the perceived-presence question from the established room',
          15:'Widen to inspect the unchanged physical room while only the subjective contour fades',
          24:'Move toward the opening hand as voluntary movement finally returns',
          25:'Widen from the restored hand to the same room entering dawn'}[index]
  scene=f'<defs><clipPath id="sleep-room-viewport"><rect width="1000" height="{room_height}"/></clipPath></defs><g clip-path="url(#sleep-room-viewport)">'+group(scene,'bedroom-camera')+'</g>'
  anim('bedroom-camera',{'scale':first},{'scale':last},0,1,reason,origin='50% 100%')
  b+=f'<g transform="translate({scene_x} {y0}) scale({scale})">{scene}</g>'

 def tracks(overlap=True):
  nonlocal b
  before=len(b)
  yy=[top+140,top+380] if p else [top+140,top+370]
  labels=[('Ý thức đang thức','Waking awareness'),('Ức chế cơ REM','REM muscle inhibition')]
  for j,y in enumerate(yy):
   b+=text(cx,y-50,labels[j],34,[MINT,LILAC][j])+rect(x0,y,span,70,DEEP,14)
   width=span*(.70 if j==0 else .65)
   start=x0+span*.3 if j==0 else x0
   bar=rect(start,y,width,70,[MINT,LILAC][j],14)
   b+=group(bar,f'state-track-{j}')
   # The bands are static state intervals. The cursor remains within their
   # overlap: waking awareness has begun while REM inhibition has not ended.
  b+=text(cx,bot-(45 if p else 25),('Tỉnh / ức chế cơ REM còn tiếp diễn','Awareness / REM inhibition persists'),32,AMBER)
  b+=group(line(x0+span*.35,yy[0]-15,x0+span*.35,yy[1]+90,AMBER,24),'overlap-cursor')
  anim('overlap-cursor',{'x':0},{'x':span*(.52 if index==12 else .26)},0,1,'Pass from the overlap toward restored movement as this section resolves' if index==12 else 'Traverse only the overlap where waking awareness has started and REM muscle inhibition persists')
  if index==12:
   anim('state-track-1',{'opacity':1},{'opacity':.2},.55,1,'REM inhibition resolves while awareness remains; this is a conceptual sequence, not measured patient timing')
  if L:
   b=b[:before]+group(b[before:],'overlap-camera')
   anim('overlap-camera',{'scale':1},{'scale':1.06 if p else 1.08},0,1,'Approach the overlap boundary while the narrator explains why awareness and muscle state differ',origin='50% 50%')

 def hand(close=True,moves=False):
  nonlocal b
  yy=mid+45
  b+=rect(x0-20,top+70,span+40,bot-top-40,'#716e9e',25)
  for j in range(5):b+=path(f'M{x0-10} {top+100+j*105}Q{cx} {top+50+j*105} {x1+10} {top+100+j*105}',stroke='#938bbb',sw=3)
  s=span/850
  arm=path('M0 0L235 0',stroke=LILAC,sw=100)+path('M230 0L355 0',stroke=SKIN,sw=65)
  arm+=path('M330 -40Q380 -60 415 -15L468 -5Q490 7 470 20L410 17L450 35Q465 50 446 57L392 35Q340 57 325 20Z',SKIN,SKIN,3)
  b+=f'<g transform="translate({x0+40} {yy}) scale({s})">'+group(arm,'supported-hand')+'</g>'
  # The intent marker moves toward the still hand, not the hand itself.
  b+=group(arrow(x0+span*.67,yy-85,x0+span*.67,yy-185,AMBER),'intention')
  if moves:anim('supported-hand',{'rotation':0},{'rotation':-14},0,1,'The previously supported wrist lifts after voluntary movement returns',origin='0% 50%')
  anim('intention',{'y':25,'opacity':.4},{'y':-30,'opacity':1},0,1,'Illustrate the intention to lift; the solid hand remains on the blanket')
  b+=text(cx,top+35,('Ý muốn cử động','Intention to move'),32,AMBER)

 def channel_gate():
  nonlocal b
  y=mid;gate=x0+span*.54
  b+=rect(x0,y-35,span,70,DEEP,20)+arrow(x0+25,y,gate-30,y,MINT)
  b+=line(gate,y-105,gate,y+105,LILAC,18)+circle(gate,y,20,LILAC)
  b+=circle(x1-55,y,35,'#756f9b',PAPER)
  b+=group(circle(x0+55,y,50,MINT),'motor-intent')
  oscillate('motor-intent','x',0,span*.34,3,'Voluntary movement intent reaches the conceptual inhibition boundary; it never travels through the closed gate')
  b+=text(x0+span*.22,y-155,('Ý muốn','Intention'),32,MINT,width=span*.42)
  b+=text(x0+span*.72,y+170,('Ức chế vận động','Motor inhibition'),32,LILAC,width=span*.52)

 family=''
 if index in (0,9):
  family='supported-hand-closeup'
  if index==0:hand()
  else:channel_gate();note(('Sơ đồ khái niệm · không phải chiếc khóa thật','Conceptual diagram · no literal lock'))
 elif index in (1,2,13,15,24,25):
  family='bedroom-subjective' if index in (2,13,15) else 'bedroom-return' if index in (24,25) else 'bedroom-establishing'
  bedroom(shadow=index in (2,13,15,24),dawn=index==25,movement=index==24)
  if index in (2,13,15):note(('Bóng viền: cảm nhận chủ quan','Outline: subjective perception'))
 elif index==3:
  family='sleep-boundaries'
  for j,(value,col) in enumerate([(('Vừa ngủ','Falling asleep'),LILAC),(('Vừa thức','Waking up'),MINT)]):
   yy=top+100+j*270;b+=rect(x0,yy,span,170,DEEP,20)+text(cx,yy-25 if p and L else yy+95,value,36,col)
   b+=group(circle(x0+55,yy+85,44 if p and L else 24,col),f'boundary-{j}');anim(f'boundary-{j}',{'x':0},{'x':span-110},reason='Locate the episode at either sleep transition without implying a fixed duration')
 elif index==4:
  family='components-of-state'
  for j,(label,col) in enumerate([(('Ý thức','Awareness'),MINT),(('Vận động','Movement'),LILAC),(('Trải nghiệm mơ','Dream experience'),AMBER)]):
   y=top+j*190;b+=rect(x0,y,span,145,DEEP,24)+text(cx,y+85,label,34,col)
   b+=group(rect(x0+15,y+112,span-30,30,col,4),f'component-state-{j}')
   anim(f'component-state-{j}',{'opacity':.15},{'opacity':1},j*.12,.65+j*.12,'Distinguish a component of sleep/waking instead of treating the whole brain as one switch')
  note(('Các thành phần không luôn đổi cùng lúc','Components need not change together'))
 elif index in (8,12):
  family='state-overlap';tracks(index!=4)
  note(('Sơ đồ trạng thái · không phải dữ liệu đo','State illustration · not a measurement'))
 elif index==5:
  family='sleep-stage-cycle'
  colors=[LILAC,MINT,LILAC,MINT];names=['Non-REM','REM','Non-REM','REM']
  for j,(name,c) in enumerate(zip(names,colors)):
   if p:xx=x0;yy=top+j*145;ww=span;hh=105
   else:xx=x0+j*span/4;yy=mid-85;ww=span/4-18;hh=170
   b+=rect(xx,yy,ww,hh,DEEP,18,c,3)+text(xx+ww/2,yy+hh*.60,name,34,c)
   strip=24 if p else 36
   b+=group(rect(xx,yy+hh-strip,ww,strip,c,3),f'cycle-stage-{j}')
   anim(f'cycle-stage-{j}',{'scaleX':.08},{'scaleX':1},0,1,'Progress through illustrative sleep cycles; block widths are not measured sleep-stage durations',origin='0% 50%')
  note(('Chu kỳ minh họa · không phải biểu đồ giấc ngủ','Illustrative cycle · not a sleep recording'))
 elif index==6:
  family='motor-inhibition'
  b+=rect(cx-110,top+20,220,110,DEEP,35,LILAC,4)+text(cx,top+90,'REM',38,LILAC)
  b+=line(cx,top+135,cx,bot-60,LILAC,18)
  for side in (-1,1):
   x=cx+side*span*.34;b+=line(cx,mid,x,mid,LILAC,8)+rect(x-42,mid+70,84,150,'#756f9b',40)
   b+=line(x-45,mid+30,x+45,mid+30,AMBER,10)
   b+=group(circle(cx,mid,48,LILAC),f'inhibition-branch-{side+1}')
   anim(f'inhibition-branch-{side+1}',{'x':0},{'x':side*span*.27},0,1,'Illustrate REM-related inhibition reaching voluntary muscle pathways; not an anatomical neural recording')
  note(('Sơ đồ ức chế nhiều cơ chủ ý','Concept: inhibition of many voluntary muscles'))
 elif index==7:
  family='dream-versus-limbs'
  # Dream-foot tracks move in an explicitly separate thought field.
  b+=rect(x0,top,span,230,DEEP,35)
  for j in range(4):
   xx=x0+80+j*(span-130)/4;yy=top+110+(j%2)*50
   sole=f'<ellipse cx="{xx}" cy="{yy}" rx="30" ry="50" fill="{AMBER}"/>'
   sole+=''.join(circle(xx-27+k*14,yy-65-(2-abs(k-2))*4,8,AMBER) for k in range(5))
   b+=group(sole,f'dream-step-{j}')
   anim(f'dream-step-{j}',{'x':-45,'opacity':.4},{'x':min(200,span*.2),'opacity':1},0,1,'Footprints advance only inside the thought field; they are not real leg movements')
  b+=text(cx,top-35,('Trong giấc mơ','In a dream'),32,AMBER)
  b+=rect(x0,top+360,span,160,'#756f9b',35)
  for dy in (-27,30):
   b+=path(f'M{x0+40} {top+430+dy}L{cx} {top+430+dy}L{x1-120} {top+430+dy}L{x1-75} {top+410+dy}',stroke=LILAC,sw=30)
  b+=text(cx,top+565,('Chân vẫn được nâng đỡ','Legs remain supported'),32,LILAC)
 elif index==10:
  family='breathing-cross-section'
  # A rib-cage schematic, not a diagnostic chest image.
  xx=cx;yy=mid-30
  b+=path(f'M{xx-180} {top+60}Q{xx-260} {yy} {xx-165} {bot-60}M{xx+180} {top+60}Q{xx+260} {yy} {xx+165} {bot-60}',stroke=PAPER,sw=12)
  for side in (-1,1):
   b+=f'<ellipse cx="{xx+side*95}" cy="{yy}" rx="80" ry="145" fill="{LILAC}" fill-opacity=".38"/>'
  diaphragm=path(f'M{xx-165} {yy+130}Q{xx} {yy+20} {xx+165} {yy+130}',stroke=MINT,sw=16)
  b+=group(diaphragm,'diaphragm');oscillate('diaphragm','y',0,65,3,'The diaphragm continues its breathing movement; no external weight is drawn on the chest')
  b+=text(cx,top+10,('Cơ hoành vẫn hoạt động','Diaphragm still working'),32,MINT)
  note(('Áp lực là cảm giác được ghi nhận','Chest pressure is a reported sensation'))
 elif index==11:
  family='brief-time'
  radius=190 if p else 215
  b+=circle(cx,mid,radius,DEEP,'#78889d',5)
  for j in range(12):
   a=j*math.pi/6;b+=line(cx+math.sin(a)*(radius-20),mid-math.cos(a)*(radius-20),cx+math.sin(a)*radius,mid-math.cos(a)*radius,PAPER,4)
  b+=f'<g transform="translate({cx} {mid})">'+group(rect(-radius,-radius,radius*2,radius*2,'none')+line(0,0,0,-radius+35,AMBER,25),'elapsed')+'</g>'
  anim('elapsed',{'rotation':0},{'rotation':210},0,1,'Illustrate passage during a usually brief episode; this is not a patient stopwatch')
  b+=text(cx,bot+20,('Vài giây đến vài phút','Seconds to minutes'),34,MINT)
 elif index==14:
  family='perceptual-channels'
  items=[(('Hình ảnh','Images'),AMBER),(('Âm thanh','Sounds'),LILAC),(('Cảm giác hiện diện','Sensed presence'),MINT)]
  for j,(label,col) in enumerate(items):
   y=top+40+j*190;b+=rect(x0,y,span,145,DEEP,20)+text(cx,y+82,label,34,col)
   b+=group(rect(x0+12,y+(105 if p or L else 125),span-24,40 if p or L else 10,col,4),f'percept-{j}')
   anim(f'percept-{j}',{'scaleX':.05},{'scaleX':1},0,1,'Introduce a possible sensory channel; these channels are not required to occur together',origin='0% 50%')
  note(('Có thể xuất hiện · không bắt buộc','May occur · not required'))
 elif index in (16,17):
  family='hypothesis-network'
  nodes=[(cx,top+115,('Cảm giác','Sensation'),MINT),(x0+span*.25,bot-125,('Cảm xúc','Emotion'),AMBER),(x0+span*.75,bot-125,('Cơ thể','Body perception'),LILAC)]
  for j,(xx,yy,label,col) in enumerate(nodes):
   b+=line(xx,yy,cx,mid,'#8193a7',4)+circle(xx,yy,80 if p else 112,DEEP,col,4)+text(xx,yy+10,label,30,col,width=span*.44)
   dot=circle(cx,mid,50,col);b+=group(dot,f'network-{j}')
   anim(f'network-{j}',{'x':0,'y':0},{'x':(xx-cx)*.65,'y':(yy-mid)*.65},0,1,'Show proposed interactions, not measured neural firing or a verified amygdala scan')
  b+=text(cx,top-35,('GIẢ THUYẾT','PROPOSED MODEL'),32,CORAL)
  if index==16:note(('Có thể liên quan hạch hạnh nhân','May involve the amygdala'))
  else:note(('Chưa có một cơ chế giải thích mọi ảo giác','No single established account of every hallucination'))
 elif index==18:
  family='differential-comparison'
  for j,values in enumerate([(('Ác mộng','Nightmare'),('Trải nghiệm giấc mơ','Dream experience'),AMBER),(('Bóng đè','Sleep paralysis'),('Ý thức + không cử động','Awareness + immobility'),MINT)]):
   y=top+j*300;b+=rect(x0,y,span,225,DEEP,22)+text(cx,y+75,values[0],36,values[2])+text(cx,y+145,values[1],32,PAPER)
   b+=group(rect(x0+15,y+(175 if p or L else 205),span-30,40 if p or L else 10,values[2],4),f'comparison-{j}');anim(f'comparison-{j}',{'scaleX':.08},{'scaleX':1},0,1,'Reveal a distinguishing feature without diagnosing every frightening nocturnal event',origin='0% 50%')
 elif index in (19,20):
  family='sleep-routine'
  for row in range(3):
   y=top+55+row*170;b+=text(x0+15,y+50,str(row+1),32,PAPER,width=55)
   b+=rect(x0+55,y,span-55,95,DEEP,14)
   start=(.04,.48,.23)[row] if index==19 else .18
   width=(.40,.28,.40)[row] if index==19 else .64
   bar=rect(x0+55+(span-55)*start,y+10,(span-55)*width,75,LILAC,12)
   b+=group(bar,f'sleep-slot-{row}')
   anim(f'sleep-slot-{row}',{'scaleX':.06},{'scaleX':1},0,1,'Compare illustrative sleep opportunities across nights; no measured patient hours or causal risk ratio',origin='0% 50%')
  note(('Thiếu ngủ / lịch thất thường: liên quan','Insufficient / irregular sleep: associated') if index==19 else ('Người lớn: thường 7–9 giờ, giờ ngủ đều','Adults: regular 7–9 hours, consistent times'))
 elif index==21:
  family='side-rest-position'
  yy=mid+55;b+=rect(x0,yy+45,span,220 if p else 130,PAPER,30)+rect(x0+25,yy-35,145,90,'#c2c1d5',30)
  b+=circle(x0+115,yy-45,62,SKIN)+path(f'M{x0+175} {yy-20}Q{cx} {yy-110} {x1-60} {yy+40}L{x1-50} {yy+55}L{x0+175} {yy+55}Z',LILAC,LILAC)
  folds=''.join(path(f'M{x0+190} {yy-30+j*(55 if p else 28)}Q{cx} {yy-65+j*(55 if p else 28)} {x1-80} {yy-30+j*(55 if p else 28)}',stroke='#d1c6f1',sw=22 if p else 12) for j in range(3))
  b+=group(rect(x0+160,yy-45,span-200,200 if p else 90,'#8c84b7',30)+folds,'side-blanket')
  oscillate('side-blanket','scaleY',1,1.22 if p else 1.15,3,'The supported side-resting body breathes; this is a possible sleep-position illustration, not an instant remedy')
  b+=text(cx,top+55,('Có thể hữu ích ≠ bảo đảm khỏi','May help ≠ guaranteed cure'),34,AMBER)
 elif index==22:
  family='clinical-assessment'
  # Original desk insert with a sleep diary, not a stock character exchange.
  b+=rect(x0-25,top+50,span+50,bot-top-25,WOOD,25)
  for j,values in enumerate([('Giấc ngủ','Sleep'),('Triệu chứng','Symptoms'),('Đánh giá','Assessment')]):
   y=top+85+j*160
   paper=rect(x0+20,y,span-40,130,PAPER,12)+text(cx,y+62,values,32,INK)
   paper+=line(x0+100,y+96,x1-100,y+96,'#87948e',3)
   b+=group(paper,f'clinical-card-{j}')
   anim(f'clinical-card-{j}',{'x':-55,'opacity':.2},{'x':0,'opacity':1},0,1,'Assemble an unfilled sleep and symptom record for assessment; no invented diagnosis or prescribed drug')
  note(('Trao đổi nếu lặp lại và ảnh hưởng giấc ngủ','Discuss repeated, distressing episodes'))
 elif index==23:
  family='diagnostic-limits'
  for j,label in enumerate([('Cơn bóng đè','An episode'),('Triệu chứng khác','Other symptoms'),('Đánh giá chuyên môn','Clinical assessment')]):
   y=top+j*190;b+=rect(x0,y,span,130,DEEP,22)
   b+=group(rect(x0,y,span,130,[LILAC,AMBER,MINT][j],22),f'assessment-highlight-{j}')
   anim(f'assessment-highlight-{j}',{'opacity':.02},{'opacity':.32 if p and L else .24},j*.18,.64+j*.18,'Progressively highlight the clinical information required; no diagnosis is produced')
   b+=text(cx,y+80,label,34,PAPER)
   if j<2:
    b+=group(arrow(cx,y+138,cx,y+184,MINT),f'assessment-step-{j}')
    anim(f'assessment-step-{j}',{'opacity':.2},{'opacity':1},j*.2,.7+j*.2,'Assessment considers other symptoms; no single episode is equated with a narcolepsy diagnosis')
  if p and L:
   b+=group(rect(x0+10,top+30,28,70,MINT,8),'assessment-cursor')
   anim('assessment-cursor',{'y':0},{'y':380},0,1,'Follow the three information rows in order; this reading guide is not a diagnostic measurement')
  note(('Một cơn không đủ để chẩn đoán ngủ rũ','One episode does not diagnose narcolepsy'))
 else:raise ValueError(index)
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{b}</svg>',motions,family


def slice_motion(motions,a,z):
 """Continue motion across real cuts, including oscillations; never restart a beat."""
 result=[]
 targets={m['target'] for m in motions}
 for target in sorted(targets):
  seq=[m for m in motions if m['target']==target]
  overlapping=[m for m in seq if min(z,m['end'])>max(a,m['start'])]
  if not overlapping:
   before=[m for m in seq if m['end']<=a];m=dict(before[-1] if before else seq[0]);state=m['to'] if before else m['from']
   result.append({**m,'start':0,'end':1,'from':state.copy(),'to':state.copy()});continue
  for original in overlapping:
   m=dict(original);lo=max(a,m['start']);hi=min(z,m['end']);length=m['end']-m['start']
   def state(at):
    f=(at-m['start'])/length
    if m.get('ease')=='sine.inOut':f=(1-math.cos(math.pi*f))/2
    return {key:value+(m['to'][key]-value)*f for key,value in m['from'].items()}
   m.update(start=(lo-a)/(z-a),end=(hi-a)/(z-a),**{'from':state(lo),'to':state(hi)})
   # State values preserve exact interval endpoints; linear subdivisions avoid
   # introducing a new ease-in at each editorial cut.
   m['ease']='none';result.append(m)
 return result


def make_plan(project,indices,gsap=None):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 (project/'resources').mkdir(exist_ok=True)
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
  boundaries=[0,1]
  if local==0 and duration>3000:
   n=max(1,math.ceil((duration-2400)/10500));boundaries=[0,2400/duration]+[2400/duration+(1-2400/duration)*j/n for j in range(1,n+1)]
  elif duration>11000:
   n=math.ceil(duration/11000);boundaries=[j/n for j in range(n+1)]
  beat=[]
  svg,motions,family=artwork(index,fmt,summary['language'])
  for v,(a,z) in enumerate(zip(boundaries,boundaries[1:])):
   sid=f'sleep-{index:02d}-{v}';rel=f'resources/{sid}.svg';(project/rel).write_text(svg)
   shot={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 and v==len(boundaries)-2 else 'b-roll' if index in (5,10,19,20,22,23) else 'action',
    'subject':HEAD[index][1],'action':PURPOSE[index],'motivation':PURPOSE[index],'new_information':PURPOSE[index],
    'visual_family':family,'weight':z-a,'set':family,'light':'warm' if index==25 else 'night','emotion':'curious','pose':'rest','framing':'insert','palette':'sleep-science',
    'svg_asset':rel,'provenance':'Original native bedroom, supported-body drawings and conceptual sleep diagrams authored for this commissioned explainer. No patient images, brain scans, EEG, competitor footage or copied article figures.',
    'lighting':{'source':'window' if index==25 else 'ambient','side':'left','color':'#ffe0a5' if index==25 else '#d8e6fb','intensity':.025,
                'reason':'Bedroom lamp and window are drawn at fixed locations; diagrams use restrained neutral light so clinical colors retain meaning.'},
    'camera':{'view':'front','axis':'neutral','reason':'Bedroom scenes use a clipped, motivated approach toward the still/restored hand or a widening to inspect the perceived presence; diagram framings remain orthographic. Portrait staging is native.'},
    'acting':{'intent':PURPOSE[index],'eyeline':'The sleeper looks toward the fixed door; the diagram viewer follows the labeled mechanism.',
              'continuity':'The hand is supported until the episode ending; the outline is subjective and has no physical contact. Mint awareness/breathing, lilac motor state, amber perceived experience.',
              'object_action':PURPOSE[index]},'motion':slice_motion(motions,a,z),
    'transition':'dissolve' if index in (24,25) and v==0 and local>0 else 'cut',
    'transition_reason':'Return to the same original bedroom and show the episode ending, then dawn' if index in (24,25) else 'Reveal the next aspect of the narrated sleep-wake mechanism or its evidence limits.'}
   if shot['transition']!='cut':shot['transition_ms']=300
   if duration*(z-a)>7000:shot['hold_reason']='The continuous physical or state demonstration develops without resetting its action solely to manufacture another cut.'
   beat.append(shot)
  shots.append(beat)
 families={s['set'] for beat in shots for s in beat}
 claims=[{'id':cid,'text':value,'source':summary['sources'][source]} for cid,i,source,value in CLAIMS if i in indices]
 direction={'version':1,'sets':{family:{'kind':'custom','identity':family+' original sleep-science illustration',
  'continuity':'Fixed bedroom lamp, window, clock, door, supported hand and blanket; explanatory colors remain stable.',
  'layers':['Original bedroom envelope or dark explanatory field','Supported body/bed or conceptual mechanism and its moving component','Readable labels and explicit perception/evidence distinction; narration captions separately at bottom']} for family in families},
  'palettes':{'sleep-science':{'wall':INK,'floor':DEEP,'sky':'#26324d','trim':AMBER,'meaning':'Mint awareness/diaphragm, lilac voluntary muscle state, amber subjective experience; warm dawn resolves the bedroom sequence.'}},
  'claims':claims,'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Waking awareness can coexist with REM muscle atonia; felt presence is not evidence of an actual visitor.',
  'mechanism':'REM-wake dissociation explains transient motor inhibition; dream-like experiences may persist and exact hallucination mechanisms remain under study.',
  'payoff':summary['retention']['resolution'],'limits':'Commissioned explainer, not market-demand evidence or medical diagnosis. Brain networks are hypothetical diagrams, never EEG or imaging. No individual treatment guarantee.',
  'beats':[{'purpose':PURPOSE[i],'visual_evidence':HEAD[i][1]+' illustrated by the authored supported-body scene or bounded mechanism',
            'cause_from':[] if local==0 else [local-1],'claim_ids':[cid for cid,idx,source,t in CLAIMS if idx==i]} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],
       'cast':{'hero_color':LILAC,'listener_color':MINT},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
 compose(project/'summary.json',project,project/'input-plan.json',gsap)
 print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),'shots',flush=True)


def build(root,gsap=None):
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(26)),gsap)
  initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(((0,13),(13,26)),1):
   cut=f'shorts/part-{part:02d}';project=root/lang/cut/'project'
   summary=json.loads((ROOT/f'scripts/trending/examples/sleep-paralysis/short-{part}-{lang}.json').read_text())
   assemble([(master,i) for i in range(a,b)],summary,project)
   timing=finish_narration(project,json.loads((project/'timeline.json').read_text()),summary['retention']['tail_ms'])
   (project/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',project/'voice.json')
   check_excerpt(master,project,{'start_beat':a,'end_beat':b});make_plan(project,list(range(a,b)),gsap)
   initial.append({'language':lang,'edition':cut,'narration_sha256':digest(project/'voiceover.wav')})
 target=root/'production-plan.json'
 if target.exists():assert json.loads(target.read_text())['editions']==initial,'Narration changed from initial production'
 else:target.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=ROOT/'outputs/sleep-paralysis');ap.add_argument('--gsap',type=Path);a=ap.parse_args();build(a.root.resolve(),a.gsap)
