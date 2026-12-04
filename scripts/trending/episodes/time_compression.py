#!/usr/bin/env python3
"""Original calendar-to-memory story. Physical lighting and analytical diagrams stay distinct."""
import argparse,copy,importlib.util,json,math,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import Stage,rect,circle,ellipse,path,poly,label,group,person
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('time_author',ROOT/'scripts/trending/examples/time-compression/author.py');author=importlib.util.module_from_spec(spec);spec.loader.exec_module(author)
RANGES=author.RANGES
INK='#343b43';CREAM='#f1e8d6';RUST='#b85d45';GREEN='#426e5f';VIOLET='#746186';SKY='#b6d3d4';GOLD='#dbad62';SKIN='#c68d70'
SPACES=['calendar-river','coffee-morning','two-questions','rain-bus-stop','model-afternoon','recalled-month','journey-fragments','event-boundaries','lab-screen','commute-montage','merged-week','equal-clock-intervals','several-influences','holiday-album','clock-film','age-and-years','childhood-firsts','hypothesis-table','research-sample','recalled-memories','encoding-association','no-age-pedal','useful-routine','park-detour','pottery-workshop','dinner-evening','journal-night','month-notebook','subjective-time-parts','park-dusk-ending']
CHANGES=[('One clock-day sits beside an unturned yearly calendar','Daily minutes and turning calendar leaves reveal the opening paradox'),('A coffee cup stands beside a Monday desk calendar','Several month tabs turn toward December while the same cup remains'),('One ambiguous time question appears','A clock-in-the-moment and retrospective album separate as two questions'),('Rain falls beside the bus shelter and its waiting passenger','A minute hand advances while waiting remains visible'),('An unfinished small architectural model rests on a workbench','The roof settles into place as the afternoon clock advances'),('An empty arrangement of last-month frames is visible','Distinct recall fragments appear in a reconstructed sequence'),('A suitcase waits beside a journey map','A station, hill and dinner fragment emerge as distinct episodes'),('A journey strip has no internal segmentation','Place and goal changes divide the illustrated trip into separate events'),('A study monitor shows a daily event video','Event-boundary recall and a duration response appear as the two measured tasks'),('A transit entrance, lift and desk fill three bays','A marker follows the same three stops across similar mornings'),('Five nearly identical day folders lie separately','The day folders converge into a single labelled ordinary-week summary'),('Two equal measured interval rulers begin together','Different illustrative recall markers appear below equal clock lengths'),('One simple event-count dial seems to explain time','Separate attention, emotion and recall controls replace the single-rule picture'),('A holiday album is shut beside a fast clock','An accordion of distinct holiday scenes unfolds under the same clock'),('A filmstrip is continuous beside an ordinary clock','Gaps appear in the memory strip while the physical clock stays regular'),('Age milestones and calendar leaves face an unanswered question','The question shifts from a fixed age effect to differences that need evidence'),('Childhood classroom, bicycle and new-place panels stand apart','Three first-experience markers become distinguishable'),('A hypothesis is alone on a research table','Interval length and measurement method appear beside it as necessary tests'),('An empty participant grid is visible','One hundred and twenty participant dots appear beside the stated age range'),('Recall cards appear beneath an unsupported fewer-memories arrow','The unsupported arrow is crossed out and vivid recall remains visible'),('New-information encoding and perceived time sit apart','A dotted association joins the measures without a causal arrow'),('An age dial appears connected to an acceleration pedal','The connection is removed while several time-perception factors remain'),('The weekly routine has work and care tasks to complete','A work bag, rest lamp and care bowl take their places without erasing routine'),('An ordinary road passes the park entrance','A route marker takes the park detour and flowers open beside a grounded walker'),('A clay cylinder sits on a pottery wheel','The clay slumps into a visibly crooked first bowl on the same supporting wheel'),('A phone lies between two dinner places','A hand puts the phone aside and the shared table is clear'),('A journal lies beneath an evening lamp','A handwritten mark appears beside one remembered detail'),('Work entries occupy a month notebook','A flowering path, crooked bowl and dinner page join the work entries'),('The age-only explanation leaves a missing answer','Attention, encoding and recall form a connected qualified explanation'),('A familiar path continues beneath a dusk sky','Distinct memory markers remain along the path while the final calendar closes')]
PHYSICAL={1:'day',3:'day',4:'day',9:'day',22:'day',23:'day',24:'day',25:'dusk',26:'night',27:'day',29:'dusk'}

def clock(x,y,r=85):
 return circle(x,y,r,CREAM).replace('/>', ' stroke="#343b43" stroke-width="5"/>')+path(f'M{x} {y}v{-r*.58}M{x} {y}l{r*.48} {r*.2}',stroke=INK,sw=8)+circle(x,y,7,RUST)
def cup(x,y,s=1):
 return f'<g transform="translate({x} {y}) scale({s})">'+ellipse(0,8,75,16,'#b7a68b')+path('M-50 -90H50L42 0Q0 20 -42 0Z',CREAM,INK,4)+path('M50 -75Q105 -85 93 -35Q85 -15 47 -25',stroke=CREAM,sw=17)+ellipse(0,-90,50,12,'#694938')+'</g>'
def notebook(x,y,w=360,h=340):
 return rect(x,y,w,h,CREAM,12,INK,4)+path(f'M{x+w*.5} {y+12}V{y+h-12}',stroke='#b4a894',sw=6)
def flower(x,y,s=1):
 body=path('M0 0Q-10 -60 0 -110',stroke=GREEN,sw=7)+ellipse(-18,-48,23,12,GREEN)+ellipse(17,-75,23,12,GREEN)
 for a in range(5):body+=circle(math.cos(a*math.tau/5)*21,-115+math.sin(a*math.tau/5)*21,18,RUST)
 return f'<g transform="translate({x} {y}) scale({s})">{body+circle(0,-115,13,GOLD)}</g>'
def bowl(x,y,s=1):
 return f'<g transform="translate({x} {y}) scale({s})">'+path('M-90 -55Q-70 35 60 10L90 -50Q15 -20 -90 -55Z','#b87054',INK,4)+ellipse(0,-52,90,22,'#69483e')+'</g>'
def photo(x,y,w,h,kind):
 body=rect(x,y,w,h,CREAM,8,INK,4)+rect(x+12,y+12,w-24,h-45,SKY,4)
 if kind=='hill':body+=poly([(x+12,y+h-40),(x+w*.5,y+35),(x+w-12,y+h-40)],GREEN)+path(f'M{x+w*.5} {y+40}L{x+w*.45} {y+80}L{x+w*.6} {y+110}',stroke=CREAM,sw=7)
 elif kind=='dinner':body+=ellipse(x+w*.5,y+h*.52,w*.34,h*.21,'#a56b4d')+circle(x+w*.35,y+h*.47,21,CREAM)+circle(x+w*.65,y+h*.47,21,CREAM)
 elif kind=='station':body+=rect(x+w*.18,y+h*.26,w*.64,h*.4,GREEN,12)+rect(x+w*.25,y+h*.31,w*.18,h*.17,CREAM,3)+rect(x+w*.54,y+h*.31,w*.18,h*.17,CREAM,3)+path(f'M{x+w*.26} {y+h*.69}L{x+w*.15} {y+h*.8}M{x+w*.72} {y+h*.69}L{x+w*.83} {y+h*.8}',stroke=INK,sw=6)
 elif kind=='classroom':
  body+=rect(x+w*.16,y+h*.21,w*.68,h*.40,GREEN,4)+path(f'M{x+w*.24} {y+h*.33}H{x+w*.7}M{x+w*.25} {y+h*.48}H{x+w*.55}',stroke=CREAM,sw=5)+rect(x+w*.2,y+h*.68,w*.6,12,'#9a7656',3)
 elif kind=='bike':
  for xx in (x+w*.27,x+w*.73):body+=circle(xx,y+h*.62,w*.16,'none').replace('/>', ' stroke="#343b43" stroke-width="4"/>')
  body+=path(f'M{x+w*.27} {y+h*.62}L{x+w*.47} {y+h*.35}L{x+w*.6} {y+h*.62}H{x+w*.27}M{x+w*.47} {y+h*.35}H{x+w*.67}L{x+w*.73} {y+h*.62}',stroke=RUST,sw=6)
 elif kind=='village':
  body+=rect(x+w*.25,y+h*.42,w*.5,h*.30,'#b48d70',3)+poly([(x+w*.18,y+h*.42),(x+w*.50,y+h*.19),(x+w*.82,y+h*.42)],RUST)+rect(x+w*.42,y+h*.53,w*.15,h*.19,GREEN,2)
 elif kind=='bowl':body+=bowl(x+w*.5,y+h*.57,.6)
 else:body+=flower(x+w*.5,y+h*.72,.7)
 return body

class TimeStage(Stage):
 def scenery(self,space):
  w,h,p=self.w,self.h,self.p;i=SPACES.index(space);time=PHYSICAL.get(i);self.bg='';self.fg=''
  if time:
   sky={'day':SKY,'dusk':'#b98f88','night':'#253044'}[time];wall={'day':'#e6d3b8','dusk':'#bd9b85','night':'#51434a'}[time]
   floor=h*.76 if p else h*.83
   if i in (3,23,29):
    self.bg=rect(0,0,w,h,sky)
    if time=='dusk':self.bg+=circle(w*.77,h*.34,65,'#e9be87')
    self.bg+=poly([(0,h*.51),(w*.25,h*.42),(w*.55,h*.54),(w*.82,h*.43),(w,h*.52),(w,h),(0,h)],'#839a7c' if time=='day' else '#6c7774')+rect(0,floor,w,h-floor,'#708477' if time=='day' else '#505b60')
    for k in range(5):
     xx=w*(.03+k*.23);self.bg+=rect(xx,h*.34,18,h*.43,'#53695c')+ellipse(xx+8,h*.34,w*.10,h*.13,'#537e69' if time=='day' else '#556568')
    self.fg=poly([(0,h),(w*.37,floor),(w*.60,floor),(w,h)],'#c5b498' if time=='day' else '#95877c')
    if i==3:
     self.bg=rect(0,0,w,h,'#91a6ac')+rect(0,floor,w,h-floor,'#68767c')
     self.bg+=rect(w*.10,h*.35,w*.74,25,INK)+path(f'M{w*.15} {h*.35}V{floor}M{w*.79} {h*.35}V{floor}',stroke=INK,sw=18)+rect(w*.25,h*.42,w*.48,h*.17,'#b9cdcb',5)
     self.fg=rect(0,h*.9,w,h*.10,'#52616a')
   elif i==9:
    self.bg=rect(0,0,w,h,'#d7d8ca')
    for k in range(3):
     xx=w*k/3;self.bg+=rect(xx+12,h*.22,w/3-24,h*.60,['#a6b6aa','#baa99b','#b4c0c3'][k],12)+path(f'M{xx+w/6} {h*.22}V{h*.82}',stroke=CREAM,sw=15)
    self.fg=rect(0,h*.84,w,h*.16,'#7f887d')
   else:
    self.bg=rect(0,0,w,h,wall)+rect(w*.64,h*.18,w*.29,h*.38,sky,8)+path(f'M{w*.785} {h*.18}V{h*.56}',stroke=CREAM if time!='night' else '#806c68',sw=16)
    if time=='night':self.bg+=circle(w*.83,h*.28,32,'#c2c2bf')
    self.bg+=rect(0,floor,w,h-floor,'#ad9073' if time=='day' else '#735c52')
    if i==4:
     for k in range(3):self.bg+=rect(w*(.03+k*.16),h*.2,w*.12,h*.24,['#ba9b77','#b3bba6','#c6a88a'][k],4)
    elif i==24:
     for k in range(4):self.bg+=rect(w*(.06+k*.23),h*.25,w*.15,h*.15,'#aa8468',6)+bowl(w*(.135+k*.23),h*.41,.35)
    elif i==26:
     self.bg+=path(f'M{w*.23} {h*.55}V{h*.32}l{w*.13} {-h*.07}',stroke='#b7926d',sw=14)+ellipse(w*.36,h*.25,64,25,GOLD)+poly([(w*.31,h*.27),(w*.41,h*.27),(w*.72,h*.79),(w*.10,h*.79)],'#78624d')
    self.bg+=poly([(0,h),(w*.10,h*(.46 if p else .52)+50),(w*.90,h*(.46 if p else .52)+50),(w,h)],'#b48e6c' if time=='day' else '#80604b')
    self.fg=rect(0,h*.92,w,h*.08,'#926b4e' if time=='day' else '#654a3c')+path(f'M0 {h*.92}H{w}',stroke='#c5a17d',sw=10)
  else:
   tint=CREAM if i<15 else '#e4e4d8';self.bg=rect(0,0,w,h,tint)
   if i in (6,7,13,16):self.bg+=poly([(0,h*.28),(w*.3,h*.12),(w*.7,h*.22),(w,h*.13),(w,h),(0,h)],'#ddd5c0')
   elif i in (18,19,20):self.bg+=rect(w*.08,h*.22,w*.84,h*.57,'#d0d8ce',18)+path(f'M{w*.08} {h*.32}H{w*.92}',stroke='#9eb4a5',sw=5)
   elif i in (2,11,12,28):self.bg+=circle(w*.5,h*.50,w*.37,'#e4dccb')
   else:
    for k in range(5):self.bg+=path(f'M0 {h*(.3+k*.14)}H{w}',stroke='#d9d1bf',sw=2)
   self.fg=path(f'M{w*.06} {h*.85}H{w*.94}',stroke='#bcb6a8',sw=7)+rect(0,h*.92,w,h*.08,'#d1c7b3')
  self.color_direction={'version':1,'name':'time-memory-'+('physical-'+time if time else 'analytical-paper'),'reason':'Physical day, dusk and night follow visible sky, window or lamp; analytical paper views are explicitly conceptual.','continuity':'Linh retains the rust cardigan; charcoal is text, green memory boundaries, violet attention. Color follows time and material.','context':{'mode':'physical' if time else 'diagram','time':time or 'not-applicable','light_source':('Overcast daylight at shelter' if i==3 else 'Directional afternoon daylight through visible window' if time=='day' else 'Low dusk sky and warm practical dining lights' if time=='dusk' else 'Visible desk lamp, dark sky outside') if time else 'Neutral, evenly lit analytical diagram; not physical outdoor sky','sky_colors':([sky] if time else [])},'protected':[RUST,GREEN,VIOLET],'roles':{'background':{},'action':{},'foreground':{},'overlay':{}}}

def drawing(i,fmt,lang,variant=0):
 en=lang=='en';s=TimeStage(fmt,SPACES[i],author.HEAD[i][1 if en else 0],lang);w,h,p=s.w,s.h,s.p;x=s.x;y=h*(.46 if p else .52);left=w*(.15 if p and en else .11 if p else .20);right=w*(.68 if p and en else .70 if p else .80);uw=right-left
 def tx(xx,yy,t,size=32,col=INK,width=None):return label(xx,yy,t[1 if en else 0] if isinstance(t,tuple) else t,size,col,width or uw)
 def g(body,name):s.action+=group(body,name)
 def mv(name,a,b,start=0,end=1,why=None,pivot=None):s.move(name,a,b,start,end,why=why or CHANGES[i][1],pivot=pivot)
 def note(xx,yy,t,col=INK):
  yy=min(yy,1150 if p else 770)
  s.overlay+=rect(left-10,yy-33,uw+20,90,CREAM,9)+tx(xx,yy,t,30,INK)
 def hand(xx,yy):return path(f'M{xx+130} {yy+60}L{xx+25} {yy+10}',stroke=RUST,sw=36)+ellipse(xx,yy,32,21,SKIN)
 if i==0:
  s.action+=clock(left+uw*.18,y,100)+path(f'M{left} {y+180}H{right}',stroke=INK,sw=6)
  for k in range(5):
   xx=left+uw*(.12+k*.19);g(rect(xx-45,y+100,90,110,CREAM,6,INK,3)+tx(xx,y+165,str(k+1),32),'day'+str(k));mv('day'+str(k),{'y':0,'opacity':1},{'y':-130-k*10,'opacity':.15},start=k*.08,end=.65+k*.07)
  s.action+=rect(x+50,y-110,180,190,CREAM,10,INK,4)+tx(x+140,y-20,('NĂM','YEAR'),32)
  g(path(f'M{x+60} {y+50}H{x+220}',stroke=RUST,sw=8),'year-line');mv('year-line',{'scaleX':.1},{'scaleX':1})
 elif i==1:
  s.action+=cup(left+uw*.18,y+190,1.4)+rect(x-35,y-170,uw*.58,330,CREAM,16,INK,5)+tx(x+uw*.23,y-100,('THỨ HAI','MONDAY'),30)
  for k,t in enumerate(['01','06','12']):
   g(rect(x-15,y-65,uw*.52,170,CREAM,5)+tx(x+uw*.23,y+40,t,90,RUST),'month'+str(k));mv('month'+str(k),{'opacity':1 if k==0 else 0},{'opacity':0 if k<2 else 1},start=k*.22,end=.35+k*.22)
 elif i==2:
  for k,t in enumerate([('BÂY GIỜ','RIGHT NOW'),('NHÌN LẠI','LOOKING BACK')]):
   yy=y-190+k*330 if p else y;xx=x if p else left+uw*(.22+.57*k)
   g((clock(xx,yy,82) if k==0 else notebook(xx-110,yy-75,220,155))+tx(xx,yy+145,t,29),'question'+str(k));mv('question'+str(k),{'x':-35 if not k else 35,'opacity':0},{'x':0,'opacity':1},start=k*.20,end=.65+k*.20)
 elif i==3:
  fy=h*.76 if p else h*.83;s.action+=person(x,fy,1.03,RUST,woman=True,expression='concerned')+clock(right-55,y-100,75)
  for k in range(12):
   xx=left+uw*((k*.173)%1);yy=h*(.25+(k*.13)%.34);g(path(f'M{xx} {yy}l-15 40',stroke='#dce7df',sw=4),'rain'+str(k));mv('rain'+str(k),{'y':-25},{'y':150})
  g(path(f'M{right-55} {y-100}v-48',stroke=RUST,sw=7),'waiting-hand');mv('waiting-hand',{'rotation':0},{'rotation':48},pivot=[right-55,y-100])
 elif i==4:
  base=y+210;s.action+=rect(left,base,uw,22,'#6f5948',4)+path(f'M{left+45} {base}V{base+170}M{right-45} {base}V{base+170}',stroke='#6f5948',sw=20)+rect(x-130,base-145,260,145,'#c3bd9f',5)+rect(x-85,base-100,65,95,GREEN,3)+rect(x+30,base-100,65,70,SKY,3)+clock(right-40,y-220,65)
  g(poly([(x-165,base-140),(x,base-260),(x+170,base-140)],RUST),'model-roof');mv('model-roof',{'y':-90},{'y':0},end=.78)
  g(hand(x+60,base-290),'model-hand');mv('model-hand',{'y':-70},{'y':30},end=.78)
 elif i in (5,6,13,16,27):
  kinds={5:['station','flower','dinner'],6:['station','hill','dinner'],13:['hill','station','dinner'],16:['classroom','bike','village'],27:['flower','bowl','dinner']}[i]
  if i==27:s.action+=notebook(left-20,y-300,uw+40,620)
  elif i==6:s.action+=rect(left,y+210,uw*.35,120,'#a88b6c',13,INK,4)+path(f'M{left+50} {y+210}v-28h65v28',stroke=INK,sw=7)
  for k,kind in enumerate(kinds):
   xx=left+uw*(.03+k*.31);yy=y-135+(k%2)*110;pw=uw*.28;ph=210 if p else 230
   g(photo(xx,yy,pw,ph,kind),'fragment'+str(k));mv('fragment'+str(k),{'opacity':0,'y':45},{'opacity':1,'y':0},start=k*.12,end=.65+k*.12)
  if i==13:
   s.action+=clock(x,y-265,65);g(path(f'M{x} {y-265}v-40',stroke=RUST,sw=6),'holiday-hand');mv('holiday-hand',{'rotation':0},{'rotation':120},pivot=[x,y-265])
  if i==16:note(x,y+300,('Các lần đầu · minh họa','Illustrative first experiences'))
 elif i==7:
  s.action+=path(f'M{left} {y+10}H{right}',stroke=GREEN,sw=22)
  for k,t in enumerate([('Ga','Station'),('Dốc','Hill'),('Bữa tối','Dinner')]):
   xx=left+uw*(.1+.4*k);g(path(f'M{xx} {y-100}V{y+100}',stroke=RUST,sw=9)+tx(xx,y+165,t,29,width=uw*.3),'boundary'+str(k));mv('boundary'+str(k),{'opacity':0},{'opacity':1},start=k*.17,end=.55+k*.17)
 elif i==8:
  s.action+=rect(left,y-240,uw,310,INK,15)+rect(left+20,y-220,uw-40,230,SKY,5)+photo(x-110,y-205,220,205,'station')+path(f'M{left+35} {y+42}H{right-35}',stroke=CREAM,sw=7)
  for k,t in enumerate([('Nhớ ranh giới','Recall boundaries'),('Ước lượng thời gian','Estimate duration')]):
   yy=y+140+k*115;g(rect(left+10,yy-48,uw-20,90,GREEN if not k else VIOLET,9)+tx(x,yy+9,t,30,CREAM),'task'+str(k));mv('task'+str(k),{'opacity':0},{'opacity':1},start=.2+k*.23,end=.62+k*.23)
  note(x,y-300,('Thí nghiệm video sự kiện','Naturalistic video experiment'))
 elif i==9:
  for k in range(3):
   xx=left+uw*(.12+k*.38)
   if k==0:s.action+=rect(xx-72,y-45,144,100,GREEN,14)+rect(xx-60,y-18,120,15,CREAM)+circle(xx-35,y+25,10,GOLD)
   elif k==1:s.action+=rect(xx-75,y-100,150,230,INK,8)+rect(xx-60,y-85,58,200,'#adb4ad',3)+rect(xx+2,y-85,58,200,'#bfc2b8',3)+poly([(xx+93,y-20),(xx+110,y-48),(xx+127,y-20)],RUST)
   else:s.action+=rect(xx-68,y-105,136,115,INK,9)+rect(xx-55,y-92,110,86,SKY,4)+path(f'M{xx} {y+10}v45M{xx-85} {y+65}H{xx+85}M{xx-65} {y+65}v75M{xx+65} {y+65}v75',stroke=INK,sw=10)
  g(circle(left+uw*.12,y+190,25,GOLD),'commute-marker');mv('commute-marker',{'x':0},{'x':uw*.76})
  note(x,y+300,('Thẻ xe · thang máy · bàn làm việc','Travel card · lift · work desk'))
 elif i==10:
  for k in range(5):
   xx=left+k*uw*.17;yy=y-150+k*25;g(rect(xx,yy,uw*.27,220,'#c7c7b2',8,INK,4)+rect(xx+15,yy+35,uw*.21,20,GREEN,3),'day-folder'+str(k));mv('day-folder'+str(k),{'x':0,'y':0},{'x':x-uw*.15-xx,'y':y-80-yy},start=k*.05,end=.75+k*.04)
  g(tx(x,y+260,('MỘT TUẦN QUEN THUỘC','AN ORDINARY WEEK'),31),'week-summary');mv('week-summary',{'opacity':0},{'opacity':1},start=.65)
 elif i==11:
  for row in range(2):
   yy=y-160+row*220;s.action+=path(f'M{left} {yy}H{right}',stroke=INK,sw=10)
   for k in range(7):s.action+=path(f'M{left+k*uw/6} {yy-18}v36',stroke=INK,sw=4)
   for k in range(5 if not row else 2):
    xx=left+uw*(k+.5)/(5 if not row else 2);g(circle(xx,yy+70,18,GREEN),'recall'+str(row)+str(k));mv('recall'+str(row)+str(k),{'opacity':0},{'opacity':1},start=.08*k,end=.55+.07*k)
  note(x,y+310,('Cùng thời lượng thật · hồi tưởng có thể khác','Equal clock time · recall can differ'))
 elif i==12:
  for k,t in enumerate([('Chú ý','Attention'),('Cảm xúc','Emotion'),('Hồi tưởng','Recall')]):
   xx=left+uw*(.13+k*.37);s.action+=circle(xx,y,75,[VIOLET,RUST,GREEN][k])+tx(xx,y+145,t,29,width=uw*.32)
   g(path(f'M{xx} {y}l20 -45',stroke=CREAM,sw=8),'dial'+str(k));mv('dial'+str(k),{'rotation':-30},{'rotation':25+k*25},pivot=[xx,y])
  note(x,y-200,('Không phải cứ nhiều sự kiện = ngày dài','More events does not always mean a longer day'))
 elif i==14:
  s.action+=clock(left+uw*.18,y,110)
  for k in range(5):
   xx=x+10+k*uw*.09;g(rect(xx,y-100,uw*.08,200,INK,4)+rect(xx+6,y-70,uw*.08-12,110,CREAM),'film'+str(k));mv('film'+str(k),{'opacity':1},{'opacity':1 if k%2==0 else .15},start=k*.10,end=.60+k*.09)
  note(x,y+280,('Ký ức không phải một cuộn phim nguyên vẹn','Memory is not an uninterrupted film'))
 elif i==15:
  s.action+=path(f'M{left} {y+40}H{right}',stroke=INK,sw=12)
  for k,t in enumerate(['20','40','60','80']):
   xx=left+uw*(.08+k*.84/3);s.action+=circle(xx,y+40,30,CREAM)+tx(xx,y+140,t,35)
  g(tx(x,y-120,'?',160,RUST),'age-question');mv('age-question',{'scale':.5,'opacity':.1},{'scale':1,'opacity':1})
 elif i==17:
  for k,t in enumerate([('Giả thuyết','Hypothesis'),('Quãng thời gian?','Which interval?'),('Cách đo?','Which measure?')]):
   yy=y-180+k*170;g(rect(left,yy-65,uw,125,[GREEN,VIOLET,INK][k],12)+tx(x,yy+10,t,32,CREAM),'test-card'+str(k));mv('test-card'+str(k),{'x':40,'opacity':0},{'x':0,'opacity':1},start=.14*k,end=.65+.14*k)
 elif i==18:
  for row in range(8):
   dots=''
   for col in range(15):
    xx=left+uw*(.04+col*.065);yy=y-160+row*38;dots+=circle(xx,yy,9,GREEN)
   g(dots,'participant-row'+str(row));mv('participant-row'+str(row),{'opacity':0},{'opacity':1},start=row*.06,end=.5+row*.06)
  note(x,y+270,('Tuổi ↔ cảm giác mười năm trôi nhanh','Age ↔ faster perceived decade'))
 elif i==19:
  for k in range(4):
   xx=left+uw*(.02+k*.245);g(photo(xx,y-220,uw*.22,220,['hill','flower','dinner','station'][k]),'recall-card'+str(k));mv('recall-card'+str(k),{'opacity':.2},{'opacity':1},start=k*.12,end=.55+k*.12)
  s.action+=tx(x,y+100,('Ít kỷ niệm → nhanh hơn?','Fewer memories → faster?'),32)
  g(path(f'M{left+40} {y+50}L{right-40} {y+140}',stroke=RUST,sw=11),'rejected-count-rule');mv('rejected-count-rule',{'scaleX':0},{'scaleX':1},start=.4)
  note(x,y+270,('Nghiên cứu này không tìm thấy liên hệ ấy','This study did not find that association'))
 elif i==20:
  for k,t in enumerate([('Ghi nhớ mới','New encoding'),('Cảm giác thời gian','Subjective time')]):
   yy=y-170+k*270;s.action+=rect(left,yy-75,uw,150,GREEN if not k else VIOLET,12)+tx(x,yy+5,t,32,CREAM)
  for k in range(6):
   yy=y-70+k*33;g(circle(x,yy,7,INK),'association'+str(k));mv('association'+str(k),{'opacity':0},{'opacity':1},start=k*.08,end=.5+k*.08)
  note(x,y+320,('Tương quan · chưa chứng minh nhân quả','Association · not proof of causation'))
 elif i==21:
  s.action+=circle(x,y-100,110,VIOLET)+tx(x,y-90,('TUỔI','AGE'),45,CREAM)+poly([(x-100,y+100),(x+65,y+40),(x+110,y+110),(x-90,y+170)],INK)
  g(path(f'M{x} {y+20}V{y+150}',stroke=RUST,sw=12),'age-pedal-link');mv('age-pedal-link',{'opacity':1},{'opacity':0},start=.25,end=.8)
  note(x,y+340,('Không có nút tăng tốc cố định','No fixed acceleration switch'))
 elif i==22:
  s.action+=rect(left,y-170,uw*.34,270,GREEN,20)+path(f'M{left+40} {y-170}v-35h{uw*.2}v35',stroke=INK,sw=10)+cup(right-90,y+100,1.1)
  g(bowl(x,y+210,1.1),'care-bowl');mv('care-bowl',{'y':-80,'opacity':0},{'y':0,'opacity':1})
  note(x,y-250,('Làm việc · nghỉ ngơi · chăm sóc','Work · rest · care'))
 elif i==23:
  fy=h*.76 if p else h*.83;s.action+=person(right-50,fy,.9,RUST,woman=True,expression='warm')
  s.action+=path(f'M{left} {y+230}H{left+uw*.66}M{left+30} {y+230}V{fy}M{left+uw*.62} {y+230}V{fy}',stroke='#7c6b53',sw=10)
  g(path(f'M{left} {fy+100}Q{x-70} {fy-30} {right-80} {fy+40}',stroke=GOLD,sw=12),'park-route');mv('park-route',{'opacity':.1},{'opacity':1})
  for k in range(5):g(flower(left+k*uw*.145,y+230,1),'park-flower'+str(k));mv('park-flower'+str(k),{'opacity':.15},{'opacity':1},start=k*.08,end=.65+k*.08)
 elif i==24:
  yy=y+180;s.action+=rect(left,yy+40,uw,30,'#755846',7)+path(f'M{left+40} {yy+70}v150M{right-40} {yy+70}v150',stroke='#755846',sw=18)+ellipse(x,yy+22,150,35,'#b5a184')
  g(rect(x-65,yy-150,130,165,'#bd8362',35),'upright-clay');mv('upright-clay',{'scaleY':1,'opacity':1},{'scaleY':.55,'opacity':0},start=.15,end=.72)
  g(bowl(x,yy+5,1.3),'crooked-bowl');mv('crooked-bowl',{'opacity':0},{'opacity':1},start=.4,end=.84)
  g(hand(x+65,yy-125),'clay-hand');mv('clay-hand',{'x':60},{'x':0},end=.6)
 elif i==25:
  fy=y+130
  s.action+=person(left+70,fy,.86,RUST,woman=True,expression='warm')+person(right-50,fy,.86,GREEN,expression='warm')
  s.action+=ellipse(x,y+100,uw*.6,180,'#8c6047')+circle(left+70,y+70,65,CREAM)+circle(right-50,y+70,65,CREAM)+cup(right-50,y-70,.6)
  g(rect(x-35,y-100,70,130,INK,12)+rect(x-26,y-86,52,99,'#8c9ea3',6),'dinner-phone');mv('dinner-phone',{'x':0},{'x':-uw*.34},end=.85)
  g(hand(x-15,y-65),'phone-hand');mv('phone-hand',{'x':0},{'x':-uw*.34},end=.85)
  note(x,y+320,('Chú ý vào cuộc trò chuyện','Attention to the conversation'),CREAM)
 elif i==26:
  s.action+=notebook(left,y-140,uw,410)
  for k in range(3):s.action+=path(f'M{left+25} {y-50+k*70}H{x-20}',stroke='#b9ad96',sw=5)
  g(path(f'M{x+20} {y+20}q55 -35 100 10q40 25 65 -5',stroke=RUST,sw=7),'journal-mark');mv('journal-mark',{'opacity':0,'scaleX':.1},{'opacity':1,'scaleX':1},start=.25,end=.9)
  g(hand(x+120,y-10)+path(f'M{x+130} {y-5}l-95 60',stroke=INK,sw=8),'writing-hand');mv('writing-hand',{'x':-60},{'x':30},start=.2,end=.9)
 elif i==28:
  for k,t in enumerate([('Chú ý','Attention'),('Ghi nhớ','Encoding'),('Hồi tưởng','Recall')]):
   xx=left+uw*(.12+.38*k);yy=y+(-65 if k%2 else 45);g(circle(xx,yy,68,[VIOLET,RUST,GREEN][k])+tx(xx,yy+100,t,29,width=uw*.3),'factor'+str(k));mv('factor'+str(k),{'opacity':0,'y':30},{'opacity':1,'y':0},start=k*.16,end=.65+k*.15)
  s.action+=path(f'M{left+uw*.18} {y+20}Q{x} {y-130} {right-60} {y+10}',stroke=INK,sw=7)
  note(x,y+310,('Tuổi tác không phải lời giải duy nhất','Age alone is not the explanation'))
 elif i==29:
  fy=h*.76 if p else h*.83;s.action+=person(x,fy,.92,RUST,woman=True,expression='warm')
  for k in range(3):
   xx=left+uw*(.12+k*.36);yy=y-170-k%2*80;g(circle(xx,yy,32,CREAM)+flower(xx,yy+35,.42),'ending-memory'+str(k));mv('ending-memory'+str(k),{'opacity':0},{'opacity':1},start=k*.18,end=.55+k*.18)
  g(path(f'M{left} {fy+100}Q{x} {fy-25} {right} {fy+70}',stroke=GOLD,sw=9),'remembered-path');mv('remembered-path',{'opacity':.2},{'opacity':1},end=.95)
 else:raise ValueError(i)
 return s

def sliced_motion(m,ca,cb):
 m=copy.deepcopy(m);a,b=m['start'],m['end'];before=m['from'];after=m['to']
 def at(t):
  u=max(0,min(1,(t-a)/(b-a))) if b>a else 1
  return {k:before.get(k,0)+(after.get(k,before.get(k,0))-before.get(k,0))*u for k in set(before)|set(after)}
 m['from']=at(ca);m['to']=at(cb);m['start']=max(0,min(1,(a-ca)/(cb-ca)));m['end']=max(0,min(1,(b-ca)/(cb-ca)))
 if m['end']<=m['start']:m['start']=0;m['end']=1
 return m

def make_plan(project,indices,gsap=None):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs'];n=math.ceil(duration/10500)
  authored=[]
  edges=([0,2400/duration,1] if local==0 and duration>3000 else [j/n for j in range(n+1)])
  for variant,(ca,cb) in enumerate(zip(edges,edges[1:])):
   stage=drawing(index,fmt,summary['language'],variant);before,after=CHANGES[index];sid=f'time-{index:02d}-{variant}'
   graph=stage.write(project,sid,before,after,summary['beats'][local]['narration'])
   z0=1+.10*ca;z1=1+.10*cb
   graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':z0},'to':{'cx':.49,'cy':.51,'zoom':z1},'reason':'Approach the changing narrated detail without restarting its action: '+after}
   shot={'id':sid,'role':'hook' if local==0 and variant==0 else 'ending' if local==len(indices)-1 else 'b-roll' if index in (1,6,9,16,23,24,25,26,27) else 'action','subject':author.HEAD[index][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[index]+'-original','weight':cb-ca,'set':SPACES[index],'light':'night' if PHYSICAL.get(index) in ('night','dusk') else 'day','emotion':'curious','pose':'rest','framing':'wide' if index in (0,3,9,15,16,23,29) else 'close-up' if index in (1,4,24,25,26,27) else 'insert','palette':'memory-materials','scene_graph':graph,'motion':[sliced_motion(m,ca,cb) for m in stage.motions],
    'lighting':{'source':'lamp' if index==26 else 'window' if index in (1,4,24,27) else 'ambient','side':'left','color':'#efc184' if index in (25,26,29) else '#e7ede0','intensity':.025,'reason':stage.color_direction['context']['light_source']},
    'camera':{'view':'front','axis':'neutral','reason':'Native composition preserves clock, visible support and changing memory object. A closer continuation preserves the current motion state.'},
    'acting':{'intent':after,'eyeline':'The illustrated observer attends to the specific clock, craft or environment named in this narrated sentence.','continuity':'One original illustrative adult woman, rust cardigan, simple design. No multi-voice dialogue or portrayal of actual study participants.','object_action':before+' → '+after},'transition':'dissolve' if index in (5,13,15,23,26,29) and local and variant==0 else 'cut','transition_ms':240,'transition_reason':'Change in time, location or analytical scale; ongoing object motions retain their state across an internal closer view.'}
   if duration*(cb-ca)>7000:shot['hold_reason']='Continuous '+after.lower()+', bounded to eleven seconds; the current physical or explanatory action is not restarted.'
   authored.append(shot)
  shots.append(authored)
 claims=[{'id':f'claim-{i}','text':author.TEXT[i][1],'source':summary['sources'][author.SOURCE_MAP[i]]} for i in indices]
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' original calendar-memory geometry','continuity':'Physical time and material light remain coherent; analytical views are explicitly conceptual. The rust cardigan and memory boundary green retain their identity.','layers':['Original native architecture or conceptual evidence space','Narration-specific changing objects and recall markers','Visible supporting floor or table and foreground depth']} for i in indices},'palettes':{'memory-materials':{'wall':'#e6d3b8','floor':'#ad9073','sky':SKY,'trim':RUST,'meaning':'Warm paper diagrams, daytime sky, cool night window, warm practical lamp; green marks event boundaries and violet marks attention. Physical time is not recolored arbitrarily.'}},'claims':claims,
  'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'A slow experienced minute and a short remembered month are different judgments, and counted memories alone do not establish aging effects.','mechanism':'Attention during experience versus reconstruction from event structure in hindsight; age associations and new-information encoding are qualified, not a single proven causal law.','payoff':summary['retention']['resolution'],'limits':'Original illustrative Linh story and qualitative diagrams. Event-video results do not establish decade-scale causation; age study is correlational and did not link autobiographical memory counts with perceived decade passage. Small lifestyle examples are not a proven intervention.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if local==0 else [local-1],'claim_ids':[f'claim-{i}']} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':RUST,'listener_color':GREEN},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,project/'input-plan.json',gsap);print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),flush=True)

def build(root,gsap=None):
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(len(author.TEXT))),gsap);initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(RANGES,1):
   cut=f'shorts/part-{part:02d}';p=root/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/time-compression/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json')
   assert timing['durationMs']<=180000;check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)),gsap);initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 record=root/'production-plan.json'
 if record.exists():assert json.loads(record.read_text())['editions']==initial,'Picture-only revisions must preserve initial narration'
 else:record.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT/'outputs/time-compression');p.add_argument('--gsap',type=Path);a=p.parse_args();build(a.root,a.gsap)
