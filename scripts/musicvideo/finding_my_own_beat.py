"""Original authored vector MV; source song preserved, no synthetic speech/stock art."""
import cairo, math, json, subprocess, sys, hashlib
from pathlib import Path
import numpy as np
import imageio_ffmpeg
P=Path('outputs/finding-my-own-beat'); F=imageio_ffmpeg.get_ffmpeg_exe(); SRC=Path('/home/huybq1/Music/Finding_My_Own_Beat.mp3')
D=180.767292; FPS=24
# Narrative cuts follow measured sung-phrase boundaries; instrumental changes are explicit.
BEATS=[(0,'room','wide','The empty space'),(6.2,'room','detail','Two cups, one untouched'),(12.34,'room','close','Tears'),(19,'room','wide','Cold room'),(25.52,'photo','detail','A photograph left behind'),(31.02,'photo','medium','Turn the frame face down'),(37.18,'rain','wide','Step into rain'),(43.68,'rain','close','Breathe, open hand'),(50.98,'bridge','wide','Rise'),(58,'bridge','medium','Find the light'),(64.02,'steps','wide','Climb, hesitate'),(70.98,'steps','medium','Recover and continue'),(76.38,'cup','detail','Sunlight fills the cup'),(82.1,'street','wide','Find a rhythm'),(88.08,'street','medium','Memory follows, does not lead'),(95.06,'street','wide','Choose the open road'),(102.78,'bridge','wide','Return transformed'),(109.22,'bridge','close','Look toward the sun'),(115.4,'steps','wide','Climb with confidence'),(121.64,'roof','wide','Arrive'),(128.94,'roof','detail','Instrumental: scarf catches wind'),(134.4,'roof','wide','Instrumental: freedom in movement'),(139.84,'garden','wide','New growth'),(144.68,'garden','close','A quiet smile'),(147.78,'roof','wide','Final rise'),(153.76,'roof','medium','Face the light'),(160.02,'street','wide','Own stride'),(166.52,'roof','wide','Open arms'),(172.02,'garden','medium','Let the past rest'),(178.2,'garden','wide','Walk into the morning')]
# Split long phrases with motivated changes of viewpoint, continuous action time.
SHOTS=[]
for i,(s,scene,view,meaning) in enumerate(BEATS):
 e=BEATS[i+1][0] if i+1<len(BEATS) else D
 mid=s+(e-s)*.52
 SHOTS.append(dict(start=s,end=mid,scene=scene,view=view,meaning=meaning,beat=i))
 SHOTS.append(dict(start=mid,end=e,scene=scene,view=('medium' if view=='wide' else 'wide' if view=='close' else view),meaning=meaning+' / consequence',beat=i))
def rgb(h):
 return tuple(int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4))
def color(c,h,a=1):c.set_source_rgba(*rgb(h),a)
def rect(c,x,y,w,h,col,r=0):
 color(c,col)
 if r:
  c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,math.pi*1.5);c.close_path()
 else:c.rectangle(x,y,w,h)
 c.fill()
def ellipse(c,x,y,rx,ry,col,a=1):
 c.save();c.translate(x,y);c.scale(rx,ry);color(c,col,a);c.arc(0,0,1,0,math.tau);c.fill();c.restore()
def line(c,pts,col,width=2,a=1):
 color(c,col,a);c.set_line_width(width);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);c.move_to(*pts[0])
 for p in pts[1:]:c.line_to(*p)
 c.stroke()
def poly(c,pts,col,a=1):
 color(c,col,a);c.move_to(*pts[0])
 for p in pts[1:]:c.line_to(*p)
 c.close_path();c.fill()
def text(c,txt,x,y,size,col):
 color(c,col);c.select_font_face('DejaVu Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL);c.set_font_size(size);c.move_to(x,y);c.show_text(txt)
def city(c,W,H,t,day=False):
 for layer in range(3):
  ground=H*(.58+layer*.09)
  for j in range(-1,int(W/65)+2):
   x=j*69-layer*23;hh=65+((j*37+layer*53)%125)
   col=['#9aafbb','#6c8797','#385868'][layer] if day else ['#24344f','#243b54','#182e42'][layer]
   rect(c,x,ground-hh,62,hh+H,col)
   for wy in range(int(ground-hh+13),int(ground-5),19):
    for wx in range(int(x+10),int(x+55),16):
     if (wx+wy)%7<4:rect(c,wx,wy,4,7,'#eccb8e' if not day else '#b4ccd0')
def person(c,x,y,s,t,act='idle',face='sad',flip=False,foot_override=None):
 # grounded animated full-body design, independently articulated limbs
 c.save();c.translate(x,y);c.scale(-s if flip else s,s)
 ellipse(c,0,1,27,5,'#102633',.24)
 phase=math.sin(t*6.7);walk=act=='walk';dance=act=='dance'
 hip=-60;top=-111
 if walk:
  feet=[(-8+19*phase,-max(0,phase)*8),(8-19*phase,-max(0,-phase)*8)]
 elif dance:feet=[(-23,0),(23,-max(0,phase)*7)]
 else:feet=[(-15,0),(14,0)]
 if foot_override is not None:feet=foot_override
 for k,(fx,fy) in enumerate(feet):
  hx=(-9 if k==0 else 9);kx=(hx+fx)/2+(8 if walk else 1)
  line(c,[(hx,hip),(kx,-31),(fx,fy-5)],'#263c53',12)
  rect(c,fx-8,fy-8,22,9,'#e3e8e5',3);line(c,[(fx-8,fy),(fx+13,fy)],'#142e40',2)
 poly(c,[(-22,top),(-15,hip+5),(18,hip+5),(24,top),(11,top-7),(-11,top-7)],'#e7a45d')
 line(c,[(1,top+3),(1,hip)],'#f6c080',2);rect(c,-2,top+2,4,24,'#f8d8b6',1)
 # shoulders and actions: motion evolves across whole phrase, not reset per cut
 shoulders=[(-19,-105),(20,-105)]
 if act=='open':wrists=[(-55,-112-12*math.sin(t*1.2)),(56,-112-12*math.sin(t*1.2))]
 elif act=='cup':wrists=[(23,-80),(26,-83)]
 elif act=='photo':wrists=[(42,-84),(18,-78)]
 elif dance:wrists=[(-44,-130-12*phase),(46,-91+18*phase)]
 elif walk:wrists=[(-23+12*phase,-67),(23-12*phase,-67)]
 else:wrists=[(-26,-67),(27,-69)]
 for (sx,sy),(wx,wy) in zip(shoulders,wrists):
  ex=(sx+wx)/2+(-8 if sx<0 else 8);ey=(sy+wy)/2+10
  line(c,[(sx,sy),(ex,ey),(wx,wy)],'#d89250',10);ellipse(c,wx,wy,5,5,'#f3c5a0')
 if act=='cup':
  rect(c,20,-93,19,18,'#eee2cd',3);c.set_line_width(3);color(c,'#eee2cd');c.arc(40,-85,6,-math.pi/2,math.pi/2);c.stroke()
 rect(c,-5,-127,11,15,'#e9ad8c',3)
 # short black bob, face skin, visible adult proportions
 ellipse(c,0,-145,23,28,'#182835');rect(c,-24,-145,15,29,'#182835',4)
 ellipse(c,3,-143,18,22,'#f3c5a0')
 poly(c,[(-20,-145),(-14,-166),(8,-170),(23,-154),(9,-157),(-4,-148)],'#182835')
 blink=(t%4.8)<.13
 for ex in [-3,13]:
  if blink:line(c,[(ex-2,-146),(ex+2,-146)],'#3c3540',1.5)
  else:ellipse(c,ex,-146,2,2.5,'#263447')
 line(c,[(-7,-153),(-1,-154 if face!='sad' else -151)],'#4a3540',1.5)
 line(c,[(10,-154),(16,-153)],'#4a3540',1.5)
 if face=='sad':line(c,[(2,-132),(7,-134),(12,-132)],'#a56e68',1.5)
 else:line(c,[(1,-135),(6,-132),(12,-135)],'#a56e68',1.5)
 ellipse(c,-5,-137,4,2,'#dc9785',.35)
 # wind-driven scarf attached at neck
 pts=[(-7,-121),(-22,-124),(-39-8*math.sin(t*2),-118),(-57-8*math.sin(t*2.3),-125),(-52,-119),(-32,-113),(-14,-118)]
 poly(c,pts,'#4ca8aa');rect(c,-9,-125,18,7,'#62b6b0',2)
 c.restore()
def photo(c,x,y,angle=0,face_down=False):
 c.save();c.translate(x,y);c.rotate(angle);rect(c,-25,-32,50,64,'#d6b78e',3);rect(c,-20,-27,40,54,'#806c64' if face_down else '#8ba6b6')
 if not face_down:
  ellipse(c,-7,-6,6,7,'#eec2a0');ellipse(c,8,-6,6,7,'#d4a68c');rect(c,-15,2,15,19,'#dfa05f',4);rect(c,2,2,15,19,'#344e60',4)
 c.restore()
def draw(t,portrait=False):
 W,H=(540,960) if portrait else (960,540);outW,outH=(1080,1920) if portrait else (1920,1080)
 surf=cairo.ImageSurface(cairo.FORMAT_RGB24,outW,outH);c=cairo.Context(surf);c.scale(2,2)
 sh=next((s for s in SHOTS if s['start']<=t<s['end']),SHOTS[-1]);scene=sh['scene'];view=sh['view'];b=sh['beat'];bs=BEATS[b][0];u=(t-bs)/max(.1,(BEATS[b+1][0] if b+1<len(BEATS) else D)-bs)
 day=t>=76.38;ground=H*.79
 # Motivated framing: preserve actor and contacts while changing shot scale.
 if scene not in ('photo',):
  zoom=1 if t<10 else {'wide':1,'medium':1.22,'close':1.65,'detail':1.3}[view]
  fx=W*.48;fy=ground-90 if not portrait else ground-160
  c.translate(W*.5,H*.57);c.scale(zoom,zoom);c.translate(-fx,-fy)
 if scene=='photo':
  # Authored object insert: a connected hand rotates the frame; no remote gesture.
  rect(c,0,0,W,H,'#536779');rect(c,0,H*.48,W,H,'#b18b70')
  prog=max(0,min(1,(u-.15)/.7)) if b==5 else 0
  angle=prog*math.pi/2
  c.save();c.translate(W*.5,H*.53);c.scale(3.7 if portrait else 3,3.7 if portrait else 3)
  photo(c,0,0,angle,prog>.7)
  # Wrist remains at the rotating top-right corner.
  hx=25*math.cos(angle)+32*math.sin(angle);hy=25*math.sin(angle)-32*math.cos(angle)
  line(c,[(150,90),(85,40),(hx+8,hy)],'#d89250',15)
  ellipse(c,hx+5,hy,8,6,'#f3c5a0');c.restore()
  return surf
 grad=cairo.LinearGradient(0,0,0,H);grad.add_color_stop_rgb(0,*rgb('#9ebbc5' if day else '#15243e'));grad.add_color_stop_rgb(1,*rgb('#f4d4a3' if day else '#53677b'));c.set_source(grad);c.paint()
 # subtle clouds / sky layers, original forms
 for j in range(6):ellipse(c,(j*193+t*1.8)%(W+200)-100,H*.18+j%3*29,100,12,'#f5e9d3' if day else '#aabcca',.12)
 if day:ellipse(c,W*.72,H*.28,45,45,'#ffe6aa',.8)
 if scene in ('room','photo','cup'):
  rect(c,0,0,W,H,'#c4c8c6' if scene=='cup' else '#607181');rect(c,0,ground,W,H-ground,'#a18b78' if day else '#3c4b5b')
  # tall inset window and exterior, warm light becomes story change
  wx=W*.12;wy=H*.14;ww=W*.38;wh=H*.47
  rect(c,wx-8,wy-8,ww+16,wh+16,'#314453',3);rect(c,wx,wy,ww,wh,'#aecbd0' if day else '#1e354e')
  c.save();c.rectangle(wx,wy,ww,wh);c.clip();c.translate(wx,wy);city(c,ww,wh,t,day);c.restore()
  line(c,[(wx+ww/2,wy),(wx+ww/2,wy+wh)],'#405665',5);line(c,[(wx,wy+wh*.62),(wx+ww,wy+wh*.62)],'#405665',5)
  poly(c,[(wx,wy+wh),(wx+ww,wy+wh),(W*.84,H),(W*.13,H)],'#ffe7ab' if day else '#8babb8',.11)
  rect(c,W*.57,ground-50,W*.31,50,'#526975',9);rect(c,W*.59,ground-80,W*.27,49,'#6f8490',8)
  for j in range(5):line(c,[(0,ground+j*H*.055),(W,ground+j*H*.055)],'#a9b4b3',1,.15)
  tx=W*.56;ty=ground-15
  rect(c,tx,ty,W*.26,12,'#c3916e',3);line(c,[(tx+10,ty+10),(tx+5,ty+75)],'#324856',6);line(c,[(tx+W*.24,ty+10),(tx+W*.25,ty+75)],'#324856',6)
  photo(c,tx+W*.16,ty-33,math.pi/2 if t>=37.18 else 0,t>=37.18)
  rect(c,tx+12,ty-16,18,16,'#e8d9bd',3)
  if t<12.34:rect(c,tx+45,ty-16,18,16,'#9fb5bc',3)
  act='photo' if scene=='photo' and u<.55 else 'cup' if scene=='cup' else 'idle'
  px=W*.39;py=ground+40;sc=1.65 if portrait else 1.3
  if view=='close':px=W*.46;sc*=1.45;py=ground+100
  person(c,px,py,sc,t,act,'smile' if day else 'sad')
  # rain on exterior glass and tears explicitly, not unverified lyric captions
  if b==2:
   ellipse(c,px+sc*13,py-sc*(140-20*u),sc*1.4,sc*3,'#9dd4e2',.8)
 elif scene=='rain':
  city(c,W,H,t);rect(c,0,ground,W,H-ground,'#1b3549')
  for j in range(23):
   xx=(j*73)%W; yy=ground+(j*19)%(H-ground);ellipse(c,xx,yy,25,2,'#86bac5',.18)
  # street lamp with motivated cone
  lx=W*.77;line(c,[(lx,ground),(lx,ground-H*.58),(lx-35,ground-H*.58)],'#25394a',6);ellipse(c,lx-35,ground-H*.58,12,5,'#ffe1a0')
  poly(c,[(lx-40,ground-H*.58),(lx-130,ground),(lx+70,ground)],'#ffd897',.09)
  person(c,W*.43,ground+22,1.85 if portrait else 1.45,t,'open' if b==7 else 'idle','sad')
  for j in range(115):
   xx=(j*87-t*48)%W; yy=(j*119+t*340)%H;line(c,[(xx,yy),(xx-6,yy+20)],'#bad9e0',1,.35)
 elif scene in ('bridge','street'):
  city(c,W,H,t,day);rect(c,0,ground,W,H-ground,'#657e87' if day else '#213d54')
  if scene=='bridge':
   for j in range(12):
    x=j*W/11;line(c,[(x,ground-65),(x,ground+12)],'#b0c2bf' if day else '#587888',5)
   line(c,[(0,ground-65),(W,ground-65)],'#cee0d9' if day else '#78939f',8)
  else:
   line(c,[(0,ground+15),(W,ground+15)],'#d8c7a8',4)
   for j in range(4):rect(c,j*W/3-t*15%(W/3),ground+75,75,8,'#b7c3bc')
   # trees with distinct depth
   for j in [0,1]:
    x=W*(.12+.75*j);line(c,[(x,ground),(x,ground-150)],'#45665e',12);ellipse(c,x,ground-170,45,67,'#57877c');ellipse(c,x-25,ground-154,30,44,'#699a82')
  px=W*(.37+.20*u) if scene=='street' else W*.48
  person(c,px,ground+30,1.8 if portrait else 1.5,t,'walk' if scene=='street' else 'open','smile' if day or b>=8 else 'sad')
 elif scene=='steps':
  city(c,W,H,t,day);rect(c,0,ground,W,H-ground,'#385768')
  # staircase supports a continuous ascent across both camera cuts
  count=7;sw=W*.09;rise=H*.035;base=ground+H*.11
  for j in range(count):rect(c,W*.1+j*sw,base-j*rise,sw+1,H,'#6e9296' if day else '#425f77');line(c,[(W*.1+j*sw,base-j*rise),(W*.1+(j+1)*sw,base-j*rise)],'#d0d7c7',3)
  z=min(5.999,u*3 if b==10 else (1+u)*3 if b==11 else u*6);idx=int(z);v=z-idx
  px=W*.1+(z+.5)*sw;py=base-z*rise;sc=1.6 if portrait else 1.2
  # One foot planted on a tread, the other swings to the next tread.
  xa=W*.1+(idx+.5)*sw;ya=base-idx*rise
  xb=xa+sw*v;yb=ya-rise*v-22*math.sin(v*math.pi)
  feet=[((xa-px)/sc,(ya-py)/sc),((xb-px)/sc,(yb-py)/sc)]
  if idx%2:feet.reverse()
  person(c,px,py,sc,t,'idle','smile' if day else 'sad',foot_override=feet)
 elif scene=='roof':
  city(c,W,H,t,True);rect(c,0,ground,W,H-ground,'#597c83');rect(c,0,ground-28,W,28,'#b8c7bd');line(c,[(0,ground-28),(W,ground-28)],'#e1dfc4',5)
  # plants at rooftop edge, foreground depth
  for x in [W*.1,W*.86]:
   rect(c,x-25,ground-8,50,55,'#bc8665',4)
   for j in range(5):
    ang=-math.pi*.85+j*.28;xx=x+math.cos(ang)*40;yy=ground-35-abs(math.sin(ang))*55;line(c,[(x,ground),(xx,yy)],'#416f60',3);ellipse(c,xx,yy,10,21,'#5a9376')
  person(c,W*.5,ground+40,1.95 if portrait else 1.65,t,'dance' if b in (21,24,25) else 'open','smile')
  for j in range(7):
   xx=(j*127+t*9)%(W+80)-40;yy=H*.2+(j%4)*37+10*math.sin(t+j);line(c,[(xx-7,yy+3),(xx,yy),(xx+7,yy+3)],'#446879',1.5)
 elif scene=='garden':
  rect(c,0,ground-30,W,H,'#83a38a');poly(c,[(W*.48,ground-60),(W*.56,ground-60),(W*.92,H),(W*.15,H)],'#e4d1ae')
  for j in range(11):
   x=(j*117)%W;y=ground-20+j%3*35;line(c,[(x,y+35),(x,y-17)],'#4d775e',3);ellipse(c,x-10,y,13,6,'#628d68');ellipse(c,x+9,y-10,12,6,'#6f9d70');ellipse(c,x,y-23,6,7,'#edc683')
  person(c,W*(.46+.18*u if b==29 else .48),ground+42,1.85 if portrait else 1.5,t,'walk' if b==29 else 'idle','smile')
 # foreground fine framing and controlled typography only at intro/outro
 if t<10:
  a=min(1,t/1.5,(10-t)/1.5);c.save();c.push_group()
  if portrait:
   text(c,'FINDING',40,H*.12,32,'#f6e5c8');text(c,'MY OWN BEAT',40,H*.12+40,32,'#f6e5c8')
  else:
   text(c,'FINDING MY OWN BEAT',50,70,28,'#f6e5c8');line(c,[(50,85),(120,85)],'#e7a45d',3)
  c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
 # soft closing exposure to warm cream; not black and no song truncation
 if t>D-1.8:
  color(c,'#f1dfbd',min(.85,(t-(D-1.8))/1.8*.85));c.paint()
 surf.flush();return surf

def render(portrait=False):
 name='Finding_My_Own_Beat_'+('9x16' if portrait else '16x9'); w,h=(1080,1920) if portrait else (1920,1080)
 cmd=[F,'-y','-v','warning','-f','rawvideo','-pixel_format','bgr0','-video_size',f'{w}x{h}','-framerate',str(FPS),'-i','-','-i',str(SRC),'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-t',str(D),'-movflags','+faststart',str(P/'final'/f'{name}.mp4')]
 with open(P/'logs'/f'{name}.log','w') as log:
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=log)
  for n in range(math.ceil(D*FPS)):
   surf=draw(n/FPS,portrait);proc.stdin.write(surf.get_data())
   if n%(FPS*15)==0: print(name,n/FPS,flush=True)
  proc.stdin.close();assert proc.wait()==0
if __name__=='__main__':
 (P/'analysis/edit-plan.json').write_text(json.dumps({'duration':D,'fps':FPS,'shots':SHOTS},indent=2))
 if '--preview' in sys.argv:
  for portrait in (False,True):
   for t in [3,15,28,34,40,46,54,61,67,73,79,85,92,99,106,112,118,125,132,137,142,146,151,157,163,169,175,179]:
    draw(t,portrait).write_to_png(str(P/'review'/f'pre-{int(portrait)}-{t}.png'))
 else:render('--portrait' in sys.argv)
