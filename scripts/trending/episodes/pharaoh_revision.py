#!/usr/bin/env python3
"""Replace the rejected slideshow with original native layered visual storytelling."""
import argparse,importlib.util,json,math,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import Stage,rect,circle,ellipse,path,poly,label,group,person
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('pharaoh_author',ROOT/'scripts/trending/examples/pharaoh-revision/author.py');author=importlib.util.module_from_spec(spec);spec.loader.exec_module(author)
RANGES=author.RANGES
INK='#273b44';PAPER='#eadcb9';GOLD='#d4ad64';TEAL='#78b8ad';PURPLE='#b7a1cf';SKIN='#c99574'
SPACES=['street','desert','chamber','clinic','press','clinic','airway','archive','registry','registry','registry','archive','archive','street','museum','archive','home','airway','airway','home','airway','lab','archive','museum','lab','archive']
CHANGES=[('Folded newspaper hides its claim','The paper opens under the reader’s gaze'),('Sand covers the entrance','A supported brush exposes the edge of a stone threshold'),('Light stops at a dark gap','A handheld lamp illuminates the steps inside'),('An occupied historical setting is gone','An empty bed and a closed dated record mark the reported death'),('A blank sheet enters the press','The roller releases a sensational printed headline'),('A bite mark is visible','A magnified skin inset reveals the reported infection site'),('A local infection is marked','A conceptual route reaches blood and lungs, not a fungal diagnosis'),('Only selected names are visible','The archivist opens the full register and the living reappear'),('A filing drawer is closed','Forty-four documented records are laid out'),('One documented cohort is mixed','Two trays separate the potential exposure/comparison membership'),('The axis and denominators are established','Both fixed mean-age bars are revealed on the same scale'),('A record rack looks complete','Eight empty slots and the unrepresented workforce become visible'),('The researcher inspects a limited dossier','The analysis note reports non-detection with a visible limits note'),('One headline hides the everyday living','The sheet moves aside, revealing the people it left out'),('Two historical events are adjacent','An attempted cause link remains visibly broken'),('The historical record remains open','An evidence note closes the early-death claim while a new hazard question opens'),('An ordinary room is still','Airflow carries illustrative spores through window light'),('Air enters a profile outline','Conceptual particles follow a breath toward the airway'),('Particles approach the airway boundary','A protective cell intercepts particles; most people do not become ill'),('A vulnerable person sits in an ordinary room','A weaker defense inset makes vulnerability explicit, without certainty of illness'),('A severe invasive infection begins in a lung model','A conceptual growth path reaches a separate organ'),('The case-evidence bench is empty','Sample, microscope and history are brought together for a case investigation'),('A historical record has no fungal test','A magnifier exposes the missing case confirmation'),('An ancient object and a present-day sample coexist','An age bracket stops at the sample’s unknown date'),('Two questions could be conflated','The population finding and unconfirmed clinical attribution remain separate'),('A headline obscures part of the archive','The headline folds down and the complete record is left open')]

def file_card(x,y,w,h,title='',c=PAPER):
 b=rect(x,y,w,h,c,8)+rect(x+w*.08,y+h*.15,w*.84,h*.045,'#6b736a',3)
 for i in range(3):b+=rect(x+w*.08,y+h*(.31+i*.15),w*(.7-i*.08),h*.035,'#8f927a',2)
 if title:b+=label(x+w/2,y+h*.27,title,32,INK,width=w*.88)
 return b

def lamp(x,y,s=1):
 body=path('M-25 -48Q-25 -105 25 -48',stroke=GOLD,sw=9)+rect(-34,-48,68,96,'#3d3630',9,GOLD,8)+rect(-20,-33,40,60,'#ffdc84',7)+rect(-45,48,90,12,GOLD,4)
 return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'

def drawing(i,fmt,lang,variant=0):
 en=lang=='en';s=Stage(fmt,SPACES[i],author.HEAD[i][int(en)],lang);w,h,p,x,y=s.w,s.h,s.p,s.x,s.y
 def txt(xx,yy,a,size=31,col=INK,width=None):return label(xx,yy,a[int(en)] if isinstance(a,tuple) else a,size,col,width=width or w*(.56 if p else .76))
 def g(body,name):s.action+=group(body,name)
 def mv(n,a,z,start=0,end=1,why=None,origin='50% 50%',pivot=None):s.move(n,a,z,start,end,why,origin,pivot=pivot)
 def particles(prefix,xx,yy,dx,dy,n=6,r=13):
  for k in range(n):
   g(circle(xx+(k%3)*44,yy+(k//3)*60,r,PURPLE),prefix+str(k));mv(prefix+str(k),{'x':0,'y':0,'opacity':.9},{'x':dx,'y':dy,'opacity':.9},start=k*.035,end=.74+k*.035)
 def body_lungs(xx,yy,scale=1,color=TEAL):
  z=path('M0 -160V-95L-80 -30M0 -95L80 -30',stroke='#c0d1c8',sw=20)
  z+=path('M-55 -95C-160 -80 -165 120 -60 120Q-15 120 -20 25Z',color,'#b5cec8',5)+path('M55 -95C160 -80 165 120 60 120Q15 120 20 25Z',color,'#b5cec8',5)
  return f'<g transform="translate({xx} {yy}) scale({scale})">{z}</g>'
 if i==0:
  s.action+=person(x,y+200,1.2,color='#42616b',woman=True)
  news=file_card(x-w*.28,y-120,w*.56,290,'?');s.action+=news;g(rect(x,y-118,w*.278,285,'#c6b994',4),'headline-open');mv('headline-open',{'scaleX':1},{'scaleX':.02},end=.96,origin='0% 50%')
  s.action+=ellipse(x-w*.26,y+30,25,42,SKIN)+ellipse(x+w*.26,y+30,25,42,SKIN)
 elif i==1:
  s.action+=person(w*.35,y+140,1.0,color='#d9d2ae',right_hand=(100,-140))
  g(rect(w*.4,y+55,w*.35,110,'#c09a64',8),'covering-sand');mv('covering-sand',{'x':0},{'x':w*.17,'y':95},start=.25)
  gx=w*.35+100;gy=y
  brush=path(f'M{gx-30} {gy-85}L{gx+62} {gy+180}',stroke='#815d3b',sw=22)+rect(gx+35,gy+165,85,28,'#e1c99a',4)
  g(brush,'brush');mv('brush',{'rotation':-7},{'rotation':7},end=.95,pivot=[gx,gy]);s.action+=circle(gx,gy,17,SKIN)
  s.action+=txt(x,h*.31,('Tháng 11 · 1922','November · 1922'),36,'#344748')
 elif i==2:
  # Light enters a stationary opening; the opening action is never replayed.
  s.action+=rect(w*.34,h*.28,w*.32,h*.44,'#0c1b25',5)
  for k in range(5):s.action+=rect(w*(.37-k*.009),h*(.58+k*.025),w*(.26+k*.018),19,'#a58b60',3)
  beam=poly([(w*.18,h*.48),(w*.69,h*.30),(w*.72,h*.73)],'#e0b560');g(beam,'torch-beam');mv('torch-beam',{'opacity':.03},{'opacity':.32},end=.9)
  hand=path(f'M0 {h*.70}L{w*.19-45} {h*.49}',stroke='#bd916f',sw=70)+lamp(w*.19,h*.49,1.4)+circle(w*.19-40,h*.49,24,SKIN);g(hand,'held-lantern');mv('held-lantern',{'x':-w*.07},{'x':w*.06},end=.88)
 elif i==3:
  # Original generic room, explicitly not a portrait of the historical patient.
  s.action+=rect(w*.18,y+35,w*.64,160,'#e4dfc4',18)+rect(w*.13,y+145,w*.73,55,'#69543f',8)+rect(w*.17,y-10,w*.14,80,'#eae6d2',20)
  s.action+=path(f'M{w*.18} {y+195}v70M{w*.81} {y+195}v70',stroke='#5b5140',sw=17)
  g(file_card(w*.36,y-155,w*.29,240,'1923'),'closed-case');mv('closed-case',{'y':-90,'opacity':.05},{'y':0,'opacity':1},end=.9)
  s.action+=txt(x,h*.34,('Carnarvon · qua đời','Carnarvon · died'),34,'#34423f')
 elif i==4:
  for k in (0,1):s.action+=circle(w*(.25+k*.5),y,80,'#1b2f36')+circle(w*(.25+k*.5),y,45,'#8c9b8c')
  g(rect(w*.2,y-115,w*.6,35,'#ead4a4',10),'press-bar');mv('press-bar',{'y':0},{'y':105},end=.27)
  news=file_card(w*.28,y-105,w*.44,300,('LỜI NGUYỀN' if not en else 'THE CURSE'));g(news,'printed-sheet');mv('printed-sheet',{'y':-120,'opacity':.05},{'y':100,'opacity':1},start=.25)
  s.action+=path(f'M{w*.16} {y+90}H{w*.84}',stroke='#26383f',sw=25)
 elif i==5:
  s.action+=path(f'M{w*.13} {y+100}Q{w*.42} {y+20} {w*.72} {y+85}',stroke=SKIN,sw=130)+ellipse(w*.75,y+78,w*.11,80,SKIN)
  s.action+=circle(x,y+45,30,'#ab5b51')+circle(x,y+45,9,'#793f3d')
  glass=circle(x,y,150,'#e3e0b9')+circle(x,y,126,SKIN)+circle(x,y,55,'#af5f54')+circle(x,y,20,'#7e4545')+path(f'M{x+106} {y+106}L{x+218} {y+218}',stroke='#364e50',sw=30)
  g(glass,'bite-magnifier');mv('bite-magnifier',{'x':w*.27,'y':-80,'opacity':.1},{'x':0,'y':0,'opacity':1},end=.86)
 elif i==6:
  s.action+=body_lungs(x+w*.08,y+55,1.4,color='#aa706b')
  vessel=path(f'M{w*.12} {y-130}Q{w*.38} {y-220} {x} {y-40}',stroke='#9c5c59',sw=55);s.action+=vessel
  for k in range(5):g(circle(w*.16+k*32,y-128,13,'#d49d84'),'blood'+str(k));mv('blood'+str(k),{'x':0,'y':0},{'x':w*.30,'y':95},start=k*.08,end=.65+k*.08)
  s.overlay+=txt(x,1200 if p else h*.76,('Bệnh sử được thuật lại · không xác nhận nấm','Reported history · fungus not confirmed'),28,'#d1ddd0')
 elif i==7:
  book=rect(w*.13,y-190,w*.37,365,PAPER,7)+rect(w*.50,y-190,w*.37,365,'#d6c8a1',7)+path(f'M{x} {y-190}V{y+175}',stroke='#6e6656',sw=6)
  for k in range(6):book+=rect(w*.18,y-125+k*42,w*.26,12,'#7f8a78',3)
  s.action+=book
  flap=rect(w*.51,y-183,w*.35,350,'#b29b70',6);g(flap,'register-cover');mv('register-cover',{'scaleX':1},{'scaleX':.03},origin='0% 50%',end=.83)
  for k in range(4):
   g(file_card(w*.54,y-155+k*75,w*.27,60,c='#b3c5af'),'full-record'+str(k));mv('full-record'+str(k),{'x':45,'opacity':.05},{'x':0,'opacity':1},start=.20+k*.10,end=.65+k*.10)
 elif i==8:
  s.action+=rect(w*.13,y-255,w*.74,500,'#2a454b',12)+rect(w*.11,y+240,w*.78,40,'#8c795b',4)
  cols=8;dx=w*.075;dy=68 if p else 64
  for k in range(44):
   xx=w*.24+(k%cols)*dx;yy=y-210+(k//cols)*dy
   token=circle(xx,yy,13,GOLD if k<25 else TEAL)+rect(xx-11,yy+17,22,29,GOLD if k<25 else TEAL,5)
   g(token,'document'+str(k//4)) if k%4==0 else None
   if k%4:s.action+=group(token,'document'+str(k//4))
  for k in range(11):mv('document'+str(k),{'x':-40,'opacity':.05},{'x':0,'opacity':1},start=.03*k,end=.57+.03*k)
  s.overlay+=txt(x,1200 if p else h*.78,('44 người phương Tây · không phải toàn bộ đoàn','44 Westerners · not the entire workforce'),30,'#ebdfc4')
 elif i==9:
  for j,(n,col,title) in enumerate([(25,GOLD,('Có khả năng phơi nhiễm','Potential exposure')),(19,TEAL,('Nhóm so sánh','Comparison pool'))]):
   yy=y-200+j*250;body=rect(w*.15,yy,w*.70,205,'#213d45',14)+txt(x,yy+47,title,28,col)
   for k in range(n):body+=circle(w*.25+(k%9)*w*.065,yy+90+(k//9)*34,11,col)
   body+=txt(w*.78,yy+150,str(n),40,col,width=100);g(body,'cohort-tray'+str(j));mv('cohort-tray'+str(j),{'x':(-1 if j==0 else 1)*w*.12},{'x':0},end=.95)
 elif i==10:
  xx=w*(.24 if p else .23);ww=w*(.40 if p else .61);yy=y-(340 if p else 280);s.action+=rect(w*.15,yy,w*.76,570,PAPER,12)
  for tick in (0,50,100):
   tx=xx+ww*tick/100;s.action+=path(f'M{tx} {yy+50}V{yy+(400 if p else 430)}',stroke='#b9b392',sw=2)+txt(tx,yy+(440 if p else 475),str(tick),32,INK,width=100)
  for j,(v,n,col) in enumerate([(70,25,GOLD),(75,11,TEAL)]):
   by=yy+95+j*190;s.action+=txt(x,by-35,('Phơi nhiễm' if j==0 else 'So sánh')+f' · n={n}' if not en else ('Exposed' if j==0 else 'Comparison')+f' · n={n}',29,INK)
   g(rect(xx,by,ww*v/100,75,col,7),'mean-age'+str(j));mv('mean-age'+str(j),{'scaleX':.01},{'scaleX':1},end=.87,origin='0% 50%');s.action+=txt(xx+ww*v/100,by+125,str(v),35,INK,width=130)
 elif i==11:
  for k in range(19):
   xx=w*.22+(k%7)*w*.086;yy=y-200+(k//7)*110;missing=k>=11
   s.action+=rect(xx,yy,w*.069,85,'#2e4345' if missing else '#c2c9ac',6, '#c99078' if missing else '#6f8c7c',3)
   if missing:g(txt(xx+w*.034,yy+60,'?',40,'#e8b39a',width=75),'missing'+str(k));mv('missing'+str(k),{'opacity':.05},{'opacity':1},start=(k-11)*.06,end=.55+(k-11)*.06)
  s.action+=txt(x,y+130,('8 ngày mất chưa biết','8 death dates unknown'),32,'#f0d2b1')
  g(path(f'M{w*.19} {y+250}H{w*.81}',stroke='#c9a170',sw=14),'sample-bound');mv('sample-bound',{'scaleX':.02},{'scaleX':1},start=.25,origin='0% 50%')
 elif i==12:
  s.action+=person(w*.28,y+170,1.03,color='#4f7775',woman=True,right_hand=(200,-165))
  s.action+=rect(w*(.34 if p else .39),y-150,w*(.42 if p else .48),330,PAPER,8)+txt(w*(.55 if p else .63),y-55,('Không phát hiện','No detected'),36,INK,width=w*(.36 if p else .43))+txt(w*(.55 if p else .63),y+5,('liên hệ rõ','association'),36,INK,width=w*(.36 if p else .43))
  g(rect(w*(.36 if p else .44),y+70,w*(.38),70,'#d1b98a',8)+txt(w*(.55 if p else .63),y+115,('Mẫu nhỏ · giới hạn','Small sample · limits'),30,INK,width=w*.35),'limits-slip');mv('limits-slip',{'x':30},{'x':0},start=.2)
 elif i==13:
  s.action+=person(w*.34,y+180,.9,color='#427d7d')+person(w*.68,y+180,1.0,color='#b07858',woman=True)
  g(file_card(w*.2,y-200,w*.6,360,''), 'selected-page');mv('selected-page',{'x':0},{'x':w*.75},start=.13,end=.94)
 elif i==14:
  left=rect(w*.13,y-230,w*.30,410,'#8a704c',9)+rect(w*.21,y-160,w*.15,330,'#182c38',6)
  right=file_card(w*.58,y-230,w*.30,410,'1923');s.action+=left+right
  chain=path(f'M{w*.43} {y-25}H{w*.47}M{w*.53} {y-25}H{w*.58}',stroke='#b4b1a3',sw=15)+txt(x,y+5,'?',64,'#e7c789',width=100);g(chain,'cause-gap');mv('cause-gap',{'opacity':.05},{'opacity':1},end=.9)
 elif i==15:
  s.action+=file_card(w*.15,y-240,w*.70,430)
  stamp=rect(w*.23,y-95,w*.54,150,'#52766c',12)+txt(x,y-25,('KHÔNG ỦNG HỘ','NOT SUPPORTED'),32,'#f2e7cd',width=w*.48)
  g(stamp,'study-result');mv('study-result',{'y':-130},{'y':0},end=.65)
  g(circle(w*(.58 if p else .68),y+(120 if p else 15),68,'#c6b187')+txt(w*(.58 if p else .68),y+(140 if p else 35),'?',55,INK,width=120),'hazard-question');mv('hazard-question',{'x':100,'y':-30},{'x':0,'y':0},start=.62)
 elif i==16:
  if variant:
   s.bg=rect(0,0,w,h,'#446d73')+poly([(0,h*.12),(w,h*.31),(w,h*.79),(0,h*.68)],'#7ea6a1')
   s.fg=path(f'M{w*.15} {h*.3}V{h*.76}M{w*.85} {h*.3}V{h*.76}',stroke='#d8c8a0',sw=24)
  s.action+=path(f'M{w*.08} {y-120}Q{x} {y-220} {w*.88} {y+50}M{w*.08} {y+20}Q{x} {y-80} {w*.88} {y+180}',stroke='#a9c7b4',sw=9)
  particles('air-spore',w*.18,y-120,w*.43,110,n=8,r=17 if not variant else 25)
  s.overlay+=txt(x,1200 if p else h*.78,('Bào tử: minh họa phóng đại','Spores: enlarged illustration'),30,'#244c51')
 elif i==17:
  # Face profile: ordinary inhalation, not a confirmed tomb exposure.
  face=path(f'M{w*.44} {y-300}Q{w*.73} {y-290} {w*.65} {y-80}L{w*.78} {y+5}L{w*.65} {y+55}Q{w*.69} {y+230} {w*.48} {y+240}V{y+310}H{w*.29}V{y+120}Q{w*.16} {y-20} {w*.30} {y-200}Z',SKIN,'#e1c2a1',6)
  s.action+=face+circle(w*.59,y-80,10,INK)+path(f'M{w*.68} {y+30}Q{w*.52} {y+15} {w*.48} {y+240}',stroke='#5b8589',sw=34)
  particles('inhale',w*.79,y-20,-w*.27,190,n=4,r=13)
 elif i==18:
  # A protective cell meets particles; this is conceptual, not a measured rate.
  g(ellipse(x+w*.15,y+30,130,110,'#c1ba90')+circle(x+w*.13,y+25,40,'#768778'),'defense-cell');mv('defense-cell',{'x':w*.15,'y':90},{'x':-w*.15,'y':-20},end=.88)
  particles('intercept',w*.20,y-80,w*.31,90,n=4,r=20)
  s.overlay+=txt(x,1200 if p else h*.77,('Mô hình bảo vệ · không mô phỏng tốc độ sinh học','Defense model · not a biological time simulation'),30,'#d5e0d3')
 elif i==19:
  s.action+=person(w*.32,y+200,1.05,color='#7b727d',woman=True,pose='seated',expression='concerned')+rect(w*.21,y+45,w*.26,30,'#695240',7)
  s.action+=path(f'M{w*.24} {y+75}v150M{w*.43} {y+75}v150',stroke='#6b5845',sw=17)
  s.action+=circle(w*.72,y-30,215,'#d9d9bd')
  s.action+=body_lungs(w*.72,y-30,1.05,'#a57979')
  barrier=path(f'M{w*.54} {y-235}H{w*.66}M{w*.74} {y-235}H{w*.86}',stroke='#8a786f',sw=20);g(barrier,'weaker-boundary');mv('weaker-boundary',{'opacity':.1},{'opacity':1},end=.9)
  s.overlay+=rect(w*.08,1150 if p else h*.75,w*.84,85,'#29444b',6)+txt(x,1200 if p else h*.78,('Dễ tổn thương hơn ≠ chắc chắn mắc bệnh','More vulnerable ≠ certain illness'),30,'#f4ead5')
 elif i==20:
  s.action+=body_lungs(w*.34,y-20,1.4,'#a27d8a')+ellipse(w*.75,y+100,115,70,'#b89682')
  branch=path(f'M{w*.34} {y-50}l-45 75m45-75l60 65m-60-65v155',stroke=PURPLE,sw=22);g(branch,'invasive-growth');mv('invasive-growth',{'scale':.08},{'scale':1},end=.6)
  g(circle(w*.46,y+80,20,PURPLE),'spread');mv('spread',{'x':0,'opacity':.02},{'x':w*.27,'opacity':1},start=.55)
  s.overlay+=txt(x,1200 if p else h*.77,('Mô hình thể nặng · không phải bệnh án năm 1923','Severe-disease model · not a 1923 case'),30,'#d2dbce')
 elif i==21:
  microscope=path(f'M{x-130} {y+190}H{x+100}M{x-25} {y+190}V{y+90}Q{x+140} {y+70} {x+55} {y-120}L{x-10} {y-60}M{x+55} {y-120}l-45 -50',stroke='#355863',sw=38)+ellipse(x-30,y+80,100,15,'#466f75')
  s.action+=microscope
  vial=rect(w*.19,y-28,85,220,'#c7e0d8',20,'#658a8d',7)+rect(w*.18,y-56,105,35,'#547b83',6)+rect(w*.2,y+77,65,100,'#91aca5',12)
  g(vial,'sample-vial');mv('sample-vial',{'x':-100,'opacity':.05},{'x':0,'opacity':1},end=.72)
  g(file_card(w*(.53 if p else .70),y-128,w*.22,320,('History' if en else 'Bệnh sử')),'clinical-history');mv('clinical-history',{'y':-80,'opacity':.05},{'y':0,'opacity':1},start=.25)
 elif i==22:
  s.action+=file_card(w*.18,y-245,w*.64,480,'1923')
  blank=rect(w*.29,y-20,w*.43,150,'#d7c8a2',5)+txt(x,y+40,('Xét nghiệm nấm: ?','Fungal test: ?'),30,INK,width=w*.38)
  g(blank,'unconfirmed-field');mv('unconfirmed-field',{'opacity':.05},{'opacity':1},end=.75)
  glass=circle(w*.65,y+45,110,'none')+path(f'M{w*.65-95} {y-60}Q{w*.65+120} {y-100} {w*.65+110} {y+90}Q{w*.65-20} {y+190} {w*.65-95} {y-60}',stroke='#647d77',sw=14)+path(f'M{w*.65+80} {y+125}l100 110',stroke='#35545b',sw=22)
  g(glass,'missing-test-lens');mv('missing-test-lens',{'x':w*.17},{'x':-w*.1},start=.15)
 elif i==23:
  s.action+=rect(w*.15,y-235,w*.31,470,'#536879',8,'#c7c4ac',5)+poly([(w*.23,y-120),(w*.39,y-120),(w*.42,y+125),(w*.2,y+125)],'#b4976a')+rect(w*.13,y+235,w*.35,35,'#a09986',4)
  vial=rect(w*.64,y-40,100,180,'#b7cdcc',17)+rect(w*.63,y-65,120,30,'#60848b',5);g(vial,'present-sample');mv('present-sample',{'y':-130,'opacity':.05},{'y':0,'opacity':1},end=.70)
  s.action+=''
  s.overlay+=rect(w*.12,1140 if p else h*.70,w*.72,100,'#233746',7)+txt(w*(.30 if p else .31),1200 if p else h*.76,('Vật cổ','Ancient object'),28,'#e6dec6',width=w*.25)+txt(w*(.59 if p else .70),1200 if p else h*.76,('Tuổi bào tử: ?','Spore age: ?'),28,'#e6dec6',width=w*(.30 if p else .34))
  g(path(f'M{w*.49} {y-40}H{w*.55}',stroke=GOLD,sw=10)+txt(w*.53,y+40,'≠',65,GOLD,width=130),'age-gap');mv('age-gap',{'opacity':.05},{'opacity':1},start=.6)
 elif i==24:
  # A population record beside a specimen, rather than replaying the two generic cards.
  s.action+=file_card(w*.13,y-220,w*.40,430)
  for k in range(8):s.action+=circle(w*.20+(k%4)*w*.075,y-80+(k//4)*60,16,TEAL)
  g(rect(w*.18,y+60,w*.30,90,'#4f7b70',8)+txt(w*.33,y+110,('Không ủng hộ','Unsupported'),28,'#f4ead6',width=w*.27),'cohort-finding');mv('cohort-finding',{'opacity':.05},{'opacity':1},end=.65)
  g(rect(w*.68,y-40,110,250,'#bdd5cc',20,'#658a8d',7)+rect(w*.67,y-65,130,35,'#4b7378',7),'case-sample-container')
  s.overlay+=rect(w*(.42 if p else .50),1140 if p else h*.70,w*.34,100,PAPER,8)+txt(w*(.59 if p else .67),1200 if p else h*.76,('Ca lịch sử: ?','Historical case: ?'),32,INK,width=w*.31)
  g(circle(w*.73,y-10,24,PURPLE),'hazard-sample');mv('hazard-sample',{'y':-55,'opacity':.05},{'y':55,'opacity':1},start=.35)
 elif i==25:
  complete=rect(w*.13,y-250,w*.74,460,PAPER,8)
  for j in range(2):
   for k in range(7):complete+=rect(w*(.17+j*.37),y-200+k*52,w*.29,15,'#6c8778',3)
  complete+=path(f'M{x} {y-240}V{y+200}',stroke='#ad976d',sw=6);s.action+=complete
  headline=file_card(w*.16,y-220,w*.68,410);g(headline,'folded-headline');mv('folded-headline',{'scaleY':1,'y':0},{'scaleY':.13,'y':140},end=.94,origin='50% 100%')
 else:raise ValueError(i)
 # Native supports are authored per physical staging; microscopic models need no fake floor.
 if i in (0,1,3,12,13,19):
  ground=y+({0:200,1:140,3:265,12:170,13:180,19:225}[i])
  s.floor_at(ground,'#b18c5e' if i==1 else '#77817a' if i in (0,13) else '#b4ab8d' if i in (3,19) else '#8b7356')
 if i in (7,21,24,25):s.surface_at(y+({7:176,21:192,24:210,25:212}[i]))
 if i==21:
  s.rest_on('sample-vial');s.rest_on('clinical-history')
 if i==24:s.rest_on('case-sample-container')
 return s

def make_plan(project,indices,gsap=None):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
  cuts=[(0,1,0)]
  if local==0 and duration>3000:cuts=[(0,2400/duration,0),(2400/duration,1,1)]
  authored=[]
  for a,b,v in cuts:
   stage=drawing(index,fmt,summary['language'],v);sid=f'pharaoh-v2-{index:02d}-{v}';before,after=CHANGES[index]
   graph=stage.write(project,sid,before,after,summary['beats'][local]['narration'])
   focus={1:('Move from the excavation context toward the brush revealing the threshold',.54,.56),3:('Move from the empty room toward the dated death record',.5,.55),5:('Inspect the infection site through the magnifier',.52,.55),6:('Follow the reported infection route into the enlarged lung illustration',.55,.54),8:('Move from the filing surface to the forty-four records so membership is readable',.51,.54),10:('Reveal the common age baseline and both documented denominators',.5,.54),11:('Inspect the absent dates and unresolved record slots',.52,.53),12:('Follow the investigator’s hand toward the analysis and its limits note',.55,.54),14:('Inspect the explicit gap between the tomb event and the death record',.5,.54),15:('Move from the historical finding to the separate airborne-hazard question',.54,.54),16:('Enter the illuminated air stream to make the enlarged conceptual spores readable',.51,.54),17:('Follow the inhaled breath from the face to the airway opening',.55,.54),19:('Move from the ordinary setting to the vulnerable respiratory inset',.55,.54),20:('Follow the conceptual route from lungs toward the separate organ',.55,.54),21:('Inspect the sample and microscope required for a case-level investigation',.52,.54),22:('Inspect the missing fungal-test field in the historical case file',.53,.54),23:('Compare the ancient artifact with the undated modern sample',.52,.54),24:('Inspect the sample beside the cohort finding without merging the conclusions',.53,.54)}
   if index in focus:
    reason,cx,cy=focus[index];graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':cx,'cy':cy,'zoom':1.30},'reason':reason}
    if index in (8,10):graph['camera_path']={'from':{'cx':cx,'cy':cy,'zoom':1.30},'to':{'cx':.5,'cy':.5,'zoom':1},'reason':reason}

   shot={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if index in (3,5,8,11,13,21,23) else 'action','subject':author.HEAD[index][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[index]+'-'+str(index),'weight':b-a,'set':SPACES[index],'light':'day','emotion':'curious','pose':'rest','framing':'wide' if index in (1,3,4,13,16,19) and not v else 'close-up' if index in (0,2,5,17,18,21) or v else 'insert','palette':'scene',
    'scene_graph':graph,'motion':stage.motions,'lighting':{'source':'lamp' if index==2 else 'window' if SPACES[index] in ('home','archive','lab') else 'ambient','side':'left','color':'#ffe3a4' if index==2 else '#d4eeeb','intensity':.12 if index==2 else .025,'reason':'A visible local source supports the room, excavation or conceptual model; no global color wash as a substitute for a location.'},
    'camera':{'view':'front','axis':'neutral','reason':'Native scene staging gives the narrated object a readable environment and contact plane.'},
    'acting':{'intent':after,'eyeline':'Follow the interacting object, evidence or supported illustrative figure.','continuity':'Original geometry and ordinary illustrative actors; no reconstructed patient, actual artifact scan or measured microscopic data.','object_action':before+' → '+after},
    'transition':'cut','transition_reason':'The next sentence introduces a new object, causal step or viewpoint; do not restart the preceding action.'}
   if duration*(b-a)>7000:shot['hold_reason']='Continuous '+after.lower()+'; one evolving action, not duplicate cuts of the same drawing.'
   authored.append(shot)
  shots.append(authored)
 sets=set(SPACES[i] for i in indices)
 claims=[{'id':f'claim-{i}','text':author.TEXT[i][1],'source':summary['sources'][2 if i in (1,2) else 1 if 16<=i<=21 else 0]} for i in indices]
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f+' original native geometry','continuity':'Illustrative spaces maintain object supports and foreground occlusion; no claim of historical reconstruction.','layers':['Actual architecture geometry','Narrated state-changing objects','Actual foreground geometry and in-story headings']} for f in sets},'palettes':{'scene':{'wall':'#715c49','floor':'#a28868','sky':'#a9bec2','trim':'#78b8ad','meaning':'Scene-specific materials are drawn in actual layered resources; gold/teal retain cohort identities and violet denotes conceptual spores.'}},'claims':claims,
 'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Memorable chronological events do not establish causation.','mechanism':'Inspect the documented cohort and the evidential gap between a fungal hazard and a historical diagnosis.','payoff':summary['retention']['resolution'],'limits':'44 Westerners, incomplete comparison death dates, small selected cohort; no confirmed millennial spores or historical fungal diagnosis.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if local==0 else [local-1],'claim_ids':[f'claim-{i}']} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':'#43817e','listener_color':'#b07858'},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,project/'input-plan.json',gsap)
 print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),flush=True)

def build(root,gsap=None):
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(26)),gsap);initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(RANGES,1):
   cut=f'shorts/part-{part:02d}';p=root/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/pharaoh-revision/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json')
   assert timing['durationMs']<=180000;check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)),gsap);initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 record=root/'production-plan.json'
 if record.exists():
  assert json.loads(record.read_text())['editions']==initial,'Picture-only revision must preserve the initial narration hashes'
 else:record.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT/'outputs/pharaoh-v2');p.add_argument('--gsap',type=Path);a=p.parse_args();build(a.root,a.gsap)
