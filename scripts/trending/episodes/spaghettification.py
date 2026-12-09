#!/usr/bin/env python3
"""Authored tidal tensor demonstration with native local freely-falling frames."""
import sys,json,math,random,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
sp=importlib.util.spec_from_file_location('tidal_author',ROOT/'scripts/trending/examples/spaghettification/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/spaghettification'
BG='#080f20';INK='#f0f5ff';CYAN='#6ce3df';GOLD='#ffc678';MUTED='#b8cbe2';BLUE='#6b97e9'
SPACES=['weightless-paradox','inward-gradient','falling-center','convergent-trajectories','absolute-inward','binding-failure','mass-question','distance-cube','horizon-comparison','crossing-and-deeper','stellar-evidence','tidal-resolution']
CHANGES=[('An intact soft test body freely falls','The soft matter elongates despite free fall'),('The near and far endpoints have equal initial speed','The near endpoint acquires more inward velocity'),('A frame follows the material center','The endpoints separate relative to the center'),('Side particles start at separated transverse positions','Their paths converge toward one gravitational center'),('Center-relative arrows have explained the difference','Absolute acceleration arrows all point inward'),('A connected elastic patch is strained','Its binding fails into a material stream'),('Two source masses are compared at an unspecified location','The question requires a defined distance'),('Distance halves with a fixed central mass','A labeled inverse cube produces eight times the gradient'),('Equal length probes sit at different horizon scales','The large horizon probe shows weaker local stretching'),('A probe crosses a causal boundary','Tidal stretching increases farther inside, without escape'),('A luminous star is disrupted in a credited artist impression','Light observations and artist visualization are distinguished'),('A freely falling material patch starts intact','Differential acceleration resolves the elongated stream')]
def arrow(x,y,dx,dy,c=GOLD,sw=7):
 l=math.hypot(dx,dy);ux,uy=dx/l,dy/l;ex,ey=x+dx,y+dy
 return path(f'M{x} {y}L{ex} {ey}M{ex-ux*19-uy*10} {ey-uy*19+ux*10}L{ex} {ey}L{ex-ux*19+uy*10} {ey-uy*19-ux*10}',stroke=c,sw=sw)
def body(x,y,r=110):
 b='<defs><radialGradient id="matter"><stop stop-color="#d1fff6"/><stop offset=".55" stop-color="#59cbc8"/><stop offset="1" stop-color="#235b8a"/></radialGradient></defs>'+circle(x,y,r,'url(#matter)')
 for k in range(-2,3):
  yy=y+k*r*.28;xx=math.sqrt(max(0,r*r-(yy-y)**2));b+=path(f'M{x-xx} {yy}Q{x} {yy+12} {x+xx} {yy}',stroke='#abe8e3',sw=2)
 return b
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.cx=self.w*(.43 if self.p else .5);self.cy=700 if self.p else 390;self.en=lang=='en';self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.fg='';self.overlay='';self.motions=[];self.used=[]
  rng=random.Random(927)
  for k in range(85):self.bg+=circle(rng.uniform(0,self.w),rng.uniform(0,self.h),rng.uniform(.8,1.8),['#293c59','#52647e','#9faac0'][k%3])
 def t(self,x,y,text,size=32,col=INK,width=None):return label(x,y,text[self.en] if isinstance(text,tuple) else text,size,col,width or self.w*(.58 if self.p else .85))
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.02,end=.96,reason='Continuous causal material evolution in a qualitative model.',pivot=None):
  q={'target':'.'+n,'from':a,'to':b,'start':start,'end':end,'origin':'50% 50%','ease':'none','reason':reason}
  if pivot is not None:q['pivot']=pivot
  self.motions.append(q)
 def note(self,text):self.overlay+=self.t(self.cx,1160 if self.p else 825,text,28,MUTED)
 def hole(self,x,y,r):
  return circle(x,y,r+12,'#25324c')+circle(x,y,r,'#02040a')+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#95a8c9" stroke-width="3" stroke-dasharray="9 9"/>'
 def write(self,project,sid,before,after,narration):
  d=project/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[]
  self.overlay+=self.t(self.cx,325 if self.p else 90,A.HEAD[self.i],38 if self.p else 46)
  for name,role,b in [('environment','background',self.bg),('physical-action','action',self.action),('depth','foreground',rect(0,self.h*.98,self.w,self.h*.02,BG)),('annotations','overlay',self.overlay)]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');row={'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original native tidal gravity diagrams; qualitative material, not numerical simulation or observed close-up.'}
   if self.used and name=='physical-action':
    target=project/'assets/documentary/eso2018a.jpg';target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/'research/eso2018a.jpg',target)
    row['raster_assets']=[{'file':'assets/documentary/eso2018a.jpg','sha256':digest(target),'source':A.SOURCES[2],'creator':'ESO/M. Kornmesser','license':'CC BY 4.0; ESO image usage https://www.eso.org/public/outreach/copyright/','adaptation':'Scaled to fit native canvas; no color changes.'}]
   layers.append(row)
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[]}
def draw(i,fmt,lang,variant=0):
 s=Scene(i,fmt,lang);x,y=s.cx,s.cy;p=s.p
 if i in (0,1,4,5,11):
  hx=x;hy=y+(340 if p else 290);s.action+=s.hole(hx,hy,90)

  if i in (0,11):
   s.g(body(x,y-70,140),'falling-matter');s.mv('falling-matter',{'y':-70,'scaleY':.8,'scaleX':1.1},{'y':40,'scaleY':1.8,'scaleX':.58})
   s.note(('Mô hình vật mềm · biến dạng phóng đại','Soft test body · deformation exaggerated'))
  elif i==1:
   s.g(body(x,y-60,170),'strained-matter');s.mv('strained-matter',{'scaleX':1.1,'scaleY':.8,'y':-35},{'scaleX':.7,'scaleY':1.3,'y':30})
   for n,yy,length in [('far',y-175,65),('near',y+55,145)]:
    s.g(circle(x,yy,16,GOLD)+arrow(x+50,yy,0,length),'endpoint-'+n);s.mv('endpoint-'+n,{'y':0},{'y':25 if n=='far' else 80})
   s.overlay+=s.t(x-230,y-170,('XA','FAR'),30,MUTED,180)+s.t(x-230,y+80,('GẦN','NEAR'),30,GOLD,180)
   s.note(('Mũi tên: gia tốc về tâm · gần lớn hơn','Arrows: inward acceleration · stronger nearer'))
  elif i==4:
   for k,(dx,dy) in enumerate([(-130,-100),(0,-180),(130,-100),(0,80)]):
    l=65 if dy<0 else 135;ex=-dx;ey=hy-(y+dy);r=math.hypot(ex,ey);s.g(body(x+dx,y+dy,65)+arrow(x+dx+65,y+dy,ex/r*l,ey/r*l),'inward'+str(k));s.mv('inward'+str(k),{'x':0,'y':-65,'scale':1},{'x':-dx*.45,'y':80 if dy<0 else 120,'scale':.75})
   s.note(('Gia tốc tuyệt đối: tất cả hướng về tâm','Absolute acceleration: every arrow points inward'))
  else:
   for k in range(11):
    yy=y-175+k*28;xx=x+(k%3-1)*18;s.g(ellipse(xx,yy,50,25,CYAN),'fragment'+str(k));s.mv('fragment'+str(k),{'y':(5-k)*18,'scaleX':1.4},{'y':(k-5)*17+65,'scaleX':.5})
   s.note(('Vượt sức liên kết → dòng vật chất','Binding overcome → a material stream'))
 elif i==2:
  s.bg=rect(0,0,s.w,s.h,'#111d32');s.action+=path(f'M{x-260} {y}H{x+260}M{x} {y-300}V{y+300}',stroke='#34516c',sw=3)+circle(x,y,12,INK)
  s.overlay+=s.t(x,y+360,('TÂM KHỐI ĐANG RƠI','FRAME FALLING WITH CENTER'),29,MUTED)
  for n,yy,dy in [('far',y-100,-95),('near',y+100,95)]:
   s.g(circle(x,yy,30,CYAN)+arrow(x+60,yy,0,dy),'relative-'+n);s.mv('relative-'+n,{'y':0},{'y':dy*.7})
  s.note(('Gia tốc tương đối · không phải lực đẩy ra xa hố đen','Relative acceleration · no outward repulsive force'))
 elif i==3:
  hy=y+335;s.action+=s.hole(x,hy,65)
  for k,dx in enumerate([-205,205]):
   s.action+=path(f'M{x+dx} {y-150}L{x+dx*.3} {y+220}',stroke='#426787',sw=4)
   s.g(circle(x+dx,y-150,28,CYAN)+arrow(x+dx,y-100,-dx*.35,155),'side'+str(k));s.mv('side'+str(k),{'x':0,'y':0},{'x':-dx*.65,'y':300})
  s.g(body(x,y,80),'squeezed');s.mv('squeezed',{'scaleX':1.5,'scaleY':.8},{'scaleX':.6,'scaleY':1.6})
  s.note(('Hai quỹ đạo chụm vào cùng tâm · không đúng tỷ lệ','Paths converge toward one center · not to scale'))
 elif i==6:
  for k,(xx,yy,r) in enumerate([(x-150,y-130,65),(x+145,y+130,145)]):
   s.action+=s.hole(xx,yy,r);s.g(body(xx+210,yy,80),'probe'+str(k));s.mv('probe'+str(k),{'x':80,'y':-100},{'x':-10,'y':80})
  s.overlay+=s.t(x,y+350,('SO Ở ĐÂU?','COMPARE WHERE?'),40,GOLD)
  s.note(('Khối lượng thôi chưa đủ để so lực thủy triều','Mass alone does not specify the tidal effect'))
 elif i==7:
  s.bg=rect(0,0,s.w,s.h,'#111d32');hy=y+290;s.action+=s.hole(x,hy,55)
  s.action+=path(f'M{x-220} {hy}V{y-200}M{x-250} {y-200}h60M{x-250} {hy}h60M{x+200} {hy}V{y+45}M{x+170} {y+45}h60',stroke=MUTED,sw=3)
  s.overlay+=s.t(x-280,y-30,'r',38,INK,100)+s.t(x+270,y+165,'r / 2',30,INK,150)
  s.g(body(x,y-200,90),'distance-probe');s.mv('distance-probe',{'y':0,'scaleX':1,'scaleY':.7},{'y':245,'scaleX':.55,'scaleY':1.5})
  s.overlay+=s.t(x,1090 if p else 780,('CHÊNH LỆCH ∝ 1 / r³','GRADIENT ∝ 1 / r³'),32,GOLD)
  s.note(('Xấp xỉ Newton · cùng khối lượng, vật nhỏ','Newtonian limit · fixed mass, small test body'))
 elif i==8:
  s.bg=rect(0,0,s.w,s.h,'#111d32')
  # Separate diagram panels; equal-size probes, source sizes deliberately schematic.
  yy1=y-(170 if p else 100);yy2=y+190
  for k,(yy,r,stretch) in enumerate([(yy1,65,2.0),(yy2,165,1.08)]):
   xx=x-100;s.action+=s.hole(xx,yy,r);s.g(body(xx+r+60,yy,68),'horizon-probe'+str(k));s.mv('horizon-probe'+str(k),{'scaleX':1,'scaleY':1},{'scaleX':stretch,'scaleY':1/stretch})
   s.overlay+=s.t(x-(264 if p else 450),yy-40,('KHỐI LƯỢNG SAO','STELLAR MASS') if k==0 else ('SIÊU NẶNG','SUPER MASSIVE'),28 if p else 29,GOLD,160 if p else 350)
  s.note(('Vật cùng cỡ · tại chân trời · kích thước sơ đồ','Equal probes at horizons · schematic sizes'))
 elif i==9:
  s.action+=s.hole(x,y,280);s.overlay+=s.t(x,y+355,('RANH GIỚI, KHÔNG PHẢI TƯỜNG','A BOUNDARY, NOT A WALL'),29,MUTED)
  s.g(body(x+310,y,80),'crossing-probe');s.mv('crossing-probe',{'x':0,'scaleX':1,'scaleY':1},{'x':-235,'scaleX':3,'scaleY':.4})
  s.note(('Mô hình không quay · không có đường quay ra','Nonrotating schematic · no route back out'))
 elif i==10:
  xx,yy,ww,hh=(20,500,900,560) if p else (190,150,1540,630);s.used=['eso'];s.action+=rect(xx,yy,ww,hh,'#05080f');s.g(f'<image href="assets/documentary/eso2018a.jpg" x="{xx}" y="{yy}" width="{ww}" height="{hh}" preserveAspectRatio="xMidYMid meet"/>','artist-impression');s.mv('artist-impression',{'opacity':.8},{'opacity':1})
  s.overlay+=s.t(x,1110 if p else 770,('Tranh minh họa · ESO/M. Kornmesser','Artist impression · ESO/M. Kornmesser'),28,MUTED)
  s.note(('Ánh sáng được quan sát · hình cận là minh họa','Light was observed · this close view is illustrated'))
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
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'tidal-{i:02d}-{v}'
   if ca or cb<1:
    for m in s.motions:
     a,b=m['start'],m['end'];af=m['from'].copy();bf=m['to'].copy()
     def at(t):
      f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
     m.update({'from':at(ca),'to':at(cb),'start':0,'end':1})
   graph=s.write(project,sid,before,after,summary['beats'][local]['narration'])
   if i in (1,4,6,7,8):graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*.18},'to':{'cx':.5,'cy':.5,'zoom':1+cb*.18},'reason':{1:'Inspect the different inward endpoint accelerations and the connected material deformation.',4:'Follow the visible inward-moving material patches; compare their converging acceleration directions.',6:'Resolve the two probe locations before a valid mass comparison.',7:'Inspect the shrinking distance and increased material strain next to fixed radius brackets.',8:'Magnify equal original probe sizes and their different horizon-local deformation.'}[i]}
   if i==10:graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*.12},'to':{'cx':.5,'cy':.5,'zoom':1+cb*.12},'reason':'Inspect the illustrated stellar stream as narration distinguishes artwork from observed light; fixed credit remains readable.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,10,12,18) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'tidal-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#c9e8ff','intensity':.01,'reason':'Space and schematic material retain directional gradients; diagram light is symbolic.'},'camera':{'view':'front','axis':'neutral','reason':'Keep a clear native relation between source, changing field/crust and receiver.'},'acting':{'intent':after,'eyeline':'Follow inward acceleration, endpoint separation and side compression.','continuity':'One physical process progresses; ESO artist impression is labeled and arrows distinguish absolute from center-relative acceleration.','object_action':before+' → '+after},'transition':'cut','transition_reason':'Change of physical scale, event date or evidence question motivates this cut; the action does not restart.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' episode-specific native scientific setting','continuity':'Cyan matter, gold acceleration and dashed pale causal boundaries retain their meanings.','layers':['Space or native analytical backdrop','Authored changing material and local acceleration geometry','Fixed readable heading, epistemic limit and source credit']} for i in indices},'palettes':{'tidal-evidence':{'wall':BG,'floor':'#16283d','sky':'#141329','trim':CYAN,'meaning':'Dark space, cyan soft matter and gold acceleration; neutral blue analytical fields.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Weightless free fall does not eliminate differential acceleration.','mechanism':'Differential inward acceleration stretches radially and compresses transversely. Binding, mass and distance determine disruption.','payoff':summary['retention']['resolution'],'limits':'Qualitative exaggerated soft matter. Newtonian gradient relation applies in its limit; horizon comparison is nonrotating and holds object size fixed.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':CYAN,'listener_color':GOLD},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(12)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/spaghettification/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Preserve initial narration during picture revisions'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
