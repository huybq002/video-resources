#!/usr/bin/env python3
"""Original native ice-giant interiors, carbon phase assembly and shock/X-ray evidence."""
import sys,json,math,random,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('diamond_author',ROOT/'scripts/trending/examples/diamond-rain/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/diamond-rain';BG='#111b2c';INK='#f0f6ff';MUT='#b5c6da';C='#a8e0ea';H='#e9c797';O='#d5a7b6';LASER='#e6a296';XRAY='#b6b2e8'
SPACES=['deep-rain-question','voyager-exterior-observations','hot-volatile-interior','depth-pressure-temperature','methane-molecular-model','separation-and-nucleation','carbon-crystal-lattice','conditional-grain-settling','laboratory-evidence-question','shock-probe-detector','diffraction-identification','oxygen-composition-effect','reaction-time-comparison','planetary-transport-gap','uncertain-interior-model','laboratory-and-inference-resolution']
CHANGES=[('Uncut grains suspended in a deep fluid','Crystal grains settle below the illustrated outer cloud layer, with a conditional planetary label'),('Voyager planet images show exteriors','A depth marker terminates at the visible outer layer rather than revealing measured interiors'),('Atmosphere merges toward an unknown hot interior','Moving fluid bands replace the mistaken rigid ice-ball interpretation'),('Shallow fluid is loosely spaced','Pressure arrows and a temperature indicator increase toward the deep sample'),('A single carbon atom is distinguished','Four hydrogen neighbours make the methane example, explicitly not a whole planet model'),('Carbon and hydrogen are mixed','Carbon moves into a carbon-rich cluster while hydrogen-rich material separates'),('Disordered carbon grains are separate','A simplified ordered carbon network forms, with an uncut grain inset'),('Grains are embedded in fluid','Denser illustrative crystals sink relative to the surrounding moving fluid'),('No interior can be directly sampled here','A lab sample, pulse source and detector establish a testable proxy'),('Laser pulse approaches the sample','Shock traverses the sample while an X-ray probe reaches a scattering detector'),('A detector is initially empty','Schematic diffraction rings emerge as a structural signature, not planetary imagery'),('A carbon-hydrogen mixture has no oxygen marker','An oxygen-containing comparison reorganises toward carbon separation'),('Two samples have different exposure durations','A longer reaction window permits a different outcome without claiming a universal threshold'),('A nanocrystal forms in a laboratory sample','A separate planetary fluid view exposes growth and transport uncertainties'),('A clean interior drawing looks certain','Overlapping alternative boundary contours explicitly show model uncertainty'),('A laboratory sample contains ordered carbon','A separate dashed planetary settling hypothesis retains its conditional label')]

def ellipse(x,y,rx,ry,c,stroke='none',sw=2):
 return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def circle(x,y,r,c,stroke='none',sw=2):return ellipse(x,y,r,r,c,stroke,sw)
def arrow(x,y,dx,dy,c=C,sw=4):
 n=math.hypot(dx,dy);u,v=dx/n,dy/n;ex,ey=x+dx,y+dy
 return path(f'M{x} {y}L{ex} {ey}M{ex-u*15-v*8} {ey-v*15+u*8}L{ex} {ey}L{ex-u*15+v*8} {ey-v*15-u*8}',stroke=c,sw=sw)
def crystal(x,y,r=25):
 return path(f'M{x} {y-r}L{x+r*.78} {y}L{x} {y+r}L{x-r*.78} {y}Z',c='#9cc3d3',stroke=C,sw=2)+path(f'M{x} {y-r}L{x-r*.13} {y}L{x} {y+r}M{x-r*.78} {y}H{x+r*.78}',stroke='#e0f6ff',sw=2)
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.en=lang=='en';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.x=470 if self.p else 960;self.y=760 if self.p else 460;self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.overlay='';self.motions=[];self.rasters=[]
 def text(self,x,y,t,size=30,col=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,max(28,size),col,width or (590 if self.p else 1600)).replace('<text ','<text style="text-shadow:0 2px 4px #000" ')
 def note(self,t):self.overlay+=self.text(self.x,1190 if self.p else 820,t,28,MUT)
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.01,end=.99,why='The narrated physical material changes state or position.',pivot=None):
  m={'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':why}
  if pivot is not None:m['pivot']=pivot
  self.motions.append(m)
 def fluid(self):
  x,y=self.x,self.y
  self.bg+=rect(0,400 if self.p else 165,self.w,660 if self.p else 555,'#25364a')
  for k in range(9):
   yy=y-235+k*60;b=path(f'M{-200} {yy}C{self.w*.2} {yy-65} {self.w*.65} {yy+90} {self.w+200} {yy-5}',stroke=['#3f5266','#455b6e','#536a79'][k%3],sw=18)
   self.g(b,'fluid-band-'+str(k));self.mv('fluid-band-'+str(k),{'x':-80 if k%2 else 80},{'x':80 if k%2 else -80},why='Schematic dense-fluid advection; not a measured planetary velocity field.')
 def grains(self,count=10,fall=220):
  rng=random.Random(611+self.i)
  for k in range(count):
   xx=self.x+rng.uniform(-290,290);yy=self.y+rng.uniform(-230,0);self.g(crystal(xx,yy,rng.uniform(14,30)),'grain-'+str(k));self.mv('grain-'+str(k),{'x':0,'y':0},{'x':rng.uniform(-18,18),'y':fall},why='Conditional settling of denser uncut crystal grains through surrounding fluid; size and speed exaggerated, not observed.')
 def write(self,p,sid,narration):
  d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True);self.overlay+=self.text(self.x,325 if self.p else 84,A.HEAD[self.i],33 if self.p else 44)
  layers=[]
  for a in self.rasters:
   dest=p/a['file'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/'media'/Path(a['file']).name,dest)
  for n,role,b in [('deep-environment','background',self.bg),('material-and-evidence','action',self.action),('depth-reference','foreground',rect(0,self.h-8,self.w,8,BG)),('text-only-annotations','overlay',self.overlay)]:
   f=d/(n+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':n,'role':role,'svg_asset':str(f.relative_to(p)),'raster_assets':[a for a in self.rasters if a['file'] in b],'provenance':'Original commissioned diamond-rain diagrams; declared NASA Voyager raster observations only. Interior, lattice, apparatus and diffraction are qualitative original drawings, not measured data.'})
  return {'version':1,'space':SPACES[self.i],'before':CHANGES[self.i][0],'after':CHANGES[self.i][1],'narration_link':narration,'layers':layers,'contacts':[]}

def cutaway(s,uncertain=False):
 x,y=s.x,s.y;r=255 if s.p else 290
 s.action+=circle(x,y,r,'#7196b0')+circle(x,y,r*.88,'#405a71')+circle(x,y,r*.65,'#796763')+circle(x,y,r*.20,'#c4a27f')
 # Dashed boundaries deliberately show unknown broad regions rather than measured sharp layers.
 for j in range(3 if uncertain else 1):
  q=ellipse(x+12*j,y-6*j,r*(.64+j*.06),r*(.72-j*.03),'none',stroke=MUT,sw=3).replace('/>',' stroke-dasharray="9 10"/>');s.g(q,'boundary-'+str(j));s.mv('boundary-'+str(j),{'opacity':.15},{'opacity':.9},why='Reveal alternative model boundaries; this is uncertainty, not a changing observed planet.')
 for k in range(7):
  a=k*.81;xx=x+math.cos(a)*r*.53;yy=y+math.sin(a)*r*.53;s.g(crystal(xx,yy,15),'interior-grain-'+str(k));s.mv('interior-grain-'+str(k),{'x':0,'y':0},{'x':(x-xx)*.26,'y':(y-yy)*.26},why='Illustrative inward settling under gravity, conditional on dense-crystal stability; no exterior cloud rain.')
 s.overlay+=s.text(x,y+(335 if s.p else 305),('Tầng sâu · không phải mây','Deep interior · not clouds'),30,C)
 s.note(('Cắt lớp giả định · không đúng tỷ lệ','Hypothetical cutaway · not to scale'))
def lattice(s,x,y,r=110):
 pts=[(x,y),(x-r,y-r*.65),(x+r,y-r*.65),(x-r*.55,y+r*.9),(x+r*.55,y+r*.9)]
 for k,(xx,yy) in enumerate(pts[1:]):
  s.g(path(f'M{x} {y}L{xx} {yy}',stroke=C,sw=7),'bond-'+str(k));s.mv('bond-'+str(k),{'opacity':0},{'opacity':1},.28,.86,why='Reveal an illustrative tetrahedral four-neighbour carbon network, projected into 2D; not measured atomic motion.')
 for k,(xx,yy) in enumerate(pts):
  s.g(circle(xx,yy,22,C),'lattice-c-'+str(k));s.mv('lattice-c-'+str(k),{'x':(-1 if k%2 else 1)*70,'y':-45},{'x':0,'y':0},.01,.75,why='Carbon nodes assemble into ordered positions; illustrative same atoms, no material creation.')
def apparatus(s,probe=True):
 x,y=s.x,s.y;dx=260 if s.p else 530
 s.action+=rect(x-26,y-145,52,290,'#8697a6')+rect(x-12,y-115,24,230,'#d0ae89')
 # Thin shocked target held by a frame, explicitly no diamond-anvil geometry.
 s.action+=rect(x-90,y-210,180,45,'#64778a',8)+rect(x-90,y+165,180,45,'#64778a',8)
 for xx in (x-64,x+64):
  for yy in (y-189,y+187):s.action+=circle(xx,yy,10,'#b7c2cd')+path(f'M{xx-5} {yy}H{xx+5}',stroke=BG,sw=2)
 s.action+=path(f'M{x-36} {y-145}V{y+145}M{x+36} {y-145}V{y+145}',stroke='#b5c6da',sw=5)
 s.action+=s.text(x,y+270,('Mẫu','Sample'),29)
 s.action+=path(f'M{x-dx} {y-190}L{x-35} {y-80}',stroke=LASER,sw=4)+s.text(x-dx+30,y-220,'Laser',28,LASER,200)
 s.g(ellipse(x-dx,y-190,27,12,LASER),'optical-pulse');s.mv('optical-pulse',{'x':0,'y':0},{'x':dx-35,'y':110},.01,.30,why='An optical laser pulse launches a shock at the sample face; schematic slowed timing, not the actual pulse duration.')
 s.g(rect(x-10,y-100,20,32,LASER),'shock-front');s.mv('shock-front',{'y':0},{'y':180},.30,.95,why='Shock propagates through the sample; beam and shock times are expanded for explanation.')
 if probe:
  s.action+=path(f'M{x-dx} {y+75}L{x+dx} {y+75}',stroke=XRAY,sw=4)+rect(x+dx-10,y-100,20,350,'#637386')
  s.action+=s.text(x-dx+20,y+145,('Tia X','X-rays'),28,XRAY,200)+s.text(x+dx-35,y+300,('Đầu dò','Detector'),28,MUT,230)
  for k,dy in enumerate([-120,120]):
   s.g(path(f'M{x} {y+75}L{x+dx-14} {y+75+dy}',stroke=XRAY,sw=4),'scatter-'+str(k));s.mv('scatter-'+str(k),{'opacity':0},{'opacity':1},.40,.99,why='Scattered probe rays reach a separate detector; these paths are schematic, not measured reflection angles.')

def draw(i,fmt,lang):
 s=Scene(i,fmt,lang);x,y=s.x,s.y;p=s.p
 if i in (0,14):
  cutaway(s,i==14)

 elif i==2:
  s.fluid()
  for k,(name,col) in enumerate([(('Nước','Water'),C),(('Amoniac','Ammonia'),O),(('Methane','Methane'),H)]):
   yy=y-150+k*145;s.action+=s.text(x,yy,name,34,col)
   s.g(path(f'M{x-300} {yy+35}Q{x-100} {yy-5} {x+100} {yy+35}T{x+320} {yy+25}',stroke=col,sw=5),'hot-stream-'+str(k));s.mv('hot-stream-'+str(k),{'x':-45},{'x':45},why='Flow marks illustrate a hot dense volatile mixture, not a rigid cold ice sphere; no measured constituent layers.')
  s.note(('Chất lưu nóng, đặc · sơ đồ thành phần','Hot dense fluid · composition schematic'))
 elif i==1:
  manifest=json.loads((R/'media/manifest.json').read_text());positions=[(x,y-170),(x,y+170)] if p else [(610,y),(1310,y)]
  for k,(name,loc) in enumerate(zip(['neptune','uranus'],positions)):
   xx,yy=loc;a=manifest[name];s.rasters.append(a);w,h=(650,366) if p else (690,388);s.g(f'<image href="{a["file"]}" x="{xx-w/2}" y="{yy-h/2}" width="{w}" height="{h}"/>','voyager-'+name);s.action+=s.text(xx,yy+h*.39,('Sao Hải Vương','Neptune') if k==0 else ('Sao Thiên Vương','Uranus'),28)
   s.g(arrow(xx+150,yy-120,-70,55,C,4),'surface-pointer-'+str(k));s.mv('surface-pointer-'+str(k),{'opacity':.1},{'opacity':1},why='Identify the visible exterior without claiming that Voyager sees inside the planet.')
  s.note(('Voyager 2 · NASA/JPL-Caltech · màu ảnh đã xử lý','Voyager 2 · NASA/JPL-Caltech · processed image colour'))
 elif i==3:
  s.fluid()
  for k in range(4):
   yy=y-190+k*115;length=65+k*40;s.action+=arrow(x-300,yy,length,0,H,5)+arrow(x+300,yy,-length,0,H,5)
  s.action+=arrow(x+340,y-210,0,420,LASER,6);s.g(circle(x+340,y-200,20,LASER),'temperature');s.mv('temperature',{'y':0},{'y':400},why='Move the explanatory depth cursor toward the hotter deep region; no quantitative temperature scale or phase threshold asserted.')
  s.note(('Sâu hơn → áp suất và nhiệt độ tăng','Deeper → higher pressure and temperature'))
 elif i==4:
  s.action+=circle(x,y,42,C)+s.text(x,y+12,'C',30,BG,100)
  for k in range(4):
   a=-math.pi/4+k*math.pi/2;dx,dy=math.cos(a)*180,math.sin(a)*180;s.g(path(f'M{x} {y}L{x+dx} {y+dy}',stroke=MUT,sw=6)+circle(x+dx,y+dy,30,H)+s.text(x+dx,y+dy+10,'H',28,BG,80),'hydrogen-'+str(k));s.mv('hydrogen-'+str(k),{'opacity':.05,'scale':.65},{'opacity':1,'scale':1},pivot=[x,y],why='Reveal four hydrogen atoms bound to one carbon; a simplified methane molecular model, not planar true geometry.')
  s.note(('CH₄ · mô hình phân tử đơn giản hóa','CH₄ · simplified molecular model'))
 elif i in (5,11):
  rng=random.Random(90);s.fluid()
  for k in range(20):
   xx=x+rng.uniform(-290,290);yy=y+rng.uniform(-210,210);carbon=k%2==0;targetx=x-140+(k%5)*38 if carbon else x+180+(k%3)*32;targety=y-80+(k//5)*55;s.g(circle(xx,yy,15,C if carbon else H),'separation-'+str(k));s.mv('separation-'+str(k),{'x':0,'y':0},{'x':targetx-xx,'y':targety-yy},why='Same illustrative carbon and hydrogen particles separate into composition-rich regions; this does not predict exact planetary molecular products.')
  if i==11:
   for k in range(4):s.action+=circle(x-250+k*150,y-230,20,O)+s.text(x-250+k*150,y-222,'O',28,BG,60)
   s.overlay+=s.text(x,y+300,('Hỗn hợp chứa oxy · kết quả thí nghiệm 2022','Oxygen-bearing mixture · 2022 experiment'),28,O)
  else:s.overlay+=s.text(x-150,y+300,('Giàu carbon','Carbon-rich'),28,C,270)+s.text(x+150,y+300,('Giàu hydro','Hydrogen-rich'),28,H,270)
  s.note(('Sơ đồ phân tách · hạt và khoảng cách phóng đại','Schematic separation · particles and spacing exaggerated'))
 elif i==6:
  lattice(s,x,y,150);s.g(crystal(x+250,y+110,35),'uncut-inset');s.mv('uncut-inset',{'opacity':0},{'opacity':1},.4,.99)
  s.note(('Mạng carbon minh họa · hạt không đúng tỷ lệ','Illustrative carbon network · grain not to scale'))
 elif i==7:
  s.fluid();s.grains();s.action+=arrow(x+340,y-160,0,320,C,5);s.note(('Giả thuyết: tinh thể đặc hơn có thể chìm','Hypothesis: denser crystals may settle'))
 elif i in (8,9):
  apparatus(s,i==9);s.note(('Sơ đồ thí nghiệm xung · thời gian phóng đại','Shock-experiment schematic · time expanded'))
 elif i==10:
  s.action+=rect(x-245,y-225,490,450,'#344351')
  for k in range(3):
   s.g(circle(x,y,70+k*60,'none',stroke=XRAY,sw=6),'diffraction-ring-'+str(k));s.mv('diffraction-ring-'+str(k),{'opacity':.38},{'opacity':1},.03+k*.08,.32+k*.08,why='Reveal a schematic diffraction signature; ring locations/intensities are not experimental measurements.')
  s.g(circle(x,y,14,INK),'direct-beam');s.mv('direct-beam',{'opacity':.2},{'opacity':1});s.note(('Nhiễu xạ minh họa · không phải dữ liệu đo','Illustrative diffraction · not measured data'))
 elif i==12:
  # Qualitative time-domain pulse trains, informed by Frost2024 Figure2.
  # Different pressure/temperature histories, not a controlled time-only experiment.
  span=500 if p else 920;left=x-span/2
  for k in range(2):
   yy=y-110+k*230;s.action+=path(f'M{left} {yy}H{left+span}',stroke=MUT,sw=4)
   count=4 if k==0 else 18;step=span/20;trace=f'M{left} {yy}'
   for j in range(count):
    px=left+(j+1)*step;trace+=f'L{px-5} {yy}L{px} {yy-95}L{px+5} {yy}'
   trace+=f'L{left+span} {yy}';s.g(path(trace,stroke=XRAY,sw=7),'pulse-train-'+str(k));s.mv('pulse-train-'+str(k),{'opacity':.55},{'opacity':1},.01,.75,why='Reveal qualitative short and longer pulse-heating windows. Pulse counts/spacing are symbolic, not the experimental pulse count or a universal crystallisation threshold.')
  s.g(path(f'M{left} {y-240}V{y+180}',stroke=INK,sw=5),'time-cursor');s.mv('time-cursor',{'x':0},{'x':span},why='A graphical time cursor scans pulse-heating windows; this is explanatory time progression, not material travelling through the apparatus.')
  s.note(('Lịch nung minh họa · điều kiện hai nghiên cứu khác nhau','Illustrative heating histories · study conditions differ'))
 elif i==13:
  s.fluid();s.grains(6,120);s.overlay+=s.text(x,y-270,('Lớn lên? · Chìm? · Tồn tại?','Grow? · Sink? · Survive?'),32,INK)
  for k in range(3):
   s.g(ellipse(x+(k-1)*220,y+210,60,18,'none',stroke=MUT,sw=3),'unknown-'+str(k));s.mv('unknown-'+str(k),{'opacity':.1},{'opacity':1},why='Expose transport and survival uncertainties, without inventing planetary grain-size measurements.')
  s.note(('Chưa quan sát trực tiếp trong hành tinh','Not directly observed inside the planets'))
 elif i==15:
  lattice(s,x-130,y-45,100)
  s.g(crystal(x+220,y-90,35),'conditional-final-grain');s.mv('conditional-final-grain',{'y':0},{'y':120},why='A visually separate planetary hypothesis follows proven laboratory crystallisation; not a continuous physical journey from lab to planet.')
  s.action+=path(f'M{x+100} {y-180}V{y+230}',stroke=MUT,sw=3).replace('/>',' stroke-dasharray="10 12"/>')
  s.overlay+=s.text(x-150,y+300,('Thí nghiệm','Laboratory'),28,C,300)+s.text(x+230,y+300,('Suy luận','Inference'),28,H,250)
  s.note(('Tạo tinh thể: đã đo · mưa hành tinh: còn kiểm chứng','Crystal formation: measured · planetary rain: still inferred'))
 return s

def focus_views(i,p):
 x=470/1080 if p else .5;y=760 if p else 460
 if i==1:return [(x,590),(x,930)] if p else [(610/1920,y),(1310/1920,y)]
 if i in (8,9):return [(x-.12,y-90),(x,y),(x+.14,y+70)]
 if i==12:return [(x,y-40)]
 if i==15:return [(x,y)]
 if i in (0,14):return [(x,y),(x-.08,y-60),(x+.07,y+50)]
 if i in (4,6):return [(x,y)]
 if i==10:return [(x,y),(x+.04,y+40)]
 return None

def make_plan(project,indices):
 d=json.loads((project/'summary.json').read_text());t=json.loads((project/'timeline.json').read_text());fmt=d['video_format'];shots=[]
 for local,i in enumerate(indices):
  start=t['cues'][local]['startMs'];end=t['cues'][local+1]['startMs'] if local+1<len(indices) else t['durationMs'];dur=end-start;count=math.ceil(dur/10000);pieces=[(k/count,(k+1)/count) for k in range(count)];rows=[]
  if local==0 and dur>3000:pieces=[(0,2400/dur),(2400/dur,1)] if dur<12400 else [(0,2400/dur),(2400/dur,.57),(.57,1)]
  views=focus_views(i,fmt=='tiktok')
  if views:
   count=math.ceil(dur/2900);pieces=[(k/count,(k+1)/count) for k in range(count)]
   if local==0:pieces=[(0,2400/dur)]+[(2400/dur+(1-2400/dur)*k/(count-1),2400/dur+(1-2400/dur)*(k+1)/(count-1)) for k in range(count-1)]
  for v,(ca,cb) in enumerate(pieces):
   s=draw(i,fmt,d['language']);sid=f'diamond-{i:02d}-{v}'
   for m in s.motions:
    a,b=m['start'],m['end'];af=m['from'].copy();bf=m['to'].copy()
    def at(q):
     f=max(0,min(1,(q-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
    if b<=ca:m.update({'from':bf,'to':bf,'start':0,'end':1})
    elif a>=cb:m.update({'from':af,'to':af,'start':0,'end':1})
    else:
     lo,hi=max(a,ca),min(b,cb);m.update({'from':at(lo),'to':at(hi),'start':(lo-ca)/(cb-ca),'end':(hi-ca)/(cb-ca)})
   if views:
    cx,fy=views[min(len(views)-1,round(v*(len(views)-1)/max(1,len(pieces)-1)))];z1=1.55 if v==0 else 1.67;z2=1.94
    if i in (4,6,15):z1,z2=1.30,1.68;cx,fy=s.x/s.w,s.y
    if i==12:z1,z2=1.15,1.52;cx,fy=s.x/s.w,s.y-30
    if i==1:
     import re
     s.action=re.sub(r'<text\b[^>]*>.*?</text>','',s.action,flags=re.S)
     which=min(1,round(v/max(1,len(pieces)-1)));s.overlay+=s.text(s.x,1125 if s.p else 775,('Sao Hải Vương','Neptune') if which==0 else ('Sao Thiên Vương','Uranus'),30,C)
    if i==12:
     import re
     s.action=re.sub(r'<text\b[^>]*>.*?</text>','',s.action,flags=re.S)
     which=min(1,round(v/max(1,len(pieces)-1)));s.overlay+=s.text(s.x,1125 if s.p else 775,('Trên: ngắn · dưới: lâu hơn','Top: short · bottom: longer'),30,XRAY)
    if i in (8,9):
     # Close views remove object labels whose objects leave frame; fixed legend remains legible.
     import re
     s.action=re.sub(r'<text\b[^>]*>.*?</text>','',s.action,flags=re.S)
     if i==9:s.overlay+=s.text(s.x,1130 if s.p else 775,('Laser: hồng · tia X: tím','Laser: salmon · X-rays: violet'),28,MUT)
    if local==0 and v==0:z1,z2=1,1.25;cx,fy=s.x/s.w,s.y
    def viewport(z):
     cy=(fy+(s.h/2-s.y)/z)/s.h;edge=.5/z
     return {'cx':max(edge,min(1-edge,cx)),'cy':max(edge,min(1-edge,cy)),'zoom':z}
    graph=s.write(project,sid,d['beats'][local]['narration'])
    graph['picture_viewport']=[0,420,1080,670] if s.p else [0,155,1920,600]
    graph['camera_path']={'from':viewport(z1),'to':viewport(z2),'reason':'Inspect the narrated '+A.HEAD[i][1].lower()+' detail: preserve material progression and labelled scale domain; editorial magnification, not physical expansion or new measured data.'}
   else:graph=s.write(project,sid,d['beats'][local]['narration'])
   rows.append({'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,10,11) else 'action','subject':A.HEAD[i][1],'action':CHANGES[i][1],'motivation':d['beats'][local]['narration'],'new_information':CHANGES[i][1],'visual_family':SPACES[i],'weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i in (4,5,6,9,10,11,12) else 'wide','palette':'ice-giant-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#cbdde8','intensity':.01,'reason':'Schematic material and evidence colours, not a physical simulation of interior light; actual Voyager images retain published pixels.'},'camera':{'view':'front','axis':'neutral','reason':'Native composition separates planetary cutaway, molecular scale and laboratory geometry. Changes of scale are editorial, never presented as measured planetary footage.'},'acting':{'intent':CHANGES[i][1],'eyeline':'Track the carbon material, inward settling, shock front or probe evidence named in the narration.','continuity':'Cyan carbon/crystals, warm hydrogen, muted rose oxygen, salmon optical pulse, violet X-ray probe.','object_action':CHANGES[i][0]+' → '+CHANGES[i][1]},'transition':'cut','transition_reason':'Change explanatory scale or evidence domain; split long continuous actions without resetting material motion.','hold_reason':'Continuous physical separation, settling, shock traversal or evidence reveal supports the narrated causal step.'})
  shots.append(rows)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' original diamond-rain scene','continuity':'Planetary inferences are always distinguished from measured lab evidence. No cloud rain or polished mined jewels.','layers':['Original dense-fluid environment or unchanged Voyager observation','Carbon transformation, settling or apparatus/evidence action','Text-only hypothesis/model/provenance annotations']} for i in indices},'palettes':{'ice-giant-evidence':{'wall':BG,'floor':BG,'sky':BG,'trim':C,'meaning':'Dark navy depth, cyan carbon, warm hydrogen, muted rose oxygen and violet probe distinguish materials and evidence roles.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':d['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':d['beats'][0]['narration'],'contradiction':'Diamond rain sounds like jewel weather but is an inferred deep-interior material process.','mechanism':'Suitable pressure, heat, mixture composition and reaction time permit carbon separation and diamond crystallisation; denser crystals may settle. Laboratory diffraction establishes a crystal phase, not an observation of planetary rain.','payoff':d['retention']['resolution'],'limits':'Voyager shows exteriors only. Cutaways, particles, lattice, shock apparatus and diffraction rings are original qualitative diagrams, not observations, fitted maps, measured traces or scale drawings. Planetary composition and transport uncertain. Nature2024 public abstract/captions only.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':d['visual_style'],'content_id':d['content_id'],'language':d['language'],'cast':{'hero_color':C,'listener_color':H},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}};pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2));compose(project/'summary.json',project,pp,None);print('COMPOSED',project,t['durationMs'],flush=True)
def build():
 rows=[]
 for lang in ['vi','en']:
  master=R/lang/'youtube/project';make_plan(master,list(range(16)));rows.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';d=json.loads((ROOT/f'scripts/trending/examples/diamond-rain/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],d,p);t=finish_narration(p,json.loads((p/'timeline.json').read_text()),d['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(t,ensure_ascii=False,indent=2));shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));rows.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 lock=R/'production-plan.json'
 if lock.exists():assert json.loads(lock.read_text())['editions']==rows,'Picture revision must preserve narration'
 else:lock.write_text(json.dumps({'editions':rows},indent=2))
if __name__=='__main__':build()
