#!/usr/bin/env python3
"""Native original bottle experiments and thermal models, never measured footage."""
import argparse
import html
import json
import math
import re
from pathlib import Path
import shutil
import sys
from PIL import ImageFont

ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books'),str(Path(__file__).parent)]
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
from sleep_paralysis import slice_motion

RANGES=((0,16),(16,32))
BG='#10262c';PANEL='#1e3c43';INK='#12313a';WHITE='#ecf7ed'
WATER='#38b5cf';ICE='#d7f7f3';HEAT='#ffbd78';SEED='#c5a2ea';MUTED='#9ebfbd'
HEAD=[
 ('Một cú gõ, rồi điều gì xảy ra?','A tap, then what?'),('Trong, lỏng… rồi trắng đục','Clear liquid… then cloudy'),
 ('Lạnh dưới 0°C, vẫn lỏng?','Below 0°C, still liquid?'),('Nước siêu lạnh','Supercooled water'),
 ('Hai hiện tượng khác nhau','Two different phenomena'),('Mốc cân bằng ≠ công tắc','Equilibrium ≠ a switch'),
 ('Các phân tử vẫn chuyển động','Molecules keep moving'),('Bắt đầu cần một mầm bền','A stable beginning'),
 ('Nối tiếp tinh thể đã có','Growing an existing crystal'),('Bề mặt và hạt tạo mầm','Surfaces and nucleating particles'),
 ('Không phải mọi tạp chất đều giống nhau','Not all impurities act alike'),('Nhiễu động có thể khởi phát','A disturbance can start growth'),
 ('Cho một điểm khởi đầu','Providing a starting point'),('Mặt trước tinh thể lan đi','The crystal front spreads'),
 ('Hai điều kiện riêng biệt','Two separate requirements'),('Đủ lạnh + có khởi đầu','Already cold + a suitable start'),
 ('Đông băng mà lại ấm lên?','Freezing, yet getting warmer?'),('Trắng đục chưa chắc đông cứng','Cloudy need not mean solid'),
 ('Đông đặc giải phóng nhiệt','Freezing releases heat'),('Nhiệt làm ấm phần nước còn lại','Heat warms the remaining water'),
 ('Muốn đông thêm, nhiệt phải thoát','More freezing needs heat removal'),('Một phép tính lý tưởng','An idealized energy budget'),
 ('Khoảng 6% khối lượng','About 6% of the mass'),('Ngăn đá lấy nhiệt ra ngoài','The freezer removes heat'),
 ('Vì sao có chai không làm được?','Why some bottles behave differently'),('Nhãn chai không bảo đảm','A label is not a guarantee'),
 ('Trắng đục không đo được lượng băng','Cloudiness is not an ice measurement'),('Lan nhanh ≠ đông cứng hoàn toàn','Fast spread ≠ fully solid'),
 ('Nối ba mắt xích','Connect the three steps'),('Cú chạm không tạo cái lạnh','The tap did not create the cold'),
 ('Thuận lợi chưa có nghĩa đã bắt đầu','Favorable does not mean started'),('Khởi đầu cần mầm. Đông tiếp cần thoát nhiệt.','A nucleus starts it. Heat removal continues it.')]
PURPOSE=[
 'A plastic bottle makes one gentle contact with the worktop, then an ice-crystal front begins; no instantaneous solid block.',
 'Establish the freezer, teal cap and worktop; liquid water changes to a visible mixture containing blue liquid pockets.',
 'Compare the same liquid bottle with a conceptual thermometer below its equilibrium mark.',
 'Locate metastable liquid below the zero-degree equilibrium boundary without claiming a measured bottle temperature.',
 'Separate tap-triggered crystallization from conditional anomalous cooling and inverse-Mpemba heating.',
 'Show an equilibrium boundary and a liquid-state path remaining below it, without a literal temperature-operated switch.',
 'Liquid model particles move independently; temporary small ordered clusters dissolve.',
 'Contrast an unstable embryo shrinking with a sufficiently stable nucleus growing; not a measured critical size.',
 'Add particles sequentially to an existing lattice, never claim simultaneous bulk molecular alignment.',
 'Compare a clean wall with an illustrative effective surface site and a suspended particle providing an initial cluster.',
 'Separate a large suspended particle from individual dissolved species; pure water is not immune to freezing.',
 'One mechanical contact disturbs the bottle; onset is possible rather than guaranteed or a function of hitting harder.',
 'A conceptual existing ice seed contacts supercooled liquid and a branched region begins to grow.',
 'Track one continuous branched growth front through blue liquid, preserving liquid pockets behind it.',
 'Separate prior cooling from the later nucleation trigger; the tap cannot substitute for cooling.',
 'Resolve chapter one with cooling, nucleation and growing ice while explicitly retaining liquid in the cloudy region.',
 'Open chapter two with orange released-energy markers warming blue liquid as ice grows.',
 'Magnify the cloudy bottle to show interspersed ice and liquid rather than a fully solid white object.',
 'Reverse energy arrows between melting and freezing: heat enters melting ice and leaves forming ice.',
 'A conceptual temperature trace rises toward zero while ice growth releases heat; no measured data implied.',
 'At equilibrium, stop net growth unless heat crosses the boundary; show coexistence rather than a perpetual chain.',
 'Compare calculated 21 kJ warming need with 333 kJ full-freezing release for the explicit idealized one-kilogram example.',
 'Reveal approximately six of one hundred mass units as an estimate, not a volume scan or observed bottle fraction.',
 'Return the slushy plastic bottle to the original freezer and carry heat from bottle to surroundings.',
 'Compare water above its freezing point, metastable cold liquid and already nucleated ice without guaranteeing outcomes.',
 'Separate particles, surface and cooling-history factors rather than infer a universal recipe from a bottle label.',
 'Show a ray scattering from dispersed crystals while a second field preserves the same liquid pockets.',
 'Compare a traversing front with longer heat-removal requirements; no literal seconds scale or measured freeze time.',
 'Join the three causal stages, with latent heat opposing unlimited rapid growth.',
 'Return to the starting contact and reveal the earlier cooling and later heat flow as distinct causal events.',
 'Distinguish thermodynamic favorability from the barrier to getting a stable crystal started.',
 'End on the original bottle with both slush and outward heat transfer, completing the opening question and energy constraint.'
]
CLAIMS=[('supercool',3,1,'At fixed pressure supercooled water can remain metastable below the equilibrium freezing point.'),
 ('mpemba-distinction',4,3,'The inverse Mpemba effect concerns anomalous heating under suitable conditions, not impact-triggered crystallization.'),
 ('equilibrium',5,1,'Equilibrium freezing and melting share a temperature at fixed pressure; a supercooled liquid can persist metastably.'),
 ('nucleation',7,0,'Crystallization requires an effective nucleus; molecules can join an already existing ice structure.'),
 ('growth',8,0,'Existing crystals can support further crystal growth.'),('sites',9,0,'Particles and some container imperfections can initiate freezing.'),
 ('purity',10,0,'Dissolved species and suspended nucleating particles need not act alike; purity does not make freezing impossible.'),
 ('disturbance',11,0,'A disturbance can initiate crystallization in supercooled water; no universal tap threshold is established.'),
 ('seed',12,0,'An existing ice crystal provides a starting structure for ice growth.'),('front',13,0,'Crystals can spread through the bottle quickly while liquid remains.'),
 ('cold-trigger',14,0,'Supercooling precedes the crystallization trigger; impact is not refrigeration.'),
 ('slush',17,0,'The cloudy bottle can contain slush rather than completely solid ice.'),
 ('latent',18,2,'Freezing releases latent heat, whereas melting requires energy input.'),
 ('warming',19,0,'Latent heat released during crystallization can warm supercooled liquid toward zero Celsius.'),
 ('limit',20,0,'Without sufficient heat removal, growth stops before complete freezing at ordinary levels of supercooling.'),
 ('calculation',21,2,'Idealized one-kg example at -5 C: mcΔT≈20.9kJ; mLf≈333–334kJ; heat of the container and environment neglected.'),
 ('fraction',22,2,'Calculated idealized fraction cΔT/Lf≈0.063 is about six percent by mass, not measured ice fraction.'),
 ('heat-removal',23,2,'Further freezing requires heat removal to the surroundings.'),
 ('variation',24,0,'Nucleation, surfaces and cooling history affect whether a bottle remains supercooled.'),
 ('no-recipe',25,0,'The cited bottle explanations do not establish a universal brand, time or tap-strength recipe.'),
 ('cloudiness',26,0,'Crystals can be distributed throughout a bottle while only a fraction of its mass is ice.'),
 ('front-versus-solid',27,0,'A rapid crystal front does not establish complete solidification.'),
 ('causal-summary',28,0,'Cooling, nucleation and latent-heat-limited growth are distinct parts of the explanation.'),
 ('energy-conclusion',31,2,'Complete freezing requires removal of the released latent heat; a mechanical trigger cannot replace it.')]

def rect(x,y,w,h,c,r=0,stroke='none',sw=3):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def path(d,c='none',stroke=WHITE,sw=4):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def line(x,y,a,b,c=WHITE,sw=4):return path(f'M{x} {y}L{a} {b}',stroke=c,sw=sw)
def circle(x,y,r,c,stroke='none',sw=3):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def group(body,name):return f'<g class="{name}">{body}</g>'
def arrow(x,y,a,b,c=HEAT,sw=7):
 angle=math.atan2(b-y,a-x);q=20
 return line(x,y,a,b,c,sw)+line(a,b,a-q*math.cos(angle-.55),b-q*math.sin(angle-.55),c,sw)+line(a,b,a-q*math.cos(angle+.55),b-q*math.sin(angle+.55),c,sw)

def artwork(index,fmt,lang):
 p=fmt=='tiktok';en=lang=='en';W,H=(1080,1920) if p else (1920,1080)
 x0,x1=(140,800) if p else (180,1740);span=x1-x0;cx=(x0+x1)/2
 top,bot=(480,1150) if p else (200,780);mid=(top+bot)/2
 b=rect(0,0,W,H,BG);motions=[]
 def text(x,y,value,size=32,color=WHITE,width=None,anchor='middle'):
  value=value[int(en)] if isinstance(value,tuple) else value;width=width or span
  f=ImageFont.truetype('DejaVuSans-Bold.ttf',size);rows=['']
  for word in value.split():
   trial=(rows[-1]+' '+word).strip()
   if f.getlength(trial)>width-18 and rows[-1]:rows.append(word)
   else:rows[-1]=trial
  if len(rows)>3:raise ValueError((index,value,width,rows))
  return ''.join(f'<text x="{x}" y="{y+j*size*1.28}" fill="{color}" font-family="DejaVu Sans,sans-serif" font-weight="600" font-size="{size}" text-anchor="{anchor}">{html.escape(row)}</text>' for j,row in enumerate(rows))
 def anim(name,a,z,start=0,end=1,reason=None,origin='50% 50%',ease='none'):
  motions.append({'target':'.'+name,'start':start,'end':end,'from':a,'to':z,'reason':reason or PURPOSE[index],'origin':origin,'ease':ease})
 def pulse(name,prop,lo,hi,cycles=2,reason=None):
  for k in range(cycles*2):anim(name,{prop:lo if k%2==0 else hi},{prop:hi if k%2==0 else lo},k/(cycles*2),(k+1)/(cycles*2),reason,ease='sine.inOut')
 def note(value):
  nonlocal b
  if p and (index==28 or (index==22 and en)):return # Row labels / large qualifier already carry this information inside the safe band.
  b+=text(cx,(1365 if index in (24,25,28) else 1200) if p else 850,value,28,MUTED)
 def label(value,y=None,color=HEAT):
  nonlocal b
  b+=text(cx,y or top+10,value,32,color)
 b+=text(cx,335 if p else 100,HEAD[index],36 if p else 44)

 def snow(x,y,r=25):
  return ''.join(line(x-r*math.cos(a),y-r*math.sin(a),x+r*math.cos(a),y+r*math.sin(a),ICE,5) for a in (0,math.pi/3,2*math.pi/3))

 def bottle(mode='liquid',tap=False,freezer=False,heat=False,seed=False):
  nonlocal b
  # Original fixed geometry; liquid and ice are clipped INSIDE the same vessel.
  large_portrait=p and index in (0,1,11,12,13,15)
  scale=1.25 if large_portrait else .94 if p else .92;xx=cx-(140 if p and en and index==31 else 0)-120*scale;yy=365 if large_portrait else 440 if p else 175
  scene=''
  if freezer:
   scene+=rect(x0-25,top-55,span+50,bot-top+90,'#466b73',24)+rect(x0,top-25,span,bot-top+35,'#173c49',15)
   for k in range(3):scene+=line(x0+10,top+90+k*190,x1-10,top+90+k*190,'#769fa6',10)
   scene+=rect(x1-100,top+5,70,40,PANEL,8)+snow(x1-65,top+25,12)
  else:
   scene+=rect(x0-35,top-125 if large_portrait else top-55,span+70,bot-top+130 if large_portrait else bot-top+110,'#244a50',22)
   scene+=rect(x0+25,top-20,span*.29,90,'#63858b',8)+line(x0+45,top+20,x0+span*.27,top+20,'#b5cfcb',6)
   scene+=rect(x1-span*.25,top-20,span*.21,110,'#315d65',8)
  scene+=rect(x0-45,yy+570*scale,span+90,36,'#bba58a',8)+rect(x0-45,yy+606*scale,span+90,35,'#736a60',4)
  body=path('M78 30L162 30L162 75Q220 100 223 145L223 530Q223 570 185 570L55 570Q17 570 17 530L17 145Q20 100 78 75Z','#c8ecec','#c8ecec',6)
  inside='M82 95L158 95Q207 110 208 153L208 529Q208 553 183 553L57 553Q32 553 32 529L32 153Q33 110 82 95Z'
  body+=f'<defs><clipPath id="water-inside"><path d="{inside}"/></clipPath></defs>'
  water=rect(15,125,215,440,WATER)+path('M12 150Q75 110 133 148T246 142L246 185L12 185Z','#76d6df','none')
  body+='<g clip-path="url(#water-inside)">'+group(water,'water-surface')
  # A mottled ice field deliberately retains blue gaps: cloudiness is NOT 100% ice.
  ice=rect(29,126,182,430,'#abdfe1')
  for j in range(9):
   for k in range(3):
    ix=45+k*62+(j%2)*12;iy=145+j*45
    ice+=snow(ix,iy,18)+circle(ix+18,iy+21,12,WATER)
  if mode in ('front','slush','warming','solid'):
   icefield='<defs><clipPath id="ice-reveal">'+rect(28,126,185,430,WHITE).replace('<rect ', '<rect class="ice-front-mask" ')+'</clipPath></defs><g clip-path="url(#ice-reveal)">'+ice+'</g>';body+=icefield
   if mode=='front':anim('ice-front-mask',{'scaleY':.02},{'scaleY':1},.04 if (en and index==12) or (p and index!=0) else .12,.95,origin='0% 0%')
   elif mode=='solid':
    body+=group(rect(28,122,185,440,ICE),'remaining-freeze')
    anim('remaining-freeze',{'opacity':.04},{'opacity':.9},0,1,'Continued heat removal converts more of the remaining liquid to ice; not a second tap')
  body+='</g>'+rect(71,5,98,39,'#cf826d',8)+line(84,15,156,15,'#e9a491',5)
  for k in range(3):body+=path(f'M37 {270+k*70}Q120 {286+k*70} 202 {270+k*70}',stroke='#b6e8e6',sw=5)
  body+=path('M52 156L52 240',stroke=WHITE,sw=7)
  scene+=f'<g transform="translate({xx} {yy}) scale({scale})">'+group(body,'bottle-contact')+'</g>'
  if not p and index in (1,11,12,13,15):
   # A native wide detail shows the same reveal at larger scale. Distinct SVG
   # clip IDs prevent either vessel from borrowing the other's coordinate space.
   macro=body.replace('water-inside','macro-water-inside').replace('ice-reveal','macro-ice-reveal')
   scene+=line(xx+235*scale,yy+280,1265,390,MUTED,4)
   scene+='<defs><clipPath id="macro-window"><rect x="0" y="0" width="410" height="380" rx="20"/></clipPath></defs>'
   macro_picture=f'<g transform="translate(-10 -210) scale(1.85)">{macro}</g>'
   if en and index==12:
    macro_picture=group(macro_picture,'macro-front-follow')
    anim('macro-front-follow',{'y':0},{'y':-610},.04,.95,'The detail follows the active crystal boundary down the vessel instead of lingering on already formed ice')
   scene+=f'<g transform="translate(1280 285)">{rect(-5,-5,420,390,PANEL,22,MUTED,4)}<g clip-path="url(#macro-window)">{macro_picture}</g></g>'
   scene+=text(1485,245,('Chi tiết minh họa','Illustrated detail'),30,MUTED,width=430)
  if tap:
   anim('bottle-contact',{'y':-20},{'y':0},0,.03 if p and index!=0 else .12,'The bottle base meets the drawn worktop once; contact does not create cold')
  pulse('water-surface','y',-7,7,2,'Liquid surface motion distinguishes remaining liquid from a rigid block')
  if heat:
   for j in range(3):
    sy=yy+180+j*110;h=arrow(xx+235*scale,sy,x1-30,sy,HEAT,12)
    scene+=h+group(rect(xx+240*scale,sy-42 if p else sy-28,115 if p else 125,85,HEAT,18),f'heat-out-{j}');anim(f'heat-out-{j}',{'x':0,'opacity':.45},{'x':max(30,x1-xx-370*scale),'opacity':1},reason='Symbolic released-energy packets travel from the vessel toward the surroundings; these are not thermal-camera measurements')
   if p: # Portrait arrows fit within the native action field.
    scene=scene.replace(f'{xx+390*scale}',f'{min(x1-10,xx+330*scale)}')
  if seed:
   scene+=group(snow(xx+115*scale,yy+120*scale,70 if en else 35),'seed-contact')
   anim('seed-contact',{'y':-100 if en else -75},{'y':0},0,.03 if en or p else .15,'An existing ice crystal reaches the liquid interface; this is an illustrative seeding sequence')
  b+=scene
  if mode=='liquid':note(('Minh họa · nước vẫn lỏng','Illustration · water remains liquid'))
  elif mode!='solid':note(('Màu nhạt: tinh thể · xanh: nước lỏng','Pale crystals · blue liquid remains'))
  else:note(('Đông tiếp khi có đường thoát nhiệt','Further freezing with heat removal'))

 def particles(kind='liquid'):
  nonlocal b
  rows,cols=(5,5) if p else (4,8);dx=span/(cols+1);dy=(bot-top-50)/(rows+1)
  b+=rect(x0-20,top-20,span+40,bot-top+30,PANEL,22)
  for j in range(rows):
   row=''
   for k in range(cols):
    x=x0+(k+1)*dx;y=top+(j+1)*dy
    row+=circle(x,y,22 if p else 28,WATER)+circle(x+13,y-22,10,WHITE)+circle(x-19,y-12,10,WHITE)
   name=f'molecular-row-{j}';b+=group(row,name)
   if kind=='liquid':
    anim(name,{'x':-35 if j%2 else 35,'y':-18},{'x':35 if j%2 else -35,'y':18},0,1,'Molecular groups change neighbors continuously; the diagram is not a molecular-dynamics measurement')
   else:
    anim(name,{'x':(-1)**j*95,'y':45,'opacity':.2},{'x':0,'y':0,'opacity':1},j*.04,1,'Groups successively join an existing ordered structure, not an instantaneous bulk conversion')
  note(('Sơ đồ phân tử · không theo tỉ lệ','Conceptual molecules · not to scale'))

 def thermometer(raising=False):
  nonlocal b
  x=cx-100;y=top+60;height=bot-top-120
  b+=rect(x-130,y-20,260,height+60,PANEL,55)+circle(x,y+height,100,WATER)
  b+=rect(x-100,y,200,height,'#29505a',20)
  b+=group(rect(x-110,y+height*.52,220,height*.48,HEAT,20),'temperature-rise')
  anim('temperature-rise',{'scaleY':.03},{'scaleY':1},0,1,'Conceptual temperature change due to latent heat, not a measured trace',origin='50% 100%')
  b+=group(circle(x,y+height*.91,60,HEAT),'heat-level')
  anim('heat-level',{'y':0},{'y':-height*.41},0,1,'Read the warming direction from the illustrative minus-five mark toward zero')
  b+=text(x+170,y+height*.50,('0°C','0°C'),40,HEAT,width=200)
  b+=text(x+180,y+height*.91,('-5°C','-5°C'),40,WATER,width=200)
  if raising:label(('Kết tinh → tỏa nhiệt','Crystallization → released heat'),top-20)
  note(('Nhiệt độ minh họa · không phép đo','Illustrative temperature · not measured'))

 def stage_cards(labels,colors=None):
  nonlocal b
  colors=colors or [WATER,SEED,HEAT]
  for j,value in enumerate(labels):
   yy=top+j*190
   b+=rect(x0,yy,span,160,PANEL,20)+text(cx,yy+55,value,32,colors[j%len(colors)])
   large_definition=p and en and index==4
   bar=rect(x0+15,yy+(85 if large_definition else 126),span-30,70 if large_definition else 24,colors[j%len(colors)],8)
   b+=group(bar,f'stage-{j}');anim(f'stage-{j}',{'scaleX':.04},{'scaleX':1},0,1,'Reading emphasis for the three definitions, not an experimental time or temperature trace' if large_definition else 'Trace this causal stage while its mechanism is narrated',origin='0% 50%')

 family=''
 if index in (0,1,11,12,13,15,23,29,31):
  family={0:'bottle-contact-hook',1:'freezer-to-worktop',11:'disturbed-bottle',12:'seeded-interface',13:'branched-front',15:'nucleation-payoff',23:'freezer-heat-transfer',29:'cold-before-contact',31:'energy-conclusion'}[index]
  bottle(mode='front' if index in (0,1,11,12,13,15) else 'solid' if index==23 else 'slush',tap=index in (0,11,29),freezer=index==23,heat=index in (23,29,31),seed=index==12)
 elif index in (2,3):
  family='liquid-below-equilibrium'
  # Broad liquid vessel next to a fixed zero boundary; no fake probe reading.
  b+=rect(x0,top+65,span*.45,470,PANEL,30)+rect(x0+15,top+125,span*.45-30,395,WATER,24)
  b+=group(path(f'M{x0+20} {top+160}Q{x0+span*.18} {top+95} {x0+span*.42} {top+160}',stroke=ICE,sw=22),'liquid-wave')
  pulse('liquid-wave','y',-15,25,3,'The liquid surface moves while the temperature position is below equilibrium')
  tx=x0+span*.75;b+=rect(tx-25,top+30,50,480,PANEL,20)+line(tx-70,top+170,tx+65,top+170,HEAT,8)
  b+=text(tx,top+135,'0°C',36,HEAT,width=200)+group(rect(tx-18,top+265,36,235,WATER,12),'cold-level')
  anim('cold-level',{'scaleY':.30},{'scaleY':1},0,1,'Cooling can move below the equilibrium line while the sample remains liquid',origin='50% 100%')
  note(('Dưới mốc cân bằng · vẫn có thể lỏng','Below equilibrium · liquid can persist'))
 elif index in (24,25,28):
  family={24:'three-bottle-initial-states',25:'particle-wall-clock-details',28:'cooling-nucleus-heat-sequence'}[index]
  labels={24:[('Chưa đủ lạnh','Not cold enough'),('Siêu lạnh, còn lỏng','Supercooled liquid'),('Đã tạo mầm','Already nucleated')],25:[('Hạt lơ lửng','Suspended particles'),('Bề mặt chai','Container surface'),('Lịch sử làm lạnh','Cooling history')],28:[('Lạnh từ trước','Already cooled'),('Mầm khởi đầu','A starting nucleus'),('Nhiệt phải thoát','Heat must escape')]}[index]
  for j in range(3):
   cell=span if p else (span-70)/3;xx=x0 if p else x0+j*(cell+35);yy=top-50+j*290 if p else top+70
   b+=rect(xx,yy,cell,275 if p else 365,PANEL,24)
   ix=xx+125 if p else xx+cell/2;iy=yy+137 if p else yy+145
   b+=text(xx+375 if p else ix,yy+105 if p else yy+300,labels[j],30,[WATER,SEED,HEAT][j],width=cell-390 if p else cell-35,anchor='start' if p else 'middle')
   name=f'causal-icon-{j}'
   icon_start=len(b)
   if index==24:
    b+=rect(ix-48,iy-65,96,125,'none',15,MUTED,5)+group(rect(ix-40,iy-25,80,77,WATER,9),name)
    if j==2:b+=snow(ix,iy+12,42)
    pulse(name,'y',-8,8,2,'The conceptual vessel retains liquid unless a crystal is already present; no guaranteed initial temperature is shown')
   elif index==25 and j==0:
    b+=group(circle(ix-25,iy,28,SEED)+circle(ix+35,iy+20,13,SEED),name)
    pulse(name,'y',-27,27,2,'Magnified suspended particles differ from dissolved molecular species')
   elif index==25 and j==1:
    b+=path(f'M{ix-65} {iy-55}L{ix-65} {iy+60}L{ix-5} {iy+60}L{ix+12} {iy+15}L{ix+30} {iy+60}L{ix+65} {iy+60}',stroke=MUTED,sw=10)
    b+=group(snow(ix+12,iy+10,36),name);anim(name,{'scale':.1},{'scale':1.3},0,1,'An illustrative effective surface site helps an ordered cluster grow; not every defect has equal efficacy')
   elif index==25:
    b+=circle(ix,iy,65,'none',MUTED,6)
    b+=f'<g transform="translate({ix} {iy})">'+group(line(0,0,0,-48,HEAT,8)+rect(-60,-60,120,120,'none'),name)+'</g>'
    anim(name,{'rotation':0},{'rotation':280},0,1,'Cooling history matters; this unnumbered clock is not a universal freezer timer')
   elif j==0:
    b+=rect(ix-45,iy-60,90,120,'none',15,MUTED,5)+group(rect(ix-35,iy-30,70,80,WATER,10),name)
    anim(name,{'opacity':.2},{'opacity':1},0,1,'Prior heat removal establishes the cold liquid before the mechanical trigger')
   elif j==1:
    b+=group(snow(ix,iy,60),name);anim(name,{'scale':.15},{'scale':1.1},0,1,'A stable nucleus starts growth after the cooling stage')
   else:
    energy=arrow(ix+20,iy,ix+100,iy,HEAT,9)
    if p and en:energy+=circle(ix+55,iy,25,HEAT)
    b+=snow(ix-25,iy,40)+group(energy,name)
    anim(name,{'x':-45 if p else -30},{'x':0 if p else 55},0,1,'Further net freezing requires released latent heat to leave')
   b=b[:icon_start]+f'<g transform="translate({ix} {iy}) scale(2.1) translate({-ix} {-iy})">'+b[icon_start:]+'</g>'
  if index==28:note(('Làm lạnh → tạo mầm → giới hạn bởi nhiệt','Cooling → nucleation → heat limits'))
 elif index in (4,14,30):
  family={4:'mpemba-distinction',14:'cooling-versus-trigger',24:'three-initial-states',25:'bottle-variables',28:'causal-chain',30:'thermodynamics-versus-kinetics'}[index]
  values={4:[('Tạo mầm: bắt đầu kết tinh','Nucleation: crystal growth starts'),('Mpemba: làm nguội có điều kiện','Mpemba: conditional cooling'),('Mpemba ngược: làm nóng','Inverse Mpemba: heating')],14:[('1 · Nước đã được làm lạnh','1 · Water was already cooled'),('2 · Có khởi đầu kết tinh','2 · Crystal growth can start'),('Gõ không thay việc làm lạnh','A tap cannot replace cooling')],24:[('Chưa đủ lạnh: không siêu lạnh','Not cold enough: not supercooled'),('Lạnh, chưa tạo mầm: còn lỏng','Cold, not nucleated: still liquid'),('Tạo mầm sớm: băng đã xuất hiện','Early nucleation: ice already forms')],25:[('Hạt trong nước','Particles in the water'),('Bề mặt của chai','Container surfaces'),('Lịch sử làm lạnh','Cooling history')],28:[('Làm lạnh → trạng thái siêu lạnh','Cooling → supercooled liquid'),('Tạo mầm → tinh thể lớn lên','Nucleation → crystal growth'),('Nhiệt tỏa ra → giới hạn đông','Released heat → growth limit')],30:[('Trạng thái nào thuận lợi?','Which phase is favorable?'),('Mầm bền đã hình thành chưa?','Has a stable nucleus formed?'),('Nhiệt có đường thoát không?','Can the released heat escape?')]}[index]
  stage_cards(values)
  if index==4:note(('Không phải cùng một tên gọi','These are different phenomena'))
 elif index==5:
  family='metastable-state-path'
  y=mid;b+=line(x0, y,x1,y,HEAT,9)+text(cx,y-40,('Mốc cân bằng','Equilibrium boundary'),32,HEAT)
  b+=rect(x0, y+65,span,200,PANEL,24)+text(cx,y+130,('Vùng có thể siêu lạnh','Possible supercooling'),32,WATER)
  b+=group(circle(x0+55,y+210,50,WATER),'metastable-path')
  anim('metastable-path',{'x':0},{'x':span-110},0,1,'The liquid state persists below equilibrium until nucleation; not a measured cooling curve')
  note(('Trạng thái tạm bền, không cân bằng bền','Metastable, not stable equilibrium'))
 elif index in (6,8):
  family='liquid-molecular-motion' if index==6 else 'sequential-crystal-growth';particles('liquid' if index==6 else 'crystal')
 elif index==7:
  family='nucleus-survival'
  for j,(label0,col) in enumerate([(('Cụm nhỏ: có thể tan','Small cluster: can dissolve'),WATER),(('Mầm bền: có thể lớn','Stable nucleus: can grow'),SEED)]):
   yy=top+120+j*300;b+=text(cx,yy-110,label0,30,col)
   cluster=''.join(circle(cx+(k%3-1)*50,yy+(k//3-1)*50,22,col) for k in range(9))
   b+=group(cluster,f'cluster-{j}')
   anim(f'cluster-{j}',{'scale':.9 if j==0 else .25,'opacity':1 if j==0 else .4},{'scale':.15 if j==0 else 1.2,'opacity':.15 if j==0 else 1},0,1,'Contrast shrinking transient embryo with a stable growing nucleus; no measured critical size')
  note(('Cụm minh họa · không kích thước tới hạn đo được','Illustrative clusters · no measured critical size'))
 elif index in (9,10):
  family='surface-assisted-nucleation' if index==9 else 'particle-versus-solute'
  b+=rect(x0,top,span,bot-top,PANEL,22)
  if index==9:
   b+=path(f'M{x0+35} {top+35}L{x0+35} {bot-50}L{cx-20} {bot-50}L{cx+25} {bot-115}L{cx+70} {bot-50}L{x1-35} {bot-50}',stroke=MUTED,sw=18)
   b+=circle(cx+25,bot-130,22,SEED)+f'<defs><clipPath id="surface-liquid">{rect(x0+35,top+20,span-70,bot-top-70,WHITE)}</clipPath></defs><g clip-path="url(#surface-liquid)">'+group(snow(cx+25,bot-175,100)+circle(cx+25,bot-175,95,ICE),'surface-cluster')+'</g>'
   anim('surface-cluster',{'scale':.1},{'scale':2.2},0,1,'An illustrative effective surface site can aid formation of a growing crystal; not every scratch is guaranteed to do so')
  else:
   b+=group(circle(cx,top+160,65,SEED),'suspended-particle')
   pulse('suspended-particle','y',-30,30,2,'A large suspended particle differs from individual dissolved species')
   for j in range(6):
    b+=group(circle(x0+60+j*(span-120)/5,top+420,15,HEAT),f'solute-{j}')
    pulse(f'solute-{j}','y',-40,40,2,'Individual dissolved species are not automatically effective nucleating particles')
  note(('Bề mặt / hạt: vai trò tùy điều kiện','Surface / particles: effects depend on conditions') if index==9 else ('Không phải mọi tạp chất đều là mầm băng','Not every impurity is an ice nucleus'))
 elif index in (16,19):
  family='latent-heat-temperature-rise';thermometer(True)
 elif index in (17,26):
  family='slush-cross-section' if index==17 else 'light-scattering'
  b+=rect(x0,top,span,bot-top,PANEL,28)
  liquid=rect(x0+25,top+25,span-50,bot-top-50,WATER,22)
  b+=liquid
  for j in range(4):
   for k in range(4):
    xx=x0+85+k*(span-160)/3;yy=top+80+j*(bot-top-150)/3
    crystal=snow(xx,yy,(95 if p else 110) if index==17 and (en or p) else (65 if p else 85))
    if p and en and index==17:
     crystal+=path('M'+'L'.join(f'{xx+35*math.cos(a*math.pi/3)} {yy+35*math.sin(a*math.pi/3)}' for a in range(6))+'Z',ICE,'none')
    b+=group(crystal,f'slush-crystal-{j}-{k}')
    anim(f'slush-crystal-{j}-{k}',{'scale':.4},{'scale':1.3},0,1,'Dispersed ice crystals remain separated by liquid; not a literal volumetric ice measurement')
  if index==26:
   ray=arrow(x0+15,mid,cx,mid,HEAT,12)+arrow(cx,mid,x1-15,top+35,HEAT,12)+arrow(cx,mid,x1-15,bot-35,HEAT,12)
   b+=group(ray,'scattered-light');pulse('scattered-light','opacity',.2,1,2,'A conceptual light path changes direction at distributed crystals; opacity is not an ice-fraction measurement')
  note(('Băng xen nước lỏng · phóng đại minh họa','Ice mixed with liquid · conceptual magnification'))
 elif index==18:
  family='melting-freezing-energy-directions'
  for j,value in enumerate([('Tan băng: nhận nhiệt','Melting: absorbs heat'),('Đông đặc: tỏa nhiệt','Freezing: releases heat')]):
   yy=top+90+j*285;b+=rect(x0,yy-25,span,170,PANEL,20)+text(cx,yy-55,value,32,HEAT)
   b+=circle(cx,yy+60,58,WATER)+group(snow(cx,yy+60,60),f'phase-ice-{j}')
   anim(f'phase-ice-{j}',{'opacity':1 if j==0 else .05},{'opacity':.05 if j==0 else 1},0,1,'Ice melts with energy input and forms while releasing energy; pale ice and blue liquid remain distinct')
   startx=x0+55 if j==0 else cx+85;endx=cx-85 if j==0 else x1-55
   b+=arrow(startx,yy+60,endx,yy+60,HEAT,10)
   b+=group(circle(startx,yy+60,25,HEAT),f'phase-energy-{j}')
   anim(f'phase-energy-{j}',{'x':0},{'x':endx-startx},0,1,'Heat enters the central ice during melting, and leaves the freezing mixture during solidification')
  note(('Chiều mũi tên: trao đổi năng lượng','Arrow direction: energy transfer'))
 elif index==20:
  family='equilibrium-growth-limit'
  b+=rect(x0,top+60,span,400,PANEL,25)
  ice=rect(x0+20,top+80,span*.36,360,ICE,18);b+=group(ice,'growth-limit')
  anim('growth-limit',{'scaleX':.20},{'scaleX':1},0,.55,'Net freezing progresses only until the latent-heat warming limit is reached',origin='0% 50%')
  b+=group(rect(x0+span*.4,top+80,span*.56-20,360,WATER,18),'coexisting-water')
  pulse('coexisting-water','opacity',.55,1,2,'Liquid remains at coexistence; its existence is distinct from continued net crystal growth')
  b+=text(cx,top+530,('Gần 0°C · băng + nước','Near 0°C · ice + water'),36,HEAT)
  note(('Đông tiếp cần lấy nhiệt đi','Further freezing needs heat removal'))
 elif index==21:
  family='calculated-energy-comparison'
  values=[('Làm ấm từ −5 lên 0°C','Warm from −5 to 0°C'),('Đông đặc toàn bộ 1 kg','Freeze the entire 1 kg')]
  for j in range(2):
   yy=top+95+j*270;b+=text(cx,yy-30,values[j],30,HEAT)+rect(x0,yy+20,span,100,PANEL,15)
   width=span*(21/333 if j==0 else 1);b+=group(rect(x0,yy+20,width,100,HEAT if j==0 else ICE,15),f'energy-budget-{j}')
   anim(f'energy-budget-{j}',{'scaleX':.05},{'scaleX':1},0,1,'Compare calculated energies on the same linear scale; not an experimental readout',origin='0% 50%')
   b+=text(cx,yy+175,'≈21 kJ' if j==0 else '≈333 kJ',42,HEAT if j==0 else ICE)
  note(('1 kg · mô hình bỏ qua chai và môi trường','1 kg · ignores container and surroundings'))
 elif index==22:
  family='calculated-mass-fraction'
  cols=10 if p else 20;rows=100//cols;size=min((span-(cols-1)*5)/cols,(bot-top-150-(rows-1)*5)/rows)
  if p and en:size=(span-(cols-1)*5)/cols*.86
  yy=top-60 if p and en else top+20;left=cx-(cols*(size+5)-5)/2
  for j in range(rows):
   for k in range(cols):
    n=j*cols+k;tile=rect(left+k*(size+5),yy+j*(size+5),size,size,ICE if n<6 else WATER,5)
    b+=group(tile,f'mass-{n}')
    if n<6:
     if en or p:anim(f'mass-{n}',{'scaleY':.01},{'scaleY':1},0,1,'Build the six numerator units of the calculated mass fraction throughout the explanation; this is not a spatial bottle scan',origin='50% 100%')
     else:anim(f'mass-{n}',{'opacity':.1},{'opacity':1},n*.06,.65+n*.06,'Approximately six of a hundred MASS units freeze in the idealized -5 C example; this is not a spatial bottle scan')
  b+=group(rect(left-3,yy-3,6*(size+5)-2,size+6,'none',8,HEAT,26 if en or p else 12),'six-mass-units')
  anim('six-mass-units',{'scaleX':.08},{'scaleX':1},0,1,'Count the six highlighted mass units behind the approximate heat-balance estimate; not a spatial ice scan',origin='0% 50%')
  # A calculation reveal spans the full diagram without changing the denominator.
  calc=text(cx,1050 if p and en else bot-30,'f ≈ cΔT / L ≈ 0.063',38,HEAT)
  b+=group(calc,'fraction-equation');anim('fraction-equation',{'opacity':.15},{'opacity':1},0,1,'Reveal the idealized heat-balance estimate, not a measured bottle percentage')
  note(('Tỉ phần khối lượng · ước tính, không phép đo','Mass fraction · estimate, not measurement'))
  if p and en:
   qualifier=rect(x0,1090,span,150,PANEL,18)+text(cx,1155,'MODEL ESTIMATE',40,HEAT)+text(cx,1215,'NOT MEASURED',40,WHITE)
   b+='<defs><clipPath id="estimate-limit">'+rect(x0,1090,span,150,WHITE).replace('<rect ','<rect class="estimate-limit-reveal" ')+'</clipPath></defs><g clip-path="url(#estimate-limit)">'+qualifier+'</g>'
   anim('estimate-limit-reveal',{'scaleX':0},{'scaleX':1},.65,.98,'Reveal the explicit model-versus-measurement qualification while the final sentence states that limit',origin='0% 50%')
 elif index==27:
  family='front-speed-versus-solidification'
  for j,value in enumerate([('Mặt trước tinh thể','Crystal front'),('Đông cứng toàn bộ','Completely solid')]):
   yy=top+80+j*280;b+=text(cx,yy-30,value,32,ICE if j==0 else HEAT)
   b+=rect(x0,yy,span,120,PANEL,18)
   b+=group(rect(x0,yy,span,120,ICE if j==0 else HEAT,18),f'progress-{j}')
   anim(f'progress-{j}',{'scaleX':.03},{'scaleX':1 if j==0 else .37},0,1,'Contrast traversing crystal front with incomplete bulk solidification; fractions are conceptual, not measured times',origin='0% 50%')
  note(('Trình tự minh họa · không thang thời gian đo','Conceptual sequence · not a measured time scale'))
 else:raise ValueError(index)
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{b}</svg>',motions,family

def make_plan(project,indices,gsap=None):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 (project/'resources').mkdir(exist_ok=True)
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
  if local==0 and duration>3000:
   n=max(1,math.ceil((duration-2400)/10500));bounds=[0,2400/duration]+[2400/duration+(1-2400/duration)*j/n for j in range(1,n+1)]
  else:
   n=max(1,math.ceil(duration/10500));bounds=[j/n for j in range(n+1)]
  svg,motions,family=artwork(index,fmt,summary['language']);beat=[]
  for v,(a,z) in enumerate(zip(bounds,bounds[1:])):
   sid=f'supercool-{index:02d}-{v}';rel=f'resources/{sid}.svg'
   # All shots coexist in one DOM. A hidden shot's animated clip must never
   # become another shot's mask through a document-global duplicate SVG ID.
   scoped=svg
   for ident in re.findall(r'\bid="([^"]+)"',svg):
    scoped=scoped.replace(f'id="{ident}"',f'id="{sid}-{ident}"').replace(f'url(#{ident})',f'url(#{sid}-{ident})')
   (project/rel).write_text(scoped)
   shot={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 and v==len(bounds)-2 else 'b-roll' if index in (4,9,10,21,22,25,26) else 'payoff' if index in (15,28,29,31) else 'action',
    'subject':HEAD[index][1],'action':PURPOSE[index],'motivation':PURPOSE[index],'new_information':PURPOSE[index],
    'visual_family':family,'weight':z-a,'set':family,'light':'day','emotion':'curious','pose':'rest','framing':'insert','palette':'supercooling',
    'svg_asset':rel,'provenance':'Original native plastic-bottle cutaway, freezer, worktop, molecular and energy models authored for this episode. No competitor footage, laboratory measurements or copied textbook figures.',
    'lighting':{'source':'ambient','side':'left','color':'#e3faf5','intensity':.02,'reason':'Diffuse cool laboratory light separates water and pale crystals; orange carries heat, never a fictitious thermal-camera readout.'},
    'camera':{'view':'front','axis':'neutral','reason':'Original object inserts and orthographic explanatory models. Native portrait staging keeps the vessel, contact and heat path within the action field.'},
    'acting':{'intent':PURPOSE[index],'eyeline':'Object demonstration: follow the contact, crystal front or heat arrow; no character dialogue.',
     'continuity':'Teal water, pale ice, violet nucleation and orange heat stay consistent. The original cap, worktop and freezer identify the same illustrative bottle.',
     'object_action':PURPOSE[index]},'motion':slice_motion(motions,a,z),
    'transition':'dissolve' if index==31 and v==0 and local>0 else 'cut',
    'transition_reason':'Move from the bottle to the model of what remains inside, or return to the resolved original object' if index==31 else 'Reveal the next causal step, comparison or evidence limit without restarting motion within a beat.'}
   if shot['transition']!='cut':shot['transition_ms']=300
   if duration*(z-a)>7000:shot['hold_reason']='Continue the same narrated physical process or calculation without restarting it merely to manufacture a cut.'
   beat.append(shot)
  shots.append(beat)
 families={s['set'] for beat in shots for s in beat}
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f+' original supercooling scene','continuity':'Fixed original bottle/cap/worktop; cyan liquid, pale ice, purple nucleus, orange heat.',
  'layers':['Original freezer/worktop or orthographic explanatory field','Bottle interior with clipped liquid/crystals or separate energy/state model','Mechanism labels and explicit conceptual/calculated qualifiers; narration captions separately below']} for f in families},
  'palettes':{'supercooling':{'wall':BG,'floor':PANEL,'sky':'#244a50','trim':HEAT,'meaning':'Cyan liquid, pale ice, violet effective nucleus and orange energy. Color is semantic, not a measured thermal image.'}},
  'claims':[{'id':cid,'text':value,'source':summary['sources'][source]} for cid,i,source,value in CLAIMS if i in indices],
  'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Liquid can persist below equilibrium, yet a disturbance can start rapid crystallization; cloudiness is not complete solidification.',
  'mechanism':'Metastable liquid needs effective nucleation; crystal growth releases latent heat, warming the remaining liquid and limiting growth without continued heat removal.',
  'payoff':summary['retention']['resolution'],'limits':'Original illustration, not a performed experiment, measured temperature trace, critical-size result or universal freezer recipe. Inverse Mpemba is a distinct heating effect.',
  'beats':[{'purpose':PURPOSE[i],'visual_evidence':HEAD[i][1]+' shown by the original object process or explicitly bounded model','cause_from':[] if local==0 else [local-1],
   'claim_ids':[cid for cid,idx,source,value in CLAIMS if idx==i]} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':WATER,'listener_color':SEED},
  'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
 compose(project/'summary.json',project,project/'input-plan.json',gsap)
 print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),'shots',flush=True)

def build(root,gsap=None):
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(32)),gsap)
  initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(RANGES,1):
   cut=f'shorts/part-{part:02d}';project=root/lang/cut/'project'
   summary=json.loads((ROOT/f'scripts/trending/examples/supercooling/short-{part}-{lang}.json').read_text())
   assemble([(master,i) for i in range(a,b)],summary,project)
   timing=finish_narration(project,json.loads((project/'timeline.json').read_text()),summary['retention']['tail_ms'])
   if timing['durationMs']>180000:raise ValueError(f'Portrait chapter too long: {lang} {part} {timing["durationMs"]}; revise chapter coverage explicitly')
   (project/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',project/'voice.json')
   check_excerpt(master,project,{'start_beat':a,'end_beat':b});make_plan(project,list(range(a,b)),gsap)
   initial.append({'language':lang,'edition':cut,'narration_sha256':digest(project/'voiceover.wav')})
 target=root/'production-plan.json'
 if target.exists():assert json.loads(target.read_text())['editions']==initial,'Picture revision changed narration'
 else:target.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=ROOT/'outputs/supercooling');ap.add_argument('--gsap',type=Path)
 a=ap.parse_args();build(a.root.resolve(),a.gsap)
