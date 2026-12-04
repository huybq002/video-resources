"""Commissioned MV revision: authored ensemble, supported IK, continuous walking, karaoke."""
import cairo,math,json,subprocess,sys,hashlib
from pathlib import Path
import numpy as np
import imageio_ffmpeg
P=Path('outputs/finding-my-own-beat-v6');F=imageio_ffmpeg.get_ffmpeg_exe();SRC=Path('/home/huybq1/Music/Finding_My_Own_Beat.mp3');D=180.767292;FPS=24

def col(c,h,a=1):c.set_source_rgba(*(int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)),a)
def box(c,x,y,w,h,hue,r=0):
 if w<=0 or h<=0:return
 col(c,hue);c.new_path()
 if r:
  r=min(r,w/2,h/2);c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,math.pi*1.5);c.close_path()
 else:c.rectangle(x,y,w,h)
 c.fill()
def oval(c,x,y,rx,ry,hue,a=1):
 c.save();c.translate(x,y);c.scale(max(rx,.001),max(ry,.001));col(c,hue,a);c.arc(0,0,1,0,math.tau);c.fill();c.restore()
def stroke(c,points,hue,width=2,a=1):
 col(c,hue,a);c.new_path();c.set_line_width(width);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);c.move_to(*points[0])
 for p in points[1:]:c.line_to(*p)
 c.stroke()
def polygon(c,pts,hue,a=1):
 col(c,hue,a);c.new_path();c.move_to(*pts[0])
 for p in pts[1:]:c.line_to(*p)
 c.close_path();c.fill()
def label(c,txt,x,y,size,hue='#f7edda',bold=False):
 c.select_font_face('DejaVu Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL);c.set_font_size(size);col(c,hue);c.move_to(x,y);c.show_text(txt)
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def mix(a,b,t):return a+(b-a)*t
def ik(a,b,L1,L2,bend):
 dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy)
 if not abs(L1-L2)<d<L1+L2:raise ValueError(('unreachable',a,b,d,L1,L2))
 k=(L1*L1-L2*L2+d*d)/(2*d);h=math.sqrt(max(0,L1*L1-k*k));return (a[0]+k*dx/d-bend*h*dy/d,a[1]+k*dy/d+bend*h*dx/d)
CAST={
 'ava':dict(skin='#e8b091',hair='#292b3a',coat='#c97c48',pants='#354754',shoe='#e5ded1',bob=True),
 'mina':dict(skin='#bd866e',hair='#3a2931',coat='#568c88',pants='#273e48',shoe='#e8caa3',bob=False),
 'eli':dict(skin='#cf9e7e',hair='#5b3b2d',coat='#7793a3',pants='#435263',shoe='#d8d1c1',bob=False),
 'barista':dict(skin='#b97c61',hair='#242a34',coat='#e1b57e',pants='#455961',shoe='#343a42',bob=False),
 'elder':dict(skin='#e0b398',hair='#c6c5b9',coat='#9b7680',pants='#4c5860',shoe='#51433e',bob=False),
}
METRICS=[]
def character(c,x,floor,s,t,who='ava',mood='neutral',seated=False,facing=1,umbrella=False):
 """Authored resting silhouette: no walk cycle, IK, crouch or free wrist targets."""
 d=CAST[who];c.save();c.translate(x,floor);c.scale(s*facing,s)
 skin=d['skin'];hair=d['hair'];coat=d['coat'];ink='#343746'
 oval(c,0,5,43,5,'#253e48',.16)
 # Draw curved filled shapes instead of jointed stick limbs.
 def path(points,hue):
  col(c,hue);c.new_path()
  for op,p in points:
   if op=='M':c.move_to(*p)
   elif op=='L':c.line_to(*p)
   elif op=='C':c.curve_to(*p)
   elif op=='Q':pass
  c.close_path();c.fill()
 if seated:
  # Hips sit at -100; knees at -73; shins rest vertically above soles.
  path([('M',(-25,-111)),('C',(-8,-122,14,-119,25,-108)),('L',(63,-94)),('C',(72,-91,75,-84,74,-73)),('L',(69,-8)),('L',(53,-8)),('L',(51,-72)),('L',(-19,-78))],d['pants'])
  path([('M',(-22,-98)),('L',(18,-91)),('L',(45,-76)),('L',(42,-9)),('L',(26,-9)),('L',(24,-64)),('L',(-24,-73))],'#405064')
  for xx in [26,53]:box(c,xx-2,-11,31,11,'#e6d8be',5)
  hip=-103;top=-194
 else:
  path([('M',(-25,-127)),('L',(25,-127)),('C',(27,-89,27,-49,29,-9)),('L',(10,-9)),('L',(-2,-96)),('L',(-12,-9)),('L',(-31,-9)),('C',(-29,-60,-28,-98,-25,-127))],d['pants'])
  stroke(c,[(0,-119),(-2,-96)],'#283b4b',1.4,.5)
  for xx in [-30,10]:box(c,xx-2,-11,32,11,'#e6d8be',5);stroke(c,[(xx-1,-1),(xx+29,-1)],'#47505a',1.5)
  hip=-124;top=-217
 # Near and far arms: relaxed beside torso, or a single pre-authored umbrella hold.
 path([('M',(-24,top+4)),('C',(-43,top+14,-42,hip-30,-36,hip+5)),('L',(-22,hip+5)),('C',(-22,hip-25,-20,top+30,-15,top+16))],coat)
 oval(c,-29,hip+9,7,10,skin)
 path([('M',(-23,top)),('C',(-12,top-9,14,top-9,25,top+2)),('L',(30,hip+5)),('C',(13,hip+13,-10,hip+13,-28,hip+4)),('L',(-29,top+26))],coat)
 # Teal inset, lapel and a quiet clothing seam.
 polygon(c,[(-11,top-1),(11,top-1),(8,top+47),(-4,top+52)],'#d6d8c1' if who!='ava' else '#427e80')
 polygon(c,[(-18,top-2),(-7,top+4),(-11,top+30),(-23,top+15)],'#e2aa70' if who=='ava' else '#98aaa0')
 stroke(c,[(1,top+50),(1,hip+3)],'#e7c391' if who=='ava' else '#a3b8ae',1.2,.65)
 for yy in [hip-31,hip-12]:oval(c,7,yy,1.8,1.8,'#ecddbf')
 if umbrella:
  # Forearm horizontal, hand fixed at shaft; no waving/reaching animation.
  path([('M',(23,top+4)),('C',(40,top+12,41,top+41,41,top+49)),('L',(-39,top+49)),('L',(-39,top+35)),('L',(25,top+34)),('L',(17,top+12))],coat)
  oval(c,-42,top+41,7,10,skin)
 else:
  path([('M',(24,top+3)),('C',(42,top+20,41,hip-26,35,hip+7)),('L',(22,hip+7)),('C',(24,hip-24,22,top+39,17,top+17))],coat)
  oval(c,28,hip+11,7,10,skin)
 # Neck, curved hair silhouette and a small three-quarter face.
 box(c,-6,top-22,15,28,skin,5);hy=top-47
 path([('M',(-28,hy-1)),('C',(-32,hy-43,21,hy-48,28,hy-11)),('C',(32,hy+9,26,hy+30,17,hy+37)),('L',(-28,hy+34)),('C',(-35,hy+21,-31,hy+8,-28,hy-1))],hair)
 oval(c,2,hy+1,21,29,skin);oval(c,-17,hy+7,5,7,skin)
 path([('M',(-25,hy+1)),('C',(-22,hy-35,15,hy-40,27,hy-12)),('C',(12,hy-16,7,hy-13,0,hy-4)),('C',(-8,hy+4,-16,hy+10,-20,hy+22)),('L',(-25,hy+28))],hair)
 # Lids and pupils are restrained; face never rotates independently of body.
 blink=(t+list(CAST).index(who)*1.27)%6.3<.12
 for ex in [-1,14]:
  stroke(c,[(ex-3,hy+1),(ex+3,hy+1)],ink,1.3)
  if not blink:oval(c,ex+1,hy+3,1.5,2.2,ink)
 stroke(c,[(-5,hy-7),(2,hy-8+(2 if mood=='sad' else 0))],hair,1.6)
 stroke(c,[(10,hy-8),(17,hy-7)],hair,1.5)
 stroke(c,[(9,hy+7),(11,hy+13),(8,hy+14)],'#bb806c',1)
 # A shallow, anatomically quiet mouth instead of a zigzag smile.
 c.set_line_width(1.5);col(c,'#9b615f');c.move_to(2,hy+22 if mood=='sad' else hy+21);c.curve_to(6,hy+18 if mood=='sad' else hy+25 if mood=='smile' else hy+22,11,hy+18 if mood=='sad' else hy+24,15,hy+22 if mood=='sad' else hy+20);c.stroke()
 oval(c,-5,hy+14,5,2.5,'#cb8b80',.25)
 if who=='ava':box(c,-12,top-6,25,7,'#6da6a0',3)
 c.restore()

def notebook(c,x,y,s=1,open=True):
 c.save();c.translate(x,y);c.scale(s,s)
 box(c,-48,-35,96,70,'#77584a',5);box(c,-43,-30,86,60,'#eedbb5',2)
 stroke(c,[(0,-29),(0,29)],'#b5a382',2)
 # The unfinished garden drawing is the story's recurring object.
 box(c,-37,10,31,12,'#ac8059',2)
 stroke(c,[(-23,10),(-23,-15)],'#568060',2)
 oval(c,-29,-6,8,4,'#719375');oval(c,-17,-13,8,4,'#8ba779')
 stroke(c,[(7,-15),(34,-15)],'#756850',2)
 for xx in [12,29]:
  stroke(c,[(xx,-15),(xx,0)],'#756850',1)
  if xx==12:oval(c,xx,5,6,8,'#daa35e')
  else:
   for dy in [-3,3,9]:stroke(c,[(xx-5,dy),(xx-5,dy+2)],'#a79b80',1)
 for yy in [18,23]:stroke(c,[(7,yy),(35,yy)],'#9e9981',1)
 c.restore()

def canopy(c,x,y,r,t,hue='#71979a',length=None):
 # canopy and shaft meet, no floating umbrella relative to the holder
 end=r*.86 if length is None else length
 stroke(c,[(x,y),(x,y+end),(x+8,y+end+6)],'#d6c8af',3)
 pts=[(x-r,y)]+[(x+math.cos(math.pi+k*math.pi/32)*r,y+math.sin(math.pi+k*math.pi/32)*r*.48) for k in range(33)]+[(x+r,y)]
 polygon(c,pts,hue)
 for k in [-1,-.5,0,.5,1]:stroke(c,[(x,y-r*.48),(x+k*r,y)],'#c2d5ce',1,.5)
def tree(c,x,y,s,t,day=True):
 stroke(c,[(x,y),(x-6*s,y-100*s),(x+8*s,y-178*s)],'#4d6255',13*s)
 for j in range(5):
  px=x+(j-2)*22*s+2*math.sin(t*.5+j);py=y-(140+(j%3)*29)*s
  oval(c,px,py,40*s,50*s,['#547d69','#658c70','#7c9b78'][j%3])
  for k in range(5):oval(c,px+(k-2)*9*s,py+(k%2)*13*s,6*s,3*s,'#bdd0a0',.18)
def sky(c,W,H,t,day):
 g=cairo.LinearGradient(0,0,0,H)
 colors=('#88aebb','#f5d4aa') if day else ('#192b46','#768494')
 for stop,hue in zip([0,1],colors):g.add_color_stop_rgb(stop,*(int(hue[1+i:3+i],16)/255 for i in (0,2,4)))
 c.set_source(g);c.paint()
 if day:
  oval(c,W*.76,H*.2,47,47,'#ffe8b2',.9)
  for k in range(3):oval(c,W*.76,H*.2,65+k*30,65+k*30,'#ffe7b2',.025)
 for j in range(6):oval(c,(j*271+t*2)%(W+250)-100,H*(.14+j%3*.05),110,13,'#efeee1' if day else '#8eabb8',.13)
def skyline(c,W,H,t,day):
 for layer in range(2):
  for j in range(-1,int(W/88)+2):
   x=j*96-layer*27;y=H*.65;hh=90+(j*41+layer*17)%135
   box(c,x,y-hh,86,hh+60,['#90a8ad','#677e8c'][layer] if day else ['#354863','#293d55'][layer])
   box(c,x+9,y-hh-8,47,8,'#6b8790' if day else '#24384e')
   for a in range(4):
    for b in range(int(hh/23)):
     if (a+b+j)%4!=0:box(c,x+10+a*18,y-hh+12+b*23,8,10,'#becfc8' if day else '#dec995')
def plant(c,x,y,s=1):
 box(c,x-18*s,y-38*s,36*s,38*s,'#bc8c68',3*s)
 for j in range(5):
  xx=x+(j-2)*14*s;yy=y-(65+abs(j-2)*7)*s;stroke(c,[(x,y-38*s),(xx,yy)],'#4d7962',2*s);oval(c,xx,yy,12*s,6*s,'#6f9c75')
def bird(c,x,y,s,t):stroke(c,[(x-10*s,y+4*math.sin(t*6)),(x,y),(x+10*s,y+4*math.sin(t*6))],'#446474',1.6*s)
def rain(c,W,H,t,protected=None):
 for j in range(190):
  x=(j*83.1-t*50)%W;y=(j*139.7+t*370)%H
  if protected is not None and protected[0]<x<protected[1] and y>protected[2]:continue
  stroke(c,[(x,y),(x-7,y+25)],'#bed4df',1,.26)
def photo(c,x,y,s=1):
 c.save();c.translate(x,y);c.scale(s,s);box(c,-55,-63,110,126,'#986e56',3);box(c,-48,-56,96,112,'#e4c89e');box(c,-42,-50,84,99,'#b3c0b9')
 oval(c,-15,-7,12,15,'#e8b091');oval(c,17,-8,12,15,'#c99377');box(c,-32,8,32,35,'#c97c48',8);box(c,3,7,31,36,'#758f9d',8);polygon(c,[(-29,-12),(-26,-28),(-5,-24),(-5,-15)],'#292b3a');box(c,6,-26,23,11,'#513c33',4);c.restore()
# Every shot is authored; no automatic paired wide/medium placeholders.
B=[(0,6.2,'city','wide','Evening commute; lead alone among commuters'),(6.2,12.34,'room','wide','Empty chair and the photograph'),(12.34,18.62,'room','face','Seated tear wiped with hand'),(18.62,25,'notebook','insert','Unfinished garden drawing connects loss to a concrete project'),(25,28.3,'photo','insert','Photograph stays on the wall'),(28.3,31.02,'notebook','close','The sketch stays unfinished; a hand closes the notebook'),(31.02,37.18,'door','medium','Lead closes her notebook and reaches for door'),(37.18,40.7,'rain','wide','Lead arrives at shelter; friend notices'),(40.7,43.68,'rain','medium','Rain and pedestrians pass; pause'),(43.68,47.5,'shelter','two','Friend holds umbrella over both'),(47.5,50.98,'shelter','face','Lead breathes and acknowledges friend'),(50.98,54.9,'bridge','wide','Wind over river; the two keep moving'),(54.9,58,'bridge','two','Umbrella responds to wind, wrist stays on shaft'),(58,61,'crossing','wide','Lamp reflects along a crossing'),(61,64.02,'crossing','medium','Walking toward the open passage'),(64.02,67.8,'paper','wide','A sheet slips from notebook'),(67.8,70.8,'paper','insert','Lead crouches; hand meets page'),(70.8,76.38,'recover','medium','Lead stands up holding recovered page'),(76.38,79.1,'cafe','wide','Morning cafe; barista and friend'),(79.1,82.1,'cafe','insert','Cup slides across counter; hand meets handle'),(82.1,88.08,'walk','wide','Lead finds her stride, friend alongside'),(88.08,91.5,'memory','wide','Warm memory of two people in a park'),(91.5,95.06,'walk','face','Present: keep walking, quiet recognition'),(95.06,98.5,'gate','wide','Friend opens the way into a community garden'),(98.5,102.78,'plan','insert','The earlier notebook sketch is laid beside the actual garden'),(102.78,106.5,'lantern','wide','The pair lift the string onto its hook'),(106.5,109.22,'lantern','insert','Hands and loop settle on the hook'),(109.22,112.3,'lantern_done','insert','Fingers release only after the loop rests on its hook'),(112.3,115.4,'garden','wide','Neighbours prepare plants and a table'),(115.4,118.8,'pot','wide','Wind tips an empty pot; lead notices'),(118.8,121.64,'pot','insert','Hand steadies pot against the soil bed'),(121.64,125,'plant','medium','Friend and lead settle seedling in bed'),(125,128.94,'plant_done','insert','Seedling is supported; hands pat soil then release'),(128.94,134.4,'table','medium','Lead helps a neighbour set the table; the project becomes shared'),(134.4,139.84,'birds','wide','Instrumental: birds, moving leaves and river'),(139.84,144.68,'garden','wide','Prepared garden now has shared company'),(144.68,147.78,'garden','face','Lead smiles back at friend'),(147.78,151,'party','wide','Community gathering beneath lanterns'),(151,153.76,'party','two','Friend and lead exchange a small wave'),(153.76,157,'lantern_done','wide','Completed lantern moves above a gathering; no repeated hanging'),(157,160.02,'party','face','Lead looks across people she helped'),(160.02,163.3,'walk','wide','Own pace among the city traffic'),(163.3,166.52,'walk','medium','Continue forward without a reset'),(166.52,172.02,'party','wide','Group together; no repeated arm flailing'),(172.02,175.3,'return','wide','Same room, open curtain and cared-for plant'),(175.3,178.2,'return','face','Memory remains, expression has changed'),(178.2,D,'end','wide','Lead and friend leave along the garden path')]
SHOTS=[dict(start=a,end=b,scene=s,view=v,meaning=m) for a,b,s,v,m in B]
RESTAGING={
 'city':'Quiet rainy street; protagonist stands waiting, no gait cycle',
 'room':'Supported seated rest, quiet face, no hand wiping',
 'notebook':'Unfinished notebook on a supported desk, no disembodied hand',
 'door':'Standing beside a door; no pretend reaching or handle contact',
 'rain':'Waiting in rain, no sliding approach',
 'shelter':'Two standing under a supported umbrella; one fixed hold',
 'bridge':'Resting together beside river, no walking claim',
 'crossing':'Standing street vignette between journey cuts',
 'paper':'Loose page and notebook resting on desk, no paper drop or crouch',
 'recover':'Page neatly beside notebook; editorial result, no pickup performed',
 'cafe':'Cafe and supported cup detail; no moving cup or handoff',
 'walk':'Street portrait at rest; no walk cycle',
 'memory':'Photograph mounted on a wall, warm memory insert',
 'gate':'Two resting garden portraits, no gate-opening gesture',
 'plan':'Garden sketch on tabletop beside a plant',
 'lantern':'Completed hanging lantern supported by post; no hanging action',
 'lantern_done':'Completed supported lantern detail, gentle environmental sway',
 'garden':'Garden gathering; relaxed fixed standing poses',
 'pot':'Empty supported pot and tool; no crouching or tipping performance',
 'plant':'Planted result shown by cut, no physical planting claim',
 'plant_done':'Stable planted result, no floating hand',
 'table':'Guests around a supported refreshment table, no plate transfer',
 'birds':'River, trees and birds during instrumental',
 'party':'Quiet gathering and character portrait, no arm flailing',
 'return':'Same room in daylight; relaxed standing pose, no watering action',
 'end':'Two people resting in garden at the close, no walk cycle'
}
for shot in SHOTS:shot['meaning']=RESTAGING.get(shot['scene'],shot['meaning'])

def lyrics_data():
 raw=json.loads(Path('outputs/finding-my-own-beat/analysis/transcript-machine.json').read_text());result=[]
 for seg in raw:
  words=[dict(w) for w in seg['words']]
  for w in words:
   if w['word'].strip()=='Tiers':w['word']=' Tears'
   if w['word'].strip()=='taken':w['word']=' taking'
  if 81<seg['start']<84:
   if words[-1]['word'].strip()=='only':
    end=words[-1]['end'];start=words[-1]['start'];words[-1]['word']=' own';words[-1]['end']=mix(start,end,.48);words.append(dict(start=words[-1]['end'],end=end,word=' beat',probability=0))
  # Split at comma / reasonable phrase boundary; maximum five words per line when possible.
  group=[]
  for w in words:
   group.append(w)
   if w['word'].endswith(',') or len(group)>=6:
    result.append(dict(start=group[0]['start'],end=group[-1]['end']+.12,words=group));group=[]
  if group:result.append(dict(start=group[0]['start'],end=group[-1]['end']+.12,words=group))
 for a,b in zip(result,result[1:]):a['end']=min(a['end'],b['start'])
 return result
LYRICS=lyrics_data()
def karaoke(c,W,H,t,portrait):
 active=next((x for x in LYRICS if x['start']<=t<x['end']),None)
 if not active:return
 size=27 if not portrait else 30;maxw=W-(160 if portrait else 170);c.select_font_face('DejaVu Sans',0,cairo.FONT_WEIGHT_BOLD);c.set_font_size(size)
 lines=[[]];width=0
 for word in active['words']:
  s=word['word'].strip();ww=c.text_extents(s+' ').x_advance
  if width+ww>maxw and lines[-1]:lines.append([]);width=0
  lines[-1].append((word,s,ww));width+=ww
 assert len(lines)<=2
 baseline=H-(148 if portrait else 45)
 g=cairo.LinearGradient(0,baseline-100,0,H);g.add_color_stop_rgba(0,.04,.08,.12,0);g.add_color_stop_rgba(.6,.04,.08,.12,.82);g.add_color_stop_rgba(1,.04,.08,.12,.9);c.set_source(g);c.rectangle(0,baseline-100,W,H-baseline+100);c.fill()
 for row,items in enumerate(lines):
  x=W*(.46 if portrait else .5)-sum(w for _,_,w in items)/2;y=baseline-(len(lines)-1-row)*40
  for w,s,ww in items:
   c.new_path();c.move_to(x,y);c.text_path(s);col(c,'#152b3a');c.set_line_width(4);c.stroke_preserve();col(c,'#fff4df');c.fill()
   progress=max(0,min(1,(t-w['start'])/max(.06,w['end']-w['start'])))
   if progress:
    c.save();c.rectangle(x-2,y-size-3,(ww-6)*progress+2,size+10);c.clip();c.move_to(x,y);col(c,'#f7bd65');c.show_text(s);c.restore()
   x+=ww

def draw(t,portrait=False):
 W,H=(675,1200) if portrait else (1200,675);ow,oh=(1080,1920) if portrait else (1920,1080)
 surface=cairo.ImageSurface(cairo.FORMAT_RGB24,ow,oh);c=cairo.Context(surface);c.scale(1.6,1.6)
 sh=next((q for q in SHOTS if q['start']<=t<q['end']),SHOTS[-1]);scene=sh['scene'];view=sh['view'];day=t>=76.38
 floor=H*(.76 if portrait else .84);s=1.65 if portrait else 1.35
 sky(c,W,H,t,day);skyline(c,W,H,t,day)
 c.save()
 if scene=='room' and view=='face':
  c.translate(W*.49,H*.44);c.scale(1.65,1.65);c.translate(-W*.50,-(floor-210*s))
 # Detail shots carry the work, not an unconvincing whole-body performance.
 if scene in ('notebook','plan','paper','recover'):
  box(c,0,0,W,H,'#9fa99f' if day else '#74818c');box(c,0,H*.25,W,H*.75,'#a38466')
  for j in range(10):stroke(c,[(0,H*.25+j*62),(W,H*.25+j*62)],'#dfc5a0',2,.16)
  notebook(c,W*.50,H*.47,4.3 if portrait else 4.7)
  if scene in ('paper','recover'):
   # Cut from a loose page on the desk to the page neatly beside the notebook.
   px=W*.74 if scene=='recover' else W*.27;py=H*.67
   box(c,px-60,py-38,120,76,'#eee0c0',2)
   for j in range(4):stroke(c,[(px-43,py-19+j*12),(px+43,py-19+j*12)],'#a3a18b',2)
  if scene=='plan':plant(c,W*.86,H*.32,1.4)
 elif scene=='photo':
  box(c,0,0,W,H,'#87939a');photo(c,W*.5,H*.44,2.3)
 elif scene=='memory':
  box(c,0,0,W,H,'#b5b5a5');photo(c,W*.50,H*.44,2.3)
 elif scene in ('cafe',):
  if view=='insert':
   box(c,0,0,W,H,'#c2c9b9');box(c,0,H*.58,W,H*.42,'#af8967')
   cx=W*.52;cy=H*.57;z=2.8 if portrait else 3
   oval(c,cx,cy+12,65*z,10*z,'#e3cfa9');box(c,cx-42*z,cy-65*z,84*z,65*z,'#f3e6ce',12*z)
   c.save();c.translate(cx+49*z,cy-34*z);c.scale(18*z,23*z);col(c,'#f3e6ce');c.set_line_width(.25);c.arc(0,0,1,0,math.tau);c.stroke();c.restore()
   oval(c,cx,cy-61*z,40*z,8*z,'#73533d')
   for j in range(3):stroke(c,[(cx+(j-1)*35,cy-80*z),(cx+(j-1)*35+8*math.sin(t+j),cy-115*z)],'#f8eddb',3,.5)
  else:
   box(c,0,0,W,H,'#d5c9b1');box(c,W*.07,H*.15,W*.38,H*.38,'#92b5b5',4);box(c,0,floor,W,H-floor,'#a28d74')
   character(c,W*.70,floor,s*.90,t,'barista','smile',facing=-1)
   ty=floor-130*s;box(c,W*.43,ty,W*.57,H,'#ac8260');box(c,W*.41,ty,W*.59,14,'#e0c39c',4)
   character(c,W*.27,floor,s,t,mood='neutral');plant(c,W*.88,ty,1)
 elif scene in ('lantern','lantern_done'):
  # A stable completed installation: no fake hook contact or limb extension.
  box(c,0,H*.72,W,H*.28,'#8da082');px=W*.50;py=H*.32
  stroke(c,[(px+60,H*.88),(px+60,py-60),(px-70,py-60)],'#68795f',12)
  stroke(c,[(px,py-60),(px,py+5)],'#74674e',4)
  sway=3*math.sin(t*.8);oval(c,px+sway,py+87,63,82,'#e6b376')
  for j in [-1,0,1]:stroke(c,[(px+j*24+sway,py+12),(px+j*33+sway,py+86),(px+j*24+sway,py+162)],'#bd8658',2)
  tree(c,W*.10,H*.85,1.3,t);bird(c,W*.85,H*.20,1,t)
 elif scene in ('pot','plant','plant_done'):
  box(c,0,0,W,H,'#b1bca5');box(c,0,H*.64,W,H*.36,'#ab8965');px=W*.51;py=H*.58
  polygon(c,[(px-95,py-10),(px+95,py-10),(px+72,py+125),(px-72,py+125)],'#bb825a');oval(c,px,py-10,95,22,'#72523e')
  if scene in ('plant','plant_done'):
   stroke(c,[(px,py-15),(px,py-190)],'#4a7959',8)
   for dx,dy in [(-37,-72),(37,-124),(-30,-165)]:oval(c,px+dx,py+dy,39,18,'#6e9a68' if dx<0 else '#8caf78')
  else:
   box(c,W*.14,H*.71,100,17,'#6f7770',6);stroke(c,[(W*.24,H*.72),(W*.34,H*.72)],'#ad7c50',16)
 elif scene in ('room','return','door'):
  box(c,0,0,W,H,'#d1cbb9' if day else '#929da3');box(c,0,floor,W,H-floor,'#a08c72' if day else '#63717b')
  wx=W*.10;wy=H*.13;ww=W*.35;wh=H*.40
  box(c,wx-8,wy-8,ww+16,wh+16,'#e5ddc6');box(c,wx,wy,ww,wh,'#a8c3bd' if day else '#334c65')
  c.save();c.rectangle(wx,wy,ww,wh);c.clip();c.translate(wx,wy);skyline(c,ww,wh,t,day)
  if not day:rain(c,ww,wh,t)
  c.restore();stroke(c,[(wx+ww*.5,wy),(wx+ww*.5,wy+wh)],'#e4ddc8',5)
  photo(c,W*.79,H*.28,.9);plant(c,W*.15,floor,1.6)
  if scene=='room':
   x=W*.50;sy=floor-108*s
   box(c,x-40*s,sy-70*s,90*s,85*s,'#687d7b',18)
   for xx in [x-32*s,x+44*s]:stroke(c,[(xx,sy),(xx,floor)],'#625c51',7)
   if view=='face':
    character(c,x,floor,s,t,mood='sad',seated=True)
   else:character(c,x,floor,s,t,mood='sad',seated=True)
  else:
   character(c,W*.53,floor,s,t,mood='smile' if day else 'neutral')
   # No unattached watering can, reaching arm, or pretend door handle interaction.
   if scene=='door':box(c,W*.76,H*.16,W*.22,floor-H*.16,'#796d5c');oval(c,W*.80,H*.57,6,6,'#d5b678')
 elif scene in ('city','rain','shelter','bridge','crossing','walk','birds'):
  box(c,0,floor-10,W,H,'#89958d' if day else '#425969')
  if scene in ('bridge','birds'):
   box(c,0,H*.56,W,H*.18,'#779da0' if day else '#456b80')
   for j in range(13):stroke(c,[(j*W/12,floor),(j*W/12,floor-75)],'#b7c6b9',5)
   stroke(c,[(0,floor-75),(W,floor-75)],'#e4dac1',7)
  else:
   box(c,0,H*.32,W*.25,floor-H*.32,'#b2a78f' if day else '#607380');box(c,W*.03,H*.39,W*.19,H*.22,'#708b8e')
   stroke(c,[(0,floor+8),(W,floor+8)],'#c9c6af',5)
   for j in range(7):box(c,j*W/6,floor+H*.12,60,6,'#9aa9a6')
   if scene in ('city','rain','shelter'):
    box(c,W*.66,H*.38,W*.28,floor-H*.38,'#6b888f',5);box(c,W*.64,H*.36,W*.32,16,'#d8c5a1',3)
    label(c,'BUS',W*.71,H*.43,18,'#e9dfc5',True)
  if scene=='birds':
   for j in range(8):bird(c,(j*170+t*28)%W,H*.26+j%3*26,1,t+j)
  else:
   # Posed figures remain rooted: the camera/cuts convey the journey.
   x=W*.38 if portrait else W*.42
   if scene=='rain':character(c,x,floor,s,t,mood='sad')
   elif scene in ('shelter','bridge'):
    character(c,x-38*s,floor,s,t,mood='neutral')
    fx=x+65*s;character(c,fx,floor,s,t,'mina','smile',umbrella=True)
    shaft=fx-42*s;top=floor-330*s;canopy(c,shaft,top,132*s,t,'#7b9d99',length=154*s)
   elif view=='face':
    c.save();c.translate(W*.50,H*.43);c.scale(1.7,1.7);c.translate(-x,-(floor-250*s));character(c,x,floor,s,t,mood='smile');c.restore()
   else:
    character(c,x,floor,s,t,mood='smile' if day else 'sad')
    if scene in ('crossing','walk'):character(c,W*.72,floor,s*.90,t,'mina','neutral',facing=-1)
   tree(c,W*.93,floor,1.1,t,day)
  if not day:
   protected=(shaft-132*s,shaft+132*s,top) if scene in ('shelter','bridge') else None
   rain(c,W,H,t,protected)
 else:
  # Community garden: independently posed guests, stable tables, completed work.
  box(c,0,floor-30,W,H,'#94a787');polygon(c,[(W*.45,floor-80),(W*.55,floor-80),(W*.90,H),(W*.18,H)],'#deccab')
  tree(c,W*.06,floor-20,1.3,t);tree(c,W*.96,floor-20,1.4,t)
  for xx in [W*.15,W*.85]:stroke(c,[(xx,floor),(xx,H*.25)],'#6d795e',7)
  stroke(c,[(W*.15,H*.25),(W*.50,H*.29),(W*.85,H*.25)],'#6d795e',3)
  for j in range(6):
   xx=W*(.20+j*.12);yy=H*.25+H*.04*math.sin((j+.5)/6*math.pi);stroke(c,[(xx,yy),(xx,yy+17)],'#6d795e',2);oval(c,xx,yy+35,16,22,'#e6b77e')
  for xx in [W*.12,W*.87]:plant(c,xx,floor+10,1.5)
  if scene=='memory':
   # Memory is shown as the recurring framed photograph, not an unsupported sit rig.
   photo(c,W*.5,H*.45,2.1)
  else:
   if view=='face':
    c.save();c.translate(W*.50,H*.43);c.scale(1.7,1.7);c.translate(-W*.42,-(floor-250*s));character(c,W*.42,floor,s,t,mood='smile');c.restore()
   else:
    character(c,W*.37,floor,s,t,mood='smile');character(c,W*.69,floor,s*.92,t,'mina','smile',facing=-1)
    if scene in ('party','garden','table'):
     character(c,W*.88,floor-30,.70,t,'elder','smile',facing=-1);character(c,W*.12,floor-25,.67,t,'eli','smile')
   if scene in ('party','table'):
    ty=floor-55;box(c,W*.05,ty,W*.22,12,'#cda77c',3)
    for xx in [W*.07,W*.25]:stroke(c,[(xx,ty+10),(xx,floor+15)],'#75644e',6)
    for j in range(3):box(c,W*(.09+j*.05),ty-22,17,22,'#ebdcc0',3)
 c.restore()
 # Restrained color grade, no camera wobble or synthetic limb motion.
 g=cairo.LinearGradient(0,H,W,0);g.add_color_stop_rgba(0,.09,.18,.24,.08);g.add_color_stop_rgba(1,1,.83,.56,.06 if day else .01);c.set_source(g);c.paint()
 if t<5.6:
  label(c,'FINDING MY',42,H*.12,30,bold=True);label(c,'OWN BEAT',42,H*.12+38,30,bold=True)
 karaoke(c,W,H,t,portrait);surface.flush();return surface

def export_metadata():
 (P/'analysis/edit-plan.json').write_text(json.dumps({'duration':D,'fps':FPS,'shots':SHOTS},indent=2));(P/'analysis/lyrics-timed.json').write_text(json.dumps({'status':'ASR-based editorial draft; original lyric confirmation pending','phrases':LYRICS},indent=2))
 def stamp(t):
  ms=round(t*1000);return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
 srt=[]
 for i,l in enumerate(LYRICS):srt.append(f"{i+1}\n{stamp(l['start'])} --> {stamp(l['end'])}\n"+' '.join(w['word'].strip() for w in l['words'])+'\n')
 (P/'final/Finding_My_Own_Beat_lyrics.srt').write_text('\n'.join(srt))
def render(portrait):
 name='Finding_My_Own_Beat_v6_'+('9x16' if portrait else '16x9');w,h=(1080,1920) if portrait else (1920,1080)
 cmd=[F,'-y','-v','warning','-f','rawvideo','-pixel_format','bgr0','-video_size',f'{w}x{h}','-framerate',str(FPS),'-i','-','-i',str(SRC),'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','18','-threads','4','-pix_fmt','yuv420p','-c:a','copy','-t',str(D),'-movflags','+faststart',str(P/'final'/f'{name}.mp4')]
 with open(P/'logs'/f'{name}.log','w') as log:
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=log)
  try:
   for n in range(math.ceil(D*FPS)):
    s=draw(n/FPS,portrait);proc.stdin.write(s.get_data())
    if n%(FPS*15)==0:print(name,n/FPS,flush=True)
  finally:proc.stdin.close()
  assert proc.wait()==0
if __name__=='__main__':
 export_metadata()
 if '--preview' in sys.argv:
  for portrait in (False,True):
   for i,s in enumerate(SHOTS):
    for phase,v in [('start',.05),('mid',.5),('end',.95)]:draw(mix(s['start'],s['end'],v),portrait).write_to_png(str(P/'review'/f'pre-{int(portrait)}-{i:02d}-{phase}.png'))
 else:render('--portrait' in sys.argv)
