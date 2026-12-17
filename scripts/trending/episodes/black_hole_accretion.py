#!/usr/bin/env python3
"""Original native accretion/exterior-light explainer with sourced simulation/observations."""
import sys,json,math,random,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,poly,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('black_hole_author',ROOT/'scripts/trending/examples/black-hole-accretion/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/black-hole-accretion';MEDIA=json.loads((R/'media/manifest.json').read_text())
BG='#08070e';PANEL='#171320';INK='#fff3e4';AMBER='#ffad58';HOT='#ffe6b2';CYAN='#70dae7';VIOLET='#d4acff';MUTED='#c5b8cd'
SPACES=['luminous-paradox','causal-horizon','exterior-disk','circularizing-gas','differential-orbits','transport-and-drift','local-dissipation','turbulent-gas','stellar-spectrum','escape-before-crossing','galactic-context','quasar-dominance','observed-3c273','fuel-depletion','bent-light-path','one-disk-image','observed-m87','shadow-not-horizon','quiescent-hole','exterior-resolution']
CHANGES=[('A luminous accretion image surrounds a dark region','The bright surroundings and dark interior coexist'),('The boundary is fixed and an interior ray is trapped','No ray emerges from inside the event horizon'),('The gas disk is outside the fixed boundary','Exterior orbiting gas is isolated as the light source'),('Gas approaches with sideways motion','Its curved route joins the exterior disk'),('Radial bands begin at distinct radii','Inner markers orbit faster than outer markers'),('Angular momentum is carried outward','Gas can drift inward, in a separately labeled direction'),('Gas moves into a deeper gravitational field','Localized dissipation becomes heat and exterior radiation'),('A smooth gas patch enters the local view','Streaks shear and magnetized disturbances develop'),('A hot exterior gas region is identified','A labeled X-ray signal leaves the stellar-mass-system model'),('Gas remains outside the causal boundary','Exterior radiation escapes while gas heads inward'),('A stellar host surrounds a compact central engine','A separate inset resolves the otherwise tiny feeding region'),('Host stars retain constant brightness','The active nucleus becomes dominant in a qualitative quasar view'),('The actual unresolved 3C273 nucleus is seen','Inspection distinguishes pointlike observational light from resolved models'),('An incoming supply feeds an orbiting disk','Supply and luminous gas fade while the black hole remains'),('A flat physical disk is viewed from the side','A bent exterior light path reveals its otherwise hidden far side'),('One physical disk has a simple geometry','NASA ray tracing shows distorted apparent upper/lower images'),('The actual radio reconstruction is shown','Its broad intensity ring remains distinct from visible-color fire'),('A dark observed central region is inspected','A separate schematic distinguishes shadow from smaller horizon'),('Luminous gas surrounds a fixed boundary','Without a bright gas supply, the hole remains while the disk fades'),('A dark central boundary sits inside luminous gas','An exterior ray escapes and resolves the opening without interior emission')]
class Scene:
 def __init__(self,index,fmt,lang):
  self.i=index;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.lang=lang;self.en=lang=='en';self.cx=self.w*(.43 if self.p else .5);self.cy=810 if self.p else 470;self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.fg='';self.overlay='';self.used=[];self.motions=[]
  rng=random.Random(731)
  for k in range(95):self.bg+=circle(rng.uniform(0,self.w),rng.uniform(0,self.h),rng.choice([.8,1.1,1.7]),['#393443','#615969','#8e8396'][k%3])
 def t(self,x,y,text,size=34,col=INK,width=None):return label(x,y,text[self.en] if isinstance(text,tuple) else text,size,col,width or self.w*(.70 if self.p else .83)).replace('<text ', '<text style="text-shadow:0 2px 3px #000" ')
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=0,end=1,reason='The narrated physical state changes without restarting.',pivot=None):
  m={'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':reason}
  if pivot is not None:m['pivot']=pivot
  self.motions.append(m)
 def reveal(self,b,n,start=.2):self.g(b,n);self.mv(n,{'opacity':0},{'opacity':1},start,min(.96,start+.2))
 def note(self,text):
  y=1180 if self.p else 835;self.overlay+=self.t(self.cx,y,text,29,MUTED)
 def image(self,name,x,y,w,h):
  self.used.append(name);return f'<image href="{MEDIA[name]["file"]}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet"/>'
 def simulation(self):
  xx,yy,ww,hh=(10,515,910,525) if self.p else (180,150,1560,630)
  self.action+=rect(xx,yy,ww,hh,'#000000')
  for k in range(36):
   self.action+=f'<g class="nasa-frame-{k}" style="opacity:{0 if k else 1}">'+self.image(f'nasa-frame-{k:02d}',xx,yy,ww,hh)+'</g>'
   if k:self.mv('nasa-frame-'+str(k),{'opacity':0},{'opacity':1},k/36,min(.999,k/36+.0003),reason='Chronological source simulation frame; illustrative playback timing, not a physical clock.')
  self.overlay+=self.t(self.cx,1100 if self.p else 765,('Mô phỏng · NASA GSFC/Jeremy Schnittman','Simulation · NASA GSFC/Jeremy Schnittman'),28,MUTED)
 def write(self,project,sid,before,after,narration):
  d=project/'resources'/sid;d.mkdir(parents=True,exist_ok=True);(project/'assets/documentary').mkdir(parents=True,exist_ok=True)
  for name in self.used:shutil.copyfile(R/'media'/(name+'.jpg'),project/MEDIA[name]['file'])
  self.overlay+=self.t(self.cx,330 if self.p else 92,A.HEAD[self.i],37 if self.p else 45)
  layers=[]
  for name,role,body in [('environment','background',self.bg),('physical-action','action',self.action),('depth','foreground',self.fg or rect(0,self.h*.97,self.w,self.h*.03,BG)),('annotations','overlay',self.overlay)]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{body}</svg>');row={'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original commissioned accretion geometry and native layout. Licensed simulation/observations individually declared and visibly credited.'}
   used=[MEDIA[n] for n in self.used if MEDIA[n]['file'] in body]
   if used:row['raster_assets']=used
   layers.append(row)
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
def disk(x,y,r,face=True,seed=10):
 # Original qualitative gas: thin annulus, sheared bright lanes, no emission inside.
 sy=1 if face else .28
 b='';rng=random.Random(seed)
 for k in range(28):
  rr=r*(.28+.72*k/28);col=['#fff0bd','#ffd585','#ffad58','#e97c43','#b34232','#692a37'][min(5,k//5)]
  b+=f'<ellipse cx="{x}" cy="{y}" rx="{rr}" ry="{rr*sy}" fill="none" stroke="{col}" stroke-width="{r*.038}" opacity=".84"/>'
 for k in range(72):
  rr=r*rng.uniform(.3,.98);a=rng.uniform(0,math.tau);span=rng.uniform(.08,.7);pts=[]
  for j in range(9):
   t=a+span*j/8;rad=rr*(1+.028*j/8);pts.append((x+rad*math.cos(t),y+rad*math.sin(t)*sy))
  b+=path('M'+'L'.join(f'{xx:.2f} {yy:.2f}' for xx,yy in pts),stroke=rng.choice(['#ffc884','#ffe4ad','#f08653','#682b32']),sw=rng.uniform(1.5,4))
 return b+ellipse(x,y,r*.245,r*.245*sy,BG)
def horizon(x,y,r,tag=True):
 return circle(x,y,r,BG)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#9487a0" stroke-width="3" stroke-dasharray="10 9"/>'
def arrow(x,y,dx,dy,c,sw=7):
 ln=math.hypot(dx,dy);ux,uy=dx/ln,dy/ln;px,py=x+dx,y+dy
 return path(f'M{x} {y}L{px} {py}M{px-ux*22-uy*13} {py-uy*22+ux*13}L{px} {py}L{px-ux*22+uy*13} {py-uy*22-ux*13}',stroke=c,sw=sw)
def galaxy(x,y,rx,ry):
 rng=random.Random(529);b=''
 for k in range(14):b+=ellipse(x,y,rx*(1-k*.045),ry*(1-k*.045),f'rgba(113,100,139,{.015+k*.001})')
 for k in range(430):
  a=rng.uniform(0,math.tau);rr=abs(rng.gauss(0,.46));xx=x+rx*rr*math.cos(a);yy=y+ry*rr*math.sin(a);b+=circle(xx,yy,rng.uniform(.7,2.7),rng.choice(['#6f657b','#b4a7b8','#d6c5bb','#8892b2']))
 return b

def draw(i,fmt,lang,variant=0):
 s=Scene(i,fmt,lang);p=s.p;x,y=s.cx,s.cy;r=300 if p else 320;w=s.w
 if i in (0,15):
  s.simulation();s.note(('Ánh sáng ở ngoài · không thoát ra từ trong','Exterior light · no escape from inside') if i==0 else ('Một đĩa khí · hình ảnh thay đổi vì ánh sáng bị bẻ cong','One gas disk · light bending changes its image'))
  if i==15:
   # The small physical inset is explanatory geometry, not another luminous disk.
   s.overlay+=ellipse(x,440 if p else 155,125,28,'#a88269')+ellipse(x,440 if p else 155,40,15,BG)+s.t(x,490 if p else 210,('Đĩa vật lý · nhìn nghiêng','Physical disk · side view'),28,MUTED)
 elif i==1:
  if p:s.bg=rect(0,0,s.w,s.h,'#292336')
  s.action+=horizon(x,y,245 if p else 250);rr=245 if p else 250
  for k in range(7):
   xx=x+(k-3)*50;s.bg+=path(f'M{xx} {y-350}Q{x+(k-3)*110} {y} {xx} {y+350}',stroke='#292331',sw=2)
  for k,(dx,dy) in enumerate([(-150,-100),(150,-100),(-150,100),(150,100)]):
   packet=arrow(x+dx,y+dy,-dx*.42,-dy*.42,HOT,14)
   s.g(packet,'interior-ray'+str(k));s.mv('interior-ray'+str(k),{'x':0,'y':0},{'x':-dx*.43,'y':-dy*.43},.01,.99,reason='Interior light packets head farther inward; none crosses the boundary outward.')
  s.overlay+=s.t(x,y-300,('CHÂN TRỜI SỰ KIỆN','EVENT HORIZON'),34,MUTED)
  s.note(('Sơ đồ ranh giới · không phải bề mặt rắn','Boundary schematic · not a solid surface'))
 elif i in (2,3,4,5,6,8,9,19):
  if i in (3,4,5,6):s.bg=rect(0,0,s.w,s.h,PANEL)
  rr=235 if p else 300
  if i not in (4,):
   if i not in (6,8):
    s.g(disk(x,y,rr,True,22+i),'gas-disk');s.mv('gas-disk',{'rotation':0},{'rotation':48},.01,.98,pivot=[x,y])
   elif i==8:
    # Orbit the texture in the disk plane, then project that plane side-on.
    # The horizon remains fixed and overlays the gas; never rotate the whole
    # flattened image as if the physical disk itself were tumbling.
    dr=rr*1.32;dy=y+30;material=disk(x,dy,dr,True,30)
    for phase in (0,2.7):
     pts=[(x+dr*.72*math.cos(phase+j*.06),dy+dr*.72*math.sin(phase+j*.06)) for j in range(25)]
     material+=path('M'+'L'.join(f'{xx:.2f} {yy:.2f}' for xx,yy in pts),stroke=HOT,sw=24)
    s.action+=f'<g transform="translate(0 {dy}) scale(1 .28) translate(0 {-dy})">'+group(material,'stellar-orbiting-gas')+'</g>'
    s.mv('stellar-orbiting-gas',{'rotation':0},{'rotation':300},.01,.99,pivot=[x,dy],reason='Hot exterior gas lanes orbit within the projected disk plane while X-ray symbols escape; illustrative timing only.')
  if i!=6:s.action+=horizon(x,y,rr*.21)
  if i==2:
   s.overlay+=s.t(x,y-rr-(65 if p else 15),('KHÍ PHÁT SÁNG','GLOWING GAS'),34,AMBER)
   s.overlay+=s.t(x,y+rr+(75 if p else 10),('Bên ngoài ranh giới','Outside the horizon'),32,MUTED)
  elif i==3:
   flow=''
   for k in range(7):
    dx=k*7;flow+=path(f'M{x+rr+60+dx} {y-rr-40}C{x+rr*1.4+dx} {y+rr*.3} {x-rr*.5} {y+rr*1.25-dx} {x-rr*.8} {y+rr*.3}',stroke=['#653345','#a45b5a','#dd9168'][k%3],sw=3+k%2*2)
   s.g(flow,'curved-feeding-route')
   for k,(dx,dy) in enumerate([(280,-220),(310,-150),(300,-80)]):
    s.g(ellipse(x+dx,y+dy,30,18,AMBER),'incoming-gas'+str(k));s.mv('incoming-gas'+str(k),{'x':0,'y':0},{'x':-180-k*25,'y':230-k*45},.03+k*.05,.9)
   s.note(('Đường vào minh họa · khí đã có chuyển động ngang','Illustrative inflow · gas already has sideways motion'))
  elif i==4:
   for k,rad in enumerate([110,180,250] if p else [125,210,295]):
    s.action+=f'<circle cx="{x}" cy="{y}" r="{rad}" fill="none" stroke="#513147" stroke-width="32"/>'
    dots=''.join(ellipse(x+rad*math.cos(a),y+rad*math.sin(a),16,8,[HOT,AMBER,'#cf7468'][k]) for a in [0,1.1,2.6,4.7])
    s.g(dots,'orbit-band'+str(k));s.mv('orbit-band'+str(k),{'rotation':0},{'rotation':[310,170,105][k]},.02,.96,pivot=[x,y])
   s.overlay+=s.t(x,y+(290 if p else 300),('Trong: nhanh hơn · ngoài: chậm hơn','Inner: faster · outer: slower'),32,INK)
   s.note(('Sơ đồ chênh lệch tốc độ · không đồng hồ đo quỹ đạo','Differential rotation · not measured orbital timing'))
  elif i==5:
   yy=y-(370 if p else 270)
   s.g(arrow(x+115,y-40,150,-55,CYAN,9),'momentum-out');s.mv('momentum-out',{'x':-20,'y':8},{'x':50,'y':-18},.03,.95)
   s.overlay+=s.t(x,yy-40,('MÔMEN ĐỘNG LƯỢNG: RA NGOÀI','ANGULAR MOMENTUM: OUTWARD'),28,CYAN)
   s.g(ellipse(x+200,y,24,16,HOT),'inward-gas');s.mv('inward-gas',{'rotation':0,'scale':1},{'rotation':170,'scale':.48},.02,.94,pivot=[x,y])
   s.overlay+=s.t(x,y+(290 if p else 300),('KHÍ: DỊCH VÀO TRONG','GAS: DRIFTING INWARD'),30,AMBER)
   s.note(('Hai hướng khác nhau · mũi tên biểu diễn đại lượng','Different directions · arrows represent quantities'))
  elif i==6:
   # Original magnified fluid energy region, not another whole-disk shot.
   s.action+=rect(x-345,y-180,690,360,'#241527',28,'#6f4956',3)
   for k in range(12):
    yy=y-145+k*26;flow=path(f'M{x-320} {yy}Q{x-40} {yy-70} {x+320} {yy+30}',stroke=['#8f3e45','#c26c53','#e5a268'][k%3],sw=8+k%3*2)
    s.g(flow,'local-flow'+str(k));s.mv('local-flow'+str(k),{'x':-10},{'x':20},.01,.98)
   glow='<defs><radialGradient id="dissipation"><stop stop-color="#fff2c8"/><stop offset=".4" stop-color="#ffd581" stop-opacity=".7"/><stop offset="1" stop-color="#ff8f53" stop-opacity="0"/></radialGradient></defs>'+ellipse(x,y,160,120,'url(#dissipation)')
   s.g(glow,'heat-zone');s.mv('heat-zone',{'opacity':.05,'scale':.4},{'opacity':1,'scale':1.25},.02,.98)
   s.g(arrow(x+175,y-60,120,-120,HOT,8),'radiation-out');s.mv('radiation-out',{'x':-20,'y':30,'opacity':.1},{'x':60,'y':-60,'opacity':1},.10,.96)
   s.overlay+=s.t(x,y-(290 if p else 300),('HẤP DẪN → NHIỆT → BỨC XẠ','GRAVITY → HEAT → RADIATION'),30,HOT)
   s.note(('Cận vùng khí tiêu tán năng lượng · mô hình định tính','Close view of gas dissipation · qualitative model'))
  elif i==8:
   for k,dx in enumerate([-170,170]):
    xx=x+dx;yy=y+35
    packet=path(f'M{xx-70} {yy}q23 -35 46 0t46 0t46 0',stroke=VIOLET,sw=14)
    s.g(packet,'xray-packet'+str(k));s.mv('xray-packet'+str(k),{'x':0,'y':0,'opacity':.6},{'x':dx*.75,'y':-240,'opacity':1},.01,.99,reason='Visible X-ray symbols travel away from the hot exterior gas, never out of the interior.')
   s.overlay+=s.t(x,y+(290 if p else 300),('Hàng triệu độ · tia X','Millions of degrees · X-rays'),34,VIOLET)
   s.note(('Ví dụ hệ khối lượng sao · màu không phải nhiệt kế','Stellar-mass example · colors are not a thermometer'))
  elif i in (9,19):
   px=x+140;py=y-90;s.g(circle(px,py,18,HOT)+path(f'M{px-45} {py+30}L{px-10} {py+7}',stroke=HOT,sw=7),'escaping-photon');s.mv('escaping-photon',{'x':0,'y':0},{'x':170 if p else 360,'y':-220},.03,.96)
   s.g(ellipse(x-185,y+80,23,12,AMBER),'crossing-gas');s.mv('crossing-gas',{'x':0,'y':0,'opacity':1},{'x':145,'y':-55,'opacity':.10},.05,.94)
   s.overlay+=s.t(x,y+(290 if p else 300),('BỨC XẠ TỪ BÊN NGOÀI','RADIATION FROM OUTSIDE'),33,HOT)
   s.note(('Vệt sáng chỉ đường truyền · không phải tia phun vật chất','Light-path guide · not a material jet'))
  if i==2:s.note(('Mô hình nhìn từ trên · không phải ảnh quan sát','Top-down model · not an observed photograph'))
 elif i==7:
  s.bg=rect(0,0,s.w,s.h,PANEL)
  rng=random.Random(98)
  for k in range(18):
   yy=y-220+k*25;aa=rng.uniform(60,145);b=path(f'M{x-330} {yy}C{x-aa} {yy-140} {x-aa} {yy+110} {x+40} {yy+15}S{x+210} {yy-100} {x+320} {yy+20}',stroke=['#c46051','#f5a866','#ffda9c'][k%3],sw=5+k%3*3)
   s.g(b,'shearing-gas'+str(k));s.mv('shearing-gas'+str(k),{'x':-30+k*2,'scaleX':.92},{'x':30-k*2,'scaleX':1.06},.02,.98)
  for k in range(3):
   s.g(path(f'M{x-250+k*100} {y-230}C{x+100} {y-180} {x-180} {y+140} {x+120+k*45} {y+230}',stroke=CYAN,sw=4),'magnetic-guide'+str(k));s.mv('magnetic-guide'+str(k),{'rotation':-8},{'rotation':12},.04,.96)
  s.note(('Khí có từ trường · các nét là ký hiệu, không phải dây','Magnetized gas · guides are symbols, not wires'))
 elif i in (10,11,13,18):
  if i!=18:s.bg+=galaxy(x,y,440 if p else 720,265)
  if i in (10,11):
   s.g(disk(x,y,105,False),'active-center');s.mv('active-center',{'opacity':.3,'scale':.6},{'opacity':1,'scale':1.65 if i==11 else 1},.03,.98,pivot=[x,y])
   if i==10:
    sx=x if p else 1500;sy=1000 if p else 470
    s.action+=rect(sx-145,sy-125,290,270,BG,16,'#786575',3)+path(f'M{x+80} {y+60}L{sx-120} {sy-140}',stroke=MUTED,sw=2)
    s.g(disk(sx,sy,90 if p else 105,True),'engine-inset');s.mv('engine-inset',{'rotation':0},{'rotation':145},.01,.99,pivot=[sx,sy],reason='The magnified external gas visibly orbits as the narration introduces the actively fed central engine.');s.overlay+=s.t(sx,1120 if p else 680,('Tâm bồi tụ phóng đại','Accretion engine enlarged'),28,MUTED,600 if p else 450)
   else:
    bloom='<defs><radialGradient id="nuclear-glare"><stop stop-color="#fff9df"/><stop offset=".13" stop-color="#ffe3a5" stop-opacity=".95"/><stop offset=".4" stop-color="#edb37a" stop-opacity=".4"/><stop offset="1" stop-color="#b98987" stop-opacity="0"/></radialGradient></defs>'+circle(x,y,340 if (p or s.en) else 300,'url(#nuclear-glare)')
    bloom+=path(f'M{x-210} {y}H{x+210}M{x} {y-160}V{y+160}',stroke=HOT,sw=5)
    s.g(bloom,'luminous-nucleus');s.mv('luminous-nucleus',{'scale':.7 if (p or s.en) else .3,'opacity':.4 if (p or s.en) else .10},{'scale':1,'opacity':1},.01,.99,pivot=[x,y],reason='Central-source glare becomes dominant while host stars remain unchanged; the halo is brightness symbolism, not a growing physical black hole.');s.overlay+=s.t(x,y+(290 if p else 300),('Một số nhân thiên hà hoạt động','Some active galactic nuclei'),30,AMBER)
   s.note(('Thiên hà mô hình · tỷ lệ và độ sáng chỉ định tính','Galaxy model · scale and brightness are qualitative'))
  else:
   if (p or s.en) and i==18:s.bg=s.bg.replace(BG,'#292336')
   s.g(disk(x,y,230 if i==13 else 170,True),'fading-gas');s.mv('fading-gas',{'opacity':1,'rotation':0},{'opacity':.02,'rotation':75},.02,.98,pivot=[x,y]);s.action+=horizon(x,y,50)
   if i==13:
    s.g(path(f'M{x+330} {y-250}Q{x+360} {y+100} {x+150} {y+140}',stroke=AMBER,sw=32),'depleting-inflow');s.mv('depleting-inflow',{'opacity':1},{'opacity':0},.02,.75)
   s.note(('Khí phát sáng mờ đi · hố đen vẫn còn','Luminous gas fades · the black hole remains'))
 elif i in (12,16,17):
  name='quasar' if i==12 else 'm87';xx,yy,ww,hh=(65,470,800,600) if p else (440,145,1040,610)
  if i==17:xx,yy,ww,hh=(70,460,800,470) if p else (230,170,960,560)
  s.action+=s.image(name,xx,yy,ww,hh)
  credit='ESA/Hubble & NASA' if i==12 else 'EHT Collaboration'
  s.overlay+=s.t(x,(935 if i==17 else 1125) if p else 780,credit,28,MUTED)
  if i in (12,16):
   fx,fy=xx+ww*.5,yy+hh*.5;bw=140 if i==12 else 190;bh=120 if i==12 else 160
   guide=path(f'M{fx-bw} {fy-bh+35}v-35h35M{fx+bw-35} {fy-bh}h35v35M{fx+bw} {fy+bh-35}v35h-35M{fx-bw+35} {fy+bh}h-35v-35',stroke=MUTED,sw=3)
   s.reveal(guide,'observation-focus',.05)
  if i==12:
   s.note(('Ảnh quang học · tâm sáng chưa phân giải','Optical image · unresolved bright nucleus'))
  elif i==16:
   s.overlay+=s.t(x,440 if p else 145,('Vô tuyến 1,3 mm · màu biểu diễn cường độ','1.3 mm radio · color represents intensity'),28,AMBER)
   s.note(('Ảnh tái tạo quan sát · không phải lửa chụp bằng mắt','Reconstructed observation · not visible-light fire'))
  else:
   gx=x if p else 1430;gy=1010 if p else 460;rr=60 if p else 125
   s.action+=horizon(gx,gy,rr*.55)+f'<circle cx="{gx}" cy="{gy}" r="{rr}" fill="none" stroke="{AMBER}" stroke-width="5"/>'
   s.g(path(f'M{gx-rr-50} {gy}h35m-12 -12 12 12 -12 12',stroke=HOT,sw=6),'shadow-inspection');s.mv('shadow-inspection',{'x':-40},{'x':0},.02,.95)
   s.overlay+=s.t(gx,gy+rr+45,('Bóng ≠ chân trời','Shadow ≠ horizon'),28,MUTED,650 if p else 500)
   s.note(('Sơ đồ riêng, không đúng tỷ lệ · không nhìn xuyên vào trong','Separate unscaled guide · no view into the interior'))
 elif i==14:
  # Side-on physical gas disk and curved ray; no fake luminous vertical ring.
  s.action+=disk(x,y+80,320 if p else 480,False)+horizon(x,y+80,75 if p else 95)
  ray=path(f'M{x-240} {y+45}C{x-90} {y-310} {x+100} {y-300} {x+350} {y-100}',stroke=HOT,sw=9)
  s.reveal(ray,'bent-light-path',.05)
  s.g(circle(x-240,y+45,38,HOT)+circle(x-240,y+45,55,'#ffe6b233'),'far-side-light')
  def ray_at(t):
   u=1-t;return (u**3*(-240)+3*u*u*t*(-90)+3*u*t*t*100+t**3*350+240,u**3*45+3*u*u*t*(-310)+3*u*t*t*(-300)+t**3*(-100)-45)
  for k in range(14):
   ax,ay=ray_at(k/14);bx,by=ray_at((k+1)/14);s.mv('far-side-light',{'x':ax,'y':ay},{'x':bx,'y':by},.05+.9*k/14,.05+.9*(k+1)/14,reason='The single far-side photon guide stays on the authored curved path; no ray starts inside the horizon.')
  s.overlay+=s.t(x,y+(280 if p else 280),('Ánh sáng từ phía sau bị bẻ cong','Light from the far side bends'),31,HOT)
  s.note(('Đường đi sơ đồ · không giải phương trình quang tuyến','Schematic path · not a ray-tracing calculation'))
 else:raise ValueError(i)
 return s

def make_plan(project,indices):
 summary=json.loads((project/'summary.json').read_text());timeline=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,i in enumerate(indices):
  start=timeline['cues'][local]['startMs'];end=timeline['cues'][local+1]['startMs'] if local+1<len(indices) else timeline['durationMs'];dur=end-start;divisions=[(0,1)]
  if local==0 and dur>3000:divisions=[(0,2400/dur),(2400/dur,1)]
  elif dur>10800:divisions=[(0,.5),(.5,1)]
  authored=[]
  for v,(ca,cb) in enumerate(divisions):
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'accretion-{i:02d}-{v}'
   if ca or cb<1:
    for m in s.motions:
     a,b=m['start'],m['end'];af=m['from'].copy();bf=m['to'].copy()
     def at(t):
      f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
     if b<=ca:m.update({'from':bf,'to':bf,'start':0,'end':1})
     elif a>=cb:m.update({'from':af,'to':af,'start':0,'end':1})
     else:
      lo,hi=max(a,ca),min(b,cb);m.update({'from':at(lo),'to':at(hi),'start':(lo-ca)/(cb-ca),'end':(hi-ca)/(cb-ca)})
   graph=s.write(project,sid,before,after,summary['beats'][local]['narration'])
   if i in (12,16,17):graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*(.35 if i==16 else .08)},'to':{'cx':.5,'cy':.5,'zoom':1+cb*(.35 if i==16 else .08)},'reason':'Inspect actual unresolved nucleus or radio shadow without changing pixels or pretending to resolve the interior.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (7,12,16) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-original','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'wide' if i in (0,10,11,12,16) else 'insert','palette':'accretion-energy','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#f4dfd0','intensity':.01,'reason':'Self-emitting gas and source images retain local brightness; mechanism colors are symbolic, not a global physical light simulation.'},'camera':{'view':'front','axis':'neutral','reason':'Keep radial inward/outward directions and fixed horizon legible; observation images retain orientation.'},'acting':{'intent':after,'eyeline':'Follow gas inward, angular momentum outward, or radiation from an exterior emitter to observer.','continuity':'The black hole boundary remains fixed; photons are never created inside and moved out. Source observation and model are labeled separately.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Change of scale or evidence question; continue measured physical state rather than restarting its motion.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; retain one coherent causal explanation with its outcome.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' authored accretion setting','continuity':'Fixed dark horizon, amber exterior gas, cyan angular-momentum guide, pale heat and violet X-ray symbol; source colors are retained.','layers':['Dark cosmic or neutral analytic background','Native accretion/transport/light-path geometry or licensed scientific source pixels','Fixed heading, adjacent attribution and model/observation limit']} for i in indices},'palettes':{'accretion-energy':{'wall':BG,'floor':PANEL,'sky':BG,'trim':AMBER,'meaning':'Physical darkness with self-emitting warm gas; cyan quantities and violet X-rays are explicitly symbolic. Source pixel colors unchanged.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'A light-trapping interior coexists with a luminous exterior; only certain well-fed systems dominate a galaxy.','mechanism':'Angular-momentum transport enables inward gas drift, dissipation heats gas and radiation escapes from outside the horizon.','payoff':summary['retention']['resolution'],'limits':'Qualitative unscaled gas/transport diagrams, not a GR/MHD simulation or measured temperature map; NASA simulation, Hubble optical observation and EHT radio reconstruction remain distinct. Not every disk is hot/luminous in the same way.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':AMBER,'listener_color':CYAN},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(20)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/black-hole-accretion/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Picture revision must preserve narration'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
