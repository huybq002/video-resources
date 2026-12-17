"""Original native kilonova direction: material macro, researched space art, causal nuclei."""
import sys,json,math,random,shutil,importlib.util,io
from pathlib import Path
from PIL import Image,ImageOps
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
spec=importlib.util.spec_from_file_location('author',ROOT/'scripts/trending/examples/kilonova/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/kilonova';INK='#fff4dd';N='#55d6c2';P='#fa8c88';GOLD='#e6b34d';BG='#0a1021'
SPACES=['material-gold','massive-star-core','merger-space','capture-plasma','beta-nucleus','radioactive-ejecta','observatory-evidence','interstellar-recycling','atomic-material-return']
CHANGES=[('A gold annulus reflects a narrow studio source beside plated contacts','Material inspection links a familiar ring to gold plated connector contacts'),('A massive star has fusion layers around an iron-group core','The iron-group endpoint is distinguished from the separate neutron-capture route'),('Two compact remnants orbit in space','An orbit contracts and neutron-rich material escapes in a researched artist view'),('A seed nucleus and an incoming free neutron are separate','A neutron joins the nucleus while the proton number remains unchanged'),('A neutron-rich seed has fixed baryon count','One neutron changes to a proton and electron plus antineutrino leave; baryon count remains fixed'),('Newly synthesized unstable nuclei lie in expanding ejecta','Expansion dilutes the free neutrons while decay heats the glowing kilonova, separate from the jet'),('A telescope spectrum records an unresolved transient','The evidence establishes heavy-element production and strontium identification, not a resolved gold inventory'),('Ejecta and an interstellar cloud begin separate','Expelled material mixes with a cloud that can supply a later generation of stars and planets'),('Familiar metal objects return after the nuclear explanation','Gold atoms connect the everyday material with cosmic production without assigning every atom to one event')]
def line(x,y,xx,yy,c=INK,sw=4):return path(f'M{x} {y}L{xx} {yy}',stroke=c,sw=sw)
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.en=lang=='en';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.x=self.w*(.44 if self.p else .5);self.y=800 if self.p else 475;self.action='';self.overlay='';self.rasters=[];self.motions=[];self.bg=rect(0,0,self.w,self.h, '#18151a' if i in (0,8) else '#102126' if i in (3,4) else BG)
  rng=random.Random(23+i)
  if i in (1,2,5,7):
   for j in range(95):self.bg+=circle(rng.uniform(45,self.w-45),rng.uniform(170,1190 if self.p else 815),rng.uniform(.6,2.2),'#758ba6')
  self.fg=ellipse(self.x,self.y+290,310 if self.p else 640,9,'#2f383e') if i in (0,8) else (line(self.x-160,self.y+340,self.x+160,self.y+340,'#486168',2) if i in (3,4) else ''.join(circle(self.w*.07+k*23,self.y+250+k*9,2,'#8d9cb6') for k in range(4)))
 def t(self,x,y,t,size=34,c=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,c,width or (740 if self.p else 1480))
 def g(self,body,name):self.action+=group(body,name)
 def mv(self,name,a,b,start=.03,end=.97,why='The narrated object changes physical state in a conceptual scientific illustration.'):
  self.motions.append({'target':'.'+name,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':why})
 def note(self,t):self.overlay+=self.t(self.x,1190 if self.p else 835,t,30,'#c0ccd4',650 if self.p else 1480)
 def raster(self,file,cx,cy,ww,hh,name,creator,source,license):
  p=R/'research'/file;im=Image.open(p).convert('RGB');im.thumbnail((round(ww),round(hh)),Image.Resampling.LANCZOS);payload=io.BytesIO();im.save(payload,format='JPEG',quality=92);key=f'LOCAL_{len(self.rasters)}';self.rasters.append({'key':key,'payload':payload.getvalue(),'source':source,'creator':creator,'license':license})
  aw,ah=im.size;self.g(f'<image href="{key}" x="{cx-aw/2}" y="{cy-ah/2}" width="{aw}" height="{ah}"/>',name)
 def write(self,p,sid,narr):
  self.overlay+=self.t(self.x,350 if self.p else 90,A.HEAD[self.i],36 if self.p else 44)
  d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[]
  for name,role,b in [('cosmic-field','background',self.bg),('scientific-objects','action',self.action),('depth-reference','foreground',self.fg),('reading','overlay',self.overlay)]:
   ras=[]
   if role=='action':
    for k,a in enumerate(self.rasters):
     f=d/f'reference-{k:02d}.jpg';f.write_bytes(a['payload']);rel=str(f.relative_to(p));b=b.replace(a['key'],rel);ras.append({'file':rel,'source':a['source'],'creator':a['creator'],'license':a['license'],'adaptation':'Resized and native-aspect positioned. Artist illustration explicitly distinguished from actual telescope spectra. No source audio used.','sha256':digest(f)})
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':name,'role':role,'svg_asset':str(f.relative_to(p)),'provenance':'Original kilonova-specific scientific diagram after ESO/NASA/DOE and Cowan et al.2021 review; licensed image provenance separately recorded. Not measured dimensions or a literal Au197 pathway.','raster_assets':ras})
  return {'version':1,'space':SPACES[self.i],'before':CHANGES[self.i][0],'after':CHANGES[self.i][1],'narration_link':narr,'layers':layers,'contacts':[]}
def defs():return '<defs><radialGradient id="neutron"><stop stop-color="#d2fff6"/><stop offset=".52" stop-color="#55d6c2"/><stop offset="1" stop-color="#167e84"/></radialGradient><radialGradient id="proton"><stop stop-color="#ffe6cd"/><stop offset=".5" stop-color="#fa8c88"/><stop offset="1" stop-color="#a93f58"/></radialGradient><linearGradient id="metal" x1="0" y1="0" x2=".8" y2="1"><stop stop-color="#835522"/><stop offset=".17" stop-color="#e7b154"/><stop offset=".3" stop-color="#fff3c1"/><stop offset=".46" stop-color="#9b661c"/><stop offset=".67" stop-color="#e6b34d"/><stop offset=".86" stop-color="#fff1bd"/><stop offset="1" stop-color="#926126"/></linearGradient><radialGradient id="star"><stop stop-color="#ffffee"/><stop offset=".4" stop-color="#ffd899"/><stop offset="1" stop-color="#c95745"/></radialGradient></defs>'
def ball(x,y,r,proton=False):return circle(x,y,r,'url(#proton)' if proton else 'url(#neutron)')+label(x,y+6,'+' if proton else 'n',max(28,r*.8),'#182931',r*2)
def material(s,variant):
 x,y=s.x,s.y;s.action+=defs();rx=235 if s.p else 290;ry=130 if s.p else 160
 ring=f'<path d="M{x-rx} {y}a{rx} {ry} 0 1 0 {rx*2} 0a{rx} {ry} 0 1 0 {-rx*2} 0M{x-rx+58} {y}a{rx-58} {ry-50} 0 1 1 {2*(rx-58)} 0a{rx-58} {ry-50} 0 1 1 {-2*(rx-58)} 0" fill="url(#metal)" fill-rule="evenodd"/>'
 ring+=path(f'M{x-rx+17} {y+8}C{x-rx+35} {y+ry+22} {x+rx-35} {y+ry+22} {x+rx-17} {y+8}',stroke='#fff0b4',sw=5)
 if variant==0:s.g(ring,'gold-ring');s.mv('gold-ring',{'rotation':-13,'y':8},{'rotation':6,'y':-8},why='Slow studio object inspection of an original geometric ring; not astronomical motion.')
 else:
  yy=y+15;ww=560 if s.p else 850;s.g(rect(x-ww/2,yy-145,ww,290,'#153d37',25)+rect(x-ww/2+18,yy-125,ww-36,250,'#245b46',18),'pcb')
  for j in range(7):
   xx=x-ww*.37+j*ww*.12;s.action+=rect(xx,yy+25,ww*.073,100,'url(#metal)',10)+line(xx+ww*.036,yy+25,xx+ww*.036,yy-65,'#70a889',5)
  s.action+=rect(x-90,yy-112,180,80,'#232c30',8)
  for j in range(12):s.action+=line(x-90+j*16,yy-112,x-90+j*16,yy-125,'#d0d5c5',4)
  s.g(rect(x-ww*.38,yy+28,14,94,'#fff1ba',4),'contact-glint');s.mv('contact-glint',{'x':0},{'x':ww*.72},why='Inspection highlight travels across gold plated contacts; the connector remains solid.')
 s.note(('Minh họa vật liệu · không truy nguồn một chiếc nhẫn','Material illustration · no particular ring traced'))
 if s.i==8:s.overlay+=s.t(x,y+270,('Au · vàng     Pt · bạch kim','Au · gold     Pt · platinum'),40,GOLD)
def fusion(s,v):
 x,y=s.x,s.y;s.action+=defs();rad=235 if s.p else 265
 layers=''
 for k,col in enumerate(['#a8443f','#da7043','#e0a064','#f8cc82']):layers+=circle(x,y,rad-k*43,col)
 s.g(layers,'fusion-layers');s.action+=circle(x,y,rad-4*43,'#615b66')
 s.mv('fusion-layers',{'opacity':.7 if v==0 else 1},{'opacity':1 if v==0 else .5},why='Analytical cross-section highlights the fusion layers and then the iron-group core; a diagram reading cue, not a neutron entering the star or physical stellar dimming.')
 s.overlay+=s.t(x,y+12,('Nhóm sắt','Iron group'),32)
 if v==0:
  s.g(path(f'M{x-rad-75} {y-130}Q{x-rad-110} {y} {x-rad-10} {y+95}',stroke='#fff0bd',sw=8),'fusion-flow');s.mv('fusion-flow',{'opacity':.25},{'opacity':1})
  # Narration names the massive star; keep the core reading area uncluttered.

 s.note(('Mặt cắt khái niệm · không đúng tỷ lệ','Conceptual cross-section · not to scale'))
def space(s,v):
 x,y=s.x,s.y
 if v==0:
  s.action+=defs()
  for side in [-1,1]:
   name='orbit-left' if side<0 else 'orbit-right'
   s.g(circle(x,y,62,'#a9eef7')+circle(x-9,y-8,44,'#f5ffff'),name)
   for j in range(16):
    def pos(f):
     r=240*(1-.7*f);a=f*math.pi*3+ (math.pi if side<0 else 0);return {'x':r*math.cos(a),'y':r*.46*math.sin(a)}
    s.mv(name,pos(j/16),pos((j+1)/16),.02+.94*j/16,.02+.94*(j+1)/16,why='The original schematic pair orbits while separation decreases; gravitational waves carry orbital energy away. Motion and scale are illustrative.')
  for k in range(3):
   s.g(f'<ellipse cx="{x}" cy="{y}" rx="{120+k*50}" ry="{60+k*25}" fill="none" stroke="#7189b2" stroke-width="3"/>',f'gw{k}');s.mv(f'gw{k}',{'scale':.65,'opacity':.6},{'scale':1.8,'opacity':.05},why='Schematic outward gravitational waves; not a detector waveform or electromagnetic light.')
  s.overlay+=s.t(x,y+315,('Mất năng lượng → quỹ đạo co lại','Energy loss → inward spiral'),30)
  s.note(('Sơ đồ quỹ đạo · không đúng tỷ lệ hay tốc độ','Orbit schematic · not to scale or speed'))
 else:
  s.raster('nasa-frame-18.jpg',x,y,790 if s.p else 1540,550,'nasa-view',"NASA's Goddard Space Flight Center/CI Lab",'https://svs.gsfc.nasa.gov/12740/','NASA media-use guidelines: factual educational use, no endorsement; raw artwork only')
  s.mv('nasa-view',{'scale':1,'x':8},{'scale':1.08,'x':-8},why='Inspect a static frame of NASA’s merger visualisation. Crop inspection does not simulate physical merger motion.')
  s.note(('Minh họa NASA/Goddard/CI Lab · không phải ảnh chụp','NASA/Goddard/CI Lab artist view · not a photograph'))
  s.overlay+=s.t(x,y+315,('Một phần vật chất thoát ra','Some neutron-rich matter escapes'),30,N)
def nucleus(s,beta=False):
 x,y=s.x,s.y;s.action+=defs();r=50 if s.p else 48;step=r*1.72
 coords=[(-1,0),(0,0),(1,0),(-1.5,-.88),(-.5,-.88),(.5,-.88),(1.5,-.88),(-1.5,.88),(-.5,.88),(.5,.88),(1.5,.88),(-1,-1.76),(0,-1.76),(1,-1.76)]
 for j,(xx,yy) in enumerate(coords):
  if not beta and j==13:continue
  b=ball(x+xx*step,y+yy*step,r,j<6)
  if beta and j==13:
   s.g(b,'old-neutron');s.mv('old-neutron',{'opacity':1},{'opacity':0},.18,.21)
   s.g(ball(x+xx*step,y+yy*step,r,True),'new-proton');s.mv('new-proton',{'opacity':0},{'opacity':1},.18,.21)
  else:s.action+=b
 if not beta:
  tx=x+coords[13][0]*step;ty=y+coords[13][1]*step
  s.g(ball(tx,ty,r),'incoming');s.mv('incoming',{'x':200,'y':-80},{'x':0,'y':0},.04,.88,why='A free neutron contacts and joins the seed nucleus; no proton changes during capture.')
  s.overlay+=s.t(x,y+215,('Thêm neutron · số proton không đổi','One more neutron · same proton count'),34,N)
 else:
  for name,yy,txt,c in [('electron',-145,'e−',INK),('antineutrino',120,'ν̅e','#d0b2ff')]:
   s.g(circle(x+step,y-1.76*step,10,c)+label(x+step,y-1.76*step-22,txt,28,c,120),name);s.mv(name,{'x':0,'y':0,'opacity':0},{'x':0,'y':0,'opacity':0},0,.21);s.mv(name,{'x':0,'y':0,'opacity':1},{'x':175 if s.p else 430,'y':yy,'opacity':1},.22,.94)
  s.overlay+=s.t(x,y+215,('n → p + e− + ν̅e','n → p + e− + ν̅e'),37)+s.t(x,y+280,('Proton +1 · neutron −1','Proton +1 · neutron −1'),31,P)
 s.overlay+=s.t(x,470 if s.p else 170,('Proton +      neutron n','Proton +      neutron n'),29)
 s.note(('Hạt nhân minh họa · không đúng tỷ lệ','Schematic nucleus · not to scale'))
def ejecta(s,v):
 x,y=s.x,s.y
 if v==0:
  s.raster('nasa-frame-20.jpg',x,y,790 if s.p else 1540,550,'heated-debris',"NASA's Goddard Space Flight Center/CI Lab",'https://svs.gsfc.nasa.gov/12740/','NASA media-use guidelines; raw visualisation only')
  s.mv('heated-debris',{'scale':.92},{'scale':1.08},why='Inspect an artist frame of an expanding neutron-rich outflow, not a resolved observation.')
  s.note(('Vật chất phát sáng · minh họa NASA/Goddard/CI Lab','Glowing ejecta · NASA/Goddard/CI Lab artist view'))
 else:
  s.action+='<defs><radialGradient id="thermal-glow"><stop stop-color="#8ba7de" stop-opacity=".38"/><stop offset=".65" stop-color="#8a9bd6" stop-opacity=".65"/><stop offset=".84" stop-color="#6c8ed2" stop-opacity=".45"/><stop offset="1" stop-color="#4263a2" stop-opacity="0"/></radialGradient></defs>'
  s.g(ellipse(x,y,310 if s.p else 480,225,'url(#thermal-glow)'),'thermal-outflow');s.mv('thermal-outflow',{'scale':.78,'opacity':.9},{'scale':1.14,'opacity':.7},why='An expanding glowing ejecta envelope remains visible as radioactive decay deposits heat; shape and colors are conceptual, not a measured distribution.')
  rng=random.Random(77)
  for j in range(32):
   a=rng.random()*math.tau;rr=rng.uniform(25,170);xx=math.cos(a)*rr;yy=math.sin(a)*rr*.75
   s.g(circle(x+xx,y+yy,5+j%5,['#f5d4b2','#ec9eb6','#b2c9ff'][j%3]),f'debris{j}');s.mv(f'debris{j}',{'x':0,'y':0},{'x':xx*.8,'y':yy*.8},why='Conceptual expansion increases particle spacing; radioactive decay supplies heat, not a jet striking every nucleus.')
  s.overlay+=s.t(x,y+270,('Giãn nở → mật độ neutron giảm','Expansion → neutron density falls'),31,N)
  s.note(('Kilonova: nhiệt từ phân rã phóng xạ','Kilonova: heating from radioactive decay'))
def evidence(s,v):
 x,y=s.x,s.y
 s.raster('eso-spectrum-jpg.jpg',x-(0 if s.p else 310),y,310 if s.p else 320,650,'observed-spectrum','ESO/E. Pian et al./S. Smartt & ePESSTO','https://www.eso.org/public/images/eso1733j/','CC BY4.0 https://creativecommons.org/licenses/by/4.0/')
 s.mv('observed-spectrum',{'x':0},{'x':-8},why='Inspect a static published spectrum. No invented spectral line is assigned to gold.')
 if s.p:
  s.overlay+=s.t(x+225,y-60,'Sr',56,N,150)+s.t(x+225,y+5,('Stronti','Strontium'),28,INK,200)+s.t(x+225,y+120,'2019',31,INK,150)
 else:
  s.overlay+=s.t(x+300,y-100,'GW170817',50)+s.t(x+300,y-15,('Stronti được nhận diện','Strontium identified'),34,N,600)+s.t(x+300,y+70,('Không phải ảnh hạt vàng','Not a picture of gold grains'),32,INK,600)
 s.note(('Quang phổ ESO/E. Pian et al./S. Smartt & ePESSTO','Spectrum: ESO/E. Pian et al./S. Smartt & ePESSTO'))
def recycling(s,v):
 x,y=s.x,s.y
 if v==0:
  s.raster('cloud-reference.jpg',x,y,790 if s.p else 1450,550,'star-forming-region','ESO/H. Drass et al.','https://www.eso.org/public/images/eso1625a/','CC BY4.0 https://creativecommons.org/licenses/by/4.0/')
  s.mv('star-forming-region',{'x':-12,'scale':1},{'x':12,'scale':1.04},why='Inspect an actual infrared image of the Orion star-forming region as a general example, not ejecta from GW170817.')
  s.note(('Ví dụ vùng tạo sao Orion · ESO/H. Drass et al.','Example: Orion star-forming region · ESO/H. Drass et al.'))
 else:
  s.action+=defs()+'<defs>'+''.join(f'<radialGradient id="cloud{k}"><stop stop-color="{col}" stop-opacity=".75"/><stop offset=".45" stop-color="{col}" stop-opacity=".25"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>' for k,col in enumerate(['#7d639e','#597aaa','#84a4b0']))+'</defs>'
  rng=random.Random(45);cloud=''
  for j in range(38):
   a=rng.random()*math.tau;rr=rng.uniform(30,230);xx=x+math.cos(a)*rr;yy=y+math.sin(a)*rr*.55;cloud+=ellipse(xx,yy,80+rng.random()*70,42+rng.random()*50,f'url(#cloud{j%3})')
  s.g(cloud,'interstellar-cloud');s.mv('interstellar-cloud',{'x':-20,'scale':1.0,'rotation':-3},{'x':15,'scale':.75,'rotation':3},why='Conceptual contraction into a later star-forming generation; not a measured time scale or an instantaneous conversion into Earth.')
  s.g(circle(x,y,58,'url(#star)'),'later-star');s.mv('later-star',{'opacity':0,'scale':.4},{'opacity':1,'scale':1},why='Reveal a later star within a schematic collapsing cloud, not a claim to reconstruct a particular system.')
  s.action+=f'<ellipse cx="{x}" cy="{y}" rx="270" ry="135" fill="none" stroke="#a9b1c0" stroke-width="3"/>'
  s.g(circle(x+220,y+78,35,'#70bfc7'),'later-planet');s.mv('later-planet',{'x':-10,'y':20},{'x':15,'y':-20},why='A later planetary system is a separate epoch, not the2017 merger arriving at an existing ring.')
  s.overlay+=s.t(x,y+270,('Thế hệ sao và hành tinh sau','Later stars and planets'),32)
  s.note(('Sơ đồ tiến trình · không cùng thang thời gian','Process schematic · different time scales'))
def draw(i,fmt,lang,v):
 s=Scene(i,fmt,lang)
 if i in (0,8):material(s,v%2)
 elif i==1:fusion(s,v)
 elif i==2:space(s,v)
 elif i==3:nucleus(s)
 elif i==4:nucleus(s,True)
 elif i==5:ejecta(s,v)
 elif i==6:evidence(s,v)
 elif i==7:recycling(s,v)
 return s

def clip(motions,ca,cb):
 out=[];groups={}
 for m in motions:groups.setdefault(m['target'],[]).append(m)
 for target,seq in groups.items():
  active=[m for m in seq if m['end']>ca and m['start']<cb]
  if not active:
   prior=[m for m in seq if m['end']<=ca];m=(prior[-1] if prior else seq[0]).copy();a=m['to'] if prior else m['from'];out.append({**m,'from':a.copy(),'to':a.copy(),'start':0,'end':1});continue
  for m in active:
   a,b=m['start'],m['end'];af=m['from'];bf=m['to']
   def at(t):
    f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
   lo=max(a,ca);hi=min(b,cb);out.append({**m,'from':at(lo),'to':at(hi),'start':(lo-ca)/(cb-ca),'end':(hi-ca)/(cb-ca)})
 return out

def make_plan(p):
 summary=json.loads((p/'summary.json').read_text());summary['sources']=A.SOURCES;(p/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');t=json.loads((p/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for i,cue in enumerate(t['cues']):
  end=t['cues'][i+1]['startMs'] if i+1<len(t['cues']) else t['durationMs'];dur=end-cue['startMs'];count=max(2,math.ceil(dur/9000));points=[j/count for j in range(count+1)]
  if i==0:points=[0,min(.22,2400/dur),.52,1]
  authored=[]
  for v,(ca,cb) in enumerate(zip(points,points[1:])):
   # Different cuts show material, then connector; space advances to escaped debris.
   variant=0 if ca<.5 else 1
   s=draw(i,fmt,summary['language'],variant);sid=f'kilonova-{i:02d}-{v}';s.motions=clip(s.motions,ca,cb) if i in (3,4) else s.motions
   graph=s.write(p,sid,summary['beats'][i]['narration'])
   if i in (3,4):
    graph['picture_viewport']=[0,500 if s.p else 175,s.w,650 if s.p else 625]
    graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*.14},'to':{'cx':.5,'cy':.5,'zoom':1+cb*.14},'reason':'Inspect neutron contact and changed proton while preserving the fixed reading overlays; continuous viewpoint across the mechanism cuts, no invented particle orbit.'}
   elif i!=6:
    graph['picture_viewport']=[0,420 if s.p else 105,s.w,730 if s.p else 695]
    graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*.3},'to':{'cx':.5,'cy':.5,'zoom':1+cb*.3},'reason':'Motivated inspection of ring reflectance and plated contacts, fusion layers versus core, ejecta texture, published spectrum or gas mixing; object action remains separately authored and reading text fixed.'}
   q={'id':sid,'role':'hook' if i==v==0 else 'ending' if i==8 else 'b-roll' if i in (0,6,7) else 'action','subject':A.HEAD[i][1],'action':CHANGES[i][1],'motivation':summary['beats'][i]['narration'],'new_information':CHANGES[i][1],'visual_family':SPACES[i]+'-original','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i in (0,3,4,6,8) else 'wide','palette':'cosmic-material','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#edf5ff','intensity':.01,'reason':'Space artwork has its authored luminous remnants; studio metal has narrow ivory highlights; nuclear schematic uses semantic markers, not simulated radiation.'},'camera':{'view':'front','axis':'neutral','reason':'Native dimensions separate complete scientific objects and fixed reading labels; nuclei and outgoing leptons remain within frame.'},'acting':{'intent':CHANGES[i][1],'eyeline':'Follow ring reflection, neutron contact, proton change, ejecta and interstellar mixing.','continuity':'Teal neutrons/coral protons retain meaning. Preserve mass/proton distinction and the separation of artist view from real spectrum.','object_action':CHANGES[i][0]+' → '+CHANGES[i][1]},'transition':'cut','transition_reason':'Advance from familiar material through physical conditions and mechanism to evidence and later recycling.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+CHANGES[i][1].lower()+'; contact and consequence stay together.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' researched kilonova illustration','continuity':CHANGES[i][0]+' → '+CHANGES[i][1],'layers':['Material/space or analytical field','Scientific objects with narrated causal state','Depth reference and separate text-only reading']} for i in range(9)},'palettes':{'cosmic-material':{'wall':BG,'floor':BG,'sky':BG,'trim':N,'meaning':'Deep space; warm gold only for metal; teal neutrons and coral protons in fixed nuclear diagrams; bright neutral text.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][{0:6,1:3,2:2,3:4,4:5,5:2,6:1,7:4,8:4}[i]]} for i in range(9)],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Ordinary core fusion cannot provide the explanation for gold on familiar objects.','mechanism':'Neutron-rich ejecta allow rapid capture; beta-minus decay changes proton count, radioactive decay heats the expanding ejecta and elements can seed later stars.','payoff':summary['retention']['resolution'],'limits':'Artist views are not telescope footage; diagrams not a literal Au197 path or unique provenance of every gold atom; contributions of different sites remain studied.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if i==0 else [i-1],'claim_ids':[f'claim-{i}']} for i in range(9)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':N,'listener_color':P},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}};pp=p/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(p/'summary.json',p,pp,None);print('COMPOSED',p,t['durationMs'],flush=True)
def build():
 for lang in ['vi','en']:
  master=R/lang/'youtube/project';make_plan(master);p=R/lang/'portrait/project';p.mkdir(parents=True,exist_ok=True)
  for n in ['voiceover.wav','voice.json','timeline.json']:shutil.copyfile(master/n,p/n)
  s=json.loads((master/'summary.json').read_text());s['video_format']='tiktok';(p/'summary.json').write_text(json.dumps(s,ensure_ascii=False,indent=2));make_plan(p)
if __name__=='__main__':build()
