"""Authored picture revision; reusable characters and real-picture repetition gates."""
import math,json,sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
import cairo
import finding_my_own_beat_v6 as b
from drawing import *
from characters import draw_character,scene_camera
from studio import preflight
P=Path('outputs/finding-my-own-beat-v7');D=b.D;FPS=b.FPS;SRC=b.SRC;F=b.F
SOURCES=[Path(__file__),Path(b.__file__)]+[Path(__file__).with_name(n) for n in ['drawing.py','characters.py','shot_audit.py','studio.py']]
# The original music timing stays intact. Each entry now specifies a new subject/state.
SUBJECTS=[
 ('city','A solitary rainy bus stop'),('room','A supported seated wait'),('room','Closer seated sadness; entire room camera'),
 ('notebook','Unfinished garden sketch on desk'),('photo','Framed memory on wall'),('coatpeg','Coat and closed umbrella prepared by door'),
 ('door','Decision to leave the room'),('shelter_bench','Empty waiting bench and a bag behind rain-streaked glass'),('puddle','Rain rings interrupt a city reflection'),
 ('shelter','A friend shares an umbrella'),('umbrella_edge','Sheltering canopy and runoff close detail'),('bridge','Two people rest beside the river'),
 ('reflection','River carries reflected lights'),('cross_signal','Pedestrian signal turns green'),('streetlamp','Street lamp lights a wet path'),
 ('loose_page','A single loose page with its own unfinished planting diagram'),('letter','Old handwritten envelope, no added invented lyric'),('river_path','Open path beyond the rain'),
 ('cafe','A warm cafe with a server'),('cafe','Coffee supported by cup and saucer'),('cafe_window','Morning window, coffee and two empty chairs'),
 ('memory','Photograph in warm light'),('sunleaf','Sun through a new leaf'),('gate','Arrival at the community garden'),
 ('seedpacket','Seeds and the project sketch'),('lantern_wide','Garden structure ready for the gathering'),('knot','Rope secured to its post, no hanging action'),
 ('lamp_glass','Lantern folds against leaves'),('garden_beds','Prepared beds, tools and a watering can resting'),('tools','Soil, gloves and trowel supported by workbench'),
 ('soil','Pot and seed packet in soil detail'),('seedling','Young plant rooted in pot'),('flowers','Blooming beds and a butterfly'),
 ('fruit_table','Shared fruit, cups and napkins on the table'),('birds','Instrumental river and birds'),('terrace','Gathering seen through the terrace gate'),
 ('guest','A distinct guest portrait at the gathering'),('cups','Two cups and a shared plate'),('canopy_evening','Lantern canopy against the evening sky'),
 ('garden_path','A lit path connects beds and table'),('leafshadow','Leaf shadows fall across the garden sketch'),('sunset_street','The city warms at sunset'),
 ('river_lights','Evening lights on river water'),('picnic','Community gathered around its table'),('return','Return to the same room in daylight'),
 ('window_plant','New plant beside the room window'),('finished_book','The finished garden sketch and a planted cutting')]
SHOTS=[]
for i,(old,(scene,meaning)) in enumerate(zip(b.SHOTS,SUBJECTS)):
 SHOTS.append({**old,'scene':scene,'meaning':meaning,'subject':scene,'state':meaning,'index':i})
b.SHOTS=SHOTS
karaoke=b.karaoke;b.karaoke=lambda *args:None

def cast(c,x,floor,scale,t,who='ava',mood='neutral',seated=False,facing=1,umbrella=False):
 return draw_character(c,x,floor,scale,t,cast=b.CAST,who=who,action='sit' if seated else 'hold-umbrella' if umbrella else 'stand',mood=mood,facing=facing)
b.character=cast
BASE={'city','room','notebook','photo','door','rain','shelter','bridge','paper','cafe','memory','gate','birds','return'}

def background(c,W,H,top,bottom):
 g=cairo.LinearGradient(0,0,0,H)
 for stop,h in [(0,top),(1,bottom)]:g.add_color_stop_rgb(stop,*(int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)))
 c.set_source(g);c.paint()
def wood(c,W,H,y,hue='#a58060'):
 box(c,0,y,W,H-y,hue)
 for j in range(7):stroke(c,[(0,y+j*51),(W,y+j*51)],'#e0c19a',2,.22)
def cup(c,x,y,s=1,hue='#f0ddbd'):
 oval(c,x,y+5,54*s,9*s,'#d8be91');box(c,x-32*s,y-51*s,64*s,51*s,hue,8*s)
 oval(c,x,y-48*s,30*s,7*s,'#77513e');stroke(c,[(x+31*s,y-42*s),(x+49*s,y-42*s),(x+49*s,y-14*s),(x+32*s,y-14*s)],hue,5*s)
def lamp(c,x,y,s=1):
 stroke(c,[(x,y-80*s),(x,y-45*s)],'#6b6751',3*s);oval(c,x,y,34*s,45*s,'#e3ac68')
 for dx in [-12,0,12]:stroke(c,[(x+dx*s,y-40*s),(x+dx*1.4*s,y),(x+dx*s,y+40*s)],'#bd8154',1.5*s)
def packet(c,x,y,s=1):
 box(c,x-38*s,y-52*s,76*s,104*s,'#eed6a1',3*s);box(c,x-38*s,y-52*s,76*s,19*s,'#739473')
 stroke(c,[(x,y+30*s),(x,y-16*s)],'#557958',2*s);oval(c,x-10*s,y+1*s,12*s,5*s,'#71986a');oval(c,x+10*s,y-12*s,12*s,5*s,'#87a773')
def pot(c,x,y,s=1,planted=True):
 polygon(c,[(x-48*s,y),(x+48*s,y),(x+36*s,y+85*s),(x-36*s,y+85*s)],'#bb8059');oval(c,x,y,48*s,12*s,'#634d37')
 if planted:
  stroke(c,[(x,y),(x,y-115*s)],'#548058',4*s)
  for dx,dy in [(-20,-48),(20,-87),(-14,-109)]:oval(c,x+dx*s,y+dy*s,23*s,10*s,'#83a875' if dx>0 else '#658d61')
def garden(c,W,H,t,dusk=False):
 background(c,W,H,'#496678' if dusk else '#92b8b4','#c9a88b' if dusk else '#d8cfab')
 box(c,0,H*.65,W,H*.35,'#71876b' if dusk else '#93a57f')
 for x in [W*.05,W*.93]:b.tree(c,x,H*.79,1.1,t)
 polygon(c,[(W*.48,H*.61),(W*.54,H*.61),(W*.83,H),(W*.21,H)],'#c6b08c')


def draw(t,portrait=False):
 shot=next((s for s in SHOTS if s['start']<=t<s['end']),SHOTS[-1]);scene=shot['scene']
 if scene in BASE:
  surface=b.draw(t,portrait);c=cairo.Context(surface);c.scale(1.6,1.6)
  W,H=(675,1200) if portrait else (1200,675)
 else:
  W,H=(675,1200) if portrait else (1200,675);surface=cairo.ImageSurface(cairo.FORMAT_RGB24,int(W*1.6),int(H*1.6));c=cairo.Context(surface);c.scale(1.6,1.6)
  u=(t-shot['start'])/(shot['end']-shot['start'])
  if scene=='shelter_bench':
   background(c,W,H,'#3d5a70','#7d959a');box(c,W*.08,H*.18,W*.84,H*.53,'#597d8b',6)
   for xx in [W*.12,W*.88]:stroke(c,[(xx,H*.18),(xx,H*.82)],'#344c5a',9)
   yy=H*.61;box(c,W*.19,yy,W*.62,22,'#b29a75',4)
   for xx in [W*.25,W*.75]:stroke(c,[(xx,yy+22),(xx,H*.80)],'#425867',9)
   box(c,W*.61,yy-78,66,78,'#a77e59',12);stroke(c,[(W*.63,yy-72),(W*.63,yy-99),(W*.68,yy-99),(W*.68,yy-72)],'#bba17d',6)
   b.rain(c,W,H,t)
  elif scene=='loose_page':
   background(c,W,H,'#829485','#9fab95');wood(c,W,H,H*.23,'#8d6c50')
   x=W*.50;y=H*.47;ww=W*.56;hh=H*.34;box(c,x-ww/2,y-hh/2,ww,hh,'#e7d7b4',4)
   for j in range(5):stroke(c,[(x-ww*.40,y+hh*(j*.14-.26)),(x+ww*.40,y+hh*(j*.14-.26))],'#b4b39c',1.5)
   stroke(c,[(x,y+hh*.30),(x,y-hh*.24)],'#628263',5);oval(c,x-28,y,32,13,'#87a276');oval(c,x+29,y-35,31,13,'#a3b48a')
   stroke(c,[(W*.82,H*.62),(W*.88,H*.35)],'#bc9868',11)
  elif scene=='coatpeg':
   background(c,W,H,'#7d8a91','#a2a698');x=W*.48;y=H*.40;box(c,x-120,y-110,240,20,'#725b46',4)
   for dx in [-70,70]:stroke(c,[(x+dx,y-100),(x+dx,y-72)],'#d9c39b',7)
   polygon(c,[(x-110,y-70),(x-60,y-82),(x-15,y-50),(x-29,y+150),(x-112,y+150)],'#c18755')
   stroke(c,[(x+70,y-70),(x+70,y+200),(x+91,y+212),(x+103,y+199)],'#b7b4a0',6)
   polygon(c,[(x+70,y-30),(x+43,y+140),(x+96,y+140)],'#547b7e')
  elif scene in ('puddle','reflection','river_lights'):
   background(c,W,H,*({'puddle':('#4a6574','#2c465b'),'reflection':('#3e7182','#6b9699'),'river_lights':('#303d63','#6b6d89')}[scene]))
   if scene=='puddle':
    polygon(c,[(W*.1,H*.35),(W*.83,H*.29),(W*.96,H*.64),(W*.15,H*.71)],'#253e54');b.rain(c,W,H,t)
   else:
    for j in range(12):box(c,j*W/11,H*.22+((j*31)%70),W*.05,H*.15,'#34495e')
   for j in range(14):
    xx=(j*113)%W;yy=H*(.40+(j%7)*.045);width=22+(j*17)%65
    stroke(c,[(xx-width,yy),(xx+width+5*math.sin(t+j),yy)],'#dbb67a' if scene=='river_lights' else '#b7ccd0',2+j%3,.45)
   if scene=='puddle':
    for j in range(4):
     rr=12+((t*18+j*23)%80);c.save();c.translate(W*(.3+j*.13),H*(.43+j%2*.1));c.scale(1,.30);col(c,'#b7cad0',.5*(1-rr/100));c.set_line_width(2);c.arc(0,0,rr,0,math.tau);c.stroke();c.restore()
  elif scene=='umbrella_edge':
   background(c,W,H,'#263b54','#58778b');b.canopy(c,W*.43,H*.43,W*.65,t,'#7da49e',length=H)
   for j in range(9):oval(c,W*(.1+j*.1),H*.43+(t*105+j*43)%(H*.20),2,6,'#bed8df',.7)
   b.rain(c,W,H,t,protected=(0,W,H*.43))
  elif scene=='cross_signal':
   background(c,W,H,'#465c73','#7d9294');b.skyline(c,W,H,t,False);box(c,0,H*.72,W,H*.28,'#566b78')
   for j in range(6):polygon(c,[(W*(j*.19-.1),H),(W*(j*.19+.015),H),(W*.54+(j-3)*36,H*.73),(W*.51+(j-3)*36,H*.73)],'#c4cabd')
   x=W*.70;stroke(c,[(x,H*.82),(x,H*.25)],'#324b58',13);box(c,x-45,H*.24,90,150,'#283e49',15);oval(c,x,H*.24+42,22,22,'#739373' if u>.25 else '#bd886c');oval(c,x,H*.24+107,22,22,'#8fbd92' if u>.25 else '#485d58')
  elif scene=='streetlamp':
   background(c,W,H,'#22324e','#637b85');x=W*.35;stroke(c,[(x,H*.84),(x,H*.26),(x+80,H*.26)],'#344b5c',13);oval(c,x+80,H*.26,37,12,'#edcf92');polygon(c,[(x+44,H*.27),(x+116,H*.27),(W*.88,H*.84),(W*.10,H*.84)],'#edcf92',.17)
   box(c,0,H*.84,W,H*.16,'#3b5363');b.rain(c,W,H,t)
  elif scene=='letter':
   background(c,W,H,'#697d8b','#a1a998');wood(c,W,H,H*.30,'#80644e');x=W*.52;y=H*.50
   box(c,x-150,y-85,300,170,'#ded0ae',4);stroke(c,[(x-150,y-85),(x,y+20),(x+150,y-85)],'#b7a883',3);oval(c,x,y+22,18,18,'#ad7865')
   b.photo(c,W*.17,H*.28,.75)
  elif scene=='river_path':
   background(c,W,H,'#7b9da6','#c1c4ad');box(c,0,H*.50,W,H*.25,'#76999e');polygon(c,[(W*.40,H*.54),(W*.46,H*.54),(W,H),(W*.09,H)],'#b9b398')
   for j in range(9):stroke(c,[(W*.23+j*W*.10,H*.77),(W*.23+j*W*.10,H*.60)],'#b8c8ba',4)
   stroke(c,[(0,H*.60),(W,H*.60)],'#d6d6bd',6);b.tree(c,W*.10,H*.86,1.4,t)
  elif scene=='cafe_window':
   background(c,W,H,'#cabfa9','#e2d2af');box(c,W*.13,H*.15,W*.74,H*.42,'#99babb',4)
   stroke(c,[(W*.5,H*.15),(W*.5,H*.57)],'#eee0bd',8);wood(c,W,H,H*.68,'#a77d57')
   for xx in [W*.28,W*.75]:box(c,xx-32,H*.63,64,100,'#6f8980',18)
   cup(c,W*.47,H*.70,1.4);b.plant(c,W*.80,H*.68,1)
  elif scene in ('sunleaf','leafshadow'):
   background(c,W,H,'#a5b4a0' if scene=='sunleaf' else '#d8c99f','#d5cfaa' if scene=='sunleaf' else '#b3946e')
   if scene=='leafshadow':wood(c,W,H,H*.23,'#bd9b70');b.notebook(c,W*.50,H*.50,3.6)
   else:oval(c,W*.72,H*.25,65,65,'#f2dba0')
   stroke(c,[(W*.12,H*.80),(W*.48,H*.36),(W*.79,H*.17)],'#4c7054' if scene=='sunleaf' else '#726b53',9,1 if scene=='sunleaf' else .22)
   for j in range(5):
    xx=W*(.25+j*.1);yy=H*(.64-j*.10);oval(c,xx+28,yy-18,51,24,'#527957' if scene=='sunleaf' else '#726b53',.85 if scene=='sunleaf' else .22)
  elif scene=='seedpacket':
   background(c,W,H,'#a3b69c','#d0c5a0');wood(c,W,H,H*.37);b.notebook(c,W*.68,H*.52,2.1);packet(c,W*.30,H*.50,2.2)
   for j in range(7):oval(c,W*.32+j*14,H*.71+(j%2)*11,5,3,'#6a5438')
  elif scene in ('lantern_wide','garden_beds','terrace','picnic'):
   garden(c,W,H,t,dusk=scene=='picnic')
   if scene=='lantern_wide':
    for xx in [W*.20,W*.80]:stroke(c,[(xx,H*.83),(xx,H*.25)],'#6b775c',9)
    stroke(c,[(W*.20,H*.25),(W*.50,H*.30),(W*.80,H*.25)],'#6e7658',3)
    for j in range(4):lamp(c,W*(.28+j*.15),H*.34,.8)
   elif scene=='garden_beds':
    for j in range(3):
     x=W*(.22+j*.27);box(c,x-65,H*.58+j%2*40,130,100,'#99714e',5)
     for k in range(4):b.plant(c,x-42+k*28,H*.59+j%2*40,.48)
    box(c,W*.15,H*.82,60,38,'#6f8f7c',5)
   else:
    fy=H*.79;ty=fy-90
    for who,xx,sc in [('ava',W*.34,1.25),('mina',W*.66,1.15),('elder',W*.82,.85)]:cast(c,xx,fy,sc,t,who,'smile',facing=-1 if who!='ava' else 1)
    box(c,W*.20,ty,W*.60,18,'#c9a679',4)
    for xx in [W*.24,W*.76]:stroke(c,[(xx,ty+18),(xx,fy+35)],'#766344',7)
    for j in range(4):cup(c,W*(.28+j*.14),ty,.45)
    if scene=='terrace':
     box(c,0,0,W*.10,H,'#526f60');box(c,W*.90,0,W*.10,H,'#526f60');box(c,0,0,W,H*.15,'#526f60')
    else:
     stroke(c,[(0,H*.22),(W,H*.18)],'#68634c',3)
     for j in range(6):lamp(c,W*(.10+j*.16),H*.26,.65)
  elif scene=='knot':
   background(c,W,H,'#91a6a0','#c1bc9a');x=W*.52;box(c,x-23,H*.17,46,H*.70,'#7f8064',7);stroke(c,[(0,H*.39),(x+15,H*.43),(W,H*.32)],'#d0ba88',13)
   c.save();c.translate(x,H*.42);c.scale(1,.65);col(c,'#ad9060');c.set_line_width(10);c.arc(0,0,32,0,math.tau);c.stroke();c.restore();stroke(c,[(x+15,H*.43),(x+45,H*.61)],'#bda371',10)
  elif scene=='lamp_glass':
   background(c,W,H,'#7c9d8a','#b9bb91');lamp(c,W*.43,H*.45,3.3);b.tree(c,W*.91,H*.84,1.3,t)
  elif scene in ('tools','soil','seedling'):
   background(c,W,H,*({'tools':('#879c8a','#a8b38f'),'soil':('#c6b899','#ac9371'),'seedling':('#8ba89a','#d9d0a7')}[scene]));wood(c,W,H,H*.26,'#9c7956')
   if scene=='tools':
    x=W*.40;y=H*.50;stroke(c,[(x-80,y-65),(x+20,y+40)],'#ba8d5e',25);polygon(c,[(x+5,y+15),(x+83,y+16),(x+105,y+100),(x+40,y+85)],'#5c7874')
    for dx in [0,72]:box(c,W*.64+dx,H*.44,55,95,'#c8bd96',15)
   elif scene=='soil':
    pot(c,W*.35,H*.48,2.2,False);packet(c,W*.76,H*.53,1.3)
    for j in range(25):oval(c,W*.15+j*17,H*.72+j%3*6,4,3,'#654e36')
   else:pot(c,W*.50,H*.58,2.5,True)
  elif scene=='flowers':
   background(c,W,H,'#a7bea0','#d7c8a0');box(c,0,H*.76,W,H*.24,'#8d7550')
   for j in range(9):
    x=W*(.08+j*.105);y=H*(.48+(j%3)*.09);stroke(c,[(x,H*.80),(x,y)],'#527850',5)
    for k in range(6):oval(c,x+17*math.cos(k*math.tau/6),y+17*math.sin(k*math.tau/6),13,13,'#c49d80' if j%2 else '#dfc68d')
    oval(c,x,y,9,9,'#9c7855')
   x=W*.61+30*math.sin(t);y=H*.27;oval(c,x-11,y,14,7,'#b9916b');oval(c,x+11,y,14,7,'#b9916b')
  elif scene in ('fruit_table','cups'):
   background(c,W,H,'#bbc3a6' if scene=='fruit_table' else '#8ca59e','#d3bc90');wood(c,W,H,H*.48,'#b28a63')
   if scene=='fruit_table':
    oval(c,W*.48,H*.60,145,27,'#dcd1b0')
    for j in range(7):oval(c,W*.35+j*31,H*.57+(j%2)*18,24,23,'#c08a65' if j%2 else '#b8b679')
    box(c,W*.73,H*.56,90,85,'#e4d5b2');cup(c,W*.18,H*.65,1.4)
   else:cup(c,W*.31,H*.55,2,'#eee0c6');cup(c,W*.73,H*.61,1.7,'#7b9f97');oval(c,W*.48,H*.74,103,14,'#dac09a')
  elif scene=='guest':
   garden(c,W,H,t);fy=H*.92
   with scene_camera(c,target=(W*.50,fy-240*1.7),anchor=(W*.50,H*.40),zoom=1.65):cast(c,W*.50,fy,1.7,t,'elder','smile')
  elif scene=='canopy_evening':
   background(c,W,H,'#4a657d','#bca48e');stroke(c,[(0,H*.31),(W*.50,H*.44),(W,H*.30)],'#65624e',5)
   for j in range(7):lamp(c,W*(.04+j*.155),H*(.38+.1*math.sin(j/6*math.pi)),1.2)
   for j in range(20):oval(c,(j*97)%W,H*.15+(j%4)*18,1.5,1.5,'#e5d7b4',.6)
  elif scene=='garden_path':
   garden(c,W,H,t,True)
   for j in range(5):
    for xx in [W*(.42-j*.055),W*(.60+j*.055)]:box(c,xx,H*(.63+j*.06),7,40,'#526550');oval(c,xx+3,H*(.63+j*.06),9,9,'#e3bf83')
  elif scene=='sunset_street':
   background(c,W,H,'#798da1','#dfbc99');oval(c,W*.42,H*.35,70,70,'#edcf9c');b.skyline(c,W,H,t,True);box(c,0,H*.77,W,H*.23,'#596e7a');cast(c,W*.24,H*.77,1.15,t,mood='smile')
  elif scene=='window_plant':
   background(c,W,H,'#d8d0b6','#a7bcb3');box(c,W*.12,H*.12,W*.76,H*.49,'#9bbabd');stroke(c,[(W*.51,H*.12),(W*.51,H*.61)],'#e3d7b7',10);wood(c,W,H,H*.64,'#a98c67');pot(c,W*.48,H*.64,2.1,True)
  elif scene=='finished_book':
   background(c,W,H,'#b1bba4','#d7c8a6');wood(c,W,H,H*.24,'#b59973');b.notebook(c,W*.46,H*.48,4.2);pot(c,W*.85,H*.65,1.2,True)
   # Complete the second lantern on the sketch, visibly different from the opening.
   x=W*.46+29*4.2;y=H*.48+5*4.2;oval(c,x,y,6*4.2,8*4.2,'#daa35e')
  else:raise ValueError(scene)
 karaoke(c,W,H,t,portrait);surface.flush();return surface

def export_metadata():
 b.P=P;b.export_metadata()
 (P/'analysis/visual-contract.json').write_text(json.dumps({'version':1,'restrained_characters':True,'repetition_gate':'required preflight + encoded','new_source_files':[str(p) for p in SOURCES],'lyric_status':'unchanged ASR draft; original confirmation pending'},indent=2)+'\n')

def render(portrait):
 suffix='9x16' if portrait else '16x9';receipt=preflight(sys.modules[__name__],portrait,P/'analysis'/f'preflight-{suffix}.json')
 if not receipt['passed']:raise RuntimeError('Repeated pictures; inspect preflight receipt and revise before rendering')
 name='Finding_My_Own_Beat_v7_'+suffix;w,h=(1080,1920) if portrait else (1920,1080)
 cmd=[F,'-y','-v','warning','-f','rawvideo','-pixel_format','bgr0','-video_size',f'{w}x{h}','-framerate',str(FPS),'-i','-','-i',str(SRC),'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','18','-threads','4','-pix_fmt','yuv420p','-c:a','copy','-t',str(D),'-movflags','+faststart',str(P/'final'/f'{name}.mp4')]
 with open(P/'logs'/f'{name}.log','w') as log:
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=log)
  try:
   for n in range(math.ceil(D*FPS)):
    proc.stdin.write(draw(n/FPS,portrait).get_data())
    if n%(FPS*15)==0:print(name,n/FPS,flush=True)
  finally:proc.stdin.close()
  if proc.wait()!=0:raise RuntimeError('render failed')

if __name__=='__main__':
 export_metadata()
 if '--preview' in sys.argv:
  for portrait in [False,True]:
   tw,th=(280,158) if not portrait else (160,284)
   for offset in [0,24]:
    page=Image.new('RGB',(6*tw,4*(th+22)),'#142b37');dd=ImageDraw.Draw(page)
    for j,s in enumerate(SHOTS[offset:offset+24]):
     fp=P/'review'/f'pre-{int(portrait)}-{offset+j:02d}.png';draw((s['start']+s['end'])/2,portrait).write_to_png(str(fp));im=Image.open(fp);im.thumbnail((tw,th));x=j%6*tw;y=j//6*(th+22);page.paste(im,(x,y));dd.text((x+2,y+th),f"{offset+j} {s['scene']}",fill='white')
    page.save(P/'review'/f'design-{int(portrait)}-{offset}.jpg')
 else:render('--portrait' in sys.argv)
