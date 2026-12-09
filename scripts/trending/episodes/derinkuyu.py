"""Original researched rock-cut architectural illustration, native in both aspects."""
import sys,json,math,random,importlib.util,shutil,base64,io
from PIL import Image,ImageOps
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
sp=importlib.util.spec_from_file_location('author',ROOT/'scripts/trending/examples/derinkuyu/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/derinkuyu';BG='#211c19';INK='#fff3d8';HOT='#dfb375';GAS='#8ed9da'
SPACES=['cellar-reveal','carved-routes','scale-evidence','vent-shaft','well-stores','communal-chamber','rolling-stone','connected-refuge','lasting-work']
CHANGES=[('A dark opening lies behind a cellar edge','Opening exposes a descending rock-cut passage; anecdotal opening is not historical footage'),('Rock chambers are connected by narrow routes','A route marker descends between unequal rooms rather than apartment slabs'),('Popular figures contrast with the official description','An eight-level visitor description is distinguished from unverified total capacity'),('A surface shaft connects lateral chambers','Air symbols pass down the shaft and into connected spaces without crossing solid rock'),('A well and storage chamber have separate roles','A bucket rises along its rope beside fixed jars and stores'),('A communal room opens into side recesses','An architectural inspection reveals carved supports and an illustrative church plan'),('A stone disk rests in a side recess','Disk rolls across a supported passage opening while air shaft remains separate'),('A section exposes connected infrastructure','Air, water, storage and defensive access remain different connected systems'),('The tunnel leads toward surface light','Inspection returns to the carved passage; infrastructure answers how refuge supports life')]
def line(x,y,xx,yy,c=HOT,sw=4):return path(f'M{x} {y}L{xx} {yy}',stroke=c,sw=sw)
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.cx=self.w*(.44 if self.p else .5);self.cy=810 if self.p else 475;self.en=lang=='en';self.action='';self.overlay='';self.fg=path(f'M25 {self.cy-260}L65 {self.cy-200}L50 {self.cy+220}L20 {self.cy+280}Z',c='#80684e');self.bg=rect(0,0,self.w,self.h,BG);self.motions=[]
 def t(self,x,y,t,size=34,col=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,col,width or self.w*(.68 if self.p else .8))
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.02,end=.98,reason='The narrated architectural object changes state; inspection reveals its function.'):
  self.motions.append({'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':reason})
 def note(self,t):self.overlay+=self.t(self.cx,1185 if self.p else 830,t,30,'#e6cbb0')
 def write(self,p,sid,before,after,narration):
  self.overlay+=self.t(self.cx,350 if self.p else 95,A.HEAD[self.i],36 if self.p else 44)
  d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[]
  for n,role,b in [('sandstone-field','background',self.bg),('carved-architecture','action',self.action),('near-rock','foreground',ellipse(self.cx,self.cy+300,320 if self.p else 575,14,'#665039')),('reading','overlay',self.overlay)]:
   if hasattr(self,'photo_key') and role=='action':
    image=d/'field-photo.jpg';image.write_bytes(self.photo_payload)
    b=b.replace('FIELD_PHOTO_LOCAL',str(image.relative_to(p)))
   f=d/(n+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':n,'role':role,'svg_asset':str(f.relative_to(p)),'provenance':('Photograph by astique, CC BY-SA 2.0; cropped/resized. See research/astique-assets.json and photo-credits.md. Contemporary field photography, not 1963 footage.' if hasattr(self,'photo_key') and role=='action' else 'Original architectural diagram after viewed Turkish Culture Portal photos ref0-2; schematic, not measured plan. Original non-photo layers.')})
  if hasattr(self,'photo_key'):
   a=json.loads((R/'research/astique-assets.json').read_text())[self.photo_key]
   layers[1]['raster_assets']=[{'file':str((d/'field-photo.jpg').relative_to(p)),'source':a['foreign_landing_url'],'creator':'astique','license':'CC BY-SA 2.0, https://creativecommons.org/licenses/by-sa/2.0/','adaptation':'Aspect-specific crop and resizing; static photographic inspection, not recreated discovery. Final adaptations CC BY-SA 4.0.','sha256':digest(d/'field-photo.jpg')}]
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
def tunnel(s):
 x=s.cx;y=s.cy;w=640 if s.p else 1260;h=610 if s.p else 550
 s.action+=rect(x-w/2,y-h/2,w,h,'#b99b78')
 rng=random.Random(24)
 for k in range(440):
  xx=x+rng.uniform(-w/2,w/2);yy=y+rng.uniform(-h/2,h/2);s.action+=ellipse(xx,yy,rng.uniform(2,10),rng.uniform(1,5),['#65523c55','#ead5ac55','#80684b55'][k%3])
 for k in range(7):
  a=k/7;rw=w*(1-a*.76)/2;rh=h*(1-a*.60)/2;cy=y+a*55+math.sin(k*2)*8
  d=f'M{x-rw} {y+h/2}V{cy+rh*.15}Q{x-rw+12*math.sin(k)} {cy-rh+15*math.cos(k)} {x} {cy-rh}Q{x+rw-18*math.cos(k)} {cy-rh+12*math.sin(k)} {x+rw} {cy+rh*.15}V{y+h/2}Z'
  s.action+=path(d,c=['#af906b','#9e805b','#8c704f','#775f43','#66523b','#514332','#342e25'][k],stroke='#d3b78b',sw=3)
 s.action+=path(f'M{x-95} {y+120}Q{x-100} {y-100} {x} {y-100}Q{x+100} {y-100} {x+95} {y+120}Z',c='#f4d598')
 for k in range(6):
  yy=y+145+k*27;s.action+=line(x-90-k*26,yy,x+90+k*26,yy,'#d7bb8f',5)
 s.g(ellipse(x,y+20,85,150,'#ffe4ad44'),'opening-light');s.mv('opening-light',{'scale':.4,'opacity':.15},{'scale':1.5,'opacity':.7},reason='Light reveals the descending aperture; illustrative inspection illumination, not ancient electric lighting.')
 s.note(('Illustration architecturale · pas un relevé','Architectural illustration · not a survey') if s.en else ('Minh họa kiến trúc · không phải bản đo','Architectural illustration · not a survey'))
def section(s,mode):
 x=s.cx;y=s.cy;left=x-(320 if s.p else 580);width=640 if s.p else 1160;top=y-300;bottom=y+310;shaft=x-20
 s.action+=rect(left,top,width,610,'#9e815e')+rect(left,top-18,width,18,'#d8b783')
 rng=random.Random(7)
 for k in range(180):s.action+=ellipse(left+rng.random()*width,top+rng.random()*610,4+rng.random()*8,2+rng.random()*3,'#68543d55')
 s.action+=rect(shaft-25,top,50,610,'#221e1a')
 for row in range(4):
  yy=top+85+row*140
  for side in [-1,1]:
   xx=shaft+side*(160 if s.p else 300);ww=(145 if s.p else 285)+(row%3)*18+(22 if side<0 else 0);xx+=side*((row%2)*17)
   s.action+=rect(xx-ww/2,yy-34,ww,80,'#30261d',24)+rect(min(xx,shaft),yy-7,abs(xx-shaft),23,'#30261d')
   # Side recesses and floor-level storage marks give the close inspection information.
   for niche in range(3):
    nx=xx-ww*.32+niche*ww*.3;s.action+=rect(nx,yy-25,ww*.12,24,'#756046',8)+ellipse(nx+ww*.06,yy+34,ww*.055,7,'#bc986c')
 if mode in ('air','all'):
  for j in range(5):
   yy=top+30+j*95;s.g(path(f'M{shaft-12} {yy}v50m-10-12l10 12 10-12',stroke=GAS,sw=8),f'air{j}');s.mv(f'air{j}',{'y':0},{'y':210},reason='Schematic air exchange along an open shaft, not measured direction or flow rate.')
  for side in [-1,1]:
   for row in range(3):
    yy=top+85+row*140;start=shaft+side*30
    s.g(path(f'M{start} {yy}h{side*55}m{-side*10}-8l{side*10} 8 {-side*10} 8',stroke=GAS,sw=6),f'branch{side}-{row}');s.mv(f'branch{side}-{row}',{'x':0},{'x':side*65},reason='Schematic air exchange enters lateral openings; no measured flow rate.')
 if mode in ('route','all','scale'):
  s.g(circle(shaft,top+35,17,'#ffdc8e'),'route');s.mv('route',{'y':0},{'y':530},reason='Trace the schematic route from surface into connected unequal chambers, not a falling person.')
 s.note(('Mặt cắt giản lược · không đúng tỷ lệ','Simplified section · not to scale'))
def photo(s,key):
 # Actual licensed contemporary field image: no fabricated historic reenactment.
 f=R/'research'/f'astique-{key}.jpg';im=Image.open(f).convert('RGB')
 pw,ph=((410,620) if key==6 else ((780,620) if s.p else (1500,620)))
 im=ImageOps.fit(im,(pw,ph),method=Image.Resampling.LANCZOS,centering=(.5,.5))
 b=io.BytesIO();im.save(b,format='JPEG',quality=94);s.photo_payload=b.getvalue()
 top=510 if s.p else 180
 s.action=f'<image x="{s.cx-pw/2}" y="{top}" width="{pw}" height="{ph}" href="FIELD_PHOTO_LOCAL"/>'
 s.action=group(s.action,'field-photo');s.motions=[];s.mv('field-photo',{'x':0},{'x':-20},reason='Inspect a static contemporary photograph; the image crop moves, no archaeological object is claimed to move.');s.overlay=''
 s.note(('Ảnh thực địa hiện đại · astique · CC BY-SA 2.0','Modern field photograph · astique · CC BY-SA 2.0'))
 s.photo_key=key

def draw(i,fmt,lang,v=0):
 s=Scene(i,fmt,lang);x=s.cx;y=s.cy
 if i in (0,8):tunnel(s)
 elif i in (1,2,3,7):
  section(s,{1:'route',2:'scale',3:'air',7:'all'}[i])
  if i==2:s.overlay+=s.t(x,470 if s.p else 205,('Nguồn chính thức: 8 tầng','Official account: 8 levels'),34,INK if s.p else '#211c19')+s.t(x,420 if s.p else 155,('18 / 20.000: không phải kiểm đếm','18 / 20,000: not a census'),32,INK)
 elif i==4:
  floor=y+270;ww=620 if s.p else 1150;s.action+=rect(x-ww/2,y-260,ww,540,'#a98861',100)+rect(x-ww/2,floor,ww,15,'#d7b987')
  wx=x-150;s.action+=rect(wx-55,y-200,110,470,'#302a24')+rect(wx-53,floor-80,106,80,'#62b4c4')
  s.g(path(f'M{wx-32} {y+180}h64l-8 55h-48Z',c='#c79963',stroke='#f0d2a5',sw=4)+line(wx,y+180,wx,y-210,'#e6ceb0',4),'bucket');s.mv('bucket',{'y':0},{'y':-290},reason='Functional well illustration raises a supported bucket, not an asserted archaeological mechanism.')
  for j in range(3):
   xx=x+40+j*65;s.action+=ellipse(xx,floor-48,32,48,'#c88f57')+ellipse(xx,floor-90,22,8,'#ead0a4')
  s.note(('Giếng và kho · minh họa chức năng','Well and stores · functional illustration'))
 elif i==5:
  tunnel(s);s.g(path(f'M{x-45} {y-110}h90v90h90v90h-90v90h-90v-90h-90v-90h90Z',c='#efc68d',stroke='#674d35',sw=7),'church-plan');s.mv('church-plan',{'opacity':.05,'scale':.5},{'opacity':.95,'scale':1},reason='Reveal a schematic cruciform church plan; not a copied or measured excavation map.')
 elif i==6:
  floor=y+230;rad=210;s.action+=rect(x-320,y-250,640,490,'#a78c68',50)+rect(x+50,y-190,220,420,'#1d1a17',80)+line(x-320,floor,x+320,floor,'#e1c394',12)
  disk=circle(x-165,floor-rad,rad,'#8b775d')+circle(x-165,floor-rad,rad-15,'none')+circle(x-165,floor-rad,22,'#30291f')
  for a in range(12):disk+=line(x-165+math.cos(a)*145,floor-rad+math.sin(a)*145,x-165+math.cos(a)*158,floor-rad+math.sin(a)*158,'#b49a73',4)
  s.g(disk,'stone-door');s.mv('stone-door',{'x':0,'rotation':0},{'x':320,'rotation':108},reason='A round stone rolls from side recess across the passage with its base on the floor; schematic inside view.')
  s.note(('Cửa chặn lối · sơ đồ nhìn từ trong','Passage closure · schematic inside view'))
 # Use observed architecture for site experience; diagrams explain hidden relations.
 if i==0:photo(s,0 if v==0 else 1)
 elif i==1 and v==0:photo(s,4)
 elif i==5:photo(s,4)
 elif i==6 and v==0:photo(s,6)
 elif i==8:photo(s,1 if v==0 else 2)
 return s

def make_plan(project,indices):
 summary=json.loads((project/'summary.json').read_text());timeline=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,i in enumerate(indices):
  start=timeline['cues'][local]['startMs'];end=timeline['cues'][local+1]['startMs'] if local+1<len(indices) else timeline['durationMs'];dur=end-start
  divisions=[(0,1)]
  points=[0]
  if local==0 and dur>3000:points.append(2400/dur)
  remaining=1-points[-1];count=max(1,math.ceil(dur*remaining/10000));base=points[-1]
  points.extend(base+remaining*k/count for k in range(1,count+1))
  if i==6:points=[0,.25,1]
  divisions=list(zip(points,points[1:]))
  authored=[]
  for v,(ca,cb) in enumerate(divisions):
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'derinkuyu-{i:02d}-{v}'
   if (ca or cb<1) and not (i==6 and v==1):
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
   if hasattr(s,'photo_key'):
    before='Contemporary field photograph shows carved stone, actual recesses and modern inspection lighting'
    after='Inspection reveals observed surface texture and spatial depth; separate diagram cuts explain function'
   graph=s.write(project,sid,before,after,summary['beats'][local]['narration'])
   graph['picture_viewport']=[0,500 if s.p else 175,s.w,650 if s.p else 625]
   # Authored inspection: exterior opening -> vault; full section -> branch details;
   # cistern -> lifting bucket; closure -> stone/floor contact. Text remains fixed.
   target={0:(.5,.46,1.30),1:(.56,.46,1.28),2:(.48,.48,1.22),3:(.5,.46,1.30),4:(.43,.48,1.24),5:(.5,.46,1.24),6:(.54,.48,1.16),7:(.5,.46,1.22),8:(.5,.43,1.32)}[i]
   def viewpoint(f):return {'cx':.5+(target[0]-.5)*f,'cy':.5+(target[1]-.5)*f,'zoom':1+(target[2]-1)*f}
   graph['camera_path']={'from':viewpoint(ca),'to':viewpoint(cb),'reason':'Inspect the opening and carved vault, then branch recesses, shaft connections or supported object contacts; reading overlays stay fixed. Progress is preserved across subdivisions.'}

   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,4,10) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'carved-stone','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#eef2ff','intensity':.01,'reason':'Illustrative warm inspection light reveals rock-cut surfaces; cyan air and turquoise water are schematic.'},'camera':{'view':'front','axis':'neutral','reason':'Separate rock, room, narrow passage and shaft; inspect actual architectural function in each native aspect.'},'acting':{'intent':after,'eyeline':'Follow route, airflow, bucket or supported closing disk.','continuity':'Carved chambers, grounded objects and separate shafts preserve architectural relations; illustrative section not surveyed geometry.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Move from passage inspection to room function and connected infrastructure.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' researched rock-cut architectural illustration','continuity':'Sandstone rock, dark excavated recesses, warm inspection light, cyan air and turquoise water.','layers':['Rock field','Carved spaces and functional objects','Near rock and separate text-only reading']} for i in indices},'palettes':{'carved-stone':{'wall':BG,'floor':BG,'sky':BG,'trim':GAS,'meaning':'Warm sandstone and readable dark recesses, cyan air and turquoise water; source distinction in text only.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][0]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'An underground refuge must restrict entry while maintaining life.','mechanism':'Ventilation, water, provisions and controlled passages support shelter.','payoff':summary['retention']['resolution'],'limits':'Original schematic architecture not a measured map. Eight-level official description distinguished from popular18/20000 and unconfirmed rediscovery details.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':GAS,'listener_color':HOT},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)

def build():
 for lang in ['vi','en']:
  master=R/lang/'youtube/project'
  make_plan(master,list(range(len(A.TEXT))))
  p=R/lang/'portrait/project';p.mkdir(parents=True,exist_ok=True)
  for n in ['voiceover.wav','voice.json','timeline.json']:
   shutil.copyfile(master/n,p/n)
  d=json.loads((master/'summary.json').read_text());d['video_format']='tiktok';(p/'summary.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');make_plan(p,list(range(len(A.TEXT))))
if __name__=='__main__':build()
