"""Commissioned MV revision: authored ensemble, supported IK, continuous walking, karaoke."""
import cairo,math,json,subprocess,sys,hashlib
from pathlib import Path
import numpy as np
import imageio_ffmpeg
P=Path('outputs/finding-my-own-beat-v4');F=imageio_ffmpeg.get_ffmpeg_exe();SRC=Path('/home/huybq1/Music/Finding_My_Own_Beat.mp3');D=180.767292;FPS=24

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
def actor(c,x,floor,scale,t,who='ava',pose='stand',mood='neutral',wrists=None,walktime=None,alpha=1,look=1,crouch=None):
 d=CAST[who];c.save();c.translate(x,floor);c.scale(scale,scale);c.push_group()
 oval(c,0,3,38,7,'#162c35',.23)
 seated=pose=='sit';kneel=pose=='kneel';hip=(0,-97 if seated else -67 if kneel else -137)
 feet=[(-20,0),(24,0)]
 if walktime is not None:
  hip=(0,-130+1.5*math.sin(walktime*math.tau/1.16))
  for leg in (0,1):
   q=walktime/1.16+leg*.5;n=math.floor(q);phase=q-n;fx=n*76-leg*38+20-walktime*76/1.16
   if phase>.6:
    v=(phase-.6)/.4;fx+=76*ease(v);fy=-24*math.sin(math.pi*v)
   else:fy=0
   feet[leg]=(fx,fy)
 elif seated:feet=[(47,0),(75,0)]
 elif kneel:feet=[(-53,0),(42,0)]
 if crouch is not None:
  hip=(0,mix(-137,-67,crouch));feet=[(mix(-20,-53,crouch),0),(mix(24,42,crouch),0)]
 # each chain has invariant bone lengths, soles coincide with contact points
 for j,foot in enumerate(feet):
  anchor=(hip[0]+(-9 if j==0 else 9),hip[1]);knee=ik(anchor,foot,70,70,(-1 if walktime is not None else (1 if j==0 else -1)) if not seated else -1)
  c.save();c.rectangle(-200,-500,400,500+foot[1]);c.clip();stroke(c,[anchor,knee,foot],d['pants'],18);c.restore()
  box(c,foot[0]-10,foot[1]-10,31,10,d['shoe'],4);stroke(c,[(foot[0]-10,foot[1]),(foot[0]+21,foot[1])],'#253440',2)
 top=hip[1]-91
 polygon(c,[(-30,top),(-25,hip[1]+8),(26,hip[1]+8),(31,top),(14,top-9),(-15,top-9)],d['coat'])
 polygon(c,[(-4,top-7),(-15,top+4),(-6,top+18),(0,top+3),(7,top+18),(18,top+4),(8,top-7)],'#edc999' if who=='ava' else '#b9c7bb')
 stroke(c,[(2,top+18),(2,hip[1]+4)],'#f0c08e' if who=='ava' else '#b3b7a8',2)
 box(c,-21,hip[1]-27,15,14,'#a96542' if who=='ava' else d['coat'],2)
 if who=='barista':polygon(c,[(-21,top+28),(22,top+28),(25,hip[1]+12),(-25,hip[1]+12)],'#796556')
 sh=[(-27,top+6),(28,top+6)]
 if wrists is None:
  wrists=[(-31,hip[1]+15),(32,hip[1]+13)]
  if walktime is not None:
   swing=math.sin(walktime*math.tau/1.16);wrists=[(-31+13*swing,hip[1]+15),(32-13*swing,hip[1]+13)]
  if pose=='open':wrists=[(-80,top+11),(81,top+4)]
  if pose=='wave':wrists=[(-35,hip[1]-5),(68,top-47+7*math.sin(t*3))]
 for j,(a,b) in enumerate(zip(sh,wrists)):
  bend=(1 if j==0 else -1)*(1 if b[1]>=a[1] else -1);elbow=ik(a,b,54,52,bend);stroke(c,[a,elbow,b],d['coat'],15);oval(c,*b,7,8,d['skin']);stroke(c,[(b[0]+2,b[1]-3),(b[0]+3,b[1]+3)],'#bb866d',1)
 headY=top-37
 box(c,-7,top-13,15,20,d['skin'],4);oval(c,0,headY-2,29,36,d['hair'])
 if d['bob']:polygon(c,[(-28,headY-9),(-31,headY+31),(-15,headY+27),(21,headY+30),(28,headY-8)],d['hair'])
 oval(c,4,headY,22,29,d['skin']);oval(c,-18,headY+3,6,8,d['skin'])
 polygon(c,[(-24,headY-7),(-18,headY-30),(6,headY-36),(26,headY-20),(15,headY-23),(7,headY-17),(-2,headY-12)],d['hair'])
 blink=t%5.7<.12
 for eye in [-3,14]:
  if blink:stroke(c,[(eye-3,headY),(eye+3,headY)],'#39313b',1.7)
  else:
   oval(c,eye,headY,3.5,4,'#f6e6d9');oval(c,eye+look,headY+.2,2.1,3,'#353343')
 brow=3 if mood=='sad' else -1
 stroke(c,[(-8,headY-10),(-1,headY-12+brow)],'#51393d',2);stroke(c,[(11,headY-12+brow),(18,headY-10)],'#51393d',2)
 stroke(c,[(7,headY+4),(9,headY+10),(6,headY+11)],'#c58b77',1.4)
 curve=-3 if mood=='sad' else 4 if mood=='smile' else 0
 stroke(c,[(1,headY+19),(7,headY+19+curve),(14,headY+18)],'#985f5b',1.8)
 oval(c,-6,headY+10,5,2.4,'#d28f80',.45)
 if who=='ava':
  # scarf remains attached; secondary motion is small and directed by outdoor wind
  polygon(c,[(-13,top-8),(-18,top-2),(-37,top+9),(-49,top+12+math.sin(t*2)*2),(-44,top+18),(-24,top+9),(-7,top+2)],'#458f91');box(c,-15,top-10,31,9,'#64aaa6',3)
 for wx,wy in wrists:
  oval(c,wx,wy,7,8,d['skin']);stroke(c,[(wx+2,wy-3),(wx+3,wy+3)],'#bb866d',1)
 c.pop_group_to_source();c.paint_with_alpha(alpha);c.restore()
 return {'x':x,'floor':floor,'scale':scale,'hip':hip,'top':top,'headY':headY,'wrists':wrists}
def canopy(c,x,y,r,t,hue='#71979a'):
 # canopy and shaft meet, no floating umbrella relative to the holder
 stroke(c,[(x,y),(x,y+r*.86),(x+8,y+r*.92)],'#d6c8af',3)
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
def rain(c,W,H,t):
 for j in range(190):
  x=(j*83.1-t*50)%W;y=(j*139.7+t*370)%H;stroke(c,[(x,y),(x-7,y+25)],'#bed4df',1,.26)
def photo(c,x,y,s=1):
 c.save();c.translate(x,y);c.scale(s,s);box(c,-55,-63,110,126,'#986e56',3);box(c,-48,-56,96,112,'#e4c89e');box(c,-42,-50,84,99,'#b3c0b9')
 oval(c,-15,-7,12,15,'#e8b091');oval(c,17,-8,12,15,'#c99377');box(c,-32,8,32,35,'#c97c48',8);box(c,3,7,31,36,'#758f9d',8);polygon(c,[(-29,-12),(-26,-28),(-5,-24),(-5,-15)],'#292b3a');box(c,6,-26,23,11,'#513c33',4);c.restore()
# Every shot is authored; no automatic paired wide/medium placeholders.
B=[(0,6.2,'city','wide','Evening commute; lead alone among commuters'),(6.2,12.34,'room','wide','Empty chair and the photograph'),(12.34,18.62,'room','face','Seated tear wiped with hand'),(18.62,25,'room','reverse','Empty chair, cooling cup, rain on window'),(25,28.3,'photo','insert','Photograph stays on the wall'),(28.3,31.02,'photo','shadow','Passing headlights move the window shadow'),(31.02,37.18,'door','medium','Lead closes her notebook and reaches for door'),(37.18,40.7,'rain','wide','Lead arrives at shelter; friend notices'),(40.7,43.68,'rain','medium','Rain and pedestrians pass; pause'),(43.68,47.5,'shelter','two','Friend holds umbrella over both'),(47.5,50.98,'shelter','face','Lead breathes and acknowledges friend'),(50.98,54.9,'bridge','wide','Wind over river; the two keep moving'),(54.9,58,'bridge','two','Umbrella responds to wind, wrist stays on shaft'),(58,61,'crossing','wide','Lamp reflects along a crossing'),(61,64.02,'crossing','medium','Walking toward the open passage'),(64.02,67.8,'paper','wide','A sheet slips from notebook'),(67.8,70.8,'paper','insert','Lead crouches; hand meets page'),(70.8,76.38,'recover','medium','Lead stands up holding recovered page'),(76.38,79.1,'cafe','wide','Morning cafe; barista and friend'),(79.1,82.1,'cafe','insert','Cup slides across counter; hand meets handle'),(82.1,88.08,'walk','wide','Lead finds her stride, friend alongside'),(88.08,91.5,'memory','wide','Warm memory of two people in a park'),(91.5,95.06,'walk','face','Present: keep walking, quiet recognition'),(95.06,98.5,'gate','wide','Friend opens the way into a community garden'),(98.5,102.78,'gate','medium','Lead notices the unfinished lantern string'),(102.78,106.5,'lantern','wide','The pair lift the string onto its hook'),(106.5,109.22,'lantern','insert','Hands and loop settle on the hook'),(109.22,112.3,'lantern','face','Light through paper lantern; a small success'),(112.3,115.4,'garden','wide','Neighbours prepare plants and a table'),(115.4,118.8,'pot','wide','Wind tips an empty pot; lead notices'),(118.8,121.64,'pot','insert','Hand steadies pot against the soil bed'),(121.64,125,'plant','medium','Friend and lead settle seedling in bed'),(125,128.94,'plant','insert','Hands release after pot is supported'),(128.94,134.4,'garden','wide','Instrumental: neighbours water and hang decorations'),(134.4,139.84,'birds','wide','Instrumental: birds, moving leaves and river'),(139.84,144.68,'garden','wide','Prepared garden now has shared company'),(144.68,147.78,'garden','face','Lead smiles back at friend'),(147.78,151,'party','wide','Community gathering beneath lanterns'),(151,153.76,'party','two','Friend and lead exchange a small wave'),(153.76,157,'lantern','insert','Sunlit lanterns; completed string'),(157,160.02,'party','face','Lead looks across people she helped'),(160.02,163.3,'walk','wide','Own pace among the city traffic'),(163.3,166.52,'walk','medium','Continue forward without a reset'),(166.52,172.02,'party','wide','Group together; no repeated arm flailing'),(172.02,175.3,'return','wide','Same room, open curtain and cared-for plant'),(175.3,178.2,'return','face','Memory remains, expression has changed'),(178.2,D,'end','wide','Lead and friend leave along the garden path')]
SHOTS=[dict(start=a,end=b,scene=s,view=v,meaning=m) for a,b,s,v,m in B]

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
 W,H=(675,1200) if portrait else (1200,675);ow,oh=(1080,1920) if portrait else (1920,1080);surface=cairo.ImageSurface(cairo.FORMAT_RGB24,ow,oh);c=cairo.Context(surface);c.scale(1.6,1.6)
 sh=next((q for q in SHOTS if q['start']<=t<q['end']),SHOTS[-1]);scene=sh['scene'];view=sh['view'];u=(t-sh['start'])/(sh['end']-sh['start']);day=t>=76.38;floor=H*(.75 if portrait else .80);baseScale=1.7 if portrait else 1.32
 sky(c,W,H,t,day);skyline(c,W,H,t,day)
 c.save()
 # Actor/prop placements are native by aspect. Camera crops are authored by scene, not blind zoom.
 if view=='face' and scene not in ('room','return'):
  z=1.8;focus=(W*.47,floor-215*baseScale);c.translate(W*.49,H*.43);c.scale(z,z);c.translate(-focus[0],-focus[1])
 elif view=='face' and scene=='room':
  c.translate(W*.48,H*.42);c.scale(2.1,2.1);c.translate(-W*.46,-(floor-195*baseScale))
 elif view=='face' and scene=='return':
  ax=W*.12+80*baseScale+24;c.translate(W*.48,H*.42);c.scale(1.8,1.8);c.translate(-ax,-(floor-230*baseScale))
 elif view=='insert' and scene in ('cafe','pot','plant','lantern','paper'):
  focus={'cafe':(W*.47,floor-115*baseScale),'pot':(W*.43+55*baseScale,floor-40*baseScale),'plant':(W*.43+55*baseScale,floor-40*baseScale),'lantern':(W*.43+54*baseScale,floor-210*baseScale),'paper':(W*.48+57*baseScale,floor-55*baseScale)}[scene]
  c.translate(W*.48,H*.43);c.scale(2.25,2.25);c.translate(-focus[0],-focus[1])
 def A(x,who='ava',pose='stand',mood='neutral',wrists=None,y=None,sc=None,wt=None,look=1,crouch=None):
  return actor(c,x,floor if y is None else y,baseScale if sc is None else sc,t,who,pose,mood,wrists,wt,look=-1 if who=='mina' else look,crouch=crouch)
 if scene in ('room','return'):
  box(c,0,0,W,H,'#8a969e' if not day else '#d1c9b5');box(c,0,floor,W,H-floor,'#88755e' if day else '#43525d')
  # wallpaper fine rules, floor perspective and baseboard
  for x in range(0,int(W),50):stroke(c,[(x,0),(x,floor)],'#c8c5b5',1,.14)
  stroke(c,[(0,floor),(W,floor)],'#d8c6aa',9)
  for x in range(-300,int(W)+400,100):stroke(c,[(W*.5,floor),(x,H)],'#263d49',1,.2)
  wx=W*.08;wy=H*.12;ww=W*.36;wh=H*.43
  box(c,wx-10,wy-10,ww+20,wh+20,'#4b5b65',4);box(c,wx,wy,ww,wh,'#b7c8c5' if day else '#263c55')
  c.save();c.rectangle(wx,wy,ww,wh);c.clip();c.translate(wx,wy);skyline(c,ww,wh,t,day)
  if not day:rain(c,ww,wh,t)
  c.restore()
  stroke(c,[(wx+ww/2,wy),(wx+ww/2,wy+wh)],'#5c6970',7);stroke(c,[(wx,wy+wh*.55),(wx+ww,wy+wh*.55)],'#5c6970',6)
  for j in range(6):box(c,wx-26+j*7,wy-17,7,wh+40,'#b4afa0' if day else '#71808b')
  box(c,wx+ww-10,wy-17,32,wh+40,'#bbb6a4' if day else '#71808b')
  polygon(c,[(wx,wy+wh),(wx+ww,wy+wh),(W*.88,H),(W*.07,H)],'#ffe1a0' if day else '#a6c0cb',.11)
  # wall photograph and books, never reset its existence
  photo(c,W*.76,H*.25,.8 if portrait else .65)
  box(c,W*.66,H*.49,W*.23,12,'#745d50',2)
  for j in range(6):box(c,W*.68+j*13,H*.49-35-j%2*8,10,35+j%2*8,['#ad8268','#597f83','#b9ad85'][j%3])
  # supported chair, empty opposing chair, lamp and low table
  sx=W*.46;sy=floor-103*baseScale
  for dx in [-39,35]:stroke(c,[(sx+dx*baseScale,sy),(sx+dx*baseScale,floor)],'#4c4241',8)
  box(c,sx-49*baseScale,sy-66*baseScale,96*baseScale,78*baseScale,'#7c8582',12);box(c,sx-49*baseScale,sy,96*baseScale,16,'#a3a798',5)
  tx=W*.71;ty=floor-70
  box(c,tx-45,ty,105,12,'#a47d61',3)
  for dx in [-34,45]:stroke(c,[(tx+dx,ty+10),(tx+dx+5,floor)],'#584f48',5)
  box(c,tx-7,ty-21,22,21,'#d9cfb9',3);stroke(c,[(tx+15,ty-17),(tx+24,ty-17),(tx+24,ty-5),(tx+15,ty-5)],'#d9cfb9',3)
  lampx=W*.9;stroke(c,[(lampx,floor),(lampx,floor-H*.38)],'#3c4f57',5);polygon(c,[(lampx-34,floor-H*.38),(lampx+34,floor-H*.38),(lampx+52,floor-H*.31),(lampx-52,floor-H*.31)],'#d5b78a')
  plant(c,W*.12,floor,1.15)
  if scene=='room':
   if view=='face':
    # Supported seated close shot: hip remains on the seat, wrist reaches cheek then settles.
    e=ease(min(u*2,1));top=-188;hand=(mix(35,18,e),mix(-110,-216,e));A(sx,pose='sit',mood='sad',wrists=[(-32,-100),hand])
    oval(c,sx+15*baseScale,floor-224*baseScale+u*13,2,4,'#a8d4dc',.8)
   elif view!='reverse':A(sx,pose='sit',mood='sad')
  else:
   px=W*.12;ax=px+80*baseScale+24
   A(ax,mood='smile',wrists=[(-80,-175),(35,-125)])
   cx=ax-80*baseScale;cy=floor-175*baseScale
   box(c,cx-10,cy-5,31,22,'#6d9694',5);stroke(c,[(cx-8,cy+8),(px,cy+18)],'#6d9694',6)
   for k in range(10):oval(c,px+(k%3-1)*2,cy+20+(t*75+k*19)%max(1,floor-80-cy-20),1.5,3,'#c1e2df',.7)
 elif scene=='photo':
  box(c,0,0,W,H,'#677583');photo(c,W*.5,H*.42,2.2 if portrait else 2.0)
  # moving shadow visibly crosses the wall without altering the photo
  shift=(t-25)*18;polygon(c,[(W*.15+shift,0),(W*.23+shift,0),(W*.64+shift,H),(W*.51+shift,H)],'#172c40',.23)
  box(c,0,H*.79,W,H,'#465462')
 elif scene=='door':
  box(c,0,0,W,H,'#78818a');box(c,W*.48,H*.12,W*.38,floor-H*.12,'#574f4b',5)
  for j in range(2):box(c,W*.53,H*.18+j*H*.26,W*.28,H*.20,'#736259',3)
  handle=(W*.56,floor-152*baseScale);oval(c,*handle,6,6,'#d7bc7c')
  box(c,0,floor,W,H-floor,'#505960');plant(c,W*.17,floor,1.25)
  x=W*.56-49*baseScale;hand=(49,-152);e=ease(u);A(x,mood='sad',wrists=[(-32,-126),(mix(34,hand[0],e),mix(-126,hand[1],e))])
  box(c,x-49*baseScale,floor-140*baseScale,35,28,'#bba283',3)
 elif scene in ('city','rain','shelter','crossing','walk'):
  ground='#596e78' if day else '#283e50';box(c,0,floor-20,W,H,ground)
  # shop frontage with awning, road, curb, drains, reflections and bus shelter
  facade='#b7ae99' if day else '#4d5f70';box(c,-20,H*.30,W*.31,floor-H*.30,facade)
  for j in range(3):
   x=-12+j*W*.11;box(c,x,H*.38,W*.085,H*.23,'#405b6a' if day else '#20364b',3);stroke(c,[(x+5,H*.42),(x+W*.06,H*.55)],'#d7dbce',2,.22)
  box(c,-10,H*.36,W*.34,18,'#c19a71');
  for j in range(10):polygon(c,[(j*W*.034,H*.36),(j*W*.034+W*.034,H*.36),(j*W*.034+W*.04,H*.40),(j*W*.034-5,H*.40)],'#849995' if j%2 else '#d5c4a4')
  stroke(c,[(0,floor+5),(W,floor+5)],'#d9d0b5' if day else '#9eacb4',5)
  for j in range(7):box(c,j*W/6-25,floor+H*.12,70,8,'#b9c3be' if day else '#637d8c')
  for j in range(16):oval(c,(j*151)%W,floor+25+(j%4)*22,32,2,'#c1d7d0' if day else '#92b6c5',.16)
  if scene in ('city','rain','shelter'):
   sx=W*.57;sy=floor-H*.38
   box(c,sx,sy,W*.34,H*.38,'#344b5d',4);box(c,sx+7,sy+10,W*.32,H*.30,'#63828b',4)
   stroke(c,[(sx+W*.17,sy),(sx+W*.17,floor)],'#284453',6)
   box(c,sx-12,sy-12,W*.38,17,'#d7c5a1',3);box(c,sx+W*.04,floor-65,W*.23,13,'#9b8267',4)
   for xx in [sx+W*.07,sx+W*.25]:stroke(c,[(xx,floor-52),(xx,floor)],'#394d56',5)
   label(c,'BUS',sx+W*.08,sy+43,19,'#e4e6ce',True)
  # independent background actors on pavement; no synchronized duplicate gestures
  bgScale=.63 if portrait else .70
  for j,(who,offset) in enumerate([('elder',0),('eli',2.3)]):
   speed=76/1.16*bgScale;wt=(t+offset)%((W+260)/speed);x=-130+wt*speed
   actor(c,x,floor-20,bgScale,t,who,'stand','neutral',walktime=wt)
   if not day:canopy(c,x+10,floor-20-250*bgScale,70*bgScale,t,'#a58a7d' if j else '#718e91')
  if scene=='city':
   # single slow passing tram, people behind glass; establishing exterior rather than a pose.
   bx=W-(t/6.2)*(W+300);by=floor-136;box(c,bx,by,340,137,'#8a9d98',10);box(c,bx+8,by+88,324,28,'#d4bb8e')
   for j in range(5):
    box(c,bx+15+j*61,by+12,51,63,'#304b61',4);oval(c,bx+40+j*61,by+35,7,9,'#b8b2a1');box(c,bx+29+j*61,by+44,23,25,'#71808a',5)
   for xx in [bx+60,bx+280]:oval(c,xx,by+134,20,20,'#253843');oval(c,xx,by+134,9,9,'#a4aaa1')
   A(W*.4,mood='sad')
  elif scene=='rain':
   elapsed=t-37.18;wt=min(elapsed,2.5);x=W*.30+wt*76/1.16*baseScale*.35
   # slower movement uses full gait scale and root speed consistently
   wt=wt*.35;A(x,mood='sad',wt=wt if elapsed<2.5 else None)
   A(W*.76,'mina',mood='neutral',sc=baseScale*.87)
  elif scene=='shelter':
   x=W*.44;friend=W*.68
   a=A(x,mood='sad' if t<47.5 else 'neutral',wrists=[(-35,-125),(28,-159)])
   h=(friend-19*baseScale,floor-195*baseScale);A(friend,'mina',mood='smile',wrists=[(-19,-195),(35,-125)])
   canopy(c,h[0],h[1]-118*baseScale,125*baseScale,t,'#799995')
  else:
   origin=W*.22;et=(t-82.1) if scene=='walk' and t<100 else (t-160.02) if scene=='walk' else t-58
   et=max(0,et);wt=et*(.38 if portrait else .7);root=origin+wt*76/1.16*baseScale
   # Each continuous street sequence keeps world foot contacts across cuts.
   if scene=='walk' and 91.5<=t<95.06:root=W*.40;wt=None
   A(root,mood='smile' if day else 'neutral',wt=wt)
   if t<100 or scene=='crossing':A(root+W*.25,'mina',mood='neutral',sc=baseScale*.85,wt=None if wt is None else wt/.85+.25)
   tree(c,W*.88,floor,1.2 if portrait else .9,t,day)
   pole=W*.13;stroke(c,[(pole,floor),(pole,H*.22)],'#36515c',6);oval(c,pole,H*.22,19,8,'#f3d7a3')
   if not day:polygon(c,[(pole-15,H*.22),(pole+15,H*.22),(pole+130,floor),(pole-80,floor)],'#edd298',.07)
  if not day:rain(c,W,H,t)
 elif scene=='bridge' or scene=='birds':
  box(c,0,H*.62,W,H*.22,'#567d89' if day else '#304f68')
  for j in range(35):stroke(c,[((j*137)%W,H*.63+(j%6)*12),((j*137)%W+35,H*.63+(j%6)*12)],'#b9d5ce' if day else '#94aebb',1,.3)
  polygon(c,[(0,H*.6),(W*.22,H*.44),(W*.26,H*.44),(W*.46,H*.6)],'#577582' if day else '#31485f')
  box(c,0,floor,W,H,'#739092' if day else '#40596c')
  for j in range(15):stroke(c,[(j*W/14,floor),(j*W/14,floor-85)],'#b5c4be' if day else '#849ca5',5)
  stroke(c,[(0,floor-85),(W,floor-85)],'#d4d9c7' if day else '#b0bec0',7)
  if scene=='bridge':
   A(W*.40,mood='neutral',wrists=[(-35,-125),(27,-167)])
   fx=W*.66;A(fx,'mina',mood='neutral',wrists=[(-22,-193),(35,-125)]);canopy(c,fx-22*baseScale,floor-193*baseScale-115*baseScale,121*baseScale,t,'#759491')
  else:
   for j in range(9):bird(c,(j*157+t*35)%W,H*.30+j%3*35,.7+j%2*.2,t+j)
   tree(c,W*.08,floor,1.4,t)
 elif scene in ('paper','recover'):
  box(c,0,floor,W,H,'#3a5266');stroke(c,[(0,floor+8),(W,floor+8)],'#a5b5b7',6)
  for j in range(18):oval(c,j*97%W,floor+25+j%3*20,27,2,'#99b5bf',.2)
  x=W*.48;friend=W*.76
  if scene=='paper':
   v=ease((t-64.02)/3.5);cr=ease((t-65.3)/2.5)
   a=A(x,mood='sad',crouch=cr,wrists=[(mix(-35,-47,cr),mix(-125,-69,cr)),(mix(35,57,cr),mix(-125,-54,cr))])
   px=mix(x+28*baseScale,x+57*baseScale,v);py=mix(floor-131*baseScale,floor-54*baseScale,v)
   if t>=67.8:px=x+57*baseScale;py=floor-54*baseScale
  else:
   # rise is staged with a new camera after a cut, page remains attached to right wrist.
   cr=1-ease((t-70.8)/2.3);wr=(mix(40,57,cr),mix(-150,-54,cr))
   a=A(x,mood='neutral',crouch=cr,wrists=[(mix(-35,-47,cr),mix(-125,-69,cr)),wr]);px=x+wr[0]*baseScale;py=floor+wr[1]*baseScale
  polygon(c,[(px-17,py-20),(px+19,py-18),(px+17,py+7),(px-15,py+10)],'#e9d9b9')
  for j in range(3):stroke(c,[(px-8,py-10+j*5),(px+10,py-10+j*5)],'#9b9d94',1)
  A(friend,'mina',mood='neutral',wrists=[(-58,-167),(35,-125)],sc=baseScale*.9)
  rain(c,W,H,t)
 elif scene=='cafe':
  box(c,0,0,W,H,'#c6bda7');box(c,0,floor,W,H,'#8c8169')
  box(c,W*.07,H*.14,W*.43,H*.35,'#70969d',4)
  for j in range(4):box(c,W*.09+j*W*.105,H*.16,W*.09,H*.30,'#b7d0c8',2)
  box(c,W*.62,H*.20,W*.27,H*.27,'#50665c',4);label(c,'COFFEE',W*.66,H*.27,22,'#e5d6b5',True)
  for j in range(3):stroke(c,[(W*.65,H*.32+j*23),(W*.84,H*.32+j*23)],'#b9c6a4',2)
  # barista stands behind counter, lower body correctly occluded by front panel
  A(W*.64,'barista',mood='smile',sc=baseScale*.95,y=floor-20,wrists=[(max(-55,min(10,(mix(W*.66,W*.47,ease((t-76.38)/5.72))-W*.64)/(baseScale*.95))),-126),(35,-137)])
  ty=floor-114*baseScale;box(c,W*.42,ty,W*.53,21,'#8b694e',4);box(c,W*.43,ty+21,W*.52,H,'#ad8c68')
  for j in range(6):stroke(c,[(W*.45+j*W*.085,ty+30),(W*.45+j*W*.085,H)],'#846b54',2,.4)
  cupx=mix(W*.66,W*.47,ease((t-76.38)/5.72));cupy=ty-25
  box(c,cupx-13,cupy,26,24,'#eee2c8',4);stroke(c,[(cupx+13,cupy+5),(cupx+23,cupy+5),(cupx+23,cupy+17),(cupx+13,cupy+17)],'#eee2c8',4)
  for j in range(3):stroke(c,[(cupx+j*4-4,cupy-3),(cupx+j*4-7,cupy-12-(t*7+j*3)%8)],'#f5ead0',1,.5)
  x=W*.47-58*baseScale;hx=(cupx-x)/baseScale;hy=(cupy+10-floor)/baseScale
  # approach cup only once its handle enters reachable distance
  target=(max(35,min(60,hx)),hy);A(x,mood='neutral',wrists=[(-35,-125),target])
  A(W*.13,'mina',mood='smile',sc=baseScale*.78)
  plant(c,W*.91,ty,1)
 elif scene=='memory':
  box(c,0,floor,W,H,'#b6b596');tree(c,W*.18,floor,1.6,t);tree(c,W*.84,floor,1.5,t)
  box(c,W*.24,floor-97*baseScale,W*.54,18,'#a48a65',5)
  for j in range(3):box(c,W*.25,floor-97*baseScale-55+j*17,W*.52,11,'#b89c73',3)
  for xx in [W*.29,W*.72]:stroke(c,[(xx,floor-97*baseScale+18),(xx,floor)],'#6e6b58',7)
  A(W*.39,pose='sit',mood='smile');A(W*.65,'eli',pose='sit',mood='smile')
  col(c,'#ddc99f',.16);c.paint()
 elif scene in ('gate','garden','lantern','pot','plant','party','end'):
  box(c,0,floor-45,W,H,'#8da58a');polygon(c,[(W*.45,floor-H*.17),(W*.54,floor-H*.17),(W*.93,H),(W*.17,H)],'#d9c7a1')
  # layered trees, brickwork, gate, raised beds and foreground leaves
  for xx,ss in [(W*.05,1.4),(W*.92,1.6)]:tree(c,xx,floor-55,ss,t)
  box(c,0,floor-105,W*.25,80,'#a4866c');box(c,W*.76,floor-105,W*.24,80,'#a4866c')
  for side in [0,W*.76]:
   for row in range(4):
    for j in range(5):stroke(c,[(side+j*65+(row%2)*25,floor-105+row*20),(side+j*65+(row%2)*25,floor-86+row*20)],'#c8b293',1)
  # string on stable supports; lantern positions connected, not levitating
  lx=W*.21;rx=W*.82;ry=H*.27
  for xx in [lx,rx]:stroke(c,[(xx,floor-35),(xx,ry-20)],'#6a7560',7)
  rope=[(lx,ry),(W*.5,ry+35),(rx,ry)];stroke(c,rope,'#59664e',2)
  for j in range(6):
   xx=mix(lx,rx,(j+.5)/6);yy=ry+33*math.sin((j+.5)/6*math.pi);stroke(c,[(xx,yy),(xx,yy+18)],'#6b725b',1.5)
   oval(c,xx,yy+35,16,20,'#e4b677' if j%2 else '#b9c6a1');stroke(c,[(xx,yy+16),(xx,yy+54)],'#f1d8a0',1,.5)
  # raised bed front occludes supports but not hands/important contacts
  for j in range(6):
   bx=W*.07+j*W*.035;by=floor-30+j%2*8;stroke(c,[(bx,by),(bx,by-40)],'#4c785c',2);oval(c,bx,by-45,11,7,'#b2bf80');oval(c,bx+5,by-48,4,5,'#d3b476')
  box(c,W*.03,floor-5,W*.28,35,'#9a7556',3);box(c,W*.72,floor-5,W*.25,35,'#9a7556',3)
  for who,xx,yy,sc in [('elder',W*.80,floor-38,.70),('barista',W*.20,floor-65,.67)]:
   a=actor(c,xx,yy,sc,t,who,'stand','smile',wrists=[(-32,-125),(55,-170)])
   canx=xx+55*sc;cany=yy-170*sc;box(c,canx-10,cany-1,25,20,'#829c8a',3);stroke(c,[(canx+15,cany+6),(canx+28,cany+17)],'#829c8a',4)
   for k in range(3):oval(c,canx+29+k*2,cany+20+(t*22+k*7)%22,1,2,'#c9e1c8',.7)
  x=W*.43;friend=W*.69
  if scene=='gate':
   A(x,mood='neutral');A(friend,'mina',mood='smile',wrists=[(-66,-161),(35,-125)])
   # open gate is already clear: front-facing actor does not fake a turn
   for j in range(5):stroke(c,[(W*.77+j*12,floor-110-j*4),(W*.77+j*12,floor-10-j*4)],'#5b796e',5)
  elif scene=='lantern':
   # reachable hook at the actor's shoulder height, not the overhead background string
   hook=(x+54*baseScale,floor-229*baseScale)
   stroke(c,[(hook[0],floor-20),(hook[0],hook[1]-15)],'#73806b',5)
   stroke(c,[(hook[0],hook[1]-15),(hook[0]+12,hook[1]-15),(hook[0]+12,hook[1]-3)],'#bba57d',3)
   v=ease(min(1,(t-102.78)/4));wr=(54,mix(-181,-229,v)) if t<109.22 else (45,-189)
   A(x,mood='smile' if t>=109.22 else 'neutral',wrists=[(-35,-125),wr]);A(friend,'mina',mood='smile',wrists=[(-52,-201),(35,-125)])
   stroke(c,[hook,(friend-52*baseScale,floor-201*baseScale)],'#8e8263',2)
   lampY=floor+wr[1]*baseScale+30 if t<109.22 else hook[1]+32
   lampX=x+wr[0]*baseScale if t<109.22 else hook[0]
   stroke(c,[(lampX,lampY-30),(lampX,lampY-17)],'#817356',2);oval(c,lampX,lampY,22,26,'#edc386');stroke(c,[(lampX,lampY-24),(lampX,lampY+24)],'#f9dc9b',2)
  elif scene in ('pot','plant'):
   pose='kneel';cr=ease((t-115.4)/3.4) if scene=='pot' else 1;wr=(mix(35,55,cr),mix(-125,-54,cr));A(x,crouch=cr,mood='neutral',wrists=[(mix(-35,-45,cr),mix(-125,-68,cr)),wr]);A(friend,'mina',pose='kneel',mood='smile',sc=baseScale*.85,wrists=[(-54,-60),(40,-73)])
   px=x+55*baseScale;py=floor-54*baseScale
   # pot's bottom is supported by raised bed, matching wrist height
   bedY=py+33;box(c,px-42,bedY,98,80,'#a3815b',3);box(c,px-42,bedY,98,10,'#645443',2)
   c.save();c.translate(px,py);tilt=(1-ease((t-115.4)/6.24))*.22 if scene=='pot' else 0;c.rotate(tilt);polygon(c,[(-19,0),(19,0),(15,31),(-15,31)],'#c18e67');box(c,-22,-4,44,8,'#d2a077',2)
   if scene=='plant':
    stroke(c,[(0,0),(0,-36)],'#4e805e',3);oval(c,-10,-23,13,6,'#739e6e');oval(c,10,-33,13,6,'#86ab77')
   c.restore()
  elif scene=='end':
   wt=(t-178.2)*.5;A(W*.37+wt*76/1.16*baseScale,mood='smile',wt=wt);A(W*.65+wt*76/1.16*baseScale*.82,'mina',mood='smile',sc=baseScale*.82,wt=wt+.2)
  else:
   A(x,mood='smile',pose='wave' if scene=='party' and 151<t<153.76 else 'stand');A(friend,'mina',mood='smile',pose='wave' if 151.5<t<154 else 'stand',sc=baseScale*.87)
   if scene=='party':
    # table, seated guest and visible refreshments create an actual gathering
    box(c,W*.13-31,floor+15-97*.71,67,11,'#a28a6d',3)
    for legx in [W*.13-25,W*.13+28]:stroke(c,[(legx,floor+15-97*.71+10),(legx,floor+15)],'#746652',4)
    actor(c,W*.13,floor+15,.71,t,'eli','sit','smile');box(c,W*.07,floor-65,W*.20,12,'#d5b28a',3)
    for dx in [.09,.23]:stroke(c,[(W*dx,floor-53),(W*dx,floor+20)],'#756b58',4)
    for j in range(3):box(c,W*.10+j*W*.04,floor-82,12,16,'#eee0bf',2)
  # foreground foliage layers frame the scene instead of repeating skyline blocks
  for j in range(5):oval(c,W*.02+j*15,H*.89+(j%2)*15,28,13,'#5a8067')
 c.restore()
 # Fine matte grain: deterministic original texture, no external assets.
 for j in range(80):oval(c,(j*139.7)%W,(j*271.3)%H,.5,.5,'#f3e7cb',.06)
 if t<5.6:
  a=min(1,t/1.0,(5.6-t)/1);c.save();c.push_group();x=42;y=H*.12
  if portrait:label(c,'FINDING MY',x,y,34,bold=True);label(c,'OWN BEAT',x,y+43,34,bold=True)
  else:label(c,'FINDING MY OWN BEAT',x,y,32,bold=True)
  c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
 karaoke(c,W,H,t,portrait)
 surface.flush();return surface

def export_metadata():
 (P/'analysis/edit-plan.json').write_text(json.dumps({'duration':D,'fps':FPS,'shots':SHOTS},indent=2));(P/'analysis/lyrics-timed.json').write_text(json.dumps({'status':'ASR-based editorial draft; original lyric confirmation pending','phrases':LYRICS},indent=2))
 def stamp(t):
  ms=round(t*1000);return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
 srt=[]
 for i,l in enumerate(LYRICS):srt.append(f"{i+1}\n{stamp(l['start'])} --> {stamp(l['end'])}\n"+' '.join(w['word'].strip() for w in l['words'])+'\n')
 (P/'final/Finding_My_Own_Beat_lyrics.srt').write_text('\n'.join(srt))
def render(portrait):
 name='Finding_My_Own_Beat_v4_'+('9x16' if portrait else '16x9');w,h=(1080,1920) if portrait else (1920,1080)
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
