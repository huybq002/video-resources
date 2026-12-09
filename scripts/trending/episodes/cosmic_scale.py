#!/usr/bin/env python3
"""Original native logarithmic atlas: spatial size, explicit boundaries and unknowns."""
import sys,json,math,random,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle as _circle,ellipse as _ellipse,path,label,group
def circle(x,y,r,c,opacity=1):return f'<g opacity="{opacity}">'+_circle(x,y,r,c)+'</g>'
def ellipse(x,y,rx,ry,c,opacity=1):return f'<g opacity="{opacity}">'+_ellipse(x,y,rx,ry,c)+'</g>'
from compose import compose
from direction import digest
from color_direction import apply as apply_color
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
sp=importlib.util.spec_from_file_location('scale_author',ROOT/'scripts/trending/examples/cosmic-scale/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/cosmic-scale'
BG='#091225';INK='#f0f5ff';CYAN='#70e1dc';GOLD='#ffd18c';MUTED='#b9cbe3';BLUE='#689cf0'
SPACES=['linear-comparison','logarithmic-workbench','unknown-electron','atomic-probability','eukaryotic-interior','human-reference','equatorial-earth','neptune-diameter','oort-boundary','galactic-disk','flow-defined-supercluster','logarithmic-atlas']
CHANGES=[('Earth and atom are enlarged separately for identification','A linear size comparison collapses the atom below visibility'),('Equal ruler intervals start at one meter','Successive equal steps multiply length by ten'),('An illustrative electron mark asks for a diameter','The unknown-diameter bracket stays unmeasured, outside the size ruler'),('A diffuse atomic cloud surrounds a tiny central nucleus','The distribution is resolved without drawing a hard shell'),('A eukaryotic cell reveals its membrane and organelles','A 20 micrometer width bracket resolves a 200000 to one atom ratio'),('An anthropometric length bracket marks a representative adult height','The human marker settles more than ten decades above the atom'),('A blue Earth is viewed along its equatorial diameter','A moving scan locates its 12756 kilometer equatorial extent'),('A Neptune orbital ring surrounds the Sun','Two opposite orbital radii establish a 60 AU diameter'),('The selected planetary boundary is visible','The hypothesized distant Oort shell is revealed outside it'),('A stellar disk resolves into spiral structure','The solar location becomes a small marker in a 100000 light year disk'),('A sparse galaxy network follows flow paths','A dashed watershed boundary indicates a flow basin rather than a solid sphere'),('A common logarithmic ruler joins the characteristic lengths','The human reference lies about ten decades above the atom, not at the selected midpoint')]
def atom(x,y,r):
 b='<defs><radialGradient id="cloud"><stop stop-color="#c7fff6" stop-opacity=".6"/><stop offset=".45" stop-color="#6fe4db" stop-opacity=".4"/><stop offset="1" stop-color="#5bb7cf" stop-opacity="0"/></radialGradient></defs>'+circle(x,y,r,'url(#cloud)')+circle(x,y,4,GOLD)
 rng=random.Random(91)
 for k in range(190):
  a=rng.random()*math.tau;rr=r*math.sqrt(rng.random())*.95;b+=circle(x+math.cos(a)*rr,y+math.sin(a)*rr,1.5+1.5*(1-rr/r),CYAN,.16+.5*(1-rr/r))
 return b
def earth(x,y,r):
 b='<defs><radialGradient id="ocean" cx=".3" cy=".28"><stop stop-color="#77c8fc"/><stop offset=".65" stop-color="#225ca7"/><stop offset="1" stop-color="#0c284c"/></radialGradient><clipPath id="globe">'+_circle(x,y,r,'white')+'</clipPath></defs>'+circle(x,y,r+5,'#558dcc')+circle(x,y,r,'url(#ocean)')
 land=f'<g transform="translate({x} {y}) scale({r})">'+path('M-.95 -.25Q-.88 -.57 -.65 -.69L-.42 -.77Q-.2 -.7 -.18 -.52L-.3 -.37L-.22 -.26L-.38 -.15L-.44 .03L-.34 .14L-.22 .12Q.03 .28 -.12 .49L-.23 .71L-.33 .84L-.37 .63L-.48 .39L-.49 .18L-.57 .08L-.63 -.11L-.84 -.13Z','#64b59d',stroke='none')+path('M.02 -.65L.13 -.82L.33 -.85L.49 -.75L.78 -.71L.93 -.46L.77 -.3L.58 -.33L.53 -.08L.42 -.01L.35 -.15L.27 -.13L.34 .06L.24 .25L.19 .48L.05 .58L-.08 .32L-.13 .09L-.02 -.07L.14 -.07L.18 -.22L.04 -.3L.13 -.44L-.01 -.48Z','#88c6a5',stroke='none')+path('M.65 .44Q.9 .37 .93 .62L.72 .74L.58 .65Z','#88c6a5',stroke='none')+'</g>'

 return b+'<g clip-path="url(#globe)">'+land+'</g>'+ellipse(x,y-r*.78,r*.45,r*.09,'#edf5ff',.7)
def cell(x,y,r):
 b=ellipse(x,y,r,r*.78,'#245d78')+f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.78}" fill="none" stroke="{CYAN}" stroke-width="8"/>'+ellipse(x-r*.2,y-r*.08,r*.28,r*.24,'#8666b3')+circle(x-r*.2,y-r*.08,r*.075,'#d4a9e2')
 for k in range(6):
  a=k*math.tau/6;xx=x+math.cos(a)*r*.65;yy=y+math.sin(a)*r*.5;b+=ellipse(xx,yy,r*.13,r*.065,'#d8b779')+path(f'M{xx-r*.08} {yy}q{r*.04} {-r*.07} {r*.08} 0t{r*.08} 0',stroke='#786447',sw=3)
 return b
def galaxy(x,y,r):
 b='<defs><radialGradient id="bulge"><stop stop-color="#fff4d5"/><stop offset=".25" stop-color="#b4bdd9" stop-opacity=".8"/><stop offset="1" stop-color="#5367ae" stop-opacity="0"/></radialGradient></defs>'+ellipse(x,y,r,r*.68,'url(#bulge)')
 rng=random.Random(197)
 for arm in range(4):
  for k in range(120):
   t=k/120;aa=t*5+arm*math.tau/4;rr=15+t*r;xx=x+math.cos(aa)*rr+rng.uniform(-7,7);yy=y+math.sin(aa)*rr*.62+rng.uniform(-6,6);b+=circle(xx,yy,1.2+(1-t)*1.5,['#a6c6fb','#f3d7ad','#89a4d7'][k%3],.8)
 return b
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.cx=464 if self.p else 960;self.cy=750 if self.p else 410;self.en=lang=='en';self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.overlay='';self.notes='';self.fg='';self.motions=[]
  rng=random.Random(670+i)
  for k in range(70):self.bg+=circle(rng.uniform(0,self.w),rng.uniform(0,self.h),rng.uniform(.6,1.8),'#344963')
 def t(self,x,y,text,size=32,col=INK,width=None):return label(x,y,text[self.en] if isinstance(text,tuple) else text,size,col,width or (650 if self.p else 1650))
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.02,end=.96,reason='Reveal the narrated size relationship through a continuous ruler or object change.',pivot=None):
  q={'target':'.'+n,'from':a,'to':b,'start':start,'end':end,'origin':'50% 50%','ease':'none','reason':reason}
  if pivot is not None:q['pivot']=pivot
  self.motions.append(q)
 def note(self,text):self.notes+=self.t(self.cx,1160 if self.p else 815,text,28,MUTED)
 def bracket(self,x,y,l,text):
  self.action+=path(f'M{x-l/2} {y-12}v24M{x-l/2} {y}h{l}M{x+l/2} {y-12}v24',stroke=GOLD,sw=4);self.overlay+=self.t(x,y+52,text,30,GOLD)
 def ruler(self,lo=-10,hi=25,active=None,start=None):
  x=180 if self.p else 210;w=560 if self.p else 1500;y=1030 if self.p else 690
  self.action+=path(f'M{x} {y}h{w}',stroke=MUTED,sw=3)
  for e in range(lo,hi+1):
   xx=x+(e-lo)/(hi-lo)*w;self.action+=path(f'M{xx} {y}v{18 if e%5==0 else 9}',stroke=MUTED,sw=2)
  self.overlay+=self.t(x+50,y+55,f'10{supernum(lo)} m',28,MUTED,170)+self.t(x+w-50,y+55,f'10{supernum(hi)} m',28,MUTED,170)
  if active is not None:
   xx=x+(active-lo)/(hi-lo)*w;self.g(path(f'M{xx} {y-40}v40',stroke=GOLD,sw=6)+circle(xx,y,7,GOLD),'scale-cursor');self.mv('scale-cursor',{'x':((start-active)/(hi-lo)*w) if start is not None else -60},{'x':0})
 def write(self,project,sid,before,after,narration):
  d=project/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[]
  self.action+=self.overlay;self.overlay=self.notes+self.t(self.cx,325 if self.p else 90,A.HEAD[self.i],38 if self.p else 46)
  self.fg=rect(0,self.h*.98,self.w,self.h*.02,BG)
  analytical=self.i in (1,2,3,4,5)
  mapping={INK:'#f4edf4',MUTED:'#c9c3d2',GOLD:'#ffb09a',CYAN:'#b9a2ef'}
  color_plan={'version':1,'name':'charcoal-measurement' if analytical else 'cosmic-atlas-night-field','reason':'A neutral charcoal analytical field separates abstract measurement from the ink-blue cosmic atlas. Pale violet diagrams and coral length marks remain readable without text backgrounds.','continuity':'Coral always marks selected lengths; violet identifies schematic micro-matter/flow, while Earth and cell material colors retain their drawn identities.','context':{'mode':'diagram','time':'not-applicable','light_source':'Explicit diagram illumination, not an outdoor day/night claim or physical lighting simulation.','sky_colors':[]},'protected':['#225ca7','#64b59d','#88c6a5','#245d78'],'roles':{'background':{BG:'#333038' if analytical else '#202332','#344963':'#504a58' if analytical else '#48516a'},'action':{**mapping,'#c7fff6':'#e1d2fa','#6fe4db':'#b4a0e3','#5bb7cf':'#8477a9'},'foreground':{BG:'#333038' if analytical else '#202332'},'overlay':mapping}}
  bodies=apply_color(self,color_plan)
  for name,role,b in [('environment','background',bodies['background']),('physical-action','action',bodies['action']),('depth','foreground',bodies['foreground']),('annotations','overlay',bodies['overlay'])]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original authored spatial scale diagrams. Approximate lengths and chosen boundaries, not a physical simulation or observational map; illustration sizes independent of log positions.'})
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[],'color_direction':color_plan}

def supernum(n):return str(n).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
def draw(i,fmt,lang,variant=0):
 s=Scene(i,fmt,lang);x,y=s.cx,s.cy;p=s.p;r=190 if p else 210
 if i==0:
  s.g(atom(x-170,y,95),'atom-shrinks');s.mv('atom-shrinks',{'scale':1},{'scale':.00001},.03,.65,reason='A linear comparison makes an atom unresolved next to Earth; it does not disappear physically.')
  s.g(earth(x+150,y,r),'earth-revealed');s.mv('earth-revealed',{'x':100,'scale':.7},{'x':-60,'scale':1.15})
  s.note(('Même thước thẳng: nguyên tử không còn thấy được'.replace('Même','Cùng'),'One linear ruler: the atom becomes invisible'))
 elif i==1:
  # A literal equal-step arithmetic ruler, not an invented astronomical mechanism.
  yy=y+100;left=x-(235 if p else 600);step=145 if p else 400
  for k in range(4):
   xx=left+k*step;s.action+=path(f'M{xx} {yy-150}v170',stroke=MUTED,sw=3);s.overlay+=s.t(xx,yy+65,['1 m','10 m','100 m','1000 m'][k],29,INK,155)
   if k<3:s.overlay+=s.t(xx+step/2,yy-180,'×10',30,GOLD,150)
  s.action+=path(f'M{left} {yy}h{step*3}',stroke=MUTED,sw=4)
  s.g(circle(left,yy,18,GOLD)+path(f'M{left} {yy-130}v130',stroke=GOLD,sw=5),'decade-selector');s.mv('decade-selector',{'x':0},{'x':step*3},.02,.96,reason='Equal travel across ruler ticks represents successive factors of ten, not equal added meters.')
  s.note(('Vị trí = kích thước · hình được phóng riêng','Position = size · illustrations enlarged separately'))
 elif i==2:
  s.action+=path(f'M{x-190} {y-100}v200M{x+190} {y-100}v200',stroke=MUTED,sw=4)
  s.g(s.t(x,y+100,'?',300,GOLD),'unknown-diameter');s.mv('unknown-diameter',{'scale':.6,'opacity':.25},{'scale':1,'opacity':1},.02,.85,reason='Reveal the missing measured diameter rather than inventing a finite electron sphere.')
  s.overlay+=s.t(x,y+260,('KHÔNG GÁN SỐ TRÊN THƯỚC','NO NUMERIC SIZE ASSIGNED'),30,CYAN)
  s.note(('Ký hiệu khái niệm · không phải ảnh electron','Conceptual symbol · not an image of an electron'))
 elif i==3:
  s.g(atom(x,y,r+60),'cloud-resolved');s.mv('cloud-resolved',{'scale':.7,'opacity':.7 if (p or s.en) else .45},{'scale':1.15 if (p or s.en) else 1.1,'opacity':1})
  s.bracket(x,y+280,400,'≈ 0.1 nm');s.note(('Đám mây phân bố · hạt nhân vẽ phóng đại','Diffuse distribution · nucleus exaggerated'))
 elif i==4:
  s.g(cell(x,y,r+30),'cell-inspection');s.mv('cell-inspection',{'scale':.75},{'scale':1})
  s.bracket(x,y+260,440,'20 μm / 0.1 nm ≈ 200 000')
  s.note(('Một ví dụ tế bào · không phải mọi tế bào cùng cỡ','One example cell · actual cell sizes vary'))
 elif i==5:
  # An anthropometric bracket, deliberately no unsupported generic character.
  h=400;s.action+=path(f'M{x-80} {y-h/2}h160M{x} {y-h/2}v{h}M{x-80} {y+h/2}h160',stroke=CYAN,sw=7)
  s.g(path(f'M{x-120} {y-h/2}h240',stroke=GOLD,sw=6),'height-measure');s.mv('height-measure',{'y':h},{'y':0})
  s.overlay+=s.t(x+180,y+20,('1,7 m','1.7 m'),40,GOLD,180);s.ruler(active=math.log10(1.7),start=-10)
  s.note(('Mốc chiều cao đại diện · không phải chuẩn mọi người','Representative height · not a universal human size'))
 elif i==6:
  s.action+=earth(x,y,r);s.g(path(f'M{x-r} {y}h{r*2}',stroke=GOLD,sw=6),'equator-scan');s.mv('equator-scan',{'scaleX':.03},{'scaleX':1})
  s.bracket(x,y+275,r*2,'≈ 12 756 km');s.note(('Đường kính xích đạo · hình cầu lược đồ','Equatorial diameter · schematic globe'))
 elif i==7:
  s.action+=circle(x,y,25,GOLD)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/>'+circle(x+r,y,15,BLUE)
  s.g(path(f'M{x} {y}h{r}',stroke=GOLD,sw=6),'one-radius');s.mv('one-radius',{'scaleX':.02},{'scaleX':1},.02,.48)
  s.g(path(f'M{x-r} {y}h{r}',stroke=CYAN,sw=6),'other-radius');s.mv('other-radius',{'opacity':0,'scaleX':.02},{'opacity':1,'scaleX':1},.45,.96)
  s.overlay+=s.t(x,y-r+80,'30 AU + 30 AU',32,GOLD);s.bracket(x,y+280,r*2,'≈ 60 AU ≈ 9 × 10¹² m');s.note(('Đường kính vùng đến quỹ đạo Hải Vương','Diameter of the region out to Neptune’s orbit'))
 elif i==8:
  s.action+=circle(x,y,17,GOLD)+f'<circle cx="{x}" cy="{y}" r="75" fill="none" stroke="{BLUE}" stroke-width="5"/>'
  rng=random.Random(38);shell='<defs><radialGradient id="oort-dust"><stop offset=".5" stop-color="#8693bd" stop-opacity="0"/><stop offset=".8" stop-color="#8693bd" stop-opacity=".42"/><stop offset="1" stop-color="#8693bd" stop-opacity="0"/></radialGradient></defs>'+circle(x,y,r*1.23,'url(#oort-dust)')
  for k in range(200):
   a=rng.random()*math.tau;rr=r*(.85+rng.random()*.3);shell+=circle(x+math.cos(a)*rr,y+math.sin(a)*rr,2.8,MUTED,.7)
  s.g(shell,'oort-reveal');s.mv('oort-reveal',{'scale':.45,'opacity':0},{'scale':1.2,'opacity':1})
  s.overlay+=s.t(x,y+280,('Đám mây Oort · giả thuyết','Oort Cloud · hypothesized'),32,MUTED);s.note(('Sơ đồ nén khoảng cách · không cùng tỷ lệ','Distances compressed · not a single linear scale'))
 elif i==9:
  s.g(galaxy(x,y,280 if p else 420),'disk-reveal');s.mv('disk-reveal',{'scale':.65,'opacity':.4},{'scale':1,'opacity':1})
  # Solar marker is attached to the same disk and not an oversized planetary system.
  xx=x+130;yy=y+75;s.g(circle(xx,yy,8,GOLD)+path(f'M{xx} {yy}l70 65',stroke=GOLD,sw=3),'solar-location');s.mv('solar-location',{'opacity':0},{'opacity':1},.45,.85)
  s.overlay+=s.t(x+155,y+205,('Vị trí Mặt Trời','Solar location'),28,GOLD,300);s.bracket(x,y+(250 if p else 270),520,'≈ 100 000 ly ≈ 10²¹ m');s.note(('Sơ đồ đĩa · năm ánh sáng đo khoảng cách','Schematic disk · a light-year measures distance'))
 elif i==10:
  rng=random.Random(54);nodes=[]
  for k in range(32):
   a=k/31*math.tau;rr=(130+90*math.sin(k*2.3));nodes.append((x+math.cos(a)*rr,y+math.sin(a)*rr*.9))
  for k,(xx,yy) in enumerate(nodes):
   nx,ny=nodes[(k+3)%len(nodes)];s.action+=path(f'M{xx} {yy}Q{x} {y} {nx} {ny}',stroke='#335378',sw=2)
   s.g(ellipse(xx,yy,8,4,CYAN),'galaxy-node'+str(k));s.mv('galaxy-node'+str(k),{'x':0,'y':0},{'x':(x-xx)*.12,'y':(y-yy)*.12},reason='Qualitative flow symbol after expansion subtraction; not a measured or literal time-evolution map.')
  boundary=path(f'M{x-270} {y-70}Q{x-220} {y-280} {x+90} {y-250}Q{x+300} {y-120} {x+250} {y+160}Q{x} {y+310} {x-240} {y+170}Z',stroke=GOLD,sw=4)
  s.g(boundary,'flow-boundary');s.mv('flow-boundary',{'opacity':0},{'opacity':1},.15,.85)
  s.overlay+=s.t(x,y+295,'≈ 160 Mpc ≈ 5 × 10²⁴ m',30,GOLD);s.note(('Sơ đồ dòng chảy · không phải bản đồ dữ liệu','Qualitative flow diagram · not a data map'))
 elif i==11:
  values=[-10,math.log10(20e-6),math.log10(1.7),math.log10(1.2756e7),math.log10(9e12),math.log10(9.46e20),math.log10(4.94e24)]
  names=[('Nguyên tử','Atom'),('Tế bào','Cell'),('Người','Human'),('Trái Đất','Earth'),('Vùng hành tinh','Planet region'),('Ngân Hà','Milky Way'),('Laniakea','Laniakea')]
  nums=['10⁻¹⁰ m','2 × 10⁻⁵ m','1.7 m','1.28 × 10⁷ m','9 × 10¹² m','≈ 10²¹ m','≈ 5 × 10²⁴ m']
  if p:
   ax=180;top=500;span=550;s.action+=path(f'M{ax} {top}v{span}',stroke=MUTED,sw=3)
   for k,e in enumerate(values):
    yy=top+(values[-1]-e)/(values[-1]-values[0])*span;s.action+=path(f'M{ax} {yy}h65',stroke=GOLD if k==2 else CYAN,sw=4)
    s.overlay+=s.t(450,yy+10,names[k][s.en]+' · '+nums[k],28,GOLD if k==2 else INK,470)
    icon=[lambda:atom(730,yy,36),lambda:cell(730,yy,35),lambda:path(f'M730 {yy-25}v50M715 {yy-25}h30M715 {yy+25}h30',stroke=GOLD,sw=4),lambda:earth(730,yy,32),lambda:circle(730,yy,5,GOLD)+f'<circle cx="730" cy="{yy}" r="32" fill="none" stroke="{BLUE}" stroke-width="2"/>',lambda:galaxy(730,yy,38),lambda:''.join(circle(715+(j%3)*14,yy-15+(j//3)*13,3,CYAN) for j in range(9))][k]()
    s.action+=icon
   hy=top+(values[-1]-values[2])/(values[-1]-values[0])*span;my=top+span/2
   s.g(circle(ax,hy,13,GOLD),'human-position');s.mv('human-position',{'y':my-hy},{'y':0},reason='Compare the representative human position with the endpoint-dependent halfway position on one consistent log axis.')
   s.action+=path(f'M{ax-25} {my}h50',stroke=MUTED,sw=3)
   s.overlay+=s.t(450,425,('Vị trí theo log₁₀(m)','Positions follow log₁₀(m)'),28,MUTED)
  else:
   ax=210;span=1500;yy=600;s.action+=path(f'M{ax} {yy}h{span}',stroke=MUTED,sw=3)
   for k,e in enumerate(values):
    xx=ax+(e-values[0])/(values[-1]-values[0])*span;s.action+=path(f'M{xx} {yy-15}v30',stroke=GOLD if k==2 else CYAN,sw=4)
    s.overlay+=s.t(xx,yy+65,names[k],28,GOLD if k==2 else INK,260)+s.t(xx,yy+110,nums[k],28,MUTED,170)
    icon=[lambda:atom(xx,390,55),lambda:cell(xx,390,55),lambda:path(f'M{xx} 340v100M{xx-25} 340h50M{xx-25} 440h50',stroke=GOLD,sw=5),lambda:earth(xx,390,55),lambda:circle(xx,390,8,GOLD)+f'<circle cx="{xx}" cy="390" r="55" fill="none" stroke="{BLUE}" stroke-width="3"/>',lambda:galaxy(xx,390,65),lambda:''.join(circle(xx-35+(j%3)*32,360+(j//3)*30,4,CYAN) for j in range(9))][k]()
    s.action+=icon
   hx=ax+(values[2]-values[0])/(values[-1]-values[0])*span;mx=ax+span/2
   s.g(circle(hx,yy,14,GOLD),'human-position');s.mv('human-position',{'x':mx-hx},{'x':0},reason='Human size lies well below the selected logarithmic midpoint; move only the reference marker, not the sizes.')
   s.action+=path(f'M{mx} {yy-35}v70',stroke=MUTED,sw=3);s.overlay+=s.t(mx,yy-70,('Giữa thước','Midpoint'),28,MUTED,250)
  s.note(('Hình phóng riêng · vị trí theo cùng thước lôgarit','Icons enlarged separately · positions use one log ruler'))

 return s

def make_plan(project,indices):
 summary=json.loads((project/'summary.json').read_text());timeline=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,i in enumerate(indices):
  start=timeline['cues'][local]['startMs'];end=timeline['cues'][local+1]['startMs'] if local+1<len(indices) else timeline['durationMs'];dur=end-start
  divisions=[(0,1)]
  if local==0 and dur>3000:
   edge=2400/dur;n=max(1,math.ceil((dur-2400)/10000));divisions=[(0,edge)]+[(edge+(1-edge)*k/n,edge+(1-edge)*(k+1)/n) for k in range(n)]
  elif dur>10800:
   n=math.ceil(dur/10000);divisions=[(k/n,(k+1)/n) for k in range(n)]
  authored=[]
  for v,(ca,cb) in enumerate(divisions):
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'scale-{i:02d}-{v}'
   if ca or cb<1:
    for m in s.motions:
     a,b=m['start'],m['end'];af=m['from'].copy();bf=m['to'].copy()
     def at(t):
      f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
     m.update({'from':at(ca),'to':at(cb),'start':0,'end':1})
   graph=s.write(project,sid,before,after,summary['beats'][local]['narration'])
   if i in (1,2,5,6,7,8,9,10,11) or (i==3 and (fmt=='tiktok' or summary['language']=='en')):
    zoom=.05 if i==11 else .07 if i==10 and fmt=='youtube' else .18
    graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*zoom},'to':{'cx':.5,'cy':.5,'zoom':1+cb*zoom},'reason':{3:'Resolve the diffuse atomic probability distribution and the much smaller central nucleus, without drawing a hard shell.',2:'Inspect the question mark instead of inventing a measured electron diameter.',8:'Inspect the distant hypothesized distribution around the chosen planetary comparison boundary.',1:'Resolve the equal ruler steps and their multiplying numerical labels as the selector advances.',5:'Inspect the representative height bracket and its position among the fixed logarithmic ticks.',6:'Resolve the equatorial measurement across a schematic globe.',7:'Inspect how the two opposite orbital radii form the selected diameter.',9:'Resolve the solar marker within the spiral disk as the planetary system becomes a location.',10:'Resolve individual flow tracers and the watershed boundary, not a solid body.',11:'Resolve characteristic lengths and the endpoint-dependent midpoint on the common native log atlas.'}[i]}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,10,12,18) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'scale-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#c9e8ff','intensity':.01,'reason':'Space and schematic material retain directional gradients; diagram light is symbolic.'},'camera':{'view':'front','axis':'neutral','reason':'Keep a clear native relation between object, characteristic extent and reference ruler.'},'acting':{'intent':after,'eyeline':'Follow the changing measurement bracket, orbit diameter or logarithmic marker.','continuity':'Gold measurement marks and cyan material retain meaning. Electron remains unmeasured; object icons are enlarged independently.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Change of physical scale, measurement definition or boundary question motivates this cut; the action does not restart.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' episode-specific native scientific setting','continuity':'Cyan material, gold measurement marks and pale chosen boundaries retain their meanings.','layers':['Native microscopic or cosmic measurement setting','Authored size relationships, flow patterns and measurement brackets','Fixed readable text-only heading and explicit epistemic limit']} for i in indices},'palettes':{'scale-evidence':{'wall':BG,'floor':'#16283d','sky':'#141329','trim':CYAN,'meaning':'Dark measurement atlas, cyan material and gold characteristic lengths; neutral limits.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Equal screen size does not imply equal physical size.','mechanism':'Equal log ruler intervals multiply lengths by ten; positions encode approximate characteristic lengths, not thumbnail sizes.','payoff':summary['retention']['resolution'],'limits':'Approximate lengths; representative 20 micrometer cell and 1.7 meter adult; equatorial Earth diameter; Neptune orbit is a selected region, not total system edge; qualitative galaxy flow diagram; no measured electron diameter.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':CYAN,'listener_color':GOLD},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(12)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/cosmic-scale/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Preserve initial narration during picture revisions'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
