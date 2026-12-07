#!/usr/bin/env python3
"""Owner revision: causal shots, articulated attention and measured phrase narration.

This is authored direction for this story, not a universal random-motion template.
The accepted v1 production and its approved voice files remain separate.
"""
import argparse
import importlib.util
import json
import math
import shutil
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import Stage,rect,circle,ellipse,path,poly,label,group
from licensed_people import illustration, LIBRARY, verify_project as verify_people
import xml.etree.ElementTree as ET
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
from episodes.time_compression import clock,cup,notebook,flower,bowl,photo,sliced_motion,SPACES,CHANGES

INK='#233c49';PAPER='#fff1d5';RUST='#b85d45';GREEN='#367c70';VIOLET='#78688b';SKY='#aad3dd';GOLD='#dfb35c';SKIN='#d8a584'
RANGES=((0,15),(15,30))
CAST={'hero_color':RUST,'listener_color':GREEN,'characters':{
 'linh':{'skin':SKIN,'hair':'#3e323b','hair_style':'bob','gender':'woman','outfit':'cardigan','shirt':RUST,'trousers':'#3c4851'},
 'friend':{'skin':'#c28c70','hair':'#302e35','hair_style':'cropped','gender':'man','outfit':'collared-shirt','shirt':GREEN,'trousers':'#384b53'},
 'older':{'skin':'#bd927a','hair':'#c0b9ae','hair_style':'wave','outfit':'collared-shirt','shirt':'#646d9a','trousers':'#35414d'}}}

# Each shot adds a particular observation, rather than a new label over a repeated image.
REVEALS=[
 ['A rain-streaked clock hand advances while a waiting person stays trapped in the moment','Calendar leaves fly past a still-warm cup: a slow moment and a vanished year coexist','The calendar collapses to one remembered year, asking why'],
 ['Linh lowers her coffee onto the morning desk','Calendar months turn while daily work objects recur','She notices December, gaze moving from work to the calendar'],
 ['A real waiting scene occupies one side of the visual field','The same interval is reconstructed later on an open notebook','Two distinct judgments remain visible together'],
 ['Linh turns her eyes toward the shelter clock before her hand rises','Rain and minute-hand close detail make the wait tangible','The still-waiting reaction follows the clock check'],
 ['Linh leans into her model-building task, ignoring the wall clock','A hand places the model roof; daylight and the clock advance','Her head lifts toward the late clock after the task'],
 ['An open journal contains work lines but no continuous record of the month','A recalled train platform materializes from one page','Flowers and dinner become separate remembered details'],
 ['A train departs an unfamiliar platform','The trip cuts to a steep path and a traveler looking up','A dinner table beneath an unfamiliar lit window closes the remembered sequence'],
 ['The train journey changes into a hill route','Place and activity changes create visible chapter breaks','A dinner scene becomes the next bounded event'],
 ['An illustrative research screen shows an event and its changes','Separate recall and duration response controls show the distinct tasks','A small study-scope card bounds the laboratory claim'],
 ['A hand taps the same travel card at the entrance','Lift doors close after the same morning trip','The monitor lights up at the same desk'],
 ['Several weekday desk moments occupy distinguishable windows','The similar work windows align into one familiar week','An ordinary-week summary remains while the real clock continues'],
 ['Two clocks advance through equal intervals side by side','One remembered interval has several distinct scenes, the other a merged routine','The illustration label explicitly separates memory from clock measurement'],
 ['A spotlight of attention lands on the waiting clock','An emotion-colored remembered scene changes the context of the question','A notebook and the question asked qualify the shortcut'],
 ['A traveler looks up at a holiday hillside while the afternoon slips by','The same trip returns as platform, hill and dinner chapters','Fast experience and rich recollection coexist'],
 ['The physical clock remains regular and intact','A remembered strip has gaps between distinct event scenes','The local answer is that recollection is not uninterrupted footage'],
 ['A birthday calendar and two adult ages frame a personal question','Linh looks from the remembered year toward the unresolved age question','An age number does not itself change the clock'],
 ['A classroom writing surface introduces a first experience','A first bicycle journey is represented by a moving wheel and path','An unfamiliar doorway marks a different first arrival'],
 ['A plausible explanation is written on a working note','A day calendar and decade calendar separate the intervals being asked about','The measurement question prevents a universal causal conclusion'],
 ['Two original adult illustrations introduce the stated age range','A large 120 sample label appears with ages 20–91, without invented results','The reported age–decade association is labelled as an association'],
 ['An older adult attends to a vivid remembered flower scene','The same vivid detail remains as the memory-count shortcut is questioned','A rejected shortcut is crossed out, not the older person or their memories'],
 ['An illustrative new-information matching task changes a card','A dotted link joins encoding and perceived decade passage','The causal arrow is absent; the routine-changing promise is explicitly withheld'],
 ['The calendar and unchanged clock return as a grounded anchor','Attention, encoding and recall appear around the lived scene','No deterministic age accelerator is added'],
 ['A work bag and a meal are prepared on a useful routine surface','A warm bedside rest scene gives routine its human value','Care items remain, rather than depicting routine as a villain'],
 ['Linh stops at the park edge and looks toward a real trellis','A close flower and leaf move gently above their supports','Her gaze settles on the noticed detail'],
 ['Hands approach clay on its supported work mat','The soft cylinder slumps into a crooked bowl','Linh reacts with a small head lift and a warm expression'],
 ['Two adults sit opposite one another with a phone in Linh’s hand','She lowers the phone to the table-side position','Her gaze returns to the friend; the listener responds after her movement'],
 ['A visible lamp illuminates the night journal while the window stays dark','A hand and pen draw one remembered mark on the supported page','The journal holds the detail without presenting a treatment claim'],
 ['The notebook opens to ordinary work entries','Flowers, crooked bowl and dinner return in their established order','Those earned details remain among work rather than erasing it'],
 ['Waiting now and remembering later share a split visual field','Attention, encoding and recall connect the lived examples','The opening contradiction resolves without an age-only explanation'],
 ['Linh notices a flower along the familiar dusk path','A close look and settled expression give the final thought room','The path remains open under a coherent dusk sky after the final words']
]


class Frame(Stage):
 def scenery(self,space):
  self.bg='';self.fg='';self.people=[]
 def title_free(self,project,sid,before,after,line):
  graph=self.write(project,sid,before,after,line)
  q=project/graph['layers'][-1]['svg_asset']
  # Permanent chapter banners competed with the focal action in the rejected v1.
  q.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{self.overlay}</svg>')
  return graph


def words(s,x,y,text,size=36,width=None,col=PAPER,back=False):
 if s.p:y=min(y,s.h*.60)
 width=width or s.w*(.60 if s.p else .76)
 body=label(x,y,text,size,col,width)
 if back:body=rect(x-width/2-15,y-size-13,width+30,(body.count('<text '))*size*1.25+28,INK,10)+body
 s.overlay+=body


def world(s,kind,time='day'):
 w,h,p=s.w,s.h,s.p;floor=h*(.79 if p else .84)
 sky={'day':SKY,'rain':'#6f8b9a','dusk':'#ba7f7e','night':'#172735'}[time]
 wall={'day':'#dfcfaf','rain':'#849aa2','dusk':'#b98d7b','night':'#3d3c50'}[time]
 if kind in ('park','hill','shelter','platform'):
  s.bg=rect(0,0,w,h,sky)+poly([(0,h*.54),(w*.26,h*.40),(w*.58,h*.56),(w*.82,h*.44),(w,h*.49),(w,h),(0,h)],'#748d7a' if time=='day' else '#556c6b')+rect(0,floor,w,h-floor,'#60777a')
  if kind=='park':
   for k in range(5):
    xx=w*(.04+k*.23);s.bg+=rect(xx,h*.27,18,floor-h*.27,'#48675e')+ellipse(xx,h*.29,w*.115,h*.14,'#4b7762' if time=='day' else '#3f5b58')
   s.fg=poly([(0,h),(w*.35,floor),(w*.58,floor),(w,h)],'#d0b58a' if time=='day' else '#9e8b79')+path(f'M0 {h*.93}Q{w*.2} {h*.8} {w*.35} {floor}',stroke='#bca373',sw=7)
  elif kind=='hill':
   s.bg+=poly([(0,h*.73),(w*.52,h*.44),(w,h*.64),(w,h),(0,h)],'#52786d')
   s.fg=path(f'M{w*.18} {h}Q{w*.68} {h*.75} {w*.52} {h*.52}',stroke='#cfbc92',sw=90 if p else 65)
   s.action+=group(ellipse(w*.65,h*.18,w*.13,h*.025,'#dde5d5')+ellipse(w*.71,h*.16,w*.07,h*.035,'#dde5d5'),'hill-cloud')
   s.move('hill-cloud',{'x':-w*.05},{'x':w*.05},why='A cloud crosses the open hillside while the still traveler observes the new place; this is physical weather, not simulated character walking.')
  elif kind=='platform':
   s.bg+=rect(0,h*.30,w,h*.37,'#e6dfc9')+rect(0,h*.34,w,45,INK)
   s.fg=rect(0,floor,w,h-floor,'#455c64')+path(f'M0 {floor+30}H{w}',stroke=GOLD,sw=13)+path(f'M0 {floor+120}H{w}',stroke='#b6c4bf',sw=10)
  else:
   s.bg=rect(0,0,w,h,sky)+rect(w*.10,h*.24,w*.80,25,INK)+path(f'M{w*.14} {h*.24}V{floor}M{w*.86} {h*.24}V{floor}',stroke=INK,sw=21)+rect(w*.22,h*.31,w*.54,h*.32,'#adc6c5',5)+rect(0,floor,w,h-floor,'#5c7178')
   s.fg=rect(0,h*.94,w,h*.06,'#354e5e')
 elif kind=='concept':
  s.bg=rect(0,0,w,h,'#213b4b')+circle(w*.73,h*.25,w*.29,'#2b4958')+path(f'M0 {h*.76}Q{w*.4} {h*.62} {w} {h*.75}',stroke='#3b5c69',sw=10)
  s.fg=rect(0,h*.93,w,h*.07,'#18303e')
 else:
  s.bg=rect(0,0,w,h,wall)+rect(0,floor,w,h-floor,'#a58b70' if time=='day' else '#695763')
  s.bg+=rect(w*.68,h*.16,w*.24,h*.36,sky,6)+path(f'M{w*.80} {h*.16}V{h*.52}',stroke='#f2e0bb' if time=='day' else '#8a777d',sw=14)
  if time=='night':s.bg+=circle(w*.84,h*.25,28,'#d9d9c3')
  if kind in ('desk','workshop','journal'):
   for k in range(3):s.bg+=rect(w*(.05+k*.16),h*.14,w*.10,h*.20,['#ac9479','#8ba899','#b89276'][k],4)
  if kind=='journal':
   s.bg+=path(f'M{w*.15} {h*.70}V{h*.36}L{w*.36} {h*.25}',stroke='#d0a569',sw=16)+ellipse(w*.36,h*.25,76,30,GOLD)+poly([(w*.3,h*.27),(w*.42,h*.27),(w*.85,h*.80),(w*.13,h*.80)],'#8f7858')
  s.fg=poly([(0,h),(w*.03,h*.92),(w*.94,h*.92),(w,h)],'#7c624e' if time=='day' else '#57474b')
 s.color_direction={'version':1,'name':kind+'-'+time,'reason':'Physical source, weather and narrative time determine material colors; concepts have an explicitly separate analytical field.','continuity':'Stable head/hair silhouettes identify the same people; green identifies remembered event boundaries; keep the physical light coherent.','context':{'mode':'diagram' if kind=='concept' else 'physical','time':'not-applicable' if kind=='concept' else ('day' if time=='rain' else time),'light_source':'Neutral analytical light' if kind=='concept' else 'Visible warm desk lamp and dark night window' if time=='night' else 'Visible low dusk sky and warm room practicals' if time=='dusk' else 'Overcast daylight' if time=='rain' else 'Daylight from the visible sky/window','sky_colors':[] if kind=='concept' else [sky]},'protected':[RUST,GREEN,VIOLET],'roles':{'background':{},'action':{},'foreground':{},'overlay':{}}}
 return floor


def actor(s,mode='notice',name='linh',x=.32,facing='right',seated=False,prop=None):
 # Stationary people use licensed illustrations, never the rejected bent-leg rig.
 floor=s.h*(.79 if s.p else .84);height=720 if s.p else 650
 stance='seated' if seated else 'standing'
 if seated:height=530 if s.p else 470
 instance='person-'+name
 body,receipt=illustration(name+'-'+stance,s.w*x,floor,height,facing=facing,instance=instance)
 # The sitting artwork's hips need a visible stool; its feet remain on the floor.
 if seated:
  direction=1 if facing=='right' else -1
  seatx=s.w*x-direction*height*.20;seaty=floor-height*.34
  s.action+=rect(seatx-55,seaty,110,16,'#7a604d',8)+path(f'M{seatx-40} {seaty+16}V{floor}M{seatx+40} {seaty+16}V{floor}',stroke='#594e46',sw=12)
 s.action+=body;s.people.append(receipt)
 if mode in ('coffee','work','clay'):
  xx=s.w*(.62 if s.p else .53);yy=s.h*.68
  delta=24 if s.p and mode=='coffee' else 35
  table=rect(xx-105,yy+delta,210,20,'#956d4f',7)+path(f'M{xx-80} {yy+delta+20}V{floor}M{xx+80} {yy+delta+20}V{floor}',stroke='#594e46',sw=12)
  s.action+=group(table,'coffee-table') if s.p and mode=='coffee' else table
  if mode=='coffee':
   if s.p:
    s.action+=group(cup(xx,yy,1.0),'coffee-cup')
    s.contacts.append({'target':'.coffee-cup','support':'.coffee-table','at':.7,'reason':'The cup saucer rests on the real tabletop; the calendar clears its rim.'})
   else:s.action+=cup(xx,yy,1.0)
   name='coffee-steam';s.action+=group(path(f'M{xx} {yy-85}q-25 -30 0 -60',stroke=PAPER,sw=5),name)
   s.move(name,{'y':8,'opacity':.25},{'y':-20,'opacity':.8},why='Warm coffee gives off steam beside the calendar; the still illustration is not claimed to move its hand.')
  elif mode=='work':
   s.action+=rect(xx-70,yy-90,140,125,'#a9b391',6)
   s.action+=group(poly([(xx-85,yy-90),(xx,yy-175),(xx+85,yy-90)],RUST),'model-roof')
   s.move('model-roof',{'y':-75},{'y':0},why='The model roof settles onto the supported walls; the next insert shows the construction detail.')
  else:
   s.action+=group(bowl(xx,yy+15,.8),'clay-result')
   s.move('clay-result',{'scaleY':1.15},{'scaleY':.8},why='Soft clay settles into the crooked bowl; the authored hand-and-clay insert supplies the action.')
 return receipt


def cutout_memory(s,kinds,caption=None):
 w,h,p=s.w,s.h,s.p;pw=w*(.30 if p else .22);ph=230 if p else 255
 for k,kind in enumerate(kinds):
  xx=w*(.12+k*.25) if p else w*(.14+k*.26);yy=h*(.38+(k%2)*.10)
  s.action+=group(photo(xx,yy,pw,ph,kind),'recall-'+str(k));s.move('recall-'+str(k),{'opacity':0,'y':35},{'opacity':1,'y':0},k*.12,.65+k*.12,why='A distinct remembered event becomes available, rather than a new decorative card.')
 if caption:words(s,w*(.43 if p else .5),h*.72,caption,30)


def shelter_rain(s):
 # Covered people stay dry: rain is outside the roof footprint or above it.
 for k,(xx,yy,drop,travel) in enumerate([(x,y,65,95) for x in (.025,.07,.94,.98) for y in (.28,.51)]+[(x,.025,65,20) for x in (.3,.56,.78)]):
  name='rain-'+str(k)
  s.action+=group(path(f'M{s.w*xx} {s.h*yy}l-17 {drop}',stroke='#cfdfdf',sw=5),name)
  s.move(name,{'y':0},{'y':travel},why='Rain falls beyond the shelter roof; the waiting person remains under cover.')


def timepiece(s,x,y,r=100):
 name='clock-seconds-'+str(sum('clock-seconds-' in m['target'] for m in s.motions))
 s.move(name,{'rotation':0},{'rotation':180},pivot=[x,y],why='The physical clock keeps regular time; equal intervals use identical hand travel, rather than an age-dependent speed change.')
 return clock(x,y,r)+group(path(f'M{x} {y}v{-r*.82}',stroke=RUST,sw=8),name)+circle(x,y,8,RUST)


def draw(index,variant,fmt,lang):
 s=Frame(fmt,SPACES[index],lang=lang,title='');w,h,p=s.w,s.h,s.p;x=w*(.43 if p else .50);y=h*(.49 if p else .52);en=lang=='en';detail=variant>0
 def t(vi,eng):return eng if en else vi
 def g(body,name):s.action+=group(body,name)
 def move(name,a,b,start=0,end=1):s.move(name,a,b,start,end,why=REVEALS[index][min(variant,2)])
 if index==0:
  if not detail:
   world(s,'shelter','rain');actor(s,'wait',x=.35);s.action+=timepiece(s,w*.76,h*.35,100)
   shelter_rain(s)
  else:
   world(s,'desk');s.action+=cup(w*.2,y+230,1.7)+rect(w*.39,y-250,w*.43,430,PAPER,15,INK,5)
   for k,month in enumerate(['01','04','08','12']):
    g(rect(w*.42,y-200,w*.37,300,PAPER,7)+label(w*.60,y-15,month,120,RUST,w*.34),'month-'+str(k));move('month-'+str(k),{'opacity':1 if k==0 else 0,'y':0},{'opacity':1 if k==3 else 0,'y':-120 if k<3 else 0},k*.17,.42+k*.17)
   words(s,x,h*.27,t('Một năm… biến đâu mất?','Where did the year go?'),42,back=True)
 elif index==1:
  world(s,'desk')
  if not detail:
   actor(s,'coffee',seated=True,prop='cup',x=.27);s.action+=rect(w*(.50 if p else .60),h*.40,w*.24,h*(.20 if p else .24),PAPER,10,INK,5)+label(w*(.62 if p else .72),h*.51,t('THÁNG 1','JANUARY'),34,INK,w*.22)
  else:
   s.action+=cup(w*.23,y+190,1.65)+rect(w*.40,y-230,w*.43,400,PAPER,14,INK,5)
   for k,month in enumerate(['01','06','12']):
    g(rect(w*.42,y-190,w*.39,280,PAPER,5)+label(w*.61,y-10,month,115,RUST,w*.35),'month-'+str(k));move('month-'+str(k),{'opacity':1 if k==0 else 0},{'opacity':1 if k==2 else 0},k*.22,.4+k*.22)
 elif index==2:
  world(s,'concept');s.bg+=rect(0,h*.27,w*.48,h*.50,'#667f8b')+rect(w*.52,h*.27,w*.48,h*.50,'#9a816e')
  s.action+=timepiece(s,w*.24,y,140)+notebook(w*.61,y-150,w*.28,310)
  words(s,w*.24,h*.30,t('Đang sống','Living it'),32,w*.36);words(s,w*(.67 if p else .73),h*.30,t('Nhìn lại','Looking back'),32,w*.36)
  g(path(f'M{w*.46} {y}H{w*.56}',stroke=GOLD,sw=10),'separate');move('separate',{'opacity':0},{'opacity':1})
 elif index==3:
  world(s,'shelter','rain')
  if not detail:actor(s,'wait',x=.37);s.action+=clock(w*.76,h*.34,90)
  else:
   s.action+=clock(x,y,190);g(path(f'M{x} {y}v-130',stroke=RUST,sw=12),'minute');s.move('minute',{'rotation':0},{'rotation':60},pivot=[x,y],why='The same minute progresses while the wait feels long.')
  shelter_rain(s)
 elif index==4:
  world(s,'workshop')
  if not detail:
   actor(s,'work',seated=True,x=.26);s.action+=clock(w*.81,h*.28,80)+rect(w*.48,h*.59,w*.20,h*.18,'#8b9d82',4)+rect(w*.53,h*.65,w*.055,h*.12,GREEN,2)
  else:
   s.action+=rect(w*.13,y+180,w*.74,30,'#765d48',5)+rect(x-150,y-10,300,190,'#a9b391',7)
   g(poly([(x-185,y),(x,y-160),(x+185,y)],RUST),'roof');move('roof',{'y':-90},{'y':0},end=.74)
   g(path(f'M{x+220} {y-230}L{x+90} {y-150}',stroke=RUST,sw=35)+ellipse(x+80,y-145,30,20,SKIN),'hand');move('hand',{'y':-85},{'y':0},end=.74)
   s.action+=clock(w*.82,h*.27,90)
 elif index in (5,6,7,13,16,27):
  if index in (6,7) and variant in (0,1) or index==13 and variant==0:
   kind='platform' if variant==0 and index!=13 else 'hill';floor=world(s,kind)
   if kind=='platform':
    train=rect(-w*.13,h*.36,w*.94,h*.32,'#d0cbb1',15,INK,6)+rect(-w*.13,h*.39,w*.94,26,GREEN)
    for k in range(5):train+=rect(w*(.03+k*.17),h*.45,w*.11,h*.14,'#6d9aab',8)
    g(train,'train');move('train',{'x':0},{'x':w*.62})
   else:actor(s,'notice',x=.30)
   if index==13:s.action+=clock(w*.79,h*.28,80)
   if index==7:words(s,x,h*(.22 if p else .11),t('Đổi nơi · đổi hoạt động','New place · new activity'),34,back=True)
  elif index==16 and variant==0:
   world(s,'desk');s.action+=rect(w*.15,h*.25,w*.68,h*.26,GREEN,6)+path(f'M{w*.25} {h*.36}H{w*.65}M{w*.25} {h*.43}H{w*.54}',stroke=PAPER,sw=8)
   actor(s,'listen',seated=True,x=.25)
   g(path(f'M{w*.25} {h*.48}H{w*.54}',stroke=PAPER,sw=8),'classroom-line');move('classroom-line',{'scaleX':.05},{'scaleX':1})
   words(s,x,h*(.21 if p else .11),t('Một lớp học mới','A new classroom'),34,back=True)
  else:
   world(s,'journal' if index in (5,27) else 'concept','day')
   if index in (5,27):s.action+=notebook(w*.10,y-280,w*.77,610)
   kinds={5:['station','flower','dinner'],6:['dinner'],7:['station','hill','dinner'],13:['station','hill','dinner'],16:['bike','village'],27:['flower','bowl','dinner']}[index]
   cutout_memory(s,kinds)
   if index==7:words(s,x,h*.24,t('Những chương khác nhau','Distinct chapters'),36,back=True)
 elif index==8:
  world(s,'concept');s.action+=rect(w*.12,h*.27,w*.76,h*.37,'#142c3a',15)+rect(w*.15,h*.30,w*.70,h*.25,'#b3ccc7',5)+photo(w*.38,h*.33,w*.25,h*.20,'station')
  words(s,x,h*.24,t('Thí nghiệm video · minh họa','Event-video task · illustration'),30)
  for k,text in enumerate([t('Nhớ ranh giới','Recall boundaries'),t('Ước lượng thời gian','Estimate duration')]):
   xx=w*.14 if p else w*(.11+k*.41);yy=h*(.53+k*.07) if p else h*.69;ww=w*(.60 if p else .35)
   g(rect(xx,yy,ww,100,[GREEN,VIOLET][k],12)+label(xx+ww/2,yy+60,text,30,PAPER,ww-35),'task-'+str(k));move('task-'+str(k),{'opacity':0,'y':25},{'opacity':1,'y':0},k*.3,.6+k*.3)
 elif index==9:
  world(s,'desk');mode=variant%3
  if mode==0:
   s.bg+=rect(w*.62,h*.28,w*.20,h*.46,'#475a60',20)+rect(w*.64,h*.35,w*.16,h*.11,'#9bbcaf',8)
   g(rect(w*.25,y-20,w*.19,130,GREEN,14)+rect(w*.27,y+5,w*.15,20,PAPER)+path(f'M{w*.10} {y+60}H{w*.25}',stroke=RUST,sw=50),'travel-card');move('travel-card',{'x':0},{'x':w*.27},end=.7)
  elif mode==1:
   s.action+=rect(w*.14,h*.22,w*.72,h*.57,INK,8)
   for k in range(2):
    xx=w*(.16+k*.35);g(rect(xx,h*.24,w*.33,h*.53,['#a8b7b2','#bdc6bf'][k],3),'door-'+str(k));move('door-'+str(k),{'x':-w*.23 if k==0 else w*.23},{'x':0})
  else:
   s.action+=rect(w*.19,h*.28,w*.62,h*.36,INK,14)+rect(w*.22,h*.31,w*.56,h*.28,'#8eb3b8',6)+path(f'M{x} {h*.64}V{h*.73}M{w*.32} {h*.74}H{w*.68}',stroke=INK,sw=25)
   g(rect(w*.25,h*.81,w*.50,55,'#ced3be',8),'keyboard');move('keyboard',{'y':40,'opacity':0},{'y':0,'opacity':1})
 elif index==10:
  world(s,'concept')
  for k in range(5):
   xx=w*(.08+k*.17);yy=y-150+(k%2)*50;body=rect(xx,yy,w*.16,220,'#c6d2bd',8,INK,4)+rect(xx+20,yy+35,w*.12,70,GREEN,5)+path(f'M{xx+25} {yy+145}h{w*.10}M{xx+25} {yy+172}h{w*.08}',stroke='#879c8b',sw=8)
   g(body,'weekday-'+str(k));move('weekday-'+str(k),{'x':0,'y':0},{'x':x-w*.08-xx,'y':y-100-yy},k*.06,.75+k*.045)
  words(s,x,h*.76,t('“Lại một tuần như mọi tuần”','“Another ordinary week”'),36,back=True)
 elif index in (11,12,14,21,28):
  world(s,'concept')
  if index==11:
   for k in range(2):
    xx=w*(.25+.48*k);s.action+=timepiece(s,xx,h*.35,125)+path(f'M{xx-w*.17} {h*.59}H{xx+w*.17}',stroke=PAPER,sw=7)
    g(rect(xx-w*.17,h*.58,w*.34,16,GOLD,3),'elapsed-'+str(k));move('elapsed-'+str(k),{'scaleX':0},{'scaleX':1})
    for j in range(4 if not k else 1):
     px=xx+w*(-.12+j*.08) if not k else xx;g(rect(px-20,h*.61,40,65,GREEN,5),'memory-'+str(k)+str(j));move('memory-'+str(k)+str(j),{'opacity':0},{'opacity':1},j*.1,.6+j*.1)
   words(s,x,h*.23,t('Cùng giờ · khác hồi tưởng','Same clock time · different recall'),34)
   words(s,x,h*.78,t('Mô hình minh họa, không phải phép đo não','Illustration, not a brain measurement'),28)
  elif index==14:
   s.action+=timepiece(s,w*.25,y,150)
   for k in range(5):
    xx=w*(.46+k*.075);body=rect(xx,y-130,w*.064,240,PAPER,3)+rect(xx+6,y-90,w*.064-12,150,GREEN,2)
    g(body,'film-'+str(k));move('film-'+str(k),{'opacity':1},{'opacity':.12 if k%2 else 1},k*.1,.60+k*.095)
   words(s,x,h*.26,t('Đồng hồ không tăng tốc','The clock did not speed up'),38,back=True)
  elif index==12:
   s.action+=clock(w*.25,y,100)+notebook(w*.55,y-160,w*.28,340)
   if detail:s.action+=photo(w*.62,y-100,w*.16,180,'flower')
   for k,tx in enumerate([t('Chú ý','Attention'),t('Cảm xúc','Emotion'),t('Cách hỏi và nhớ','Question & recall')]):
    words(s,w*((.20+k*.22) if p else (.18+k*.30)),h*.27,tx,30,w*(.21 if p else .25))
   g(ellipse(w*.24,y,w*.18,h*.20,'#e0b969'),'attention-pool');move('attention-pool',{'opacity':.22,'x':0},{'opacity':.32,'x':w*.40})
  elif index==21:
   s.action+=timepiece(s,w*.70,y,160);actor(s,'remember',x=.28)
   words(s,x,h*(.23 if p else .11),t('Tuổi tác ≠ nút tăng tốc','Age ≠ an accelerator'),38,back=True)
  else:
   s.bg+=rect(0,h*.29,w*.48,h*.46,'#718d98')+rect(w*.52,h*.29,w*.48,h*.46,'#9d816b');s.action+=timepiece(s,w*.24,y,145)+notebook(w*.59,y-130,w*.29,300)
   for k,tx in enumerate([t('Chú ý','Attention'),t('Ghi nhớ','Encoding'),t('Hồi tưởng','Recall')]):
    words(s,w*((.20+k*.22) if p else (.18+k*.30)),h*.25,tx,30,w*(.21 if p else .25))
   words(s,x,h*.78,t('Tuổi không phải lời giải duy nhất','Age alone is not the whole answer'),30)
   g(path(f'M{w*.39} {y}Q{x} {y-80} {w*.61} {y}',stroke=GOLD,sw=12),'answer-link');move('answer-link',{'opacity':0,'scaleX':.1},{'opacity':1,'scaleX':1},start=.20,end=.85)
 elif index==15:
  world(s,'desk');actor(s,'remember',x=.26)
  s.action+=rect(w*.50,h*.31,w*.35,h*.35,PAPER,12,INK,5)+label(w*(.60 if p else .68),h*.48,'20 → 80?',56,RUST,w*.30)+timepiece(s,w*.68,h*.71,80)
  words(s,x,h*(.21 if p else .11),t('Lớn tuổi là thời gian chạy nhanh?','Does older mean faster time?'),36,back=True)
 elif index==17:
  world(s,'desk');s.action+=notebook(w*.12,y-220,w*.74,500)
  words(s,x,h*.25,t('Hợp lý… nhưng chưa đủ','Plausible… but not enough'),36,back=True)
  for k,tx in enumerate([t('Một ngày?','One day?'),t('Mười năm?','A decade?')]):
   xx=w*(.29+k*(.32 if p else .36));g(rect(xx-w*.13,y-100,w*.26,200,[GREEN,VIOLET][k],10)+label(xx,y,tx,31,PAPER,w*.23),'interval-'+str(k));move('interval-'+str(k),{'opacity':0,'y':30},{'opacity':1,'y':0},k*.25,.65+k*.25)
 elif index==18:
  world(s,'concept');actor(s,'notice',name='linh',x=.20);actor(s,'remember',name='older',x=.74,facing='left')
  g(label(x,h*.28,'120',110,PAPER,w*.5),'sample-size');move('sample-size',{'opacity':.2},{'opacity':1},end=.8)
  words(s,x,h*.39,t('người · tuổi 20–91','people · ages 20–91'),32)
  words(s,w*(.49 if p else .5),h*(.50 if p else .76),t('Tuổi ↔ cảm giác mười năm trôi nhanh','Age ↔ perceived decade passage'),28 if p else 30,w*(.26 if p else .76))
 elif index==19:
  world(s,'concept')
  if not detail:
   actor(s,'remember',name='older',x=.27);s.action+=photo(w*.55,h*.32,w*.29,h*.27,'flower')
   g(rect(w*.55,h*.32,w*.29,h*.27,PAPER,5),'memory-cover');move('memory-cover',{'opacity':1,'scaleX':1},{'opacity':0,'scaleX':0})
  else:
   s.action+=photo(w*.18,h*.28,w*.62,h*.40,'flower')
   g(flower(x,h*.58,1.8),'vivid-flower');s.move('vivid-flower',{'rotation':-12},{'rotation':12},pivot=[x,h*.58],why='A vivid flower detail remains accessible; a gentle, rooted movement represents the recalled scene, not a count of memories.')
  words(s,x,h*(.23 if p else .11),t('Ít kỷ niệm → nhanh hơn?','Fewer memories → faster?'),36,back=True)
  g(path(f'M{w*.20} {h*(.27 if p else .12)}L{w*.77} {h*(.30 if p else .15)}',stroke=RUST,sw=10),'shortcut');move('shortcut',{'scaleX':0},{'scaleX':1},start=.35)
  words(s,x,h*(.29 if p else .78),t('Nghiên cứu không tìm thấy liên hệ ấy','This study did not find that link'),29,back=p)
 elif index==20:
  world(s,'concept');s.action+=rect(w*.12,h*(.30 if p else .32),w*.76,h*(.13 if p else .18),GREEN,12)+rect(w*.12,h*(.55 if p else .64),w*.76,h*(.10 if p else .13),VIOLET,12)
  words(s,x,h*(.37 if p else .41),t('Ghi nhớ thông tin mới','New-information encoding'),34)
  words(s,x,h*(.60 if p else .72),t('Cảm giác về mười năm','Perceived decade passage'),32)
  for k in range(5):g(circle(x,h*((.45+k*.016) if p else (.52+k*.022)),7,PAPER),'association-'+str(k));move('association-'+str(k),{'opacity':0},{'opacity':1},k*.1,.5+k*.1)
  words(s,x,h*.25,t('Liên hệ chưa phải nguyên nhân','Association is not causation'),32)
  note=t('Chưa chứng minh nguyên nhân','Causation not established') if detail else t('Liên hệ thống kê','Statistical association')
  g(rect(w*.15,h*(.44 if p else .515),w*.70,h*(.08 if p else .11),PAPER,10)+label(x,h*(.49 if p else .58),note,30,INK,w*.63),'study-note');move('study-note',{'x':-w*.16},{'x':0})
 elif index==22:
  if not detail:
   world(s,'desk')
   # A familiar work bag and warm meal share a real supported surface.
   # The old floating cover barely changed in the narrow crop.
   base=y+150;bx=w*.70
   s.bg+=rect(w*.10,base,w*.78,25,'#956d4f',6)+path(f'M{w*.14} {base+25}V{h*.79}M{w*.84} {base+25}V{h*.79}',stroke='#594e46',sw=16)
   s.action+=rect(w*.18,y-180,w*.30,330,GREEN,22)+path(f'M{w*.23} {y-180}v-35h{w*.18}v35',stroke=INK,sw=12)
   s.action+=path(f'M{bx-140} {base-100}Q{bx-130} {base} {bx-70} {base}H{bx+70}Q{bx+130} {base} {bx+140} {base-100}Z','#b87054',INK,5)+ellipse(bx,base-100,140,30,'#69483e')
   g(path(f'M{bx-35} {base-150}q-25 -30 0 -60M{bx+35} {base-150}q25 -30 0 -60',stroke=PAPER,sw=8),'meal-steam');move('meal-steam',{'y':20,'opacity':.3},{'y':-45,'opacity':.8})
  else:
   world(s,'bedroom','night');s.action+=rect(w*.13,h*.59,w*.74,h*.17,'#737b91',20)+rect(w*.15,h*.58,w*.19,h*.07,PAPER,18)+rect(w*.18,h*.76,25,h*.09,INK)+rect(w*.78,h*.76,25,h*.09,INK)+ellipse(w*.26,h*.61,w*.055,h*.035,SKIN)
   g(ellipse(w*.53,h*.65,w*.23,h*.07,'#aab8b1'),'blanket');move('blanket',{'scaleY':.50},{'scaleY':1.02},end=.95)
   words(s,x,h*.27,t('Làm việc · nghỉ ngơi · chăm sóc','Work · rest · care'),35,back=True)
 elif index in (23,29):
  floor=world(s,'park','dusk' if index==29 else 'day')
  if not detail:
   actor(s,'notice' if index==23 else 'remember',x=.67,facing='left')
   for k in range(3):
    xx=w*(.15+k*.11);g(flower(xx,h*.66,.9),'stem-'+str(k));s.move('stem-'+str(k),{'rotation':-10},{'rotation':10},pivot=[xx,h*.66],why='A breeze moves the flowers Linh notices while their stems stay attached to the trellis.')
   s.action+=path(f'M{w*.11} {h*.66}H{w*.50}M{w*.15} {h*.66}V{floor}M{w*.46} {h*.66}V{floor}',stroke='#71644c',sw=10)
  else:
   s.action+=path(f'M{w*.16} {h*.77}H{w*.77}M{w*.23} {h*.77}V{floor+100}M{w*.70} {h*.77}V{floor+100}',stroke='#71644c',sw=15)
   for k in range(3):
    xx=w*(.23+k*.21);g(flower(xx,h*.74,1.7 if p else 1.8),'flower-'+str(k));s.move('flower-'+str(k),{'rotation':-10},{'rotation':10},pivot=[xx,h*.74],why='The noticed flower moves around its rooted stem, rather than floating as a rigid decorative card.')
   if index==29:words(s,x,h*.27,t('Dành chỗ cho điều muốn nhớ','Room for what you want to remember'),35,back=True)
 elif index==24:
  world(s,'workshop')
  if not detail:
   actor(s,'clay',seated=True,x=.26)

  else:
   yy=y+170;s.action+=rect(w*.13,yy+55,w*.74,35,'#755846',6)+ellipse(x,yy+35,w*.26,45,'#b9a17b')
   g(rect(x-75,yy-165,150,190,'#bf8964',38),'clay');move('clay',{'scaleY':1,'opacity':1},{'scaleY':.45,'opacity':0},end=.72)
   g(bowl(x,yy,1.6),'bowl');move('bowl',{'opacity':0},{'opacity':1},start=.35,end=.80)
   g(path(f'M{x+200} {yy-160}L{x+85} {yy-65}',stroke=RUST,sw=45)+ellipse(x+65,yy-50,38,26,SKIN),'hand');move('hand',{'x':70},{'x':0},end=.60)
 elif index==25:
  world(s,'dinner','dusk')
  if not detail:
   actor(s,'listen',seated=True,x=.23);actor(s,'listen',name='friend',seated=True,x=.78,facing='left')
   floor=h*(.79 if p else .84);top=h*.63
   # Visible table legs belong to the table, behind the seated people.
   s.bg+=rect(w*.34,top,w*.32,20,'#956d4f',5)+path(f'M{w*.36} {top+20}V{floor}M{w*.64} {top+20}V{floor}',stroke='#594e46',sw=13)
   s.action+=bowl(w*.50,top-6,.65)
   g(path(f'M{x} {top-50}q-20 -30 0 -55',stroke=PAPER,sw=5),'dinner-steam');move('dinner-steam',{'y':5,'opacity':.25},{'y':-15,'opacity':.8})
  else:
   top=h*.64
   s.action+=rect(w*.10,top,w*.80,35,'#956d4f',8)+path(f'M{w*.14} {top+35}V{h*.86}M{w*.86} {top+35}V{h*.86}',stroke='#594e46',sw=18)
   # An explicit foreground hand carries the phone; it does not float between people.
   cx=w*.50;cy=top-110
   body=rect(cx-40,cy-70,80,140,INK,12)+rect(cx-28,cy-55,56,95,'#9bb6b9',5)+ellipse(cx+42,cy+25,24,42,SKIN)+path(f'M{cx+60} {cy+45}L{w*.91} {cy+130}',stroke=RUST,sw=48)
   g(body,'put-phone-down');move('put-phone-down',{'y':-70},{'y':40},end=.82)
   words(s,x,h*.24,t('Đặt xuống để thật sự lắng nghe','Put it down. Be here.'),35,back=True)
 elif index==26:
  world(s,'journal','night');s.action+=notebook(w*.12,y-210,w*.73,540)
  for k in range(4):s.action+=path(f'M{w*.16} {y-110+k*70}H{w*.42}',stroke='#b9aa8c',sw=5)
  g(path(f'M{x+35} {y+50}q75 -40 125 8q70 25 130 -4',stroke=RUST,sw=8),'mark');move('mark',{'opacity':0,'scaleX':.05},{'opacity':1,'scaleX':1},start=.10,end=.95)
  g(path(f'M{x+220} {y+110}L{x+125} {y+45}',stroke=RUST,sw=38)+ellipse(x+113,y+32,33,23,SKIN)+path(f'M{x+113} {y+32}l-65 45',stroke=INK,sw=10),'pen-hand');move('pen-hand',{'x':-80},{'x':180},start=0,end=1)
 else:raise ValueError(index)
 return s


def make_plan(project,indices,gsap=None):
 from character_research import verify as verify_character_research
 verify_character_research(project)
 summary=json.loads((project/'summary.json').read_text());timeline=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[];viewers=[]
 for local,index in enumerate(indices):
  cue=timeline['cues'][local];end=timeline['cues'][local+1]['startMs'] if local+1<len(indices) else timeline['durationMs'];duration=end-cue['startMs']
  n=max(2 if index in (0,1,3,4,6,7,9,13,16,22,23,24,25,27,29) else 1,math.ceil(duration/6500))
  edges=[k/n for k in range(n+1)]
  if local==0:edges=[0,min(.28,2300/duration),1] if duration<=10500 else [0,2300/duration,.60,1]
  if index==0:
   source=project
   if not (source/'narration-delivery.json').exists():source=Path(json.loads((project/'audio_provenance.json').read_text())[0]['source'])
   first_end=json.loads((source/'narration-delivery.json').read_text())['phrases'][0]['segments'][0]['endMs']
   if 0<first_end<=3000:edges[1]=first_end/duration
  local_shots=[]
  for variant,(a,b) in enumerate(zip(edges,edges[1:])):
   s=draw(index,variant,fmt,summary['language']);sid=f'revised-{index:02d}-{variant}';reveal=REVEALS[index][min(variant,2)]
   # Different views reveal different facts. We do not add a uniform drift to every shot.
   graph=s.title_free(project,sid,REVEALS[index][0],reveal if variant else REVEALS[index][1],summary['beats'][local]['narration'])
   if s.people:
    graph['layers'][1]['provenance']='Open Peeps illustrations by Pablo Stanley, CC0-1.0, combined with original setting/object drawings. See licensed-people.json and pinned source manifest.'
   if index in (2,28):
    # Read the lived clock first, then the retrospective journal. The return in
    # the ending deliberately resolves the opening comparison.
    focus_x=.47 if variant==0 else .53
    graph['camera_path']={'from':{'cx':focus_x,'cy':.5,'zoom':1.10 if variant==0 else 1.25},'to':{'cx':focus_x,'cy':.5,'zoom':1.25 if variant==0 else 1.10},'reason':'Move attention from the experienced clock to retrospective reconstruction in the journal, then recover the two-field comparison. '+reveal}
   if index==14 and fmt=='tiktok':
    graph['camera_path']={'from':{'cx':.47 if variant==0 else .53,'cy':.5,'zoom':1.10 if variant==0 else 1.22},'to':{'cx':.53 if variant==0 else .47,'cy':.5,'zoom':1.22 if variant==0 else 1.10},'reason':'Read the unchanged physical clock, then inspect the gaps between remembered events; return to the comparison without changing clock speed.'}
   if index==22 and variant==0:
    graph['camera_path']={'from':{'cx':.46,'cy':.5,'zoom':1.10},'to':{'cx':.54,'cy':.5,'zoom':1.25},'reason':'Read the familiar work bag, then the supported warm meal: routine also contains work and care, not only lost time.'}
   if index==16 and variant and not s.people:
    graph['camera_path']={'from':{'cx':.48,'cy':.48,'zoom':1.05},'to':{'cx':.53,'cy':.5,'zoom':1.20},'reason':'Inspect the recalled bicycle and unfamiliar place as distinct first experiences; finish on the new place rather than holding two static cards.'}
   if s.people:
    focus={0:(.52,.43),1:(.48,.57),3:(.52,.42),4:(.48,.54),6:(.40,.48),7:(.46,.48),13:(.48,.48),15:(.52,.46),16:(.43,.49),18:(.50,.49),19:(.52,.46),21:(.52,.47),23:(.48,.51),24:(.46,.57),25:(.50,.58),29:(.50,.48)}[index]
    graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':max(.46,min(.54,focus[0])),'cy':max(.46,min(.54,focus[1])),'zoom':1.10},'reason':'Approach the specific static illustrated person and their noticed object; the source figure itself remains still. '+reveal}
   if index in (0,1,3,4,23,24,26,27,29) and variant:
    graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.49,'cy':.51,'zoom':1.06},'reason':'A restrained approach to the newly revealed tactile detail: '+reveal}
   shot={'id':sid,'role':'hook' if local==0 and variant==0 else 'ending' if local==len(indices)-1 else 'b-roll' if index in (1,6,9,16,23,24,25,26,27) else 'action',
    'subject':SPACES[index]+' '+('physical action' if variant==0 else 'consequence/detail'), 'action':reveal,'new_information':reveal,'visual_family':SPACES[index]+'-'+str(variant),
    'motivation':summary['beats'][local]['narration'],'weight':b-a,'set':SPACES[index],'light':'night' if s.color_direction['context']['time'] in ('night','dusk') else 'day','emotion':'curious','pose':'rest',
    'framing':'medium' if s.people else 'wide' if variant==0 else 'insert','palette':'lived-time','scene_graph':graph,'motion':[sliced_motion(m,a,b) for m in s.motions],
    'lighting':{'source':'lamp' if index==26 or index==22 and variant else 'ambient','side':'left','color':'#edc17e' if index in (25,26,29) else '#dce8e5','intensity':.02,'reason':s.color_direction['context']['light_source']},
    'camera':{'view':'front','axis':'neutral','reason':'Show noticed object, motivated physical action and consequence. '+reveal},
    'acting':{'intent':reveal,'eyeline':'Static illustration establishes the person; causal object inserts show the narrated action. No animated gaze or articulated acting is claimed.','continuity':'Linh retains the same Open Peeps medium-bangs head; friend short hair, older adult grey hair; one narrator, illustrative people, not real participants.','object_action':REVEALS[index][0]+' → '+reveal},
    'transition':'dissolve' if variant==0 and local and index in (5,13,23,26,29) else 'cut','transition_ms':240,'transition_reason':'A new observation earns the cut; a dissolve only marks remembering or a change in physical time.'}
   if s.people:shot['licensed_people']=s.people
   if duration*(b-a)>7000:shot['hold_reason']='Continue a complete physical/reflective action without resetting it; this hold remains bounded to eleven seconds.'
   local_shots.append(shot)
  shots.append(local_shots);viewers.append({'beat':local,'global_beat':index,'question':REVEALS[index][0],'answer_or_new_evidence':REVEALS[index][1:],'shot_ids':[s['id'] for s in local_shots],'delivery_intent':summary['beats'][local]['delivery']['intent']})
 base_path=ROOT/'outputs/time-compression'/summary['language']/'youtube/project/input-plan.json';base=json.loads(base_path.read_text())
 direction=base['direction'];direction['script']['opening_question']=summary['beats'][0]['narration']
 direction['script']['beats']=[{'purpose':REVEALS[i][1],'visual_evidence':' → '.join(REVEALS[i]),'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]
 direction['claims']=[c for c in direction['claims'] if int(c['id'].split('-')[-1]) in indices]
 for c in direction['claims']:
  if c['id']=='claim-0':c['text']=summary['beats'][0]['narration']
 direction['sets']={SPACES[i]:{'kind':'custom','identity':'Original scene-specific lived-time staging: '+SPACES[i],'continuity':'Native supported geometry, source-led physical light; licensed consistent people and stable object identity.','layers':['Specific architecture/weather or explicitly analytical space','Acted task, object and causal change','Floor/table/foreground providing scale and support']} for i in indices}
 direction['palettes']={'lived-time':{'wall':'#dfcfaf','floor':'#a58b70','sky':SKY,'trim':RUST,'meaning':'Physical daylight/rain/dusk/night, tactile surfaces and a separate dark analytical field; no arbitrary hue quota.'}}
 plan={'character_research_version':1,'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':CAST,'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,project/'input-plan.json',gsap)
 (project/'viewer-plan.json').write_text(json.dumps({'version':1,'summary_sha256':digest(project/'summary.json'),'timeline_sha256':digest(project/'timeline.json'),'beats':viewers,'limits':'Authored questions and shot labels do not prove curiosity, emotion or retention.'},ensure_ascii=False,indent=2)+'\n')
 scenes=[]
 for local_shots in shots:
  for shot in local_shots:
   if not shot.get('licensed_people'):continue
   file=shot['scene_graph']['layers'][1]['svg_asset'];r=ET.parse(project/file).getroot()
   for person in shot['licensed_people']:
    node=next(n for n in r.iter() if person['instance'] in n.get('class','').split());person['transform']=node.get('transform')
   scenes.append({'shot':shot['id'],'file':file,'sha256':digest(project/file),'people':shot['licensed_people']})
 (project/'licensed-people.json').write_text(json.dumps({'version':1,'manifest_sha256':digest(LIBRARY/'manifest.json'),'scenes':scenes},ensure_ascii=False,indent=2)+'\n')
 verify_people(project)
 print('COMPOSED',project,sum(map(len,shots)),flush=True)


def build(root,gsap=None):
 records=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(30)),gsap);records.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(RANGES,1):
   cut=f'shorts/part-{part:02d}';p=root/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/time-compression/revision/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b})
   make_plan(p,list(range(a,b)),gsap);records.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 path=root/'production-plan.json'
 if path.exists():assert json.loads(path.read_text())['editions']==records,'Do not replace narration after picture revisions without explicit direction'
 else:path.write_text(json.dumps({'editions':records},indent=2)+'\n')


if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=ROOT/'outputs/time-compression-v2');parser.add_argument('--gsap',type=Path);args=parser.parse_args();build(args.root,args.gsap)
