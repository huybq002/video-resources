"""Original environmental/object-led 1816 documentary, native in both aspect ratios."""
import json,math,sys,shutil,random,importlib.util,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,poly,group,label
from compose import compose
spec=importlib.util.spec_from_file_location('summer_author',ROOT/'scripts/trending/examples/year-without-summer/author.py')
A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/year-without-summer'
INK='#faf2e6';GOLD='#e5bc78';VIOLET='#bd9ed0';SNOW='#e1e8ec';BG='#252630';PAPER='#eee0c3';DARK='#303039'
F=['summer-snow-field','tambora-caldera-record','ash-versus-gas','stratospheric-scattering','uneven-north-atlantic','damaged-harvest','geneva-house-and-window','ghost-stories-and-blank-paper','manuscript-development','three-historical-dates','retrospective-and-climate-evidence','circumstances-and-authorship']
SHA=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ASSETS={
 'tambora':{'source':'https://images.nasa.gov/details/iss020e006563','creator':'NASA / Expedition20 crew / Johnson Space Center','license':'NASA media usage guidelines: factual educational/editorial use, acknowledged, no endorsement','adaptation':'Modern2009 photograph, bottom identifier margin removed, contained in native frame; original colors retained.'},
 'villa':{'source':'https://commons.wikimedia.org/wiki/File:Villa_diodati_2008.07.27_rg_1.JPG','creator':'Robertgrassi','license':'Public domain, author release documented in cached Wikimedia imageinfo','adaptation':'Modern2008 photograph, contained with original colors; no simulated1816 rain added to photograph.'},
 'title1818':{'source':'https://www.gutenberg.org/files/41445/41445-h/images/tp1.jpg','creator':'1818 title-page typesetting, digitized photo-reprint via Project Gutenberg','license':'Public-domain1818 work; factual historical title-page reproduction','adaptation':'Contained whole title page, no rewritten date or author credit on the scan.'}}

def grain(x,y,k=1,bent=False):
 b=path(f'M{x} {y+90*k}Q{x+8*k} {y} {x+(48 if bent else 0)*k} {y-90*k}',stroke='#bdab76' if not bent else '#92947f',sw=5*k)
 for j in range(6):
  yy=y-80*k+j*13*k;xx=x+((48-j*5) if bent else 0)*k
  b+=ellipse(xx-10*k,yy,13*k,5*k,'#d0b786' if not bent else '#a9aa94')+ellipse(xx+10*k,yy+5*k,13*k,5*k,'#d0b786' if not bent else '#a9aa94')
 return b

def book(x,y,k=1,opened=False):
 if opened:
  b=path(f'M{x} {y-55*k}Q{x-80*k} {y-90*k} {x-150*k} {y-45*k}V{y+105*k}Q{x-70*k} {y+65*k} {x} {y+105*k}Q{x+70*k} {y+65*k} {x+150*k} {y+105*k}V{y-45*k}Q{x+80*k} {y-90*k} {x} {y-55*k}Z',c=PAPER,stroke='#8f7760',sw=4)
  b+=path(f'M{x} {y-50*k}V{y+100*k}',stroke='#9b8265',sw=3)
  for side in [-1,1]:
   for j in range(5):b+=path(f'M{x+side*22*k} {y+j*17*k}l{side*90*k} {-12*k}',stroke='#8a7a6a',sw=3)
  return b
 b=rect(x-110*k,y-145*k,220*k,290*k,'#5c3943',6,stroke='#b99b73',sw=3)+rect(x-94*k,y-135*k,12*k,270*k,'#392b35')
 for yy in [-100,100]:b+=path(f'M{x-74*k} {y+yy*k}h155',stroke=GOLD,sw=3)
 return b

class Scene:
 def __init__(self,i,fmt,lang,variant=0):
  self.i=i;self.p=fmt=='tiktok';self.en=lang=='en';self.v=variant
  self.w,self.h=(1080,1920) if self.p else (1920,1080);self.x=465 if self.p else 960;self.y=790 if self.p else 475
  self.bg=rect(0,0,self.w,self.h,BG);self.a='';self.f='';self.o='';self.m=[];self.rasters=[]
  self.mode='diagram';self.time='not-applicable';self.light='Symbolic diagram illumination';self.sky=[]
 def txt(self,x,y,t,size=32,c=INK,width=None):
  return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,c,width or (720 if self.p else 1580)).replace('<text ','<text style="text-shadow:0 2px 4px #181720" ')
 def moving(self,b,n,to,fr=None,start=0,end=1,why=None):
  self.a+=group(b,n);self.m.append({'target':'.'+n,'start':start,'end':end,'from':fr or {k:0 for k in to},'to':to,'origin':'50% 50%','ease':'none','reason':why or 'Authored '+F[self.i]+' progression follows the narrated change; not measured historical footage.'})
 def note(self,t):self.o+=self.txt(self.x,1170 if self.p else 840,t,28,'#ddd2c3')
 def photo(self,name):
  from PIL import Image
  source=R/'research'/(name+'.jpg');dest=self.project/'media'/(name+'.jpg');dest.parent.mkdir(exist_ok=True)
  if name=='tambora':
   im=Image.open(source);im.crop((0,0,im.width,im.height-38)).save(dest,quality=94)
  else:shutil.copyfile(source,dest)
  iw,ih=Image.open(dest).size;ww,hh=(740,650) if self.p else (1480,625)
  
  if name=='title1818':hh=420
  scale=min(ww/iw,hh/ih);ww,hh=iw*scale,ih*scale
  cy=self.y-(30 if self.p else 45) if name=='title1818' else self.y
  self.a+=f'<image href="media/{name}.jpg" x="{self.x-ww/2}" y="{cy-hh/2}" width="{ww}" height="{hh}" preserveAspectRatio="xMidYMid meet"/>'
  self.rasters.append({'file':f'media/{name}.jpg','sha256':SHA(dest),**ASSETS[name]})
  return ww,hh
 def field(self,damaged=False):
  self.mode='physical';self.time='overcast-day';self.light='Diffuse overcast sky';self.sky=['#707681','#9b9ea4']
  w,h=self.w,self.h;y=self.y
  self.bg=rect(0,0,w,h,BG)+rect(60,y-285,w-120,550,'#7d828a')
  self.bg+=path(f'M60 {y+80}Q{w*.3} {y-30} {w*.55} {y+45}T{w-60} {y+50}V{y+270}H60Z',c='#5c665e',stroke='none')
  self.bg+=path(f'M60 {y+170}Q{w*.5} {y+50} {w-60} {y+165}V{y+330}H60Z',c='#594f45',stroke='none')
  for j in range(11):
   xx=80+j*(w-160)/10;self.bg+=path(f'M{self.x+(xx-self.x)*.25} {y+170}L{xx} {y+330}',stroke='#786c55',sw=3)
  for j in range(10):self.a+=grain(self.x+(j-4.5)*(68 if self.p else 130),y+100+(j%3)*30,.9 if self.p else 1.2,damaged)
  self.f+=path(f'M60 {y+330}H{w-60}',stroke='#9c9a8d',sw=4)
 def snow(self):
  rng=random.Random(1816);b=''
  for j in range(210):
   xx=rng.uniform(80,self.w-120);yy=rng.uniform(self.y-650,self.y+130)
   b+=path(f'M{xx-9} {yy}h18m-9 -9v18',stroke=SNOW,sw=4)
  snowstart=len(self.a)
  self.moving(b,'summer-snow',{'x':180,'y':510},fr={'x':-30,'y':-20},why='A brief local snow episode crosses cultivated plants; not continuous snow over all continents.')
  self.a=self.a[:snowstart]+f'<defs><clipPath id="field-weather"><rect x="60" y="{self.y-285}" width="{self.w-120}" height="550"/></clipPath></defs><g clip-path="url(#field-weather)">'+self.a[snowstart:]+'</g>'
 def window(self):
  x,y=self.x,self.y;ww=630 if self.p else 1050
  self.mode='physical';self.time='rainy-evening';self.light='Dim blue overcast window plus local candle';self.sky=['#536171']
  self.bg=rect(0,0,self.w,self.h,'#2a252d')+rect(x-ww/2-32,y-270,ww+64,470,'#735d52',10)+rect(x-ww/2,y-245,ww,415,'#526071')
  self.bg+=path(f'M{x-ww/2} {y+50}Q{x-180} {y-80} {x+40} {y+40}T{x+ww/2} {y+30}V{y+170}H{x-ww/2}Z',c='#354753',stroke='none')
  for j in range(14):self.bg+=path(f'M{x-ww/2+20+j*ww/14} {y+95}h{ww/30}',stroke='#82909a',sw=2)
  drops=''
  for j in range(300):
   xx=x-ww/2+30+(j*87)%(int(ww)-80);yy=y-900+(j*63)%1070;drops+=path(f'M{xx} {yy}l-18 54',stroke='#c4d0d8',sw=5)
  rainstart=len(self.a)
  self.moving(drops,'rain-on-outside-glass',{'y':840,'x':0},why='Rain streaks remain inside the outdoor glass area; writing desk stays sheltered and dry.')
  self.a=self.a[:rainstart]+f'<defs><clipPath id="rain-glass"><rect x="{x-ww/2}" y="{y-245}" width="{ww}" height="415"/></clipPath></defs><g clip-path="url(#rain-glass)">'+self.a[rainstart:]+'</g>'
  self.f+=rect(x-ww/2-22,y-270,22,470,'#887163')+rect(x+ww/2,y-270,22,470,'#887163')+rect(x-10,y-245,20,420,'#927b68')+rect(x-ww/2,y-50,ww,17,'#927b68')
  self.a+=path(f'M{x-340} {y+190}H{x+340}L{x+390} {y+285}H{x-390}Z',c='#795745',stroke='#b59772',sw=3)
  self.f+=rect(x-340,y+285,22,80,'#493b36')+rect(x+318,y+285,22,80,'#493b36')
  self.a+=ellipse(x+230,y+205,42,12,'#c9aa76')+rect(x+218,y+115,24,90,PAPER)
  self.moving(path(f'M{x+230} {y+115}Q{x+208} {y+80} {x+230} {y+65}Q{x+251} {y+95} {x+230} {y+115}',c=GOLD,stroke='none'),'candle-flame',{'scaleX':.85,'scaleY':1.08},fr={'scaleX':1,'scaleY':1},why='Small local candle variation motivates the interior warmth; it is not the main narrated action.')
 def write(self,p,sid,narr):
  self.o+=self.txt(self.x,350 if self.p else 83,A.HEAD[self.i],35 if self.p else 43)
  layers=[];d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True)
  if not self.f:self.f=path(f'M60 {self.y+330}H{self.w-60}',stroke='#4b4245',sw=2)
  for n,role,b in [('environment','background',self.bg),('causal-action','action',self.a),('near-material','foreground',self.f),('bare-annotations','overlay',self.o)]:
   f=d/(n+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>')
   layers.append({'id':n,'role':role,'svg_asset':str(f.relative_to(p)),'raster_assets':[a for a in self.rasters if a['file'] in b],'provenance':'Original1816 environmental/object/atmospheric artwork, with explicitly credited modern Tambora/Villa photos and1818 title scan where declared. No human figures or movie creature.'})
  color={'version':1,'name':'overcast-fields-to-candle-and-paper','reason':'Real photographs keep actual material color; diagrams use violet sulfur and ochre sunlight; dark rainy evening is locally candlelit, not recolored as daytime.','continuity':'Ochre incoming energy, violet sulfur aerosol, white snow, neutral archival paper. Weather and writing occupy different physical/material settings.','context':{'mode':self.mode,'time':self.time,'light_source':self.light,'sky_colors':self.sky},'protected':[INK,GOLD,VIOLET,SNOW],'roles':{'background':{},'action':{},'foreground':{},'overlay':{}}}
  graph={'version':1,'space':F[self.i],'before':'The current historical or physical condition precedes its narrated change','after':A.HEAD[self.i][1]+' is clarified through the visible object/action','narration_link':narr,'layers':layers,'contacts':[],'color_direction':color,'picture_viewport':[60,420,850,730] if self.p else [60,130,1800,685]}
  if self.i in [1,9] or self.i==6 and self.v==0:
   graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.22 if self.i in [1,9] else 1.15},'reason':'Inspect the real caldera relief or shuttered facade in a dated modern still; this is a motivated detail inspection, not invented historical action.'}
  return graph

def draw(i,fmt,lang,p,variant=0):
 s=Scene(i,fmt,lang,variant);s.project=p;x,y=s.x,s.y;portrait=s.p;half=290 if portrait else 610
 if i==0:
  s.field();s.snow();s.o+=s.txt(x,y-185,('Đông bắc Bắc Mỹ · 1816','Northeastern North America ·1816'),31)
  s.note(('Từng đợt tuyết và rét · minh họa','Episodic snow and cold · illustration'))
 elif i==1:
  s.photo('tambora');s.note(('Tambora · ảnh NASA / ISS, 2009','Tambora · NASA / ISS photograph,2009'))
  # Inspect an actual caldera feature; a dot is an annotation, not an eruption.
  s.moving(ellipse(x,y,95,65,'none').replace('/>',' stroke="#f2d09e" stroke-width="5"/>'),'caldera-inspection',{'scaleX':1.5,'scaleY':1.5},fr={'scaleX':.7,'scaleY':.7},why='A restrained annotation traces the broad caldera in a dated modern photo; no fake1815 lava plume is superimposed.')
 elif i==2:
  base=y+255;vx=x-half*.35
  s.a+=path(f'M{x-half} {base}Q{vx-100} {base-75} {vx-65} {base-185}L{vx-18} {base-198}L{vx+25} {base-180}Q{vx+180} {base-60} {x+half} {base}Z',c='#8a7667',stroke='#c0aa8b',sw=4)
  for j in range(4):s.a+=path(f'M{x-half+40+j*35} {base-j*18}Q{x} {base-70-j*20} {x+half-40-j*35} {base-j*18}',stroke='#ae927b',sw=3)
  s.a+=path(f'M{x-half} {y-120}H{x+half}',stroke='#afbac8',sw=3)
  s.o+=s.txt(x+half*.55 if portrait else x,y-175,('Tầng bình lưu','Stratosphere'),32,width=300 if portrait else None)
  gas=''.join(circle(vx+(j%3-1)*22,base-205-(j//3)*25,9,VIOLET) for j in range(12))
  s.moving(gas,'sulfur-gas-rises',{'y':-235,'x':40},why='Sulfur-bearing plume reaches above the symbolic tropopause; heights and particles are not to scale.')
  ash=''.join(poly([(vx+75+j*13,base-220-j*6),(vx+83+j*13,base-205-j*6),(vx+66+j*13,base-207-j*6)],'#bcb1a2') for j in range(12))
  s.moving(ash,'heavy-ash-falls',{'x':135,'y':170},why='Coarse ash deposits nearer the volcano while the gas path rises; this is not a measurement of fallout radius.')
  s.o+=s.txt(x-half*.6,y+310,('Tro nặng ↓','Heavy ash ↓'),29,PAPER,320)+s.txt(x+half*.5,y+50,('SO₂ ↑','SO₂ ↑'),40,VIOLET,250)
  s.note(('Mặt cắt khái niệm · không đúng tỷ lệ','Conceptual cross-section · not to scale'))
 elif i==3:
  s.a+=path(f'M{x-half} {y+225}Q{x} {y+130} {x+half} {y+225}V{y+275}H{x-half}Z',c='#827e72',stroke='none')
  for j in range(14):s.a+=circle(x-half+25+j*2*half/14,y-75+(j%3-1)*35,14,VIOLET)
  s.o+=s.txt(x,y-325,('Giọt aerosol axít sulfuric','Sulfuric-acid aerosol droplets'),32,VIOLET)
  # Staggered arrivals at aerosol then reflected rays; no downward reflection.
  for j in range(3):
   xx=x-half*.65+j*half*.55
   s.moving(path(f'M{xx-70} {y-260}l80 150',stroke=GOLD,sw=15),f'incident-light-{j}',{'x':60,'y':120},start=0,end=.45,why='Incident sunlight reaches the aerosol layer before the scattered path develops.')
   s.moving(path(f'M{xx+10} {y-100}l90 -120m-35 10l35 -10 -3 37',stroke=GOLD,sw=12),f'scattered-light-{j}',{'opacity':1},fr={'opacity':0},start=.44,end=.74,why='Some light is scattered upward toward space; not all incoming sunlight is blocked.')
  s.moving(path(f'M{x+half*.65} {y-100}v270m-20 -22l20 22 20 -22',stroke='#e7c99b',sw=12),'remaining-sunlight',{'opacity':.55},fr={'opacity':1},start=.2,end=1,why='Some light still reaches the surface; attenuated flux is schematic, not a total blackout.')
  
  for j in range(3):
   xx=x-half*.65+j*half*.55
   s.moving(ellipse(xx+20,y-130,23,38,GOLD),f'outgoing-energy-packet-{j}',{'x':75,'y':-110,'opacity':1},fr={'x':0,'y':0,'opacity':0},start=.48,end=1,why='A schematic energy packet carries scattered sunlight upward, showing the consequence rather than leaving a completed static arrow.')
  s.o+=s.txt(x,y+335,('Một phần nắng trở lại không gian','Some sunlight returns to space'),29,GOLD)
  s.note(('Sơ đồ tán xạ · kích thước giọt phóng đại','Scattering schematic · droplets exaggerated'))
 elif i==4:
  # Real generalized coastlines, but no invented historical climate measurements.
  src=R/'research/atlantic-reference.png';dest=p/'media/atlantic-reference.png';shutil.copyfile(src,dest)
  mw=740 if portrait else 900;mh=mw*.65
  s.a+=f'<image href="media/atlantic-reference.png" x="{x-mw/2}" y="{y-mh/2}" width="{mw}" height="{mh}"/>'
  s.rasters.append({'file':'media/atlantic-reference.png','sha256':SHA(dest),'source':'https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson','creator':'Natural Earth / NACIS contributors; original regional rendering','license':'Public domain; official repository README states free use in any project','adaptation':'Generalized land outlines, equirectangular regional crop -110..40 longitude / 0..80 latitude; muted original palette. Circulation overlays are qualitative, not1816 measurements.'})
  bands=''
  for j in range(5):bands+=path(f'M{x-half*.55} {y-110+j*45}Q{x} {y-175+j*45} {x+half*.5} {y-115+j*45}',stroke='#d3c4da',sw=9)
  s.moving(bands,'circulation-paths',{'x':half*.13,'y':20},fr={'x':-half*.12,'y':-15},why='Qualitative circulation transports aerosol; this is not a reconstructed1816 wind or temperature map.')
  s.o+=s.txt(x-half*.55,y+290,('Bắc Mỹ','North America'),28,INK,300)+s.txt(x+half*.55,y+290,('Châu Âu','Europe'),28,INK,300)
  s.note(('Bắc Đại Tây Dương · sơ đồ định tính','North Atlantic · qualitative schematic'))
 elif i==5:
  s.field(True);s.snow()
  frost=''
  for j in range(18):frost+=ellipse(x-half+20+j*(2*half/18),y+255-(j%3)*16,26,8,SNOW)
  s.moving(frost,'frost-over-damaged-crops',{'scaleX':1,'opacity':.9},fr={'scaleX':.15,'opacity':.5},why='A qualitative frost layer reveals crop vulnerability; it does not imply every famine was solely frost-caused.')
  s.m[-1]['origin']='0% 50%'
  s.note(('Tác động không đồng đều theo vùng','Impacts varied across regions'))
 elif i==6 and variant==0:
  s.photo('villa');s.note(('Villa Diodati · Robertgrassi, 2008 · public domain','Villa Diodati · Robertgrassi,2008 · public domain'))
  s.moving(path(f'M{x-140} {y+130}h220',stroke=GOLD,sw=5),'facade-observation',{'y':-170},why='Brief inspection of actual windows/shutters in the modern exterior, followed by an explicitly interpretive interior.')
 elif i in [6,7,11]:
  s.window()
  if i==6:
   s.a+=book(x-90,y+190,.65,True)
   s.note(('Cửa sổ mưa và bàn viết · minh họa bối cảnh','Rain window and desk · interpretive setting'))
  elif i==7:
   s.a+=book(x-125,y+185,.72,True)+rect(x+10,y+158,140,80,PAPER)
   for j in range(4):
    xx=x-270+j*175;s.f+=path(f'M{xx-38} {y+335}v-80h76v80m-68 -60v45m60 -45v45',stroke='#9f7a5e',sw=9)
   s.moving(path(f'M{x+45} {y+185}h60',stroke='#66554b',sw=5),'first-story-line',{'scaleX':1},fr={'scaleX':.05},why='The writing challenge leaves an initially sparse page; this symbolic line does not claim an extant ur-story manuscript.')
   s.m[-1]['origin']='0% 50%'
   s.note(('Đọc truyện → thử sáng tác · không phải phục dựng căn phòng','Reading → writing challenge · not a room reconstruction'))
  else:
   s.a+=book(x-90,y+140,.85)
   s.o+=s.txt(x-90,y+120,'Frankenstein',29,PAPER,230)+s.txt(x-90,y+170,'Mary Shelley',28,PAPER,230)
   s.moving(path(f'M{x-165} {y+205}h150',stroke=GOLD,sw=6),'authorship-emphasis',{'scaleX':1},fr={'scaleX':.2},why='Emphasize the authored published work in a sheltered writing environment, not a deterministic volcano-to-book machine.')
   s.m[-1]['origin']='0% 50%'
   s.note(('Hoàn cảnh khí hậu ≠ quyền tác giả','Climate context ≠ authorship'))
 elif i==8:
  s.bg=rect(0,0,s.w,s.h,'#332b30');s.a+=path(f'M{x-half-20} {y+245}H{x+half+20}L{x+half+55} {y+315}H{x-half-55}Z',c='#765544',stroke='none')
  for j in range(5):
   xx=x-half*.6+j*half*.25;yy=y-50+j*27;b=rect(xx-105,yy-130,210,275,PAPER,3)
   for k in range(7):b+=path(f'M{xx-75} {yy-90+k*30}h{130-(k%3)*15}',stroke='#857468',sw=3)
   s.moving(b,f'draft-sheet-{j}',{'y':0,'x':0,'opacity':1},fr={'y':-70-j*6,'x':60,'opacity':.05},start=j*.13,end=min(1,.45+j*.13),why='Successive original illustrative draft sheets accumulate over development, not an authentic manuscript or instantaneous finished novel.')
  s.o+=s.txt(x,y+315,('1816–1817 · phát triển bản thảo','1816–1817 · developing the manuscript'),31,GOLD)
  s.note(('Giấy minh họa · không phải bản thảo gốc','Illustrative pages · not original manuscripts'))
 elif i==9:
  s.photo('title1818');s.note(('Trang nhan đề gốc · tập I, 1818','Original title page · Vol.I,1818'))
  # Dates sit outside the contained scan; no change to historical print.
  yy=1060 if portrait else 730
  for j,(v,t) in enumerate([('1815',('Phun trào','Eruption')),('1816',('Mùa hè','Summer')),('1818',('Xuất bản','Publication'))]):
   xx=x+(j-1)*(235 if portrait else 470);s.o+=s.txt(xx,yy,v,39,GOLD,220)+s.txt(xx,yy+45,t,28,INK,220)
  s.moving(circle(x-(235 if portrait else 470),yy+70,12,GOLD),'date-reading',{'x':470 if portrait else 940},why='Read the three distinct dated stages in order, below their labels and clear of the original printed imprint.')
 elif i==10:
  # Bring unlike evidence side by side, with actual whole-page motion rather
  # than a decorative underline. Dates are part of their respective pages.
  for sign in [-1,1]:
   xx=x+sign*(180 if portrait else 400);body=rect(xx-125,y-170,250,340,PAPER,4)
   body+=s.txt(xx,y-105,'1831' if sign==1 else '1816',48,DARK,220)
   if sign==-1:
    for j in range(3):body+=path(f'M{xx-80} {y+j*40}q80 -60 160 0',stroke='#827689',sw=7)
    s.o+=s.txt(xx,y+225,('Khí hậu theo vùng','Regional climate'),28,INK,300)
   else:
    for j in range(5):body+=path(f'M{xx-85} {y-10+j*27}h{160-j*10}',stroke='#827568',sw=4)
    s.o+=s.txt(xx,y+225,('Hồi ức tác giả','Author recollection'),28,INK,300)
   travel=45 if portrait else 110
   s.moving(body,'evidence-page-'+str(sign),{'x':-sign*travel},fr={'x':sign*travel},why='Juxtapose two distinct dated evidence pages for comparison; a late recollection remains separate from regional climate attribution, not a same-night record.')
  s.note(('Hồi ức 1831 ≠ nhật ký 1816','1831 recollection ≠1816 diary'))
 return s

def plan(p):
 d=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());shots=[]
 for i in range(12):
  dur=(t['cues'][i+1]['startMs'] if i<11 else t['durationMs'])-t['cues'][i]['startMs'];n=math.ceil(dur/6300);bounds=[j/n for j in range(n+1)]
  if i==0:bounds=[0,min(.3,2200/dur),.65,1]
  if i==6:bounds=[0,min(.36,4200/dur),.68,1]
  rows=[]
  for j,(a,b) in enumerate(zip(bounds,bounds[1:])):
   s=draw(i,d['video_format'],d['language'],p,j);clipped=[]
   for m in s.m:
    ma,mb=m['start'],m['end'];left=max(a,ma);right=min(b,mb)
    if right<=left:
     # A completed/awaiting action retains its actual state across subdivision.
     u=0 if b<=ma else 1;fr=m['from'];to=m['to'];state={k:fr.get(k,0)+(to.get(k,fr.get(k,0))-fr.get(k,0))*u for k in fr.keys()|to.keys()};m['from']=state;m['to']=state;m['start']=0;m['end']=1;clipped.append(m);continue
    fr=m['from'];to=m['to'];u=(left-ma)/(mb-ma);v=(right-ma)/(mb-ma)
    m['from']={k:fr.get(k,0)+(to.get(k,fr.get(k,0))-fr.get(k,0))*u for k in fr.keys()|to.keys()};m['to']={k:fr.get(k,0)+(to.get(k,fr.get(k,0))-fr.get(k,0))*v for k in fr.keys()|to.keys()};m['start']=(left-a)/(b-a);m['end']=(right-a)/(b-a);clipped.append(m)
   s.m=clipped;sid=f'summer-{i:02}-{j}';graph=s.write(p,sid,d['beats'][i]['narration'])
   if graph.get('camera_path'):
    cp=graph['camera_path'];z=cp['to']['zoom'];cp['from']['zoom']=1+(z-1)*a;cp['to']['zoom']=1+(z-1)*b
   rows.append({'id':sid,'role':'hook' if i==j==0 else 'ending' if i==11 else 'b-roll' if i in [1,6,9] else 'action','subject':A.HEAD[i][1],'action':A.TEXT[i][1],'motivation':A.TEXT[i][1],'new_information':A.TEXT[i][1],'visual_family':F[i],'weight':b-a,'set':F[i],'light':'night' if i in [7,11] or i==6 and j else 'day','emotion':'curious','pose':'rest','framing':'wide' if j==0 else 'insert','palette':'historical-materials','scene_graph':graph,'motion':s.m,'lighting':{'source':'ambient','side':'left','color':'#fff1d6','intensity':.01,'reason':'Actual local candle/window geometry and photographic light determine material appearance; diagram illumination is symbolic.'},'camera':{'view':'front','axis':'neutral','reason':'Native fixed spatial relationships keep aerosol paths, dates, archived photographs and sheltered desk clear.'},'acting':{'intent':A.HEAD[i][1],'eyeline':'Follow falling snow/ash, rising gas, scattered sunlight or developing manuscript.','continuity':'No human animation; object and environmental state remains continuous across subdivisions.','object_action':A.TEXT[i][1]},'transition':'cut','transition_reason':'Move between physical mechanism and its regional/literary consequence; preserve continuous object state within a beat.'})
  shots.append(rows)
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f,'continuity':'1815 eruption,1816 climate and literary context,1818 publication,1831 recollection remain distinct.','layers':['Actual photo or original physical/analytical setting','Causal environmental or writing/evidence objects','Near material and fixed bare text']} for f in F},'palettes':{'historical-materials':{'wall':BG,'floor':'#795745','sky':'#7d828a','trim':GOLD,'meaning':'Overcast grey cultivated fields, warm sheltered timber, neutral archival paper; photographs keep actual color.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':A.SOURCES[A.CLAIM_SOURCES[i]]} for i in range(12)],'script':{'opening_question':A.TEXT[0][1],'contradiction':'A tropical eruption connects to a cold northern summer and literary history, without mechanically producing a novel.','mechanism':'Stratospheric sulfur aerosols scatter sunlight, circulation modulates regional weather, harvests suffer; indoor reading/challenge and imaginative work generate a literary seed.','payoff':d['retention']['resolution'],'limits':'Regional anomaly, not worldwide continuous snow; retrospective1831 origin account; qualitative illustrations and dated modern photos, no exact interior reconstruction.','beats':[{'purpose':A.HEAD[i][1],'visual_evidence':A.TEXT[i][1],'cause_from':[] if i==0 else [i-1],'claim_ids':[f'claim-{i}']} for i in range(12)]}}
 q=p/'input-plan.json';q.write_text(json.dumps({'style_id':d['visual_style'],'content_id':d['content_id'],'language':d['language'],'cast':{'hero_color':GOLD,'listener_color':VIOLET},'captions':{'phrase_layout':True},'direction':direction,'editions':{d['video_format']:shots}},ensure_ascii=False,indent=2));compose(p/'summary.json',p,q,None)

def build():
 for lang in ['vi','en']:
  master=R/lang/'youtube/project';plan(master);portrait=R/lang/'portrait/project';portrait.mkdir(parents=True,exist_ok=True)
  for n in ['voiceover.wav','timeline.json','voice.json','script.txt']:shutil.copyfile(master/n,portrait/n)
  d=json.loads((master/'summary.json').read_text());d['video_format']='tiktok';(portrait/'summary.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');plan(portrait)
if __name__=='__main__':build()
