#!/usr/bin/env python3
"""Authored magnetar documentary: NASA concepts, physical diagrams and measured speech."""
import sys,json,math,random,hashlib,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,poly,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
sp=importlib.util.spec_from_file_location('magnetar_author',ROOT/'scripts/trending/examples/magnetar-atoms/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/magnetar-atoms';MEDIA=json.loads((R/'media/manifest.json').read_text())
BG='#080f22';INK='#edf5ff';CYAN='#5edff1';GOLD='#ffca75';VIOLET='#c69aff';BLUE='#74b8ff';MUTED='#b2c2d9';PAPER='#e8eff5';DARK='#172c43'
SPACES=['cosmic-introduction','stellar-remnant','core-collapse','diameter-and-mass','magnetic-specialization','field-comparison','field-topology','guided-plasma','crust-coupling','stored-energy','surface-release','field-rearrangement','2004-arrival','energy-duration','ionosphere-arrival','2020-radio-event','multi-band-detection','origin-inference','observation-and-model','energy-resolution']
CHANGES=[('The emitting body is small in a wide cosmic scene','A restrained approach locates the compact magnetar'),('An emitting compact body is unexplained','The neutron-star identity is distinguished from a black hole'),('A massive stellar core is extended','The core contracts while the outer envelope expands'),('The compact remnant has no scale','A diameter bracket and separate mass label establish size and mass'),('Two compact remnants share a size','A stronger surrounding field distinguishes a magnetar'),('An ordinary neutron-star field is the baseline','The typical thousandfold comparison becomes explicit'),('External field topology is unresolved','Closed pole-to-pole guide curves appear around the star'),('A field path is empty','A charged-material highlight follows that same curve'),('A solid crust is initially unstrained','Surface displacement and connected field stress develop together'),('The field surrounds an emitting remnant','A localized release draws on the emphasized magnetic energy store'),('An artist concept shows the surface','A bounded close-up locates a potential release patch'),('A crustal boundary is stressed','A displacement is followed by rearrangement and outward radiation'),('A dated 2004 source is located','Radiation leaves the source toward distant receivers'),('A short burst has no energy context','A tenth-second interval is contrasted with accumulated solar energy'),('Radiation is still outside Earth','The pulse reaches the ionosphere while Earth remains fixed'),('A 2020 event awaits detection','A short radio envelope arrives at a schematic receiver'),('X-ray and radio paths are separate','Independent bands reach their corresponding receivers'),('One magnetar produces a radio event','The demonstrated link is separated from unresolved other origins'),('An artist close-up dominates','Modeled appearance is distinguished from detected signals'),('Compact size and magnetic energy seem contradictory','Core, field and outgoing radiation form the closing causal image')]
class Scene:
 def __init__(self,index,fmt,lang):
  self.i=index;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.lang=lang;self.en=lang=='en';self.cx=self.w*(.43 if self.p else .5);self.cy=835 if self.p else 480;self.rad=180 if self.p else 190
  self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.fg='';self.overlay='';self.used=[];self.motions=[]
  rng=random.Random(402)
  for k in range(105):
   x=rng.uniform(0,self.w);y=rng.uniform(0,self.h);self.bg+=circle(x,y,rng.choice([.8,1,1.5,2]),['#334868','#667998','#9aa8bc'][k%3])
 def t(self,x,y,text,size=34,col=INK,width=None):return label(x,y,text[self.en] if isinstance(text,tuple) else text,size,col,width or self.w*(.70 if self.p else .83))
 def g(self,body,n):self.action+=group(body,n)
 def mv(self,n,a,b,start=0,end=1,reason='The narrated physical state progresses without resetting.',origin='50% 50%'):
  self.motions.append({'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':origin,'ease':'none','reason':reason})
 def reveal(self,body,n,start=.2):self.g(body,n);self.mv(n,{'opacity':0},{'opacity':1},start,min(.96,start+.18))
 def note(self,text):
  y=1180 if self.p else 835;self.overlay+=rect(self.w*.07,y-45,self.w*(.76 if self.p else .86),94,BG,12)+self.t(self.cx,y,text,30,MUTED)
 def picture(self,name,zoom=False):
  original=name
  if self.p:name+='-portrait'
  self.used.append(name);w,h=self.w,self.h
  if self.p:self.bg+=f'<image href="{MEDIA[name]["file"]}" x="0" y="440" width="930" height="650" preserveAspectRatio="xMidYMid meet"/>'
  else:self.bg+=f'<image href="{MEDIA[name]["file"]}" x="0" y="135" width="{w}" height="650" preserveAspectRatio="xMidYMid slice"/>'
  name=original
  if not self.p:self.overlay+=rect(w*.08,735,w*.84,55,BG,8)
  self.overlay+=self.t(self.cx,1120 if self.p else 775,('Tranh mô phỏng · NASA/JPL-Caltech' if name in ('hero','detail') else 'Tranh mô phỏng · NASA GSFC/S. Wiessinger','Artist concept · NASA/JPL-Caltech' if name in ('hero','detail') else 'Artist concept · NASA GSFC/S. Wiessinger'),28,MUTED)
 def write(self,project,sid,before,after,narration):
  dest=project/'resources'/sid;dest.mkdir(parents=True,exist_ok=True);(project/'assets/documentary').mkdir(parents=True,exist_ok=True)
  for name in self.used:shutil.copyfile(R/'media'/(name+'.jpg'),project/MEDIA[name]['file'])
  self.overlay+=self.t(self.cx,330 if self.p else 92,A.HEAD[self.i][self.en],38 if self.p else 46)
  layers=[]
  for name,role,body in [('environment','background',self.bg),('physical-action','action',self.action),('depth','foreground',self.fg or rect(0,self.h*.96,self.w,self.h*.04,BG)),('annotations','overlay',self.overlay)]:
   f=dest/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{body}</svg>')
   a={'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original native scientific layout and causal geometry; NASA concept images explicitly credited and declared.'}
   used=[MEDIA[n] for n in self.used if MEDIA[n]['file'] in body]
   if used:a['raster_assets']=used
   layers.append(a)
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
def sphere(x,y,r,kind='neutron'):
 # Shaded model: blue-white compact body, not a photograph or measured surface map.
 name=f'sphere-{kind}-{int(x)}-{int(y)}-{int(r)}';c1,c2,c3=('#fffef4','#87cfee','#203c78') if kind=='neutron' else ('#fff0af','#ffbd51','#b84d20') if kind=='sun' else ('#9bd9e9','#2876ab','#0c234e')
 b=f'<defs><radialGradient id="{name}" cx="32%" cy="26%" r="76%"><stop stop-color="{c1}"/><stop offset=".52" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></radialGradient><clipPath id="clip-{name}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath></defs>'+circle(x,y,r*1.12,'#11243c')+circle(x,y,r,f'url(#{name})')
 rng=random.Random(28);tex=''
 if kind!='earth':
  for k in range(52):
   yy=y-r+rng.random()*2*r;xx=x-r+rng.random()*2*r
   tex+=path(f'M{xx} {yy}q{r*.13} {-r*.10} {r*.28} {r*.03}t{r*.22} {-r*.04}',stroke='#b4e4ef' if k%2 else '#5c88ac',sw=1.5 if r<150 else 2.5)
 else:
  tex+=path(f'M{x-r*.8} {y-r*.35}l{r*.3} {-r*.3} {r*.3} {r*.16} {-r*.05} {r*.28} {-r*.17} {r*.09} {.16*r} {.18*r} {-r*.2} {.22*r} {-r*.10} {r*.5} {-r*.21} {-r*.3} {.07*r} {-r*.4}Z','#58a993','#58a993',1)
  tex+=path(f'M{x+r*.14} {y-r*.43}l{r*.42} {.07*r} {.2*r} {.29*r} {-r*.31} {.12*r} {-r*.11} {.32*r} {-r*.24} {-r*.09} {-r*.05} {-r*.36}Z','#58a993','#58a993',1)
 b+=f'<g clip-path="url(#clip-{name})" opacity=".5">{tex}</g>'+ellipse(x-r*.25,y-r*.45,r*.35,r*.09,'#e8fbff')
 return b
def fields(x,y,r,col=CYAN,n=4):
 b=''
 for side in (-1,1):
  for k in range(n):
   reach=r*(1.7+k*.46)*side
   b+=path(f'M{x} {y-r*.9}C{x+reach} {y-r*1.8} {x+reach} {y+r*1.8} {x} {y+r*.9}',stroke=col,sw=2.5+k*.6)
 return b

def context_draw(i,fmt,lang,variant=0):
 s=Scene(i,fmt,lang);p=s.p;w,h=s.w,s.h;x,y,r=s.cx,s.cy,s.rad
 if i in (0,1,10,18):
  s.picture('detail' if i==1 else 'hero' if i in (0,18) else 'quake')
  if i==0:
   s.reveal(s.t(x,420 if p else 185,('SAO TỪ','MAGNETAR'),50,GOLD),'identity',.12)
   s.g(f'<ellipse cx="{w*(.44 if p else .65)}" cy="{925 if p else 640}" rx="100" ry="100" fill="none" stroke="{CYAN}" stroke-width="3"/>','locate');s.mv('locate',{'opacity':0},{'opacity':1},.32,.55)
  elif i==1:
   s.action+=rect(w*.1,360 if p else 140,w*.66,100,BG,12)
   s.reveal(s.t(x,420 if p else 190,('PHẦN LÕI CÒN LẠI','A STELLAR CORE REMAINS'),36,CYAN)+path(f'M{w*.18} {y-110}L{w*.38} {y+30}',stroke=CYAN,sw=4),'remnant',.2)
  elif i==10:s.reveal(s.t(x,420 if p else 190,('Ứng suất → giải phóng năng lượng','Stress → energy release'),34,GOLD)+path(f'M{w*.18} {y+165}L{w*(.28 if p else .54)} {y-20}',stroke=GOLD,sw=4),'surface-question',.25)
  else:
   s.reveal(rect(w*.08,930 if p else 570,w*.70,170,BG,15)+s.t(x,985 if p else 625,('Bề mặt: tranh mô phỏng','Surface: artist concept'),32)+s.t(x,1040 if p else 680,('Bức xạ: tín hiệu được ghi nhận','Radiation: detected signals'),32,CYAN),'evidence-distinction',.35)
  s.note(('Không phải ảnh chụp cận bề mặt','Not a close-up surface photograph'))
 elif i==2:
  s.g(sphere(x,y,r*1.35,'sun'),'collapsing-core');s.mv('collapsing-core',{'scale':1},{'scale':.40},.15,.75)
  shell=''
  for k in range(12):
   a=k*math.pi/6;xx=x+math.cos(a)*r*1.65;yy=y+math.sin(a)*r*1.65;shell+=ellipse(xx,yy,20,12,GOLD)
  s.g(shell,'outer-ejecta');s.mv('outer-ejecta',{'scale':.7,'opacity':.25},{'scale':1.35,'opacity':1},.1,.8)
  s.note(('Mô hình: lõi co lại · lớp ngoài bung ra','Model: core contracts · outer layers expand'))
 elif i==3:
  y-=80 if p else 60
  s.g(sphere(x,y,r),'dense-core')
  bracket=path(f'M{x-r} {y+r+65}h{r*2}m{-r*2} -16v32m{r*2} -32v32',stroke=CYAN,sw=5)
  s.reveal(bracket,'diameter',.12);s.overlay+=s.t(x,y+r+130,('ĐƯỜNG KÍNH ≈ 20 km','DIAMETER ≈ 20 km'),34,CYAN)
  mass_y=430 if p else 155
  s.overlay+=rect(x-(390 if p else 410),mass_y-40,780 if p else 820,66,BG,12)+s.t(x,mass_y,('KHỐI LƯỢNG > MẶT TRỜI','MASS > OUR SUN'),34,GOLD)
  s.note(('Kích thước và khối lượng là hai đại lượng khác nhau','Size and mass are different quantities'))
 elif i in (4,5):
  if p:centers=[(x,y-220),(x,y+120)];rr=90
  else:centers=[(w*.29,y),(w*.70,y)];rr=125
  for k,(xx,yy) in enumerate(centers):
   s.g(sphere(xx,yy,rr),f'body{k}');s.g(fields(xx,yy,rr,BLUE if k==0 else CYAN,2 if k==0 else 4),f'field{k}')
   if k:s.mv(f'field{k}',{'opacity':.18},{'opacity':1},.15,.75)
   s.overlay+=s.t(xx,yy+rr+65,('Sao neutron' if k==0 else 'Sao từ') if not s.en else ('Neutron star' if k==0 else 'Magnetar'),30,width=w*(.65 if p else .36))
  if i==5:s.reveal(s.t(x,450 if p else 220,'≈ 1,000×',60,GOLD),'comparison',.35)
  s.note(('So sánh từ trường điển hình · không phải tỷ lệ kích thước','Typical field comparison · not a size comparison'))
 elif i in (6,7,9,19):
  s.g(sphere(x,y,r*.72),'remnant');s.g(fields(x,y,r*.86,n=3),'magnetic-topology');s.mv('magnetic-topology',{'opacity':.25},{'opacity':1},.04,.3)
  if i==7:
   # Same cubic dipolar guide, highlighted in segments: no detached orbiting dots.
   xx=x;reach=r*.86*2.16;rr=r*.86;curve=f'M{xx} {y-rr*.9}C{xx+reach} {y-rr*1.8} {xx+reach} {y+rr*1.8} {xx} {y+rr*.9}'
   for k in range(7):
    t=k/6;u=1-t;px=u**3*xx+3*u*u*t*(xx+reach)+3*u*t*t*(xx+reach)+t**3*xx;py=u**3*(y-rr*.9)+3*u*u*t*(y-rr*1.8)+3*u*t*t*(y+rr*1.8)+t**3*(y+rr*.9)
    s.reveal(circle(px,py,12,GOLD),'guided-charge'+str(k),.07+k*.105)
   s.note(('Trajectoire minh họa · không đúng tỷ lệ','Illustrative path · not to scale') if s.en else ('Đường đi minh họa · không đúng tỷ lệ','Illustrative path · not to scale'))
  elif i==9:
   s.g(ellipse(x,y,r*1.8,r*1.6,'none')+path(f'M{x+r*.5} {y-r*.5}l{r*.9} {-r*.65}',stroke=GOLD,sw=8),'energy-release');s.mv('energy-release',{'opacity':0},{'opacity':1},.3,.65);s.note(('Năng lượng gắn với từ trường','Energy stored in the magnetic field'))
  elif i==19:
   s.g(circle(x,y,r*1.12,'none'),'signal-ring');s.mv('signal-ring',{'scale':.6,'opacity':0},{'scale':2,'opacity':.7},.3,.95)
   s.action=s.action.replace('<g class="signal-ring"','<g stroke="#c69aff" stroke-width="6" class="signal-ring"');s.note(('Lõi đặc → từ trường → tín hiệu','Dense core → magnetic field → signal'))
  else:s.note(('Đường sức là ký hiệu · không phải dây sáng','Field lines are symbols · not luminous wires'))
 elif i in (8,11):
  r=245 if p else 325;yy=y+20;xx=x-r*1.3;ww=r*2.6
  s.bg+=rect(w*.07,480 if p else 220,w*(.76 if p else .86),650 if p else 500,'#16283d',25)
  s.g(path(f'M{xx} {yy+35}Q{xx+ww*.25} {yy-30} {x-12} {yy}V{yy+110}Q{xx+ww*.25} {yy+70} {xx} {yy+145}Z','#a5d6df','#70b6c8',3),'left-crust');s.g(path(f'M{x+10} {yy}Q{x+ww*.25} {yy-20} {x+ww*.48} {yy+35}V{yy+145}Q{x+ww*.25} {yy+75} {x+10} {yy+110}Z','#b8e2e7','#70b6c8',3),'right-crust');s.mv('right-crust',{'y':0},{'y':-24},.2,.60)
  s.g(''.join(path(f'M{x-r*(.75+k*.12)} {yy+10}Q{x} {yy-r*(1.5+k*.25)} {x+r*(.75+k*.12)} {yy-10}',stroke=CYAN,sw=3+k) for k in range(3)),'stressed-field');s.mv('stressed-field',{'rotation':-5},{'rotation':7},.1,.58)
  s.overlay+=s.t(x,yy+215,('LÁT CẮT VỎ SAO · MÔ HÌNH','CRUST SECTION · MODEL'),30,MUTED)
  if i==11:
   s.g(path(f'M{x+5} {yy-20}q-35 -140 15 -270m-15 270q120 -120 220 -145',stroke=VIOLET,sw=13)+circle(x,yy,32,'#fff4cf'),'radiative-release');s.mv('radiative-release',{'opacity':0,'scale':.3},{'opacity':1,'scale':1},.58,.90)
   s.note(('Tia X · gamma / cơ chế kích hoạt còn được nghiên cứu','X-rays · gamma rays / trigger still studied'))
  else:
   s.reveal(path(f'M{xx} {yy-40}h80m-20-14 20 14-20 14M{x+ww*.48} {yy-40}h-80m20-14-20 14 20 14',stroke=GOLD,sw=6),'stress-arrows',.22);s.note(('Vỏ và từ trường tương tác · sơ đồ phóng đại','Coupled crust and field · enlarged schematic'))
 elif i==12:
  s.picture('quake');s.reveal(rect(w*.08,470 if p else 210,w*.68,105,BG,12)+s.t(x,535 if p else 278,'SGR 1806−20',44,GOLD),'dated-source',.18)
  s.g(path(f'M{w*.17} {y+220}H{w*.72}',stroke=VIOLET,sw=8),'outgoing-radiation');s.mv('outgoing-radiation',{'scaleX':.05,'opacity':.1},{'scaleX':1,'opacity':1},.35,.85,origin='0% 50%');s.note(('Ngày tín hiệu đến Trái Đất','Date the signal reached Earth'))
 elif i==13:
  sy=y-100 if p else y;bx=x-(0 if p else 300);sx=x+(0 if p else 330);sun_y=sy+(240 if p else 0);br=125 if p else 175
  s.g(sphere(bx,sy,br,'neutron'),'burst-source');s.g(sphere(sx,sun_y,90 if p else 165,'sun'),'sun-energy')
  # A single outward radiation front accompanies the short release, not repeated explosions.
  front=f'<circle cx="{bx}" cy="{sy}" r="{br*1.15}" fill="none" stroke="{VIOLET}" stroke-width="24"/>'
  if p:
   s.action+=f'<defs><clipPath id="burst-comparison-panel"><rect x="70" y="470" width="780" height="410"/></clipPath></defs><g clip-path="url(#burst-comparison-panel)">{group(front,"burst-front")}</g>'
   s.action+=path(f'M{w*.15} 885H{w*.71}',stroke='#344e6c',sw=3)
  else:s.g(front,'burst-front')
  s.mv('burst-front',{'scale':.8,'opacity':.95},{'scale':2.2,'opacity':.2},.02,.95)
  s.overlay+=s.t(bx,sy-190,'≈ 0.1 s',48,VIOLET)
  if p:s.overlay+=s.t(sx,sy+390,('> 100.000 năm Mặt Trời','> 100,000 solar years'),34,GOLD)
  else:s.reveal(s.t(sx,sy+250,('> 100.000 năm Mặt Trời','> 100,000 solar years'),34,GOLD),'solar-time',.32)
  s.note(('So sánh tổng năng lượng · ước tính NASA','Total energy comparison · NASA estimate'))
 elif i==14:
  ex=x+80 if p else w*.65;ey=y if p else y-15;rr=225 if p else 300
  # Broad symbolic radiation front approaches the fixed planet; no magnetic dragging.
  front_x=ex-rr-750;beam=poly([(front_x,ey-260),(front_x+180,ey-210),(front_x+260,ey),(front_x+180,ey+210),(front_x,ey+260)],'#875fc2')
  for k in range(3):beam+=path(f'M{front_x+35+k*30} {ey-180}Q{front_x+150+k*30} {ey} {front_x+35+k*30} {ey+180}',stroke=VIOLET,sw=11)
  s.g(beam,'incoming-wave');s.mv('incoming-wave',{'x':-50},{'x':520 if p else 560},.01,.90)
  s.used.append('earth');s.g(f'<defs><clipPath id="earth-disk"><circle cx="{ex}" cy="{ey}" r="{rr}"/></clipPath></defs><image href="{MEDIA["earth"]["file"]}" x="{ex-rr}" y="{ey-rr}" width="{rr*2}" height="{rr*2}" clip-path="url(#earth-disk)"/>','earth');s.overlay+=s.t(x,460 if p else 185,('NASA · Suomi NPP · ảnh ghép','NASA · Suomi NPP · composite'),28,MUTED);s.g(f'<circle cx="{ex}" cy="{ey}" r="{rr*1.10}" fill="none" stroke="{CYAN}" stroke-width="13"/>','ionosphere');s.mv('ionosphere',{'opacity':.3},{'opacity':1},.70,.95)
  s.note(('Tầng điện ly · hình và khoảng cách không đúng tỷ lệ','Ionosphere · not to scale' if p else 'Ionosphere · sizes and distance not to scale'))
 elif i==16 and p:
  # Native portrait: two independent receivers below one source, with visible
  # outward signal envelopes. No measured timing offset is asserted.
  sy=635;s.g(sphere(x,sy,145),'radio-source')
  for k,dx in enumerate([260,680]):
   dy=1020;col=VIOLET if k==0 else BLUE;tag='X-RAY' if k==0 else 'RADIO'
   startx=x+(-65 if k==0 else 65);starty=sy+130;endx=dx;endy=dy-92
   s.g(path(f'M{startx} {starty}L{endx} {endy}',stroke=col,sw=9),'band'+str(k));s.mv('band'+str(k),{'opacity':.10},{'opacity':.75},.02,.90)
   packet=''.join(path(f'M{startx-72} {starty+q*25}Q{startx} {starty+50+q*25} {startx+72} {starty+q*25}',stroke=col,sw=14) for q in range(3))
   s.g(packet,'signal-envelope'+str(k));s.mv('signal-envelope'+str(k),{'x':0,'y':0},{'x':endx-startx,'y':endy-starty},.02,.92)
   s.action+=rect(dx-145,dy-75,290,150,'#16304a',18,col,4)+s.t(dx,dy+14,tag,38,col,width=270)
   s.reveal(circle(dx+115,dy-49,15,col),'received'+str(k),.88)
  s.note(('Hai dải tín hiệu · thiết bị và khoảng cách vẽ sơ đồ','Two signal bands · receivers and distances schematic'))
 elif i in (15,16):
  sy=y-190 if p else y;sourcex=x if p else w*.23;s.g(sphere(sourcex,sy,120 if i==15 else 90),'radio-source')
  coords=[(x, y-20),(x,y+210)] if p else [(w*.72,y-140),(w*.72,y+150)]
  for k,(dx,dy) in enumerate(coords):
   if i==15 and k==0:continue
   col=VIOLET if k==0 else BLUE;tag='X-RAY' if k==0 else 'RADIO';s.action+=rect(dx-130,dy-65,260,130,'#16304a',18,col,3)+s.t(dx,dy+12,tag,32,col,width=240)
   s.g(path(f'M{sourcex+60} {sy}Q{dx-180} {dy-30} {dx-140} {dy}',stroke=col,sw=6),'band'+str(k));s.mv('band'+str(k),{'opacity':0},{'opacity':1},.02 if i==15 else .12+k*.22,.15 if i==15 else .35+k*.22)
   if i==15:
    packet=''.join(path(f'M{sourcex+60+q*24} {sy-100}Q{sourcex+150+q*24} {sy} {sourcex+60+q*24} {sy+100}',stroke=BLUE,sw=13) for q in range(3))
    s.g(packet,'radio-packet');s.mv('radio-packet',{'x':0,'y':0},{'x':dx-sourcex-230,'y':dy-sy},.02,.9)
   s.reveal(circle(dx+100,dy-40,10,col),'received'+str(k),.5+k*.15)
  s.note(('Thiết bị và tín hiệu được vẽ sơ đồ · không phải dữ liệu đo','Schematic receivers and signals · not measured traces'))
 elif i==17:
  if p:
   s.g(f'<circle cx="{x}" cy="{y-100}" r="120" fill="none" stroke="{BLUE}" stroke-width="14"/>','demonstrated-radio-front');s.mv('demonstrated-radio-front',{'scale':.95,'opacity':.95},{'scale':1.7,'opacity':.25},.01,.95,reason='One outward radio front illustrates the demonstrated production of a burst; it is not a signal from every unknown FRB source.')
  s.g(sphere(x,y-100,110),'proven-origin');s.reveal(s.t(x,y+90,('SAO TỪ CÓ THỂ TẠO FRB','MAGNETARS CAN PRODUCE FRBs'),32,CYAN),'can-link',.15)
  s.reveal(rect(w*.12,y+170,w*.62,120,'#1d2c42',15)+s.t(x,y+220,('Mọi FRB cùng nguồn gốc?','Every FRB from the same origin?'),30)+s.t(x,y+270,('CHƯA ĐƯỢC CHỨNG MINH','NOT ESTABLISHED'),28,GOLD),'open-question',.52)
  s.note(('Không suy ra nguồn của mọi FRB' if p else 'Một sự kiện xác lập khả năng, không xác lập mọi nguồn','Not every FRB origin is established' if p else 'One event establishes a possibility, not every origin'))
 else:raise ValueError(i)
 return s


# Original per-sentence recording and quantum-cloud staging for this commission.
for _i in (0,4,5,6,7,8,9,19):
 SPACES[_i]='recording-quantum-'+str(_i)
 CHANGES[_i]=('The relevant recording or atomic state is isolated',A.TEXT[_i][1])
def card(s,x,y,scale=1):
 b=rect(x-220,y-135,440,270,'#d7dce3',22,'#7d8ca1',4)+rect(x-219,y-93,438,64,'#242630')
 b+=rect(x-175,y+10,250,35,'#fff4d6',4)+path(f'M{x-160} {y+65}h230',stroke='#5b6474',sw=5)
 return b
def phone(s,x,y):
 return rect(x-115,y-210,230,420,'#697585',28)+rect(x-104,y-200,208,399,'#0c1420',24)+rect(x-91,y-159,182,302,'#25466a',8)+rect(x-31,y-188,62,10,'#8c9cad',5)+circle(x,y+174,12,'#8494ab')+s.t(x,y+10,('ẢNH','PHOTOS'),28,INK,170)
def cloud(x,y,r):
 return f'<defs><radialGradient id="cloudprob"><stop stop-color="#e5f9ff" stop-opacity=".9"/><stop offset=".4" stop-color="#72dcf1" stop-opacity=".7"/><stop offset=".78" stop-color="#279bd3" stop-opacity=".3"/><stop offset="1" stop-color="#279bd3" stop-opacity="0"/></radialGradient></defs>'+circle(x,y,r,'url(#cloudprob)')
def draw(i,fmt,lang,variant=0):
 if i not in (0,4,5,6,7,8,9,19):return context_draw(i,fmt,lang,variant)
 s=Scene(i,fmt,lang);x,y=s.cx,s.cy;p=s.p;w=s.w
 if i in (4,5,6,7,8,9):s.bg=rect(0,0,s.w,s.h,'#101a2c')
 if i==0:
  s.g(card(s,x-175 if p else x-210,y),'card');s.g(phone(s,x+200,y),'phone')
  s.mv('card',{'x':-20 if p else -65},{'x':0},0,.7);s.mv('phone',{'y':60},{'y':0},.05,.85)
  s.note(('Thí nghiệm tưởng tượng · không thể đưa thiết bị tới sao','A thought experiment · not a practical test'))
 elif i==4:
  s.action+=card(s,x,y-100)
  for k in range(7):
   xx=x-270+k*90;yy=y+205
   arrow=path(f'M{xx-32} {yy}h64m-18 -17l18 17 -18 17',stroke=CYAN,sw=9)
   s.g(arrow,'domain'+str(k));s.mv('domain'+str(k),{'rotation':180 if k%2 else 0},{'rotation':0},.1,.85)
  s.action+=path(f'M{x-160} {y-128}L{x-180} {y+140}M{x+140} {y-128}L{x+170} {y+140}',stroke=MUTED,sw=3)
  s.note(('Vùng từ hóa · phóng đại sơ đồ, không đúng tỷ lệ','Magnetized regions · enlarged schematic'))
 elif i==5:
  px=x-210 if not p else x-200;s.action+=phone(s,px,y)
  xx=x+180 if not p else x+160
  for k in range(4):
   yy=y-150+k*95;s.action+=rect(xx-105,yy-32,210,66,'#263c57',10,CYAN,3)
   for j in range(3):s.g(circle(xx-55+j*50,yy,9,BLUE),'charge'+str(k)+str(j));s.mv('charge'+str(k)+str(j),{'opacity':.35},{'opacity':1},.05,.9)
  s.overlay+=s.t(xx,y+300,('ĐIỆN TÍCH','CHARGE'),32,CYAN,300)
  s.note(('Ô nhớ flash phóng đại · không phải dải từ','Enlarged flash cells · not magnetic recording'))
 elif i in (6,7,8,9):
  rr=260 if p else 280
  s.g(cloud(x,y,rr),'probability-cloud');s.action+=circle(x,y,13,GOLD)
  if i in (6,7):
   s.mv('probability-cloud',{'scale':.72},{'scale':1},.04,.9)
   s.overlay+=s.t(x,y+rr+20,('Mây xác suất · không có quỹ đạo tròn','Probability cloud · no circular orbit'),30,CYAN)
  else:
   for k in range(5):
    xx=x+(k-2)*100;s.action+=path(f'M{xx} {y+330}V{y-330}m-12 18l12 -18 12 18',stroke='#426e91',sw=3)
   # Keep the nucleus fixed; compression across B dominates, no taffy stretch.
   s.mv('probability-cloud',{'scaleX':1,'scaleY':1} if i==8 else {'scaleX':.30,'scaleY':.80},{'scaleX':.30,'scaleY':.80},.05,.92)
   s.overlay+=s.t(x+310,y-300,'B',36,CYAN,100)
   # The fixed heading and epistemic note already identify the model; avoid redundant overlapping text.
  s.note(('Hạt nhân phóng đại · màu biểu diễn xác suất','Nucleus enlarged · color represents probability'))
 elif i==19:
  s.g(card(s,x-100,y-170),'recording');s.mv('recording',{'x':-50},{'x':0},.02,.45)
  s.g(cloud(x+120,y+185,150),'atomic-close');s.action+=circle(x+120,y+185,10,GOLD);s.mv('atomic-close',{'scaleX':1,'scaleY':1},{'scaleX':.3,'scaleY':.8},.3,.9)
  s.note(('Hai cơ chế khác nhau · không mô phỏng chuyến bay an toàn','Different effects · not a safe approach simulation'))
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
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'magnetar-{i:02d}-{v}'
   if ca or cb<1:
    for m in s.motions:
     a,b=m['start'],m['end'];af=m['from'].copy();bf=m['to'].copy()
     def at(t):
      f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
     m.update({'from':at(ca),'to':at(cb),'start':0,'end':1})
   graph=s.write(project,sid,before,after,summary['beats'][local]['narration'])
   # Hero/art push is restrained; analytical view stays stable to preserve labels.
   if i in (0,1,10,12,18):graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*.04},'to':{'cx':.5,'cy':.5,'zoom':1+cb*.04},'reason':'Approach the documented artist-concept subject without losing its credit or fixed scientific labels.'}
   elif i in (3,4,5,9,13,14,15) or (i in (16,17) and fmt=='tiktok'):graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.25 if i==4 else 1.18 if i in (3,5,9,13,16,17) else 1.12},'reason':'Move close enough to inspect the narrated diameter, emitted front or receiver; keep fixed scale and evidence notes readable.'}
   else:graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.015},'reason':'A slight approach keeps the evolving causal boundary legible; no measured geometry or new viewpoint is claimed.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,10,12,18) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'cosmic-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#c9e8ff','intensity':.01,'reason':'Self-emitting source models and NASA artwork retain their own directional highlights; diagrams use symbolic light.'},'camera':{'view':'front','axis':'neutral','reason':'Keep a clear native relation between source, changing field/crust and receiver.'},'acting':{'intent':after,'eyeline':'Follow the energy path from compact source through field or radiation to its receiver.','continuity':'One physical process progresses; NASA concepts remain explicitly labeled and symbolic curves never become literal wires.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Change of physical scale, event date or evidence question motivates this cut; the action does not restart.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' episode-specific native scientific setting','continuity':'Blue-white stellar remnant, cyan symbolic field, violet high-energy radiation, blue radio and golden energy accents remain stable.','layers':['Cosmic field, credited NASA artist concept or native analytical backdrop','Authored changing core/field/crust/radiation/receiver geometry','Fixed readable heading, epistemic limit and source credit']} for i in indices},'palettes':{'cosmic-evidence':{'wall':BG,'floor':'#16283d','sky':'#141329','trim':CYAN,'meaning':'Cosmic darkness and luminous blue-white sources; cyan field guides, violet X/gamma radiation, blue radio, gold energy. NASA pixels are unchanged.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Small physical size can coexist with huge magnetic energy; artwork is not a surface photograph.','mechanism':'A compact neutron-star remnant with a strong coupled field/crust can release stored magnetic energy as radiation.','payoff':summary['retention']['resolution'],'limits':'Representative scale and artist models, not measured surface maps, field-line photographs, universal FRB origins or a settled trigger mechanism. Historical flare energy is an estimate.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':CYAN,'listener_color':GOLD},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(20)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/magnetar-atoms/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Preserve initial narration during picture revisions'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
