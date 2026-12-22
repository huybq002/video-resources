#!/usr/bin/env python3
"""Original native qualitative cosmic-web diagrams; no measured/simulated source pixels."""
import sys,json,math,random,shutil,importlib.util,hashlib
import cairosvg
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('cosmic_web_author',ROOT/'scripts/trending/examples/cosmic-web/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/cosmic-web'
BG='#161b2b';INK='#fff4db';MAT='#bda4f8';GAS='#78dfeb';MUTED='#c3cadc';HOT='#ffce87'
SPACES=['web-overview','filament-and-node','diffuse-not-cable','initial-density','gravitational-growth','expanding-coordinates','anisotropic-geometry','dark-matter-framework','gas-stars-tracers','cosmic-history','evidence-question','projection-depth','spectral-distance','observation-model','density-visibility','inhabited-void','binding-scales','foam-analogy','diagram-scale-limit','gravity-resolution']
CHANGES=[('Many galaxy points appear amid diffuse filaments','The connected density pattern surrounds large underdense regions'),('An irregular cosmic density network is established','A filament, node and void are distinguished by galaxy density'),('A filament is inspected at closer scale','Separate galaxies and diffuse matter replace the intuition of a solid cable'),('Matter is almost uniform','A small density difference is isolated with exaggerated contrast'),('Matter surrounds a modest overdensity','Inward motion builds the peak rather than creating a wire'),('Reference distances increase','A local overdensity gathers matter within expanding coordinates'),('Three spatial compression views begin','A sheet, filament and node show distinct anisotropic geometry'),('The dark-matter density framework is established','Ordinary gas collects within its gravitational structure'),('A halo contains diffuse gas','Gas contracts and warm star/galaxy markers appear'),('Early nearly uniform matter is contrasted with late structure','A qualitative billion-year growth path resolves the origin question'),('The web is an attractive diagram','The need for independent depth evidence is introduced'),('Two galaxies overlap in apparent sky direction','A side view exposes their different line-of-sight depths'),('A spectral line fingerprint is identified','Its shifted counterpart and inferred depth separate direction from distance'),('Galaxy tracers and density models occupy separate views','Observational reconstruction and model prediction remain explicitly distinct'),('A luminous density rendering overlays galaxy tracers','Density colors fade, leaving the galaxy tracers visible to eyes'),('A low-density interior is selected','Sparse galaxies and nonzero diffuse material remain inside the void'),('A compact cluster and remote nodes share the view','Local infall differs from separating remote groups'),('Bubble-like outlines enclose sparse regions','Diffuse irregular density replaces any impression of rigid membranes'),('Large illustrative galaxy markers are prominent','A marker-size comparison exposes the deliberate exaggeration'),('The resolved irregular web retains underdense interiors','Matter structure and bright tracers complete the gravity explanation')]
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.en=lang=='en';self.cx=self.w*(.43 if self.p else .5);self.cy=790 if self.p else 465;self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.fg='';self.overlay='';self.motions=[];self.rasters=[]
  rng=random.Random(91)
  for k in range(100):self.bg+=circle(rng.uniform(0,self.w),rng.uniform(0,self.h),rng.uniform(.6,1.3),'#525c75')
 def t(self,x,y,text,size=32,col=INK,width=None):return label(x,y,text[self.en] if isinstance(text,tuple) else text,size,col,width or self.w*(.72 if self.p else .80)).replace('<text ','<text style="text-shadow:0 2px 3px #000" ')
 def g(self,b,n):
  if 'density' in n and len(b)>12000 and '<text' not in b:
   # Cache only our authored static texture; keep the narrated object transform live.
   # Thousands of decorative density dots otherwise make browser overlap inspection quadratic.
   key=hashlib.sha256((str(self.w)+str(self.h)+b).encode()).hexdigest();folder=R/'artwork';folder.mkdir(exist_ok=True);f=folder/(key+'.png')
   if not f.exists():cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">{b}</svg>'.encode(),write_to=str(f))
   row={'file':'assets/original/'+f.name,'sha256':digest(f),'source':'Project original: scripts/trending/episodes/cosmic_web.py; qualitative generated geometry, not external data','creator':'Original commissioned cosmic-web artwork','license':'Original project artwork, owner use permitted','adaptation':'Native-resolution raster cache of original SVG particle texture; no external image pixels'}
   self.rasters.append(row);b=f'<image href="{row["file"]}" width="{self.w}" height="{self.h}"/>'
  self.action+=group(b,n)
 def mv(self,n,a,b,start=.01,end=.99,reason='Narrated density, component or spatial relation changes continuously.',pivot=None):
  d={'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':reason}
  if pivot is not None:d['pivot']=pivot
  self.motions.append(d)
 def note(self,t):self.overlay+=self.t(self.cx,1170 if self.p else 825,t,28,MUTED)
 def write(self,project,sid,before,after,narration):
  d=project/'resources'/sid;d.mkdir(parents=True,exist_ok=True);(project/'assets/original').mkdir(parents=True,exist_ok=True)
  for row in self.rasters:shutil.copyfile(R/'artwork'/Path(row['file']).name,project/row['file'])
  self.overlay+=self.t(self.cx,330 if self.p else 92,A.HEAD[self.i],36 if self.p else 44)
  if not self.overlay:self.note(('Sơ đồ định tính','Qualitative diagram'))
  layers=[]
  for name,role,body in [('environment','background',self.bg),('density-and-galaxies','action',self.action),('depth','foreground',self.fg or rect(0,self.h*.97,self.w,self.h*.03,BG)),('annotations','overlay',self.overlay)]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{body}</svg>');layers.append({'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'raster_assets':[a for a in self.rasters if a['file'] in body],'provenance':'Original commissioned cosmic-web native diagram. Authored synthetic coordinates, no real survey data or numerical simulation. Scientific references in research/source-ledger.json.'})
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
def arrow(x,y,dx,dy,c=GAS,sw=6):
 ln=math.hypot(dx,dy);u,v=dx/ln,dy/ln;xx,yy=x+dx,y+dy
 return path(f'M{x} {y}L{xx} {yy}M{xx-u*18-v*10} {yy-v*18+u*10}L{xx} {yy}L{xx-u*18+v*10} {yy-v*18-u*10}',stroke=c,sw=sw)
def galaxy(x,y,r=5,c=INK):
 return ellipse(x,y,r*2.5,r*.7,c)+circle(x,y,r*.7,'#fff8ed')
# Original irregular planar projection; diagrams are not data or solved gravitation.
NODES=[(-.96,-.89),(-.49,-.61),(.11,-.91),(.83,-.51),(-.83,-.08),(-.09,-.25),(.38,.03),(.98,.29),(-.96,.89),(-.38,.46),(.18,.89),(.86,.81)]
EDGES=[(0,1),(1,2),(2,3),(0,4),(1,5),(2,6),(3,7),(4,5),(5,6),(6,7),(4,8),(5,9),(6,10),(7,11),(8,9),(9,10),(10,11),(4,9),(6,11),(2,5),(5,10)]
def web(x,y,rx,ry,seed=55,only=False):
 rng=random.Random(seed);density='';dots=''
 for e,(a,b) in enumerate(EDGES):
  ax,ay=NODES[a];bx,by=NODES[b];bend=[.12,-.17,.08,-.11,.19,-.08,.14][e%7]
  # Diffuse low-contrast envelope plus branching particle filaments: no rigid edge.
  for k in range(32):
   t=k/31;xx=x+rx*(ax*(1-t)+bx*t);yy=y+ry*(ay*(1-t)+by*t+bend*math.sin(t*math.pi))
   density+=ellipse(xx,yy,rx*.035,ry*.045,'rgba(115,84,150,0.065)')
  for k in range(110):
   t=rng.random();spread=.014+.018*math.sin(t*math.pi)**2
   xx=x+rx*(ax*(1-t)+bx*t+rng.gauss(0,spread));yy=y+ry*(ay*(1-t)+by*t+bend*math.sin(t*math.pi)+rng.gauss(0,spread))
   density+=circle(xx,yy,rng.uniform(1.5,5),['#4d405f','#695280','#9977b0','#3a3954'][k%4])
  # Fine subsidiary strand that converges toward the main filament.
  branch=rng.choice([-1,1])*.10
  for k in range(48):
   t=rng.uniform(.12,.9);xx=x+rx*(ax*(1-t)+bx*t+rng.gauss(0,.012));yy=y+ry*(ay*(1-t)+by*t+(bend+branch)*math.sin(t*math.pi)+rng.gauss(0,.012));density+=circle(xx,yy,rng.uniform(1,3),'#65517b')
  for k in range(9):
   t=rng.random();xx=x+rx*(ax*(1-t)+bx*t+rng.gauss(0,.018));yy=y+ry*(ay*(1-t)+by*t+bend*math.sin(t*math.pi)+rng.gauss(0,.018));dots+=galaxy(xx,yy,rng.uniform(1.5,3.2))
 for a,(nx,ny) in enumerate(NODES):
  for k in range(28):
   xx=x+rx*nx+rng.gauss(0,rx*.025);yy=y+ry*ny+rng.gauss(0,ry*.028);density+=circle(xx,yy,rng.uniform(3,8),'#695784')
  dots+=galaxy(x+rx*nx,y+ry*ny,5,HOT)
 # Low-density regions are not empty: retain a nonzero sparse background.
 for k in range(120):density+=circle(x+rx*rng.uniform(-1,1),y+ry*rng.uniform(-.9,.9),rng.uniform(1,2.5),'#35394e')
 return dots if only else density,dots

def draw(i,fmt,lang,variant=0):
 s=Scene(i,fmt,lang);x,y=s.cx,s.cy;p=s.p;rx=405 if p else 730;ry=300 if p else 285;rng=random.Random(200+i)
 if i in (0,1,2,7,9,10,13,14,15,17,19):
  if i==2:rx,ry=450 if p else 690,270
  if i==2:
   # A local filament cross-section: no cable outline, widely separated galaxies.
   for chunk in range(8):
    b=''
    for k in range(85):
     xx=x+rng.uniform(-350,350);yy=y+rng.gauss(0,55);b+=circle(xx,yy,rng.uniform(2,7),['#534463','#78608e','#3a3853'][k%3])
    s.g(b,'diffuse-filament-'+str(chunk));s.mv('diffuse-filament-'+str(chunk),{'scaleY':1.2},{'scaleY':.75},pivot=[x,y],reason='Diffuse matter converges toward a filament axis; separated galaxy markers never become a solid cable.')
   s.action+=''.join(galaxy(x+dx,y+dy,12) for dx,dy in [(-260,-12),(-140,27),(10,-20),(170,15),(290,-12)])
   s.note(('Vùng mật độ cao · thiên hà vẫn cách xa nhau','A denser region · galaxies remain far apart'))
  elif i==10:
   # Observer and several independent sight lines replace another repeated web.
   ox,oy=x,y+220
   s.action+=ellipse(ox,oy,65,30,'#7f91ad')+circle(ox,oy,20,GAS)
   for k,(dx,dy) in enumerate([(-270,-360),(-80,-480),(170,-400),(280,-240)]):
    s.action+=path(f'M{ox} {oy}L{ox+dx} {oy+dy}',stroke='#65728c',sw=3)+galaxy(ox+dx,oy+dy,14,HOT)
    packet='';length=math.hypot(dx,dy);ux,uy=dx/length,dy/length
    for z in [-22,0,22]:
     xx=ox+dx+ux*z;yy=oy+dy+uy*z;packet+=path(f'M{xx-uy*36} {yy+ux*36}Q{xx-ux*16} {yy-uy*16} {xx+uy*36} {yy-ux*36}',stroke=GAS,sw=10)
    s.g(packet,'evidence-signal-'+str(k));s.mv('evidence-signal-'+str(k),{'x':0,'y':0},{'x':-dx*.85,'y':-dy*.85},reason='Schematic light signals reach the observer; galaxy distances require spectra, not just sky directions.')
   s.note(('Hướng nhìn chưa đủ để biết khoảng cách','Sky direction alone does not give distance'))
  elif i==13:
   # Independently drawn tracers vs a density prediction, deliberately not survey data.
   for j,(cx,cy) in enumerate([(x,y-170),(x,y+180)] if p else [(580,y),(1340,y)]):
    d,g=web(cx,cy,340 if p else 310,135 if p else 245,seed=55+j*3);s.g(d if j else '', 'comparison-density-'+str(j))
    s.g(g,'map-'+str(j));s.mv('map-'+str(j),{'opacity':.42,**({'scale':.78} if p else {})},{'opacity':1,**({'scale':1} if p else {})},pivot=[cx,cy],reason='Progressively reveal and enlarge each schematic comparison panel for native portrait inspection; this is graphical inspection, not physical expansion.')
    if j:s.mv('comparison-density-'+str(j),{'opacity':.42},{'opacity':1})
    s.overlay+=s.t(cx,cy-160 if p else cy-285,('Thiên hà: sơ đồ phép đo','Galaxy tracers: measurement sketch') if j==0 else ('Mật độ: sơ đồ mô hình','Density: model sketch'),28,GAS if j==0 else MAT,780 if p else 640)
   s.note(('Hai sơ đồ, không phải dữ liệu DESI','Both schematic · not DESI data'))
  elif i==9:
   d,g=web(x,y,rx,ry);s.g(d,'late-density');s.g(g,'late-web');s.mv('late-density',{'opacity':.25},{'opacity':1});s.mv('late-web',{'opacity':.25},{'opacity':1})
   # A separate early-state inset is clearly a different historical state.
   s.overlay+=s.t(x,y+(300 if p else 280),('Chênh lệch nhỏ → cấu trúc lớn','Tiny differences → large structures'),31,HOT)
   s.note(('Tiến hóa hàng tỷ năm · thời gian nén','Billions of years · compressed time'))
  elif i==15:
   # A new close interior view replaces a tiny circle accidentally covering a dense node.
   # Dense surroundings remain distinct from a sparse interior containing actual material.
   for k in range(950):
    a=rng.uniform(0,math.tau);rad=rng.gauss(1,.055);xx=x+345*rad*math.cos(a);yy=y+230*rad*math.sin(a);s.action+=circle(xx,yy,rng.uniform(2,6),['#615072','#92729e','#42394e'][k%3])
   for k in range(24):
    a=k*math.tau/24;rad=1+.03*math.sin(k*2);s.action+=galaxy(x+345*rad*math.cos(a),y+230*rad*math.sin(a),rng.uniform(3.5,5.5),HOT)
   for k in range(35):
    a=rng.uniform(0,math.tau);rr=rng.uniform(0,.85);s.action+=circle(x+320*rr*math.cos(a),y+205*rr*math.sin(a),rng.uniform(1,3),'#586179')
   for j,(dx,dy) in enumerate([(-150,-60),(80,-90),(-60,80),(170,50)]):
    s.action+=galaxy(x+dx,y+dy,12,HOT)
   for j in range(6):
    a=j*math.tau/6+.2;gx=x+math.cos(a)*125;gy=y+math.sin(a)*70;cloud=''
    for k in range(60):
     xx=gx+rng.gauss(0,45);yy=gy+rng.gauss(0,30);cloud+=circle(xx,yy,rng.uniform(2,7),['#385b69','#437481','#5b98a4'][k%3])
    s.g(cloud,'void-gas-'+str(j));s.mv('void-gas-'+str(j),{'x':0,'y':0},{'x':math.cos(a)*110,'y':math.sin(a)*65},reason='Residual diffuse gas drifts toward denser surrounding material under gravity; the void interior retains sparse galaxies and matter throughout, not an empty vacuum or repulsive force.')
   s.overlay+=s.t(x,y-300,('Khí và thiên hà trong vùng thưa','Gas and galaxies inside a void'),29,GAS)
   s.note(('Rìa đậm hơn · khí thưa ở trong · sơ đồ','Denser edges · sparse gas inside · diagram'))
  elif i==17:
   d,g=web(x,y,rx,ry);s.g(d,'irregular-density');s.action+=g;s.mv('irregular-density',{'opacity':.3},{'opacity':1})
   outlines=''
   for xx,yy,rr in [(x-rx*.4,y+ry*.2,110),(x+rx*.2,y-ry*.35,100),(x+rx*.65,y+ry*.3,90)]:outlines+=f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="7 10"/>'
   s.g(outlines,'analogy-outline');s.mv('analogy-outline',{'opacity':.8},{'opacity':0})
   s.note(('Phép so sánh hình dạng · không có màng rắn','A shape analogy · no solid membranes'))
  else:
   d,g=web(x,y,rx,ry)
   s.g(d,'matter-density');s.g(g,'galaxy-tracers')
   if i==14:s.mv('matter-density',{'opacity':1},{'opacity':0},reason='Turn off the density encoding; galaxy light remains, distinguishing visualization from eyesight.')
   else:s.mv('matter-density',{'opacity':.3},{'opacity':1},reason='Density contrast is progressively exposed, not a simulated snapshot or a material cable growing.')
   if i==0:s.mv('galaxy-tracers',{'opacity':.45},{'opacity':1})
   if i==19 and p:
    s.mv('galaxy-tracers',{'opacity':.25,'scale':.78},{'opacity':1,'scale':1},pivot=[x,y],reason='Final schematic inspection progressively reveals and enlarges galaxy tracers together with the density pattern; graphical magnification is not a numerical simulation or physical growth rate.')
    s.mv('matter-density',{'scale':.78},{'scale':1},pivot=[x,y],reason='Match the final diagram magnification of tracers and density, preserving their spatial correspondence.')
   if i==1:
    if p and s.en:
     s.mv('matter-density',{'scale':.84},{'scale':1},pivot=[x,y],reason='Graphically enlarge the node-and-filament diagram for closer native portrait inspection; this is not physical structure expansion.')
     s.mv('galaxy-tracers',{'scale':.84,'opacity':.4},{'scale':1,'opacity':1},pivot=[x,y],reason='Reveal and enlarge galaxy tracers with their density context during the node/filament explanation, preserving their spatial alignment.')
    nx,ny=x+rx*NODES[5][0],y+ry*NODES[5][1]
    s.action+=f'<circle cx="{nx}" cy="{ny}" r="55" fill="none" stroke="{GAS}" stroke-width="3"/>'
    s.overlay+=s.t(x,y-300,('Nút đông thiên hà · sợi nối vùng mật độ cao','Crowded nodes · elongated dense regions'),29,GAS)
    s.overlay+=s.t(x,y+(300 if p else 280),('Chấm sáng: thiên hà · vùng tím: mật độ','Bright dots: galaxies · violet: density'),29,MAT)
   if i==7:
    # Ordinary gas converges toward an existing curved matter filament.
    ax,ay=NODES[5];bx,by=NODES[6];bend=-.17
    for k in range(8):
     t=(k+.5)/8;xx=x+rx*(ax*(1-t)+bx*t);yy=y+ry*(ay*(1-t)+by*t+bend*math.sin(t*math.pi));offset=-65 if k%2 else 65
     s.g(ellipse(xx,yy+offset,17,9,GAS),'ordinary-gas-'+str(k));s.mv('ordinary-gas-'+str(k),{'x':0,'y':0,'opacity':.6},{'x':0,'y':-offset,'opacity':1},reason='Ordinary gas moves toward the actual displayed dark-matter filament axis, rather than crossing an unrelated empty void.')
    s.overlay+=s.t(x,y+(300 if p else 280),('Tím: vật chất tối · xanh: khí','Violet: dark matter · cyan: gas'),30)
   s.note(('Sơ đồ mật độ · không phải ảnh hay dữ liệu đo','Density sketch · not measured data' if p else 'Density diagram · not a photograph or measured data'))
 elif i in (3,4,5):
  if i==5:
   grid=''
   for k in range(-3,4):
    grid+=path(f'M{x-330} {y+k*70}H{x+330}M{x+k*100} {y-220}V{y+220}',stroke='#536078',sw=2)
   s.g(grid,'expansion-grid');s.mv('expansion-grid',{'scale':.85},{'scale':1.17},pivot=[x,y],reason='Coordinate reference separations grow while local matter collects; not a camera zoom.')
  for chunk in range(12):
   particles=''
   for k in range(30):
    a=rng.uniform(0,math.tau);rr=rng.uniform(55,345);xx=x+rr*math.cos(a);yy=y+rr*.7*math.sin(a);particles+=circle(xx,yy,rng.uniform(2.5,5.5),MAT if k%3 else GAS)
   s.g(particles,'matter-'+str(chunk));f=.97 if i==3 else .40 if i==4 else .58;s.mv('matter-'+str(chunk),{'scale':1},{'scale':f},pivot=[x,y],reason='Matter converges toward a local density peak; contrast is exaggerated and there is no universal cosmic center.')
  peak=''
  for k in range(120):
   xx=x+rng.gauss(0,40);yy=y+rng.gauss(0,30);peak+=circle(xx,yy,rng.uniform(2,6),MAT)
  s.g(peak,'overdensity');s.mv('overdensity',{'opacity':.25},{'opacity':.6 if i==3 else 1})
  s.overlay+=s.t(x,y+315,('Chênh lệch được phóng đại','Differences exaggerated') if i==3 else ('Vật chất đi về vùng đậm đặc','Matter moves toward the denser region') if i==4 else ('Lưới tọa độ giãn · vùng cục bộ gom','Grid expands · local matter gathers'),30,HOT)
  s.note(('Sơ đồ cục bộ · không phải tâm của vũ trụ','Local diagram · not the center of the universe'))
 elif i==6:
  # Distinct schematic spatial examples, not a mandatory timeline for every region.
  positions=[(x,y-225),(x,y),(x,y+225)] if p else [(520,y),(960,y),(1400,y)]
  for j,(xx,yy) in enumerate(positions):
   points=''
   for k in range(180):
    u=rng.uniform(-145,145);v=rng.uniform(-100,100);points+=circle(xx+u,yy+v,3.6,MAT)
   s.g(points,'compression-'+str(j));s.mv('compression-'+str(j),{'scaleX':1,'scaleY':1},{'scaleX':[1,1,.30][j],'scaleY':[.52,.12,.30][j]},pivot=[xx,yy],reason='Separate qualitative anisotropic compression examples: sheet projection, filament, and compact node, not a universal strict sequence.')
   s.overlay+=s.t(xx,yy+105 if p else yy+185,[('Mảng','Sheet'),('Sợi','Filament'),('Nút','Node')][j],30)
  s.note(('Các dạng cấu trúc · sơ đồ không theo tỷ lệ','Structure types · schematic, not to scale'))
 elif i==8:
  # Matter halo remains visible; gas contracts independently, star markers appear.
  for k in range(400):
   a=rng.uniform(0,math.tau);rr=abs(rng.gauss(0,160));s.action+=circle(x+rr*math.cos(a),y+rr*.75*math.sin(a),rng.uniform(2,6),'#55466f')
  gas=''
  for k in range(200):
   a=rng.uniform(0,math.tau);rr=rng.uniform(0,260);gas+=circle(x+rr*math.cos(a),y+rr*.7*math.sin(a),rng.uniform(3,6),GAS)
  s.g(gas,'cooling-gas');s.mv('cooling-gas',{'scale':1},{'scale':.38},pivot=[x,y],reason='Qualitative gas concentration inside a larger matter halo; no claim of a solved cooling rate.')
  stars=''.join(galaxy(x+rng.gauss(0,55),y+rng.gauss(0,30),rng.uniform(3,6),HOT) for k in range(70));s.g(stars,'formed-stars');s.mv('formed-stars',{'opacity':0},{'opacity':1},.15,.99)
  s.note(('Quầng rộng hơn vùng sao · sơ đồ','Halo extends beyond stars · diagram') if p else ('Quầng tối rộng hơn vùng sao · kích thước phóng đại','Matter halo extends beyond stars · sizes exaggerated'))
 elif i==11:
  # Top projection retains apparent closeness; depth view separates actual positions.
  s.action+=path(f'M{x-320} {y-175}H{x+320}',stroke='#536078',sw=3)
  s.action+=galaxy(x-20,y-205,16,HOT)+galaxy(x+20,y-195,13,GAS)
  s.overlay+=s.t(x,y-275,('Hướng nhìn gần nhau','Nearby sky directions'),30)
  z=y+140;s.action+=arrow(x-340,z,650,0,MUTED,3);s.action+=circle(x-330,z,12,INK)
  for j,(col,target) in enumerate([(HOT,150),(GAS,490)]):
   s.g(galaxy(x-310,z-25+j*50,18,col),'depth-galaxy'+str(j));s.mv('depth-galaxy'+str(j),{'x':0},{'x':target})
  s.overlay+=s.t(x,y+310,('Chiều sâu tách biệt','Different line-of-sight depths'),31)
  s.note(('Hình chiếu và chiều sâu đều là sơ đồ','Projection and depth are both schematic'))
 elif i==12:
  # Two spectral fingerprints, clearly a diagram, then a depth inference.
  for j,yy in enumerate([y-140,y+70]):
   s.action+=path(f'M{x-330} {yy}H{x+330}',stroke='#64718b',sw=4)
   for k,(off,col) in enumerate([(-200,GAS),(-110,MAT),(30,HOT)]):
    n=f'line-{j}-{k}';s.g(path(f'M{x+off} {yy-55}V{yy+55}',stroke=col,sw=12),n)
    if j:s.mv(n,{'x':0},{'x':.45*(off+330)},.01,.60,reason='Scale wavelengths about the left-hand wavelength-axis origin by the same factor 1+z; different lines do not receive an unphysical equal additive wavelength shift. This is a qualitative comparison, not a measured spectrum.')
  s.overlay+=s.t(x,y-240,('Vạch tham chiếu','Reference fingerprint'),30)
  s.overlay+=s.t(x,y+175,('Quan sát: dịch về bước sóng dài','Observed: longer wavelengths'),30,HOT)
  s.action+=arrow(x-300,y+270,600,0,MUTED,4)
  for j,target in enumerate([110,330,550]):
   s.g(galaxy(x-300,y+270+(j-1)*40,26,INK),'inferred-position-'+str(j));s.mv('inferred-position-'+str(j),{'x':0,'opacity':.15},{'x':target,'opacity':1},.20 if p and s.en else .35,.99,reason='As the spectral fingerprint shifts, a qualitative distance reconstruction separates galaxy positions; illustrative positions, not measured DESI coordinates.')
  s.note(('Dịch đỏ + mô hình → khoảng cách ước tính','Redshift + model → estimated distance'))
 elif i==16:
  for j,(xx,yy) in enumerate([(x-230,y-150),(x+230,y+130)]):
   cloud=''.join(galaxy(xx+rng.gauss(0,85),yy+rng.gauss(0,65),rng.uniform(2,5),HOT if j==0 else GAS) for k in range(90));s.g(cloud,'node-'+str(j));s.mv('node-'+str(j),{'x':0,'y':0},{'x':-70 if j==0 else 70,'y':-30 if j==0 else 30},reason='Remote group positions separate qualitatively; this does not classify every filament as a bound object.')
  center=''.join(galaxy(x+rng.gauss(0,100),y+rng.gauss(0,80),rng.uniform(3,6)) for k in range(130));s.g(center,'local-cluster');s.mv('local-cluster',{'scale':1},{'scale':.65},pivot=[x,y],reason='A compact local cluster is contrasted with remote groups; local infall does not bind the entire network.')
  s.note(('Cụm cục bộ ≠ mọi siêu cấu trúc liên kết','A local cluster ≠ every superstructure bound'))
 elif i==18:
  s.g(galaxy(x-170,y-30,85 if p else 110,HOT),'exaggerated-marker');s.mv('exaggerated-marker',{'scale':1},{'scale':.45},pivot=[x-170,y-30],reason='Reduce an illustrative marker size to expose graphical exaggeration; this is not a physical galaxy shrinking.')
  s.action+=galaxy(x+180,y-30,7,HOT)
  s.action+=arrow(x-70,y-30,160,0,GAS,7)
  s.overlay+=s.t(x,y-190,('Ký hiệu lớn → nhỏ','Large marker → small marker'),31)
  d,g=web(x,y+210,350 if p else 560,95);s.g(d,'scale-density');s.g(g,'scale-context');s.mv('scale-density',{'opacity':.25},{'opacity':1});s.mv('scale-context',{'opacity':.25},{'opacity':1})
  s.note(('Không phải tỷ lệ kích thước thật','Not the real size ratio'))
 return s
def make_plan(project,indices):
 summary=json.loads((project/'summary.json').read_text());timeline=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,i in enumerate(indices):
  start=timeline['cues'][local]['startMs'];end=timeline['cues'][local+1]['startMs'] if local+1<len(indices) else timeline['durationMs'];dur=end-start;divisions=[(0,1)]
  if local==0 and dur>3000:divisions=[(0,2400/dur),(2400/dur,1)]
  elif dur>10800:divisions=[(0,.5),(.5,1)]
  authored=[]
  for v,(ca,cb) in enumerate(divisions):
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'cosmic-web-{i:02d}-{v}'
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
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (2,6,8,11,12,13,18) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-original','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'wide' if i in (0,1,9,19) else 'insert','palette':'cosmic-matter','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#e2d9ff','intensity':.01,'reason':'Diagram lighting only, not physical night or matter emitting visible light; component colors are symbolic density encodings.'},'camera':{'view':'front','axis':'neutral','reason':'Native projected causal view; galaxy coordinates and model panels remain consistent, no decorative camera drift.'},'acting':{'intent':after,'eyeline':'Follow density concentration, galaxy tracers, line-of-sight depth or spectral fingerprints according to the sentence.','continuity':'Violet density, cyan gas or selected comparison, warm galaxies. All hand-placed coordinates and spectral distances are labeled schematic.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Move between spatial scale, physical mechanism, or evidence question; retain continuous state within a measured beat.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; one coherent causal explanation including the consequence.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' commissioned cosmic-web diagram','continuity':'Irregular branching density and galaxy tracers; no solid cables, fabricated observation or measured scale. Diagram time not physical day/night.','layers':['Original analytic dark field with sparse reference points','Original state-changing density, gas, galaxy, projection or spectrum geometry','Native fixed text with limits and no enclosing backgrounds']} for i in indices},'palettes':{'cosmic-matter':{'wall':BG,'floor':BG,'sky':BG,'trim':MAT,'meaning':'Violet matter-density encoding, cyan ordinary gas/selected evidence, warm luminous tracers; not the naked-eye appearance of dark matter.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Galaxies look scattered on the sky but have a structured three-dimensional distribution; a glowing illustration is not itself evidence.','mechanism':'Gravity amplifies initial overdensities within cosmic expansion, yielding sheets, filaments and nodes; redshift surveys estimate three-dimensional galaxy positions.','payoff':summary['retention']['resolution'],'limits':'All imagery is original qualitative diagram geometry, not observational data or a solved cosmological simulation. Density colors, galaxy size, time and spatial dimensions are exaggerated; redshift distance depends on a cosmological model.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':HOT,'listener_color':GAS},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(20)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/cosmic-web/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Picture revision must preserve narration'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
