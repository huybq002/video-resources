#!/usr/bin/env python3
"""Research-led documentary remake: credited field/TEM evidence and authored cutaways."""
import sys,math,json,hashlib,shutil,random,html,importlib.util
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books'),str(Path(__file__).parent)]
import blood_falls as base
from stagecraft import rect,path,ellipse,circle,label,group
from compose import compose
R=ROOT/'outputs/blood-falls-remake';MEDIA=R/'media';MEDIA.mkdir(exist_ok=True)
INK='#eaf5ff';BG='#081e2a';BLUE='#46c3e7';ORANGE='#ef8546';MUTED='#a9c5d3'
AUTHOR='Sklute, Mikucki, Dyar, Lee, Livi & Mitchell (2022)'
SOURCE='https://doi.org/10.3389/fspas.2022.843174'
LICENSE='CC BY 4.0 https://creativecommons.org/licenses/by/4.0/'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def prepare_media():
 # Crops preserve the underlying observations and in-figure labels/scale bars.
 crops={'field':('figure1.webp',(8,2,1768,986)),'crust':('figure1.webp',(0,1497,712,1837)),
 'samples':('figure1.webp',(2,1000,870,1489)),'moraine':('figure1.webp',(1299,1000,1771,1837)),
 'nano':('figure10.webp',(4,515,464,960)),'amorphous':('figure10.webp',(473,515,915,960)),
 'diffraction':('figure10.webp',(922,515,1367,960)),'elements':('figure10.webp',(5,1400,1370,2336))}
 records={}
 for name,(source,bounds) in crops.items():
  src=R/'research'/source;dest=MEDIA/(name+'.jpg');Image.open(src).convert('RGB').crop(bounds).save(dest,quality=96)
  records[name]={'file':'assets/documentary/'+dest.name,'sha256':sha(dest),'source':SOURCE,'creator':AUTHOR,'license':LICENSE,'adaptation':f'Crop {bounds} from {source}; retain existing labels/scale bars; native reframing, no recoloring; source sha256 {sha(src)}'}
 (MEDIA/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
 return records
MEDIA_RECORDS=prepare_media()
class Scene:
 def __init__(self,fmt,index,lang):
  self.w,self.h=(1080,1920) if fmt=='tiktok' else (1920,1080);self.p=self.h>self.w;self.i=index;self.en=lang=='en';self.lang=lang
  self.space='blood-falls-research-'+str(index);self.title=base.author.HEAD[index][self.en];self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.fg='';self.overlay='';self.motions=[];self.contacts=[];self.used=[]
 def text(self,x,y,t,size=38,col=INK,width=None):
  if self.p and size>=30:
   if abs(x-self.w*.5)<2:x=self.w*.43
   width=min(width or self.w*.8,self.w*.56)
  return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,col,width or self.w*.8)
 def image(self,name,x,y,w,h,fit='xMidYMid slice'):
  if name not in self.used:self.used.append(name)
  return f'<image href="{MEDIA_RECORDS[name]["file"]}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{fit}"/>'
 def move(self,n,a,b,start=0,end=1,why='The narrated material is revealed in its physical setting.',origin='50% 50%'):
  self.motions.append({'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':origin,'ease':'none','reason':why})
 def g(self,body,name):self.action+=group(body,name)
 def write(self,project,sid,before,after,narration_link):
  project=Path(project);d=project/'resources'/sid;d.mkdir(parents=True,exist_ok=True);target=project/'assets/documentary';target.mkdir(exist_ok=True)
  for name in self.used:shutil.copyfile(MEDIA/(name+'.jpg'),target/(name+'.jpg'))
  w,h=self.w,self.h
  # An editorial masthead, no repeated full-width title rectangle.
  heading=self.text(w*.5,332 if self.p else 103,self.title,40 if self.p else 48,width=w*(.72 if self.p else .84))
  credit=self.text(w*.5,1240 if self.p else 820,('Ảnh: Sklute et al. 2022 · CC BY 4.0','Sklute et al. 2022 · CC BY 4.0' if self.p else 'Images: Sklute et al. 2022 · CC BY 4.0'),30,MUTED,width=w*.85)
  if not self.used:credit=''
  self.fg+=rect(0,h*.96,w,h*.04,BG)
  layers=[]
  for name,role,body in [('environment','background',self.bg),('explanation','action',self.action),('depth','foreground',self.fg),('titles','overlay',heading+self.overlay+credit)]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>')
   item={'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original documentary layout and physical model; licensed source-image crops recorded explicitly.'}
   refs=[MEDIA_RECORDS[n] for n in self.used if MEDIA_RECORDS[n]['file'] in body]
   if refs:item['raster_assets']=refs
   layers.append(item)
  return {'version':1,'space':self.space,'before':before,'after':after,'narration_link':narration_link,'layers':layers,'contacts':[]}
def defs():
 return '''<defs><linearGradient id="ice" x1="0" y1="0" x2="0.8" y2="1"><stop stop-color="#f2fbff"/><stop offset=".45" stop-color="#80bdd6"/><stop offset="1" stop-color="#1c5d7d"/></linearGradient><linearGradient id="top"><stop stop-color="#effcff"/><stop offset="1" stop-color="#92cfde"/></linearGradient><linearGradient id="rock" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ad9274"/><stop offset="1" stop-color="#3b3937"/></linearGradient><radialGradient id="water"><stop stop-color="#8be4ee"/><stop offset="1" stop-color="#14769a"/></radialGradient><radialGradient id="iron"><stop stop-color="#ffc398"/><stop offset=".45" stop-color="#ce6235"/><stop offset="1" stop-color="#7c301e"/></radialGradient></defs>'''
def model(s):
 # A labelled qualitative oblique section, not an inferred literal underground pipe.
 w,h=s.w,s.h;p=s.p;L=w*.08;W=w*.80;T=h*(.36 if p else .26);H=h*(.29 if p else .43)
 s.action+=defs()
 s.action+=path(f'M{L} {T+H}L{L+W} {T+H-30}L{L+W+35} {T+H+80}L{L-20} {T+H+100}Z','url(#rock)','#cbb597',2)
 s.action+=path(f'M{L} {T}Q{L+W*.3} {T-35} {L+W*.58} {T-8}L{L+W} {T+45}V{T+H-30}Q{L+W*.5} {T+H-80} {L} {T+H}Z','url(#ice)','#d4edf5',3)
 s.action+=path(f'M{L} {T}L{L+55} {T-60}Q{L+W*.4} {T-100} {L+W} {T-15}L{L+W} {T+45}Q{L+W*.3} {T-35} {L} {T}Z','url(#top)','#e6fbff',2)
 rng=random.Random(4)
 for k in range(40):
  xx=L+rng.random()*W;yy=T+30+rng.random()*(H-80)
  s.action+=path(f'M{xx} {yy}l{-8-rng.random()*15} 25l8 40l-12 24',stroke='#b7e1ec',sw=1+rng.random()*2)
 for k in range(14):
  xx=L+k*W/14;yy=T+H+25+(k%3)*11;s.action+=ellipse(xx,yy,10+k%4*5,5+k%3*4,['#6c6051','#bba58b','#83705b'][k%3])
 d=f'M{L+W*.08} {T+H-7}Q{L+W*.32} {T+H-48} {L+W*.48} {T+H-48}Q{L+W*.61} {T+H-60} {L+W*.69} {T+H-130}L{L+W*.76} {T+H-180}L{L+W*.83} {T+H-122}L{L+W+10} {T+H-85}'
 s.g(path(d,stroke='#164f68',sw=25)+path(d,stroke=BLUE,sw=12),'brine-path')
 s.move('brine-path',{'opacity':.08},{'opacity':1},0,.30,why='Reveal a qualitative liquid-bearing fracture network within ice and along the bed.')
 s.overlay+=rect(w*.10,388 if p else 148,w*.74 if p else w*.80,108 if p else 65,BG,12)
 s.overlay+=s.text(w*.5,425 if p else 190,('Coupe schématique' if False else 'Mặt cắt minh họa · hình dạng chưa xác định','Schematic section · reservoir shape unresolved'),30,MUTED)
 return L,W,T,H,d

def drawing(i,fmt,lang,variant=0):
 s=Scene(fmt,i,lang);w,h=s.w,s.h;p=s.p;cx=w*.5;cy=h*(.51 if p else .50);rng=random.Random(i+12)
 photo=lambda name,x,y,ww,hh:s.image(name,x,y,ww,hh)
 if i in (0,1,18):
  name='field' if i in (0,1) else 'crust';x=0;y=410 if p else 155;hh=700 if p else 630
  s.bg+=photo(name,x,y,w,hh)
  if i==1:
   s.overlay+=s.text(cx,1155 if p else 760,('Taylor Glacier · Thung lũng khô McMurdo','Taylor Glacier · McMurdo Dry Valleys'),34)
  # Visible evidence changes through close framing, not fake growth in an archival photo.
  s.g(path(f'M{w*.33} {y+hh*.65}Q{w*.5} {y+hh*.56} {w*.66} {y+hh*.68}',stroke='#ffbc82',sw=5),'outlet-guide')
  s.move('outlet-guide',{'opacity':0},{'opacity':1},.22,.36,why='Locate the real photographed deposit without animating a fabricated eruption.')
 elif i in (2,4,5,6,8,9,17):
  L,W,T,H,d=model(s)
  if i==4:
   s.g(path(f'M{L+80} {T-10}L{L+W*.48} {T+H-50}L{L+W*.73} {T+12}',stroke='#f5bf68',sw=4),'survey-signal');s.move('survey-signal',{'opacity':0},{'opacity':1},.2,.4)
  if i==5:
   for k in range(3):
    x=L+W*(.16+k*.25);s.g(path(f'M{x} {T}L{x+70} {T+H-80}L{x+140} {T+12}',stroke='#f5bf68',sw=4),'radar'+str(k));s.move('radar'+str(k),{'opacity':0},{'opacity':1},k*.17,.25+k*.17)

  if i==6:
   for k in range(7):
    x=L+W*(.12+k*.11);yy=T+H-25-70*(k/6)
    s.g(circle(x,yy,7,'#d3fbff'),'front'+str(k));s.move('front'+str(k),{'opacity':0},{'opacity':1},k*.10,k*.10+.12)
  if i==8:
   # A freezing boundary grows into the local brine; heat propagates into ice.
   s.g(path(f'M{L+W*.69-18} {T+H-150}l35 -10l15 45l-20 40l-30 -25Z','#e2f8ff',BLUE,3),'freezing-front');s.move('freezing-front',{'opacity':0},{'opacity':1},.15,.36)
   for k in range(3):
    yy=T+H-130+(k-1)*35;s.g(path(f'M{L+W*.69+20} {yy}q90 -35 170 -5l-20 -20m20 20l-25 10',stroke=ORANGE,sw=7),'heat'+str(k));s.move('heat'+str(k),{'x':-15,'opacity':0},{'x':22,'opacity':1},.18+k*.1,.45+k*.1)
  if i==9:
   s.g(path(f'M{L+W+10} {T+H-85}q15 30 5 65l-20 20',stroke=ORANGE,sw=10),'surface-exposure');s.move('surface-exposure',{'opacity':0},{'opacity':1},.65,.85,why='Brine reaches the ice margin; rusty color is confined to material exposed at the surface.')
  if i==17:
   for k in range(3):
    xx=L+W*(.15+k*.29);yy=T+H+40;s.g(ellipse(xx,yy,45 if k==1 else 25,8 if k==2 else 15,BLUE),'alternative'+str(k));s.move('alternative'+str(k),{'opacity':0},{'opacity':1},.15+k*.18,.3+k*.18)
 elif i in (3,10,11):
  if p:s.overlay+=rect(w*.12,1140,w*.64,68,BG,8)
  s.action+=defs();x=w*(.12 if p else .10);y=h*(.40 if p else .31);ww=w*(.58 if p else .80);hh=h*(.20 if p else .35)
  s.action+=rect(x,y,ww,hh,'#123d51',24,'#407e94',3)
  s.action+=path(f'M{x} {y+hh*.52}Q{cx} {y+hh*.48} {x+ww} {y+hh*.52}',stroke=BLUE,sw=5)
  if i in (10,11):
   s.action+=path(f'M{x+ww/2} {y-40}V{y+hh}',stroke='#aac6d5',sw=3)+s.text(w*.29,y-65,('Sous-glace' if False else 'Dưới băng','Under ice'),34)+s.text(w*(.67 if p else .72),y-65,('Gặp không khí','Exposed to air'),34)
  for k in range(14):
   xx=x+ww*(.07+(k%7)*.14);yy=y+hh*(.30+(k//7)*.42);col='#d1a4ff' if i==3 and k%2 else ORANGE;n='ion'+str(k)
   body=circle(xx,yy,29,col)+s.text(xx,yy+9,'Cl⁻' if i==3 and k%2 else 'Fe',28,'#08202c',100)
   s.g(body,n);s.move(n,{'x':-7,'y':3},{'x':9,'y':-3},0,.94)
  if i in (10,11):
   for k in range(5):
    xx=x+ww/2+ww*(.09+k*.085);yy=y+hh*.23
    cluster=''.join(circle(xx+math.cos(j)*18,yy+math.sin(j)*18,12,'url(#iron)') for j in range(5))
    s.g(cluster,'oxidation'+str(k));s.move('oxidation'+str(k),{'opacity':0,'scale':.2},{'opacity':1,'scale':1},.25+k*.06,.43+k*.06)
   s.overlay+=s.text(cx,1180 if p else y+hh+75,('Sơ đồ cơ chế phóng đại' if p else 'Phóng đại cơ chế · không phải ảnh phân tử','Enlarged mechanism diagram' if p else 'Enlarged mechanism · not molecular imaging'),30,MUTED)
  else:s.overlay+=s.text(cx,1180 if p else y+hh+75,('Muối + sắt · ký hiệu minh họa' if p else 'Muối hòa tan + sắt · ký hiệu quy ước','Salts + iron · symbolic colors' if p else 'Dissolved salts + iron · symbolic colors'),32,MUTED)
 elif i==7:
  s.action+=defs()
  for k in range(2):
   xx=w*(.08+k*.48);yy=h*(.41 if p else .33);ww=w*.35;hh=h*(.18 if p else .32)
   s.action+=path(f'M{xx} {yy}L{xx+ww} {yy}L{xx+ww+25} {yy+hh}L{xx-15} {yy+hh}Z','url(#water)','#a9e3ed',3)
   s.overlay+=s.text(xx+ww*.5,yy-50,('Nước mặn' if k else 'Nước ngọt') if not s.en else ('Salty' if k else 'Fresh'),36,width=ww+30)
   if not k:
    b=''
    for j in range(16):
     X=xx+ww*(.1+(j%4)*.25);Y=yy+hh*(.1+j//4*.25)
     b+=path(f'M{X} {Y}l30 -13l15 24l-16 28l-32 -9Z','#d7f2fa','#8fc9df',2)
    s.g(b,'ice-crystals');s.move('ice-crystals',{'opacity':0},{'opacity':1},.15,.4)
   else:
    for j in range(9):
     X=xx+ww*(.15+j%3*.32);Y=yy+hh*(.2+j//3*.30)
     s.g(circle(X,Y,8,'#dbabff'),'salt'+str(j));s.move('salt'+str(j),{'x':-4},{'x':8},0,1)
  s.overlay+=s.text(cx,1185 if p else h*.75,('Cùng làm lạnh · so sánh định tính','Same cooling · qualitative comparison'),32,MUTED)
 elif i in (12,13,14):
  name='nano' if i in (12,13) else 'amorphous';yy=540 if p else 220;sz=600 if p else 530;xx=w*.40-sz/2 if p else (w-sz)/2
  s.bg+=photo(name,xx,yy,sz,sz)
  s.overlay+=s.text(cx,445 if p else 180,('Ảnh TEM thật · ES126' if p else 'Ảnh hiển vi điện tử thật · mẫu ES126','Actual TEM · ES126' if p else 'Actual electron micrograph · sample ES126'),34,width=w*.85)
  if i==14:
   # The source scale bar is retained, unlike the old invented optical microscope.
   s.g(ellipse(cx,yy+sz*.47,sz*.27,sz*.24,'none')+path(f'M{xx+sz*.22} {yy+sz*.28}h{sz*.55}',stroke=ORANGE,sw=5),'no-lattice');s.move('no-lattice',{'opacity':0},{'opacity':1},.3,.45)
  else:
   s.g(path(f'M{xx+sz*.1} {yy+sz*.25}h{sz*.55}',stroke=ORANGE,sw=5),'sample-focus');s.move('sample-focus',{'opacity':0},{'opacity':1},.22,.4)
 elif i in (15,16,19):
  yy=450 if p else 200;hh=720 if p else 550
  s.bg+=photo('field',0,yy,w,hh)
  texts={15:('Màu đỏ xuất hiện khi nước ra ngoài','Red develops as brine emerges'),16:('MUỐI CỔ ≠ TUỔI TỪNG GIỌT NƯỚC','ANCIENT SALTS ≠ AGE OF EACH DROP'),19:('NƯỚC MẶN · SẮT · BĂNG · KHÔNG KHÍ','BRINE · IRON · ICE · AIR')}
  s.g(rect(w*.08,yy+hh*.63,w*.84,110,'#0a2535',12)+s.text(cx,yy+hh*.63+46,texts[i],34,width=w*.78),'conclusion')
  s.move('conclusion',{'opacity':0},{'opacity':1},.15,.3,why='Resolve the narrated distinction over the observed field setting.')
 else:raise ValueError(i)
 # Every action layer must describe actual geometry; the lower keyline gives a visible reference.
 if not s.action:s.action=path(f'M{w*.08} {h*.7}H{w*.92}',stroke=BLUE,sw=3)
 return s

CHANGES=[('Full field photograph','The real photographed margin and deposit are located'),('A wider field view','The deposit is placed against the observed glacier face'),('Ice interior is opaque','A labelled qualitative cutaway reveals brine-bearing fractures'),('Dissolved chemistry is hidden','Enlarged salt and iron symbols move within brine'),('The field surface is visible','Signals are distinguished from the inferred water-bearing zone'),('Surface survey paths are marked','Conceptual radar pulses traverse the ice section'),('Liquid is confined within fractures','Brine markers progress toward the outlet'),('Two cooled samples retain liquid','Fresh-water crystals form while saline water retains liquid'),('Liquid and ice share a boundary','Growing ice releases heat into nearby material'),('A glacier face hides internal routes','The labelled pathway connects bed to margin'),('Oxygen-poor brine lies upstream','Air exposure is marked before colored particles form'),('Dissolved iron is initially dispersed','Iron-bearing aggregates develop after exposure'),('Rust is an everyday shortcut','An actual electron micrograph replaces the shortcut'),('The field sample is unexplained','Actual TEM nanosphere evidence is highlighted'),('A TEM particle is unresolved','The actual amorphous micrograph is examined without a false lattice'),('A deposit is observed','Surface color is distinguished from an invented red reservoir'),('The field setting is ancient','A graphic separates salt history from water-drop age'),('Reservoir shape is unresolved','Three qualitative alternatives appear within the section'),('Deposit texture is seen from afar','A close field crop reveals crust and erosion texture'),('The outlet photograph closes the loop','Four narrated materials reconnect in the field setting')]
def build():
 base.drawing=drawing;base.CHANGES=CHANGES
 for lang in ('vi','en'):
  for cut,indices in [('youtube',list(range(20))),('shorts/part-01',list(range(10))),('shorts/part-02',list(range(10,20)))]:
   if '--portraits-only' in sys.argv and cut=='youtube':continue
   p=R/lang/cut/'project';base.make_plan(p,indices)
   plan_path=p/'input-plan.json';plan=json.loads(plan_path.read_text())
   direction=plan['direction']
   direction['palettes']['ice-chemistry'].update(wall=BG,floor='#83705b',sky='#80bdd6',trim=ORANGE,meaning='Preserve original field/TEM pixels. Navy analytical background, shaded blue-white ice, brown bed, cyan brine, purple salt; orange denotes exposed iron-bearing material or an evidence guide, never lava.')
   direction['script']['limits']='Credited 2022 field photographs and electron micrographs are observations. Authored subsurface sections and chemical symbols are qualitative models, not radar data or measured reservoir geometry. Exact water age and reservoir form remain unresolved.'
   for setting in direction['sets'].values():
    setting['identity']+='; documentary source crops or original qualitative model'
    setting['layers']=['Licensed field/TEM pixels or authored ice/bed section','Narrated evidence guide, liquid path or phase change','Fixed heading, readable source credit and caption separation']
   for edition in plan['editions'].values():
    for beats in edition:
     for shot in beats:
      shot['acting']['continuity']='Field and TEM observations retain source pixels and scale bars; custom models remain explicitly schematic, with stable material colors.'
   plan_path.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(p/'summary.json',p,plan_path,None)
 print('Research-led documentary native plans composed; inspect before rendering all editions.')
if __name__=='__main__':build()
