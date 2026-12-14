#!/usr/bin/env python3
"""Original layered astronomical illustration and conditional thermal/detection models."""
import sys,json,math,shutil,importlib.util,random
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
sp=importlib.util.spec_from_file_location('rogue_author',ROOT/'scripts/trending/examples/rogue-planets/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/rogue-planets';BG='#090b17';INK='#f5f0eb';HOT='#f0ab77';GAS='#c2a0eb';MUTED='#c5c4d2'
SPACES=['unbound-world','birth-routes','distant-stars','rocky-thermal-reserve','hydrogen-opacity','surface-versus-interior','alignment-geometry','magnification-pulse','host-ambiguity','infrared-survey','conditional-water-model','finite-cooling']
CHANGES=[('A cloudy world drifts against distant stars without a nearby sun','The unlit drifting world poses the missing-sun retained-heat question'),('A small planet approaches a giant in a stellar system; a diffuse gas cloud sits apart','The encounter redirects the planet outward while the alternative cloud contracts'),('Distant stars remain around a dark foreground planet','Foreground drift reveals the lack of a close heating star without erasing the sky'),('A cold rocky shell surrounds a retained thermal reservoir','Outward energy transport exposes primordial heat and radioactive replenishment'),('A hypothetical rocky surface emits infrared into retained hydrogen','Outgoing radiation is absorbed and re-emitted in gas while some energy still escapes'),('A cold crust covers a warm interior','The atmosphere fades as a conditional feature, leaving interior and surface distinctly different'),('A distant star and near observer establish a line of sight','A dark foreground lens approaches alignment, not a physical stellar encounter'),('A background star sits at baseline brightness','A moving lens produces one magnification rise and return with a synthetic light curve'),('A background source is separate from the foreground planetary lens','A possible remote host remains uncertain beyond the constrained region'),('Ordinary visible-light field shows faint sources','An infrared detection reveals a young unresolved point at the same position'),('A thick hypothetical hydrogen layer surrounds a rocky model','A possible liquid layer appears only beneath the explicitly conditional model label'),('A finite thermal reserve emits energy through its environment','Outgoing energy reduces the reserve; no endless power source is implied')]
def line(x,y,xx,yy,c=INK,sw=3):return path(f'M{x} {y}L{xx} {yy}',stroke=c,sw=sw)
def arrow(x,y,dx,dy,c=HOT):
 z=math.hypot(dx,dy);u,v=dx/z,dy/z;xx,yy=x+dx,y+dy
 return path(f'M{x} {y}L{xx} {yy}M{xx-u*17-v*9} {yy-v*17+u*9}L{xx} {yy}L{xx-u*17+v*9} {yy-v*17-u*9}',stroke=c,sw=5)
def globe(x,y,r,seed=4,dim=False):
 """Original atmospheric ribbons, multiple turbulent scales, diffuse limb, spherical shading."""
 rng=random.Random(seed);uid=f'p{seed}-{int(x)}-{int(r)}';b=f'<defs><clipPath id="{uid}">{circle(x,y,r,"white")}</clipPath><radialGradient id="{uid}-base" cx="35%" cy="30%" r="80%"><stop stop-color="#ab8d89"/><stop offset=".48" stop-color="#74606b"/><stop offset=".82" stop-color="#302b43"/><stop offset="1" stop-color="#131521"/></radialGradient><radialGradient id="{uid}-shade" cx="35%" cy="28%" r="75%"><stop stop-color="#ffffff" stop-opacity=".08"/><stop offset=".6" stop-color="#090b17" stop-opacity=".10"/><stop offset="1" stop-color="#02030a" stop-opacity=".9"/></radialGradient></defs>'
 b+=circle(x,y,r,f'url(#{uid}-base)');bands=''
 for k in range(42):
  yy=y-r+k*r/20.5;coords=[]
  amp=r*(.015+.015*rng.random());phase=rng.random()*6;hh=r*(.014+.028*rng.random())
  for j in range(31):
   xx=x-r+j*r/15;v=yy+amp*math.sin(j*.35+phase)+amp*.6*math.sin(j*.94+k*.5);coords.append((xx,v))
  d='M'+'L'.join(f'{a:.1f} {bb:.1f}' for a,bb in coords)+'L'+'L'.join(f'{a:.1f} {bb+hh:.1f}' for a,bb in reversed(coords))+'Z'
  col=['#c5ad98','#ad8b82','#513647','#847688','#d0b5a1','#654655'][k%6];bands+=f'<path d="{d}" fill="{col}" opacity="{.2+rng.random()*.26:.2f}"/>'
 # Subordinate turbulent curls rather than a plain striped ball.
 for k in range(35):
  xx=x+rng.uniform(-.9,.9)*r;yy=y+rng.uniform(-.9,.9)*r;rr=r*rng.uniform(.02,.075)
  bands+=path(f'M{xx-rr} {yy}q{rr} {-rr} {rr*2} 0t{rr*2} 0',stroke='#d6b59c55',sw=max(1,r*.006))
 b+=f'<g clip-path="url(#{uid})">{bands}</g>'+circle(x,y,r,f'url(#{uid}-shade)')+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#b8a2c2" stroke-width="2" stroke-opacity=".35"/>'
 if dim:b+=circle(x,y,r,'#080a1588')
 return b
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.en=lang=='en';self.cx=self.w*(.43 if self.p else .5);self.cy=800 if self.p else 470;self.action='';self.overlay='';self.fg='';self.motions=[];self.bg=rect(0,0,self.w,self.h,BG)
  rng=random.Random(421)
  for k in range(190):
   xx=rng.uniform(30,self.w-30);yy=rng.uniform(130,self.h-120);rr=rng.choice([.7,1,1.2,1.8]);self.bg+=circle(xx,yy,rr,['#b6b9cf55','#e4d4c977','#e6e5edaa'][k%3])
  # Foreground brighter stellar points supply true depth without a caption stripe.
  self.fg=circle(self.w*.14,self.h*.30,2.3,'#f1e4dcaa')+line(self.w*.14-6,self.h*.30,self.w*.14+6,self.h*.30,'#f1e4dc55',1)+circle(self.w*.83,self.h*.64,2,'#dac5e977')
 def t(self,x,y,t,size=32,col=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,col,width or self.w*(.66 if self.p else .80))
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.02,end=.98,reason='The narrated planet, energy packet or magnification changes state in the scientific model.'):
  self.motions.append({'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':reason})
 def note(self,t):self.overlay+=self.t(self.cx,1185 if self.p else 825,t,30,MUTED)
 def write(self,project,sid,before,after,narration):
  dest=project/'resources'/sid;dest.mkdir(parents=True,exist_ok=True);self.overlay+=self.t(self.cx,350 if self.p else 92,A.HEAD[self.i],36 if self.p else 43)
  layers=[]
  for n,role,b in [('distant-field','background',self.bg),('world-and-process','action',self.action),('near-field','foreground',self.fg),('annotations','overlay',self.overlay)]:
   f=dest/(n+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}"><style>text{{paint-order:stroke fill;stroke:#090b17;stroke-width:1.5px;stroke-linejoin:round}}</style>{b}</svg>');layers.append({'id':n,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original astronomical artwork and physical diagrams after viewed ESO2120 artwork/survey, NASA Earth Interior Graphic, lunar terrain analog PIA00405 and Mroz2020 light-curve figure. No external pixels reused. Enhanced artist-view brightness; hypothetical interiors, time and thickness not to scale.'})
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
def rocky_world(x,y,r):
 """Hypothetical rocky exterior after viewed NASA lunar terrain analog, not observed rogue geography."""
 rng=random.Random(894);uid='rock-surface';b=f'<defs><clipPath id="{uid}">{circle(x,y,r,"white")}</clipPath><radialGradient id="rock-light" cx="30%" cy="25%" r="83%"><stop stop-color="#ffffff" stop-opacity=".08"/><stop offset=".45" stop-color="#0a0b14" stop-opacity=".12"/><stop offset="1" stop-color="#05060d" stop-opacity=".95"/></radialGradient></defs>'+circle(x,y,r,'#7b7677');terrain=''
 for k in range(75):
  xx=x+rng.uniform(-1,1)*r;yy=y+rng.uniform(-1,1)*r;rx=r*rng.uniform(.06,.23);ry=rx*rng.uniform(.45,1.0);pts=[]
  for j in range(10):
   a=j*math.tau/10;f=rng.uniform(.7,1.2);pts.append((xx+math.cos(a)*rx*f,yy+math.sin(a)*ry*f))
  d='M'+'L'.join(f'{a:.1f} {bb:.1f}' for a,bb in pts)+'Z';terrain+=f'<path d="{d}" fill="{["#59565f55","#a4a09633","#46465366","#b7ac9b22"][k%4]}"/>'
 for k in range(48):
  xx=x+rng.uniform(-.97,.97)*r;yy=y+rng.uniform(-.97,.97)*r;rr=r*rng.uniform(.012,.055);squash=max(.35,math.sqrt(max(0,1-((xx-x)/r)**2)))
  terrain+=ellipse(xx,yy,rr*squash,rr,'#393b4666')+f'<ellipse cx="{xx}" cy="{yy-rr*.1}" rx="{rr*squash}" ry="{rr}" fill="none" stroke="#bbb0a355" stroke-width="1.4"/>'
 return b+f'<g clip-path="url(#{uid})">{terrain}</g>'+circle(x,y,r,'url(#rock-light)')+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#8c8593" stroke-width="2"/>'

def core(s,x,y,r,water=False):
 # Exposed hemispherical section, cool solid crust outside, no lava surface claim.
 s.action+=rocky_world(x,y,r)
 uid=f'section-{s.i}';s.action+=f'<defs><clipPath id="{uid}"><path d="M{x} {y-r}A{r} {r} 0 0 1 {x} {y+r}Z"/></clipPath><radialGradient id="thermal"><stop stop-color="#fbd697"/><stop offset=".42" stop-color="#da8657"/><stop offset=".8" stop-color="#794957"/><stop offset="1" stop-color="#4b4352"/></radialGradient></defs>'
 section=circle(x,y,r-8,'#5e5867')+circle(x,y,r*.88,'url(#thermal)')+circle(x,y,r*.54,'#ca7857')+circle(x,y,r*.29,'#f0c48a')
 for k in range(9):
  yy=y-r*.68+k*r*.17;section+=path(f'M{x+25} {yy}Q{x+r*.45} {yy-25} {x+r*.8} {yy+12}',stroke='#f3ad7a44',sw=4)
 if water:section+=f'<circle cx="{x}" cy="{y}" r="{r*.91}" fill="none" stroke="#85c9ed" stroke-width="10"/>'
 s.action+=f'<g clip-path="url(#{uid})">{section}</g>'+line(x,y-r,x,y+r,'#b8a7ad',2)
 return r

def draw(i,fmt,lang,v=0):
 s=Scene(i,fmt,lang);x=s.cx;y=s.cy;r=245 if s.p else 255
 if i in (0,2):
  s.g(globe(x-20,y,r+25,dim=i==2),'wanderer');s.mv('wanderer',{'x':-35,'y':-10},{'x':35,'y':20})
  if i==0:
   pass # Retained heat is revealed later in a labeled cutaway, never as a glowing surface patch.
  s.note(('Minh họa · tăng sáng để thấy vật thể','Artist view · brightness enhanced'))
 elif i==1:
  if s.p:ax,ay=x,620;bx,by=x,970;rad=125
  else:ax,ay=x-405,y;bx,by=x+430,y;rad=145
  s.action+=circle(ax-120,ay,40,'#efc98f')+f'<ellipse cx="{ax-120}" cy="{ay}" rx="205" ry="95" fill="none" stroke="#66637a" stroke-width="2" stroke-dasharray="6 8"/>'+globe(ax+60,ay+20,rad*.43,8)
  s.g(globe(ax-15,ay+90,24,7),'ejected');s.mv('ejected',{'x':-100,'y':40},{'x':-5,'y':0},0,.35);s.mv('ejected',{'x':-5,'y':0},{'x':210,'y':-160},.35,1)
  s.action+=path(f'M{ax-115} {ay+130}Q{ax+25} {ay+120} {ax+195} {ay-75}',stroke='#c5a4eb88',sw=3)
  cloud=''
  for k in range(15):cloud+=ellipse(bx+math.cos(k*2.4)*70,by+math.sin(k*2.4)*45,65,38,'#af9dc522')
  s.g(cloud,'collapse');s.mv('collapse',{'scale':1.65,'opacity':.8},{'scale':.24,'opacity':.25})
  s.g(globe(bx,by,45,22),'newborn');s.mv('newborn',{'opacity':.05,'scale':.35},{'opacity':1,'scale':1},.32,.96)
  s.overlay+=s.t(ax,ay+210,('Bị hất khỏi hệ','Ejected from a system'),30,width=400)+s.t(bx,by+140,('Đám mây co lại','Cloud contraction'),30,width=390)
  s.note(('Hai khả năng hình thành · sơ đồ','Two formation routes · schematic'))
 elif i in (3,5,10,11):
  core(s,x,y,r,water=i==10)
  if i in (5,10):
   s.g(f'<circle cx="{x}" cy="{y}" r="{r+35}" fill="none" stroke="{GAS}" stroke-width="20" opacity=".45"/>','atmosphere');s.mv('atmosphere',{'opacity':1 if i==10 else .7},{'opacity':1 if i==10 else 0})
  if i==3:
   s.g(circle(x+80,y-30,30,HOT)+circle(x+125,y+65,17,'#ffd6a2'),'radioactivity');s.mv('radioactivity',{'scale':.55,'opacity':.3},{'scale':1.2,'opacity':1})
  if i==11:
   s.g(circle(x+25,y,90,'#f6ce90aa'),'reserve');s.mv('reserve',{'scale':1,'opacity':1},{'scale':.45,'opacity':.4})
  for j in range(3):
   ang=-.75+j*.72
   # Phone-scale heat transport must cross the crust visibly; tiny near-static
   # arrows failed the actual native portrait export. Exaggerated energy symbols,
   # never a moving physical crust or a measured cooling speed.
   phone_heat=i==3 and (s.p or s.en)
   xx=x+math.cos(ang)*r*(.28 if phone_heat else .63);yy=y+math.sin(ang)*r*(.28 if phone_heat else .63)
   length=105 if phone_heat else 55;travel=260 if phone_heat else 90
   symbol=arrow(xx,yy,math.cos(ang)*length,math.sin(ang)*length)
   if phone_heat:symbol=symbol.replace('stroke-width="5"','stroke-width="13"')+circle(xx,yy,22,'#f6cf98')
   s.g(symbol,'energy'+str(j));s.mv('energy'+str(j),{'x':0,'y':0,'opacity':.95},{'x':math.cos(ang)*travel,'y':math.sin(ang)*travel,'opacity':.55})
  if i==10:
   s.overlay+=s.t(x,y-r-75,('MÔ HÌNH CÓ ĐIỀU KIỆN','CONDITIONAL MODEL'),30,GAS)+s.t(x,y+r+(90 if s.p else 55),('Nước lỏng có thể tồn tại?','Could liquid water persist?'),31,'#9ed8f5')
   s.note(('Chưa quan sát được đại dương hay sự sống','No observed ocean or evidence of life'))
  else:
   s.overlay+=s.t(x,y-r-60,('Mặt cắt hành tinh đá giả định','Hypothetical rocky-planet section'),30,MUTED)
   s.note(('Nhiệt bên trong ≠ nhiệt độ bề mặt','Internal heat ≠ surface temperature') if i==5 else ('Nhiệt từ lúc hình thành + phân rã phóng xạ','Formation heat + radioactive decay') if i==3 else ('Kho nhiệt hữu hạn · thời gian nén','Finite thermal reserve · time compressed'))
 elif i==4:
  # Local curved surface section, transparent gas, both escape and re-emission.
  ground=y+180;left=x-320;right=x+320
  s.action+=path(f'M{left} {ground+90}V{ground}Q{x} {ground-85} {right} {ground}V{ground+90}Z',c='#6c4b4d',stroke='#b78470',sw=4)
  s.action+=path(f'M{left} {ground-320}Q{x} {ground-390} {right} {ground-320}',stroke=GAS,sw=2)
  for k in range(11):
   xx=left+35+(k%4)*175;yy=ground-60-(k//4)*95;s.action+=circle(xx,yy,8,GAS)+circle(xx+18,yy+5,8,GAS)+line(xx,yy,xx+18,yy+5,GAS,3)
  for j in range(3):
   xx=x-200+j*185;d=f'M{xx} {ground-40}q-25 -20 0 -40t0 -40t0 -40';s.g(path(d,stroke=HOT,sw=6),'ir'+str(j));s.mv('ir'+str(j),{'y':0},{'y':-175 if j!=1 else -85},0,.7)
   if j!=1:
    s.mv('ir'+str(j),{'y':-175,'opacity':1},{'y':-260,'opacity':.1},.7,1)
  s.g(arrow(x+20,ground-180,-60,85,HOT),'reemitted');s.mv('reemitted',{'opacity':0,'y':0},{'opacity':1,'y':55},.45,.95)
  s.overlay+=s.t(x,440 if s.p else 190,('NẾU giữ được hiđrô đủ dày','IF thick hydrogen is retained'),31,GAS)+s.t(x,1130 if s.p else 780,('Chậm mất nhiệt · không tạo nhiệt','Slower heat loss · no heat creation'),29,HOT)
  s.note(('Hồng ngoại hấp thụ và phát lại · sơ đồ','Infrared absorbed and re-emitted · schematic'))
 elif i in (6,8):
  # Native portrait rotates depth layout, not a crop of the wide picture.
  if s.p:pts=[(x,520),(x,815),(x,1060)]
  else:pts=[(x-570,y),(x,y),(x+570,y)]
  (sx,sy),(px,py),(ox,oy)=pts
  s.action+=line(sx,sy,ox,oy,'#b8b0c466',3)+circle(sx,sy,30,'#f3ddbb')+circle(sx,sy,43,'#e7d9bf22')
  s.action+=f'<ellipse cx="{ox}" cy="{oy}" rx="{48 if s.p else 13}" ry="{13 if s.p else 48}" fill="none" stroke="#c8c9d5" stroke-width="5"/>'
  s.g(globe(px,py,45,3,True),'lens')
  if i==6:s.mv('lens',{'x':120 if s.p else 0,'y':0 if s.p else 120},{'x':-35 if s.p else 0,'y':0 if s.p else -35})
  if s.p:
   s.overlay+=s.t(x,450,('Sao nền ở xa','Distant background star'),30)+s.t(x-100,850,('Hành tinh gần hơn','Nearer planet'),30,width=310)+s.t(x,1130,('Người quan sát','Observer'),30)
  else:s.overlay+=s.t(sx,sy+110,('Sao nền ở xa','Distant source'),29,width=350)+s.t(px,py+175,('Hành tinh gần hơn','Nearer planet'),29,width=350)+s.t(ox,oy+110,('Người quan sát','Observer'),29,width=350)
  if i in (6,8):
   # Two exaggerated light paths converge at the observer; the lens is nearer
   # than the source, never shown orbiting or physically touching that star.
   if s.p:
    rays=path(f'M{sx} {sy}Q{px-100} {py-100} {px-80} {py}Q{px-65} {py+100} {ox} {oy}',stroke='#f2dfc5',sw=4)+path(f'M{sx} {sy}Q{px+100} {py-100} {px+80} {py}Q{px+65} {py+100} {ox} {oy}',stroke='#f2dfc5',sw=4)
   else:
    rays=path(f'M{sx} {sy}Q{px-170} {py-120} {px} {py-100}Q{px+200} {py-80} {ox} {oy}',stroke='#f2dfc5',sw=4)+path(f'M{sx} {sy}Q{px-170} {py+120} {px} {py+100}Q{px+200} {py+80} {ox} {oy}',stroke='#f2dfc5',sw=4)
   s.g(rays,'deflected-rays');s.mv('deflected-rays',{'opacity':.3},{'opacity':.9},.02,.95)
   # Distributed light packets visibly progress from distant source to near observer.
   for side in [-1,1]:
    if s.p:controls=[((sx,sy),(px+side*100,py-100),(px+side*80,py)),((px+side*80,py),(px+side*65,py+100),(ox,oy))]
    else:controls=[((sx,sy),(px-170,py+side*120),(px,py+side*100)),((px,py+side*100),(px+200,py+side*80),(ox,oy))]
    points=[]
    for aa,bb,cc in controls:
     for j in range(4):
      f=j/4;points.append(((1-f)**2*aa[0]+2*(1-f)*f*bb[0]+f*f*cc[0],(1-f)**2*aa[1]+2*(1-f)*f*bb[1]+f*f*cc[1]))
    points.append((ox,oy))
    for j,((aa,ab),(ba,bb)) in enumerate(zip(points,points[1:])):
     name=f'light-packet-{side}-{j}';s.g(circle(aa,ab,16,'#f7e7c7'),name);s.mv(name,{'x':0,'y':0},{'x':ba-aa,'y':bb-ab},.01,.99,reason='Schematic light transport moves along the deflected route toward the near observer; not measured photons.')
  if i==8:
   bound=180 if s.p else 225
   s.g(f'<circle cx="{px}" cy="{py}" r="{bound}" fill="#bd9acb22" stroke="#bca3ce" stroke-width="3" stroke-dasharray="8 10"/>','searched-region');s.mv('searched-region',{'scale':.2,'opacity':.25},{'scale':1,'opacity':.85},.01,.99,reason='A finite schematic search footprint grows around the fixed foreground lens; a possible remote host remains beyond it.')
   hx=x+215;hy=y-100 if s.p else y-220;s.g(circle(hx,hy,22,'#d8b580')+s.t(hx,hy-45,'?',45,HOT),'possible-host');s.mv('possible-host',{'opacity':0},{'opacity':1},.2,.9)
   if not s.p:s.overlay+=s.t(x,740,('Sao chủ xa? Chưa chắc loại trừ','Distant host? Not always excluded'),30,HOT)
  s.note(('Khoảng cách và độ lệch phóng đại','Distances and deflection exaggerated') if i==6 else ('Vùng kiểm tra hữu hạn · sơ đồ','Finite search region · schematic'))
 elif i==7:
  gy=y+230;gw=580 if s.p else 1000;gx=x-gw/2;peak=x;baseline=gy
  s.action+=line(gx,gy,gx+gw,gy,'#a8a4b4',3)+line(gx,gy,gx,gy-240,'#a8a4b4',3)
  coords=[(gx+gw*j/100,baseline-180*math.exp(-((j-50)/15)**2)) for j in range(101)]
  d='M'+'L'.join(f'{a} {b}' for a,b in coords);s.action+=path(d,stroke=HOT,sw=6)
  s.g(circle(gx,baseline,10,'#fff3db'),'cursor');
  for j in range(10):
   ax,ay=coords[j*10];bx,by=coords[(j+1)*10];s.mv('cursor',{'x':ax-gx,'y':ay-baseline},{'x':bx-gx,'y':by-baseline},j/10,(j+1)/10)
  sy=y-160;s.g(circle(x,sy,25,'#f9e8cf')+circle(x,sy,58,'#ffe3b52b'),'source-light');s.mv('source-light',{'scale':.65},{'scale':1.45},0,.5);s.mv('source-light',{'scale':1.45},{'scale':.65},.5,1)
  s.g(globe(x-180,sy,30,3,True),'crossing-lens');s.mv('crossing-lens',{'x':0},{'x':360})
  s.overlay+=s.t(x,gy+65,('Thời gian →','Time →'),30)+s.t(x,gy-280,('Độ sáng sao nền','Background-star brightness'),29)
  s.note(('Đường cong minh họa · không phải dữ liệu đo','Illustrative curve · not measured data'))
 elif i==9:
  # Two windows are empty fields, no label backing boxes. Same point coordinates.
  if s.p:views=[(x,600),(x,970)];rr=140
  else:views=[(x-400,y),(x+400,y)];rr=190
  for v0,(xx,yy) in enumerate(views):
   for k in range(23):
    a=k*2.399;dist=rr*math.sqrt((k+.5)/23);s.action+=circle(xx+dist*math.cos(a),yy+dist*math.sin(a),2.4,'#c9c2d799')
   s.overlay+=s.t(xx,yy-rr-50,('Ánh sáng nhìn thấy','Visible light') if v0==0 else ('Hồng ngoại · giả màu','Infrared · false color'),29,width=450)
  xx,yy=views[1];radius=160 if s.p else 145
  spot=f'<defs><radialGradient id="point-spread"><stop stop-color="#ffd2f0"/><stop offset=".25" stop-color="#be80bf" stop-opacity=".9"/><stop offset=".55" stop-color="#a663ae" stop-opacity=".75"/><stop offset="1" stop-color="#a663ae" stop-opacity="0"/></radialGradient></defs>'+circle(xx+25,yy+25,radius,'url(#point-spread)')+circle(xx+25,yy+25,8,'#ffe1fa')
  s.g(spot,'ir-detection');s.mv('ir-detection',{'opacity':.35,'scale':.6},{'opacity':1,'scale':1.45},.01,.99,reason='Enlarge the explicitly labeled unresolved image to inspect whether surface features emerge; only a smooth point-spread profile appears. This is image magnification, not physical planetary growth.')
  s.overlay+=s.t(xx,1130 if s.p else yy+190,('Điểm phóng đại · sơ đồ','Enlarged point · model' if s.p else 'Magnified point · schematic'),30,width=460)
  s.g(path(f'M{xx-15} {yy+25}H{xx+8}M{xx+42} {yy+25}H{xx+65}M{xx+25} {yy-15}V{yy+8}M{xx+25} {yy+42}V{yy+65}',stroke=GAS,sw=3),'locator');s.mv('locator',{'opacity':0},{'opacity':1},.4,.95)
  s.note(('Hồng ngoại từ vật thể trẻ · chưa phân giải','Young-object infrared · unresolved'))
 return s

def make_plan(project,indices):
 summary=json.loads((project/'summary.json').read_text());timeline=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,i in enumerate(indices):
  start=timeline['cues'][local]['startMs'];end=timeline['cues'][local+1]['startMs'] if local+1<len(indices) else timeline['durationMs'];dur=end-start
  divisions=[(0,1)]
  if local==0 and dur>3000:divisions=[(0,2400/dur),(2400/dur,1)]
  elif dur>10800:divisions=[(0,.5),(.5,1)]
  authored=[]
  for v,(ca,cb) in enumerate(divisions):
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'rogue-planets-{i:02d}-{v}'
   if ca or cb<1:
    grouped={}
    for m in s.motions:grouped.setdefault(m['target'],[]).append(m)
    clipped=[]
    for target,seq in grouped.items():
     active=[m for m in seq if m['end']>ca and m['start']<cb]
     if not active:
      prior=[m for m in seq if m['end']<=ca];base=(prior[-1] if prior else seq[0]).copy();state=base['to'] if prior else base['from'];base.update({'from':state.copy(),'to':state.copy(),'start':0,'end':1});clipped.append(base);continue
     for m in active:
      a,b=m['start'],m['end'];af=m['from'];bf=m['to']
      def at(t):
       f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
      lo=max(a,ca);hi=min(b,cb);clipped.append({**m,'from':at(lo),'to':at(hi),'start':(lo-ca)/(cb-ca),'end':(hi-ca)/(cb-ca)})
    s.motions=clipped
   graph=s.write(project,sid,before,after,summary['beats'][local]['narration'])
   graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.015},'reason':'Keep energy direction, foreground lens and distant source visible.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,4,10) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'rogue-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#eef2ff','intensity':.01,'reason':'Enhanced dim diffuse artist illumination for unknown exteriors; warm thermal and lavender H2 colors in explicit models are symbolic.'},'camera':{'view':'front','axis':'neutral','reason':'Separate source, lens, interior and surface; keep the mechanism legible in each native aspect.'},'acting':{'intent':after,'eyeline':'Follow outgoing energy or moving foreground lens.','continuity':'Continuous outgoing energy and source-lens depth preserve scientific relations; symbols are not measured objects.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Change between artist exterior, thermal section and observational evidence motivates the cut.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' researched astronomical illustration','continuity':'Dim mauve/brown exterior, warm internal heat, lavender hypothetical H2, white light and unresolved detection points.','layers':['Distant stellar field','Original atmosphere, internal section, light and thermal paths','Nearer stellar points and fixed text-only limits']} for i in indices},'palettes':{'rogue-evidence':{'wall':BG,'floor':BG,'sky':BG,'trim':GAS,'meaning':'Dim astronomical exterior, amber internal energy, lavender conditional H2, off-white light. No false nearby sun.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'A world without stellar heating may retain internal heat.','mechanism':'Finite internal heat and conditional hydrogen opacity slow heat loss; microlensing and infrared reveal dark objects.','payoff':summary['retention']['resolution'],'limits':'Unknown exterior illumination enhanced. Hypothetical rocky layers and H2 thickness not to scale; no measured ocean/life, no universal atmosphere; wide hosts may remain undetected.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':GAS,'listener_color':HOT},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(12)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/rogue-planets/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Preserve initial narration during picture revisions'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
