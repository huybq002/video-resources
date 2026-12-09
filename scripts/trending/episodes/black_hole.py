#!/usr/bin/env python3
"""Authored black_hole documentary: NASA concepts, physical diagrams and measured speech."""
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
sp=importlib.util.spec_from_file_location('black_hole_author',ROOT/'scripts/trending/examples/black-hole/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/black-hole';MEDIA=json.loads((R/'media/manifest.json').read_text())
BG='#080f22';INK='#edf5ff';CYAN='#5edff1';GOLD='#ffca75';VIOLET='#c69aff';BLUE='#74b8ff';MUTED='#b2c2d9';PAPER='#e8eff5';DARK='#172c43'
SPACES=['disk-question', 'emitting-gas', 'causal-boundary', 'future-directions', 'exterior-escape', 'outside-resolution', 'model-assumptions', 'inward-future', 'causal-options', 'classical-limit', 'shadow-distinction', 'closing-boundary']
CHANGES=[('Unexplained luminous disk', 'Question distinguishes external gas from an absent material surface'), ('Lensed light wraps around a dark region', 'The emitting disk remains outside and is identified as simulation'), ('A spatial boundary is unmarked', 'A dashed horizon separates escaping and trapped signals without a wall'), ('Future directions are unclear', 'Time and radial axes define the future light cone'), ('An exterior cone has no selected path', 'An outward future ray escapes to larger radius'), ('The visible ring is unexplained', 'External light supplies the first local resolution'), ('The geometry is unspecified', 'The uncharged nonrotating model is bounded explicitly'), ('Cones straddle the horizon', 'Inside even the outward future edge points to smaller radius'), ('A path could appear to turn out', 'Alternative massive paths remain inside the inward cone'), ('The classical endpoint is hidden', 'The inward path ends at the limit of the classical model'), ('Shadow could be mistaken for the horizon', 'Lensed dark shadow and smaller horizon are distinct concepts'), ('A material surface was expected', 'External light and causal boundary resolve the opening')]
class Scene:
 def __init__(self,index,fmt,lang):
  self.i=index;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.lang=lang;self.en=lang=='en';self.cx=self.w*(.43 if self.p else .5);self.cy=835 if self.p else 480;self.rad=180 if self.p else 190
  # The sparse portrait boundary needs a visible blue field rather than a
  # near-black empty surround; retain the physically dark trapped region.
  self.bg=rect(0,0,self.w,self.h,'#182a46' if self.p and index==2 else BG);self.action='';self.fg='';self.overlay='';self.used=[];self.motions=[]
  rng=random.Random(402)
  for k in range(105):
   x=rng.uniform(0,self.w);y=rng.uniform(0,self.h);self.bg+=circle(x,y,rng.choice([.8,1,1.5,2]),['#334868','#667998','#9aa8bc'][k%3])
 def t(self,x,y,text,size=34,col=INK,width=None):return label(x,y,text[self.en] if isinstance(text,tuple) else text,size,col,width or self.w*(.70 if self.p else .83))
 def g(self,body,n):self.action+=group(body,n)
 def mv(self,n,a,b,start=0,end=1,reason='The narrated physical state progresses without resetting.',origin='50% 50%'):
  self.motions.append({'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':origin,'ease':'none','reason':reason})
 def reveal(self,body,n,start=.2):self.g(body,n);self.mv(n,{'opacity':0},{'opacity':1},start,min(.96,start+.18))
 def note(self,text):
  y=1180 if self.p else 835;self.overlay+=self.t(self.cx,y,text,30,MUTED,width=self.w*(.56 if self.p else .83))
 def picture(self,name,zoom=False):
  original=name
  if self.p:name+='-portrait'
  self.used.append(name);w,h=self.w,self.h
  if self.p:self.bg+=f'<image href="{MEDIA[name]["file"]}" x="0" y="440" width="930" height="650" preserveAspectRatio="xMidYMid meet"/>'
  else:self.bg+=f'<image href="{MEDIA[name]["file"]}" x="0" y="135" width="{w}" height="650" preserveAspectRatio="xMidYMid slice"/>'
  name=original
  self.overlay+=self.t(self.cx,1120 if self.p else 775,('Tranh mô phỏng · NASA GSFC/J. Schnittman' if name in ('hero','detail') else 'Tranh mô phỏng · NASA GSFC/J. Schnittman','Artist concept · NASA GSFC/J. Schnittman' if name in ('hero','detail') else 'Artist concept · NASA GSFC/J. Schnittman'),28,MUTED)
 def write(self,project,sid,before,after,narration):
  dest=project/'resources'/sid;dest.mkdir(parents=True,exist_ok=True);(project/'assets/documentary').mkdir(parents=True,exist_ok=True)
  for name in self.used:shutil.copyfile(R/'media'/(name+'.jpg'),project/MEDIA[name]['file'])
  self.overlay+=self.t(self.cx,330 if self.p else 92,A.HEAD[self.i][self.en],38 if self.p else 46)
  layers=[]
  for name,role,body in [('environment','background',self.bg),('physical-action','action',self.action),('depth','foreground',self.fg or rect(0,self.h*.96,self.w,self.h*.04,BG)),('annotations','overlay',self.overlay)]:
   f=dest/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}"><style>text{{paint-order:stroke fill;stroke:#080f22;stroke-width:2px;stroke-linejoin:round}}</style>{body}</svg>')
   a={'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original native scientific layout and causal geometry; NASA concept images explicitly credited and declared.'}
   used=[MEDIA[n] for n in self.used if MEDIA[n]['file'] in body]
   if used:a['raster_assets']=used
   layers.append(a)
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
def draw(i,fmt,lang,variant=0):
 s=Scene(i,fmt,lang);p=s.p;w,h=s.w,s.h;x=s.cx;y=790 if p else 460
 if i in (0,1,5,10,11):
  s.picture('hero')
  names={0:('PAS DE SURFACE','NO SOLID SURFACE'),1:('KHÍ NÓNG · ÁNH SÁNG BỊ BẺ CONG','HOT GAS · BENT LIGHT'),5:('ÁNH SÁNG ĐẾN TỪ NGOÀI','LIGHT ARRIVES FROM OUTSIDE'),10:('BÓNG ≠ CHÂN TRỜI','SHADOW ≠ HORIZON'),11:('RANH GIỚI · KHÔNG PHẢI VỎ','BOUNDARY · NOT A SHELL')}
  if i==0:names[0]=('BỀ MẶT VẬT CHẤT?','A MATERIAL SURFACE?')
  s.overlay+=s.t(x,440 if p else 200,names[i],32,INK)
  # A large light envelope moves from the visible exterior disk to the observer side.
  yy=960 if p else 650
  sx=w*.26;ex=w*.63;cx=w*.44
  s.g(path(f'M{sx} {yy}Q{cx} {yy-90} {ex} {yy-45}',stroke=GOLD,sw=9),'escaping-path');s.mv('escaping-path',{'opacity':.08},{'opacity':1},.02,.95)
  s.g(circle(sx,yy,18,GOLD),'light-packet')
  def point(t):return {'x':(1-t)**2*sx+2*(1-t)*t*cx+t*t*ex-sx,'y':-180*(1-t)*t-45*t*t}
  for k in range(24):s.mv('light-packet',point(k/24),point((k+1)/24),.02+.93*k/24,.02+.93*(k+1)/24)
  s.note(('Simulation NASA · pas une photographie' if False else 'Mô phỏng NASA · không phải ảnh chụp','NASA simulation · not a telescope image'))
 elif i==2:
  rr=220 if p else 240
  s.action+=circle(x,y,rr,'#01030b')+f'<circle cx="{x}" cy="{y}" r="{rr}" fill="none" stroke="{CYAN}" stroke-width="5" stroke-dasharray="15 15"/>'
  s.g(circle(x+rr*.5,y,20,GOLD),'inside-signal');s.mv('inside-signal',{'x':0},{'x':-rr*.65},.03,.95)
  s.g(circle(x+rr+55,y-80,20,CYAN),'outside-signal');s.mv('outside-signal',{'x':0,'y':0},{'x':150,'y':-150},.03,.95)
  s.overlay+=s.t(x,y+rr+85,('Nét đứt là ký hiệu ranh giới','Dashes mark a boundary'),32,CYAN)
  s.note(('Lát cắt không gian · không có tường vật chất','Spatial slice · no material wall'))
 else:
  # Painleve-Gullstrand-inspired local cones: dr/dT = -sqrt(rs/r) +/- 1.
  # Upward future and outward right. Cones are local tangent directions, not global rays.
  left=w*.12;right=w*.79;top=500 if p else 220;bottom=1030 if p else 680;horizon=w*.46
  s.action+=rect(left,top,horizon-left,bottom-top,'#201a35',10)+path(f'M{left} {bottom}H{right}M{right-20} {bottom-12}L{right} {bottom}L{right-20} {bottom+12}',stroke=MUTED,sw=4)+path(f'M{left} {bottom}V{top}m-12 20L{left} {top}l12 20',stroke=MUTED,sw=4)
  s.action+=f'<path d="M{horizon} {top}V{bottom}" stroke="{CYAN}" stroke-width="4" stroke-dasharray="14 13"/>'
  s.overlay+=s.t(w*.36,460 if p else 180,('TƯƠNG LAI ↑ · BÁN KÍNH →','FUTURE ↑ · RADIUS →'),30,MUTED)
  s.overlay+=s.t(horizon,bottom+60,('Chân trời','Horizon'),28,CYAN,width=w*.4)
  positions=[(w*.68,1.7)] if i in (3,4) else [(w*.65,1.6),(horizon,1),(w*.33,.58)] if i in (6,7) else [(w*.36,.65)]
  for k,(px,rad) in enumerate(positions):
   py=bottom-100;dy=205 if p else 200;factor=85 if p else 115
   a=px-factor*(1+rad**-.5);b=px+factor*(1-rad**-.5)
   body=poly([(px,py),(a,py-dy),(b,py-dy)],'#244b65')+path(f'M{px} {py}L{a} {py-dy}M{px} {py}L{b} {py-dy}',stroke=CYAN,sw=6)
   s.reveal(body,'cone'+str(k),.02+k*.12)
   endpoint=b if i in (3,4,6,7) else (a+b)/2
   s.g(circle(px,py,20,GOLD),'future-path'+str(k));s.mv('future-path'+str(k),{'x':0,'y':0},{'x':endpoint-px,'y':-dy},.04,.95)
   if i==8:
    s.g(path(f'M{px} {py}Q{px-30} {py-90} {(a+b)/2} {py-dy}',stroke=GOLD,sw=9),'turned-path');s.mv('turned-path',{'opacity':.08},{'opacity':1},.04,.95)
  if i==9:
   s.overlay+=s.t(x,top+48,('r = 0 · giới hạn cổ điển','r = 0 · classical limit'),30,GOLD)
  s.note(('Nón cục bộ · sơ đồ tọa độ','Local coordinate cones · schematic'))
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
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'black-hole-{i:02d}-{v}'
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
   # Hero/art push is restrained; analytical view stays stable to preserve labels.
   if i in (0,1,5,10,11):graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*.12},'to':{'cx':.5,'cy':.5,'zoom':1+cb*.12},'reason':'Approach the documented artist-concept subject without losing its credit or fixed scientific labels.'}
   elif i in (3,4,7,8,9):graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.08},'reason':'Inspect the cone edges and causal alternatives; axis and epistemic labels remain fixed.'}
   else:graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.015},'reason':'A slight approach keeps the evolving causal boundary legible; no measured geometry or new viewpoint is claimed.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,10,12,18) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'cosmic-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#c9e8ff','intensity':.01,'reason':'NASA emitting-disk pixels retain their highlights; causal diagrams are symbolic.'},'camera':{'view':'front','axis':'neutral','reason':'Keep a clear native relation between emitting gas, causal boundary and future directions.'},'acting':{'intent':after,'eyeline':'Follow the future-directed paths and separate external light from the causal horizon.','continuity':'One physical process progresses; NASA concepts remain explicitly labeled and symbolic curves never become literal wires.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Change of physical scale, event date or evidence question motivates this cut; the action does not restart.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' episode-specific native scientific setting','continuity':'Warm external emitting gas, cyan symbolic horizon and local null directions, gold causal signal; purple trapped region.','layers':['Cosmic field, credited NASA artist concept or native analytical backdrop','Authored causal boundary, local null cones and external light geometry','Fixed readable heading, epistemic limit and source credit']} for i in indices},'palettes':{'cosmic-evidence':{'wall':BG,'floor':'#16283d','sky':'#141329','trim':CYAN,'meaning':'Warm accretion-gas emission, cyan causal boundary/null edges, gold signals, purple trapped region; NASA source colors retained.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'A bright ring is visible but no material surface exists.','mechanism':'A causal horizon bounds signals; PG local cones have inward future null directions inside a Schwarzschild horizon.','payoff':summary['retention']['resolution'],'limits':'Schwarzschild nonrotating uncharged classical model; local cones are not global photon trajectories; NASA simulation is not a telescope observation. The singularity is a limit of classical theory.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':CYAN,'listener_color':GOLD},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(12)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/black-hole/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Preserve initial narration during picture revisions'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
