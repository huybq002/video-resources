#!/usr/bin/env python3
"""Original cryogenic glassware and magnified surface-film illustration."""
import sys,json,math,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
sp=importlib.util.spec_from_file_location('superfluid_author',ROOT/'scripts/trending/examples/superfluid/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/superfluid';BG='#24283e';INK='#f8f3ef';GLASS='#c0d4e5';FILM='#d9a1ff';MUTED='#c4ccda';HOT='#ffbe79'
SPACES=['escaping-cup','cryogenic-dewar','temperature-scale','two-fluid-volume','adsorbed-film','over-rim-path','raised-cup','falling-droplet','driving-conditions','narrow-channel','film-interruption','resolved-film']
CHANGES=[('An intact glass cup contains clear helium','A connected surface path and falling drop reveal escape without a hole'),('A bucket sits inside a cold glass dewar','The cooled sample crosses the bounded lambda threshold'),('The low temperature is initially unfamiliar','Absolute zero and the 2.17K operating region are separated'),('One helium volume is established','Coexisting normal and superfluid schematic components have different mobility'),('A glass wall is seen edge on','An exaggerated adsorbed film runs parallel to the solid surface'),('The whole over-rim route is established','Tracer follows inner wall, rounded rim and exterior wall'),('The cold bucket is raised from a bath','A continuous wall film connects the inner reservoir to the lower outlet'),('A small amount collects below the cup','A drop detaches and reaches the lower bath while the inner level decreases'),('A height and cold condition are established','A finite draining reservoir rules out a self-powered closed cycle'),('A connected microscopic channel is visible','Flow passes the channel, then vortex symbols mark a limited-flow regime'),('Film approaches a protected sensor','A local warm segment leaves a dry interruption before the sensor'),('An intact cup and surface path remain','Finite film transport over the rim resolves the escape question')]
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.en=lang=='en';self.cx=self.w*(.43 if self.p else .5);self.cy=800 if self.p else 470;self.action='';self.overlay='';self.fg='';self.motions=[]
  self.bg=rect(0,0,self.w,self.h,BG)
 def t(self,x,y,t,size=32,col=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,col,width or self.w*(.66 if self.p else .8))
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.02,end=.98,reason='A narrated film, level or droplet evolves along its actual surface path.'):
  self.motions.append({'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':reason})
 def note(self,t):self.overlay+=self.t(self.cx,1220 if self.p else 830,t,28,MUTED)
 def write(self,project,sid,before,after,narration):
  dest=project/'resources'/sid;dest.mkdir(parents=True,exist_ok=True);self.overlay+=self.t(self.cx,330 if self.p else 92,A.HEAD[self.i],36 if self.p else 44)
  layers=[]
  for n,role,b in [('laboratory','background',self.bg),('glass-and-film','action',self.action),('front-reflections','foreground',self.fg or '<g/>'),('annotations','overlay',self.overlay)]:
   f=dest/(n+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}"><style>text{{paint-order:stroke fill;stroke:#24283e;stroke-width:1.5px;stroke-linejoin:round}}</style>{b}</svg>');layers.append({'id':n,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original researched cryostat/bucket/film illustration; Usami et al methods and publicly viewed Rudnick thumbnails. No external pixels reused. Film thickness/color exaggerated and labeled.'})
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
_ellipse=ellipse
def ellipse(x,y,rx,ry,c,stroke=None,sw=2):
 b=_ellipse(x,y,rx,ry,c)
 return b.replace('/>',f' stroke="{stroke}" stroke-width="{sw}"/>') if stroke else b
def arrow(x,y,dx,dy,c=FILM):
 z=math.hypot(dx,dy);u,v=dx/z,dy/z;xx,yy=x+dx,y+dy
 return path(f'M{x} {y}L{xx} {yy}M{xx-u*17-v*9} {yy-v*17+u*9}L{xx} {yy}L{xx-u*17+v*9} {yy-v*17-u*9}',stroke=c,sw=5)
def glass(x,y,w,h):
 # Native section: rounded glass walls, open elliptical lip, pale transmitted reflections.
 return f'<defs><linearGradient id="glass-{int(x)}" x1="0" x2="1"><stop stop-color="#adcede" stop-opacity=".08"/><stop offset=".12" stop-color="#e4f4ff" stop-opacity=".36"/><stop offset=".3" stop-color="#7995ac" stop-opacity=".09"/><stop offset=".8" stop-color="#d5ecfa" stop-opacity=".10"/><stop offset="1" stop-color="#e5f6ff" stop-opacity=".5"/></linearGradient></defs>'+path(f'M{x} {y}V{y+h-22}Q{x} {y+h} {x+22} {y+h}H{x+w-22}Q{x+w} {y+h} {x+w} {y+h-22}V{y}',c=f'url(#glass-{int(x)})',stroke=GLASS,sw=6)+ellipse(x+w/2,y,w/2,18,'none',GLASS,5)+path(f'M{x+12} {y+32}V{y+h-32}M{x+w-13} {y+32}V{y+h-32}',stroke='#ffffff65',sw=3)
def bucket(s,film=True):
 w=520 if s.p else 620;h=300 if s.p else 340;x=s.cx-w/2;y=s.cy-h/2
 # Shaded bath and upper support frame identify experimental rather than domestic use.
 b=ellipse(s.cx,y+h+200,w*.78,28,'#8aacc525')+glass(x-85,y-130,w+170,h+330)+rect(x-80,y+h+180,w+160,38,'#a2cadd30')+ellipse(s.cx,y+h+180,(w+160)/2,20,'#c0dbe833')
 b+=path(f'M{x+45} {y-180}V{y-20}M{x+w-45} {y-180}V{y-20}',stroke='#a2afbd',sw=9)+rect(x-110,y-190,w+220,18,'#707f95')
 b+=glass(x,y,w,h)+group(rect(x+10,y+h*.5,w-20,h*.5-8,'#b8d6e31a'),'cup-liquid')+group(ellipse(s.cx,y+h*.5,w/2-12,15,'#badce52a',GLASS,2),'cup-surface')
 if film:
  # Continuous route is inside left wall, over the lip, down outside and to underside.
  film_start=y+h*.52+(35 if s.i in (7,8,11) else 0)
  d=f'M{x+18} {film_start}V{y+8}Q{x+18} {y-18} {x+2} {y-18}Q{x-14} {y-18} {x-14} {y+8}V{y+h-16}Q{x-14} {y+h+22} {x+25} {y+h+22}H{s.cx}'
  b+=path(d,stroke=FILM,sw=8)
  pts=[(x+18,film_start),(x+18,y+8),(x+2,y-18),(x-14,y+8),(x-14,y+h-16),(x+25,y+h+22),(s.cx,y+h+22)]
  for j,(ax,ay) in enumerate(pts[:-1]):
   bx,by=pts[j+1];n='film-tracer';
   if j==0:s.g(circle(ax,ay,11,'#fff2fc'),n)
   # Relative transforms from the initial point, with sequential nonoverlapping intervals.
   sx,sy=pts[0];s.mv(n,{'x':ax-sx,'y':ay-sy},{'x':bx-sx,'y':by-sy},j/6,(j+1)/6)
 s.action=b+s.action
 return x,y,w,h
def draw(i,fmt,lang,v=0):
 s=Scene(i,fmt,lang);x=s.cx;y=s.cy
 if i in (0,1,2,5,6,7,8,11):
  bx,by,w,h=bucket(s,i not in (1,2))
  if i in (0,7,11):
   s.g(path(f'M{x} {by+h+25}C{x-30} {by+h+63} {x-18} {by+h+80} {x} {by+h+80}C{x+18} {by+h+80} {x+30} {by+h+63} {x} {by+h+25}',c='#d9e9f4',stroke='#fff6ff',sw=2),'drop');s.mv('drop',{'y':0},{'y':95},.55,.96)
  if i in (7,8,11):
   lowered=(h*.5-8-35)/(h*.5-8);s.mv('cup-liquid',{'scaleY':1 if i==7 else lowered},{'scaleY':lowered},.1,.95);s.motions[-1]['origin']='50% 100%';s.mv('cup-surface',{'y':0 if i==7 else 35},{'y':35},.1,.95)
  if i in (1,2):
   s.overlay+=s.t(x,by+h+90,('T < 2,17 K','T < 2.17 K'),42,FILM)
   s.g(rect(bx+w+50,by+30,60,180,'#9778b5'),'cooling');s.mv('cooling',{'scaleY':1},{'scaleY':.25})
  if i==8:s.overlay+=s.t(x,by+h+95,('Hệ lạnh cần năng lượng','Cooling requires energy'),30,HOT)
  s.note(('Mặt cắt minh họa · màng phóng đại','Illustrated section · film exaggerated') if i not in (1,2) else ('Heli thật trong suốt · hệ lạnh chuyên dụng','Real helium is clear · cryogenic apparatus'))
 elif i==3:
  s.action+=glass(x-260,y-170,520,350)
  for j in range(12):
   xx=x-200+(j%4)*125;yy=y-110+(j//4)*100
   s.g(circle(xx,yy,15,FILM),'super'+str(j));s.mv('super'+str(j),{'x':0},{'x':35},.03,.95)
   s.action+=circle(xx+36,yy+25,12,'#96a8bb')
  s.overlay+=s.t(x,y+270,('Hai thành phần cùng một thể tích','Both components share one volume'),30)
  s.note(('Ký hiệu mô hình · không phải ảnh nguyên tử','Model symbols · not imaged atoms'))
 elif i==4:
  s.action+=rect(x-300,y-250,240,500,'#8ca4ba')+rect(x-60,y-250,90,500,FILM)+path(f'M{x-280} {y-230}V{y+230}',stroke='#eaf7ff',sw=4)
  for j in range(5):
   s.g(circle(x-15,y+210-j*80,20,'#ffffff'),'layer'+str(j));s.mv('layer'+str(j),{'y':0},{'y':-110})
  s.overlay+=s.t(x-180,y-285,('Kính','Glass'),36,GLASS,width=240)+s.t(x+170,y+70,('Màng heli','Helium film'),36,FILM,width=240)+path(f'M{x+25} {y+25}L{x+90} {y+55}',stroke=FILM,sw=3)
  s.note(('Bề dày phóng đại · cỡ chục nm','Thickness exaggerated · tens of nm'))
 elif i==9:
  s.action+=rect(x-310,y-160,620,130,'#8ca4ba')+rect(x-310,y+40,620,130,'#8ca4ba')
  for j in range(5):
   s.g(circle(x-260+j*95,y+5,12,FILM),'channel'+str(j));s.mv('channel'+str(j),{'x':0},{'x':145},.02,.95)
  s.g(path(f'M{x+190} {y-8}c70 -80 130 50 50 70c-50 5 -60 -50 -15 -45',stroke=HOT,sw=5),'vortex');s.mv('vortex',{'opacity':0},{'opacity':1},.55,.9)
  s.note(('Khe và xoáy là sơ đồ · không chung tỷ lệ','Channel and vortex schematic · not to scale'))
 else:
  s.action+=rect(x-310,y-80,620,120,'#8ca4ba')+path(f'M{x-310} {y-90}H{x-35}M{x+95} {y-90}H{x+310}',stroke=FILM,sw=10)
  s.g(path(f'M{x-35} {y-90}H{x+95}',stroke=FILM,sw=10),'bridge');s.mv('bridge',{'opacity':1},{'opacity':0},.01,.99)
  for j in range(3):
   s.g(arrow(x+j*50-35,y-280,0,100,HOT),'warming'+str(j));s.mv('warming'+str(j),{'y':0},{'y':85},.01,.99)
  # Large qualitative vapor markers reveal evaporation; not imaged helium atoms.
  for j in range(7):
   s.g(circle(x-55+j*27,y-100-(j%3)*40,30,'#eed9f0'),'evaporating'+str(j));s.mv('evaporating'+str(j),{'y':0,'scale':.45,'opacity':.95},{'y':-240-j*12,'scale':1.4,'opacity':.15},.01,.99)

  s.action+=rect(x+215,y-190,80,80,'#cad7df')
  s.overlay+=s.t(x,y+170,('Đoạn nóng làm bay hơi màng','A warm segment evaporates the film'),30,HOT)
  s.note(('Sơ đồ chặn màng · cảm biến ở phía sau','Film-stop schematic · sensor beyond the gap'))
 if i in (0,1,2,5,6,7,8,11):s.fg=path(f'M{bx-70} {by-80}V{by+h+180}',stroke='#e4f4ff55',sw=3)
 elif i==3:s.fg=path(f'M{x-248} {y-140}V{y+140}',stroke='#e4f4ff55',sw=3)
 elif i==4:s.fg=path(f'M{x-280} {y-230}V{y+230}',stroke='#e4f4ff55',sw=3)
 elif i==9:s.fg=path(f'M{x-310} {y-160}H{x+310}',stroke='#e4f4ff55',sw=3)
 else:s.fg=path(f'M{x-310} {y+40}H{x+310}',stroke='#e4f4ff55',sw=3)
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
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'superfluid-{i:02d}-{v}'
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
   graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.015},'reason':'Keep the full connected film path, glass support and outlet visible while fluid moves.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,4,10) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'cosmic-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#eef2ff','intensity':.01,'reason':'Laboratory overhead illumination reflects on glass edges; film tracer color is symbolic.'},'camera':{'view':'front','axis':'neutral','reason':'Keep a clear native relation between wall, film, rim, outlet and lower bath.'},'acting':{'intent':after,'eyeline':'Follow the connected film and dropping helium.','continuity':'Continuous film flow progresses on the surface; symbols are not measured particles.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Change between cryostat, surface magnification and flow limitation motivates the cut.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' researched cryogenic illustration','continuity':'Clear glass and helium, violet exaggerated film, metal supports, connected inner-rim-outer path.','layers':['Shaded laboratory and cold bath','Original glass wall, moving film, droplets and channels','Fixed text-only labels and limits']} for i in indices},'palettes':{'cosmic-evidence':{'wall':BG,'floor':'#30354d','sky':BG,'trim':FILM,'meaning':'Clear helium and silver glass; violet only exaggerated film, amber local warmth. No global saturation shifts.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Helium leaves an intact open cup without passing through glass.','mechanism':'A continuous adsorbed superfluid film passes over the rim and down the exterior under cryogenic conditions.','payoff':summary['retention']['resolution'],'limits':'Film thickness/color exaggerated; physical helium clear. Finite-temperature normal component, critical velocity and cryogenic driving conditions remain. No perpetual motion.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':FILM,'listener_color':HOT},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(12)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/superfluid/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Preserve initial narration during picture revisions'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
