"""Original Casimir episode: conducting faces, allowed modes, interaction energy, metrology."""
import sys,json,math,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,path,label,group
from compose import compose
from direction import digest
from color_direction import apply as apply_color
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
sp=importlib.util.spec_from_file_location('casimir_author',ROOT/'scripts/trending/examples/casimir/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/casimir'
BG='#252830';INK='#f4f2ee';CYAN='#87b9e3';GOLD='#e8c789';MUTED='#bec4cb';CORAL='#ee9f91'
SPACES=['noncontact-attraction','parallel-face-alignment','vacuum-field','boundary-modes','whole-system-energy','energy-gradient','fourth-power-gap','real-metal-surface','cantilever-metrology','electrostatic-compensation','work-and-support','matter-field-interaction']
CHANGES=[('Two unconnected conducting faces have an enlarged gap','Opposing coral force arrows reveal noncontact attraction'),('The two metal faces are separated','A precise alignment scan resolves their parallel inner faces'),('Air is absent between conducting faces','A continuous field is revealed without a particle wind'),('An unconstrained wave meets conducting faces','Standing modes match boundary nodes across the gap'),('Two plate separations are compared','Both interior and exterior field regions enter the whole-system comparison'),('A distance marker begins on the interaction energy curve','Decreasing gap follows lower energy and inward force'),('Equal-area plates start at gap d','A half-gap comparison builds a sixteenfold pressure bar'),('Ideal flat metal is the reference','A magnified real surface reveals roughness and material response'),('An original source plate approaches the clamped cantilever','A rear optical detector reads the qualitative resonance-frequency change'),('Electrostatic background can mimic attraction','A counterbias scan locates the minimum before a distance comparison'),('Attractive forces act on supported surfaces','Elastic supports oppose attraction and separation requires supplied work'),('Metal surfaces interact across a field','Boundary-dependent interaction is resolved without an absolute-vacuum-energy claim')]
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.cx=464 if self.p else 960;self.cy=740 if self.p else 430;self.en=lang=='en';self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.overlay='';self.notes='';self.fg='';self.motions=[]
  self.bg+=path(f'M90 {self.cy+320}H{self.w-110}',stroke='#414650',sw=2)
 def t(self,x,y,text,size=32,col=INK,width=None):return label(x,y,text[self.en] if isinstance(text,tuple) else text,size,col,width or (690 if self.p else 1600))
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.01,end=.98,reason='Show the causal progression of the narrated apparatus or quantum interaction.',pivot=None):
  q={'target':'.'+n,'from':a,'to':b,'start':start,'end':end,'origin':'50% 50%','ease':'none','reason':reason}
  if pivot is not None:q['pivot']=pivot
  self.motions.append(q)
 def note(self,t):self.notes+=self.t(self.cx,1160 if self.p else 825,t,29,MUTED)
 def plate(self,x,y,h=340,w=42):
  return '<defs><linearGradient id="metal"><stop stop-color="#707b88"/><stop offset=".3" stop-color="#dce2e4"/><stop offset=".55" stop-color="#919ba4"/><stop offset="1" stop-color="#4f5965"/></linearGradient></defs>'+path(f'M{x-w/2} {y-h/2}l16 -15h{w}v{h}l-16 15Z','#525e6b',stroke='#adb8c0',sw=2)+rect(x-w/2,y-h/2,w,h,'url(#metal)')+path(f'M{x+w/2-3} {y-h/2+3}v{h-6}',stroke='#eef1e9',sw=3)
 def plates(self,gap=240):
  x,y=self.cx,self.cy;self.action+=self.plate(x-gap/2-24,y)+self.plate(x+gap/2+24,y)
 def arrow(self,x,y,dx,col=CORAL):return path(f'M{x} {y}h{dx}m{-math.copysign(19,dx)} -13l{math.copysign(19,dx)} 13l{-math.copysign(19,dx)} 13',stroke=col,sw=6)
 def waves(self,x,y,w,n=2,amp=38):
  return path('M'+'L'.join(f'{x+w*k/120:.2f} {y+amp*math.sin(math.pi*n*k/120):.2f}' for k in range(121)),stroke=CYAN,sw=4)
 def bracket(self,x,y,w,t):
  self.action+=path(f'M{x-w/2} {y-10}v20M{x-w/2} {y}h{w}M{x+w/2} {y-10}v20',stroke=GOLD,sw=3);self.overlay+=self.t(x,y+55,t,31,GOLD)
 def write(self,project,sid,before,after,narration):
  d=project/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[];self.action+=self.overlay;self.overlay=self.notes+self.t(self.cx,325 if self.p else 85,A.HEAD[self.i],38 if self.p else 45);self.fg=rect(0,self.h*.985,self.w,self.h*.015,BG)
  cp={'version':1,'name':'neutral-vacuum-analysis' if self.i<8 or self.i>9 else 'muted-teal-metrology','reason':'Charcoal analysis distinguishes mathematical modes from a muted teal experimental workbench. No decorative night sky or falsely photographic vacuum.','continuity':'Metal faces stay neutral; blue marks field modes, coral force, gold gap.','context':{'mode':'diagram','time':'not-applicable','light_source':'Original explanatory diagram with upper-left metal highlights.','sky_colors':[]},'protected':['#dce2e4','#919ba4',CYAN,CORAL,GOLD],'roles':{'background':{BG:'#263637' if self.i in (8,9) else BG},'action':{},'foreground':{BG:'#263637' if self.i in (8,9) else BG},'overlay':{}}};bodies=apply_color(self,cp)
  for name,role in [('environment','background'),('physical-action','action'),('depth','foreground'),('annotations','overlay')]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{bodies[role]}</svg>');layers.append({'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'provenance':'Original Casimir diagrams; enlarged gaps, one-dimensional modes and qualitative metrology are not experimental footage or measured data.'})
  return {'version':1,'space':SPACES[self.i],'before':before,'after':after,'narration_link':narration,'layers':layers,'contacts':[],'color_direction':cp}
def draw(i,fmt,lang,variant=0):
 s=Scene(i,fmt,lang);x,y=s.cx,s.cy;p=s.p
 if i in (0,1,2,3,11):
  s.plates()
  if i==0:
   s.g(s.arrow(x-85,y,65)+s.arrow(x+85,y,-65),'attraction-revealed');s.mv('attraction-revealed',{'opacity':.1,'scale':.5},{'opacity':1,'scale':1});s.bracket(x,y+230,240,('KHE HỞ','GAP'));s.note(('Không tiếp xúc · không cần nối pin','No contact · no applied battery required'))
  elif i==1:
   s.g(path(f'M{x-110} {y-155}h220',stroke=GOLD,sw=4),'alignment-scan');s.mv('alignment-scan',{'y':0},{'y':310});s.bracket(x,y+230,240,'d');s.note(('Hai mặt dẫn song song · khe hở vẽ phóng đại','Parallel conducting faces · gap enlarged'))
  elif i==2:
   b=''
   for k in range(5):b+=s.waves(x-115,y-120+k*60,230,k%3+1,18)
   s.g(b,'field-revealed');s.mv('field-revealed',{'opacity':.1},{'opacity':1});s.note(('Trường lượng tử · không phải luồng hạt đang thổi','Quantum field · not a particle wind'))
  elif i==3:
   for k in range(3):s.g(s.waves(x-116,y-110+k*110,232,k+1,35),f'mode-{k}');s.mv(f'mode-{k}',{'opacity':.15},{'opacity':1},k*.12,.98)
   s.note(('Sóng minh họa 1 chiều · nút tại hai biên','One-dimensional illustration · nodes at boundaries'))
  else:
   s.g(s.waves(x-116,y,232,2,65),'interaction-resolves');s.mv('interaction-resolves',{'opacity':.1,'scaleY':.3},{'opacity':1,'scaleY':1});s.overlay+=s.t(x,y+280,('VẬT LIỆU ↔ TRƯỜNG','MATTER ↔ FIELD'),35,GOLD);s.note(('Tương tác phụ thuộc khoảng cách và điều kiện biên','Distance and boundaries determine the interaction'))
 elif i==4:
  # Two clearly separated comparison configurations; exterior modes explicitly retained.
  for k,(yy,gap) in enumerate([(y-145,170),(y+150,95)]):
   s.action+=s.plate(x-gap/2-20,yy,180,30)+s.plate(x+gap/2+20,yy,180,30)
   s.action+=s.waves(x-gap/2,yy,gap,2,26)+s.waves(x-305,yy,140,2,26)+s.waves(x+165,yy,140,2,26)
   s.overlay+=s.t(x+260,yy+100,['d₁','d₂'][k],32,GOLD,100)
  s.g(path(f'M{x-340} {y-260}v520',stroke=GOLD,sw=5),'whole-system-comparison');s.mv('whole-system-comparison',{'x':0},{'x':680});s.note(('Tính cả trường bên ngoài · không đếm vài đường sóng','Include exterior fields · drawn waves are not a count'))
 elif i==5:
  left=x-270;top=y-130;w=530;h=340
  s.action+=path(f'M{left} {top-60}v{h+70}h{w+35}M{left} {top}h{w}',stroke=MUTED,sw=3)
  pts=[(left+50+k*4.6,top+310/(1+k*.026)**3) for k in range(101)]
  s.action+=path('M'+'L'.join(f'{xx:.2f} {yy:.2f}' for xx,yy in pts),stroke=CYAN,sw=5)
  s.overlay+=s.t(left+35,top-85,'E/A',31,CYAN,120)+s.t(left+w+15,top+h+65,'d',34,GOLD,100)+s.t(x,top+h+105,'E/A = −π²ℏc / (720 d³)',30,INK)
  # Short segments trace the actual curve in reverse, avoiding a straight-line fake trajectory.
  s.g(circle(pts[80][0],pts[80][1],13,GOLD),'energy-marker')
  def pos(f):
   n=80-70*f
   return left+50+n*4.6,top+310/(1+n*.026)**3
  for k in range(30):
   a=pos(k/30);b=pos((k+1)/30);s.mv('energy-marker',{'x':a[0]-pts[80][0],'y':a[1]-pts[80][1]},{'x':b[0]-pts[80][0],'y':b[1]-pts[80][1]},k/30,(k+1)/30)
  s.note(('Tấm dẫn hoàn hảo · T = 0 · đường mô hình','Perfect conductors · T = 0 · model curve'))
 elif i==6:
  xx=x if p else x-300;yy=y-80 if p else y
  s.action+=s.plate(xx-114,yy,300)+s.plate(xx+114,yy,300);s.bracket(xx,yy+200,180,'d / 2')
  bx=x-230 if p else x+100;by=y+280 if p else y+240
  s.action+=rect(bx,by-11.25,30,11.25,CYAN)+s.t(bx+15,by+65,'1',29,CYAN,90)
  s.g(rect(bx+120,by-180,45,180,CORAL),'pressure-ratio');s.mv('pressure-ratio',{'scaleY':1/16},{'scaleY':1},pivot=[bx+142,by]);s.overlay+=s.t(bx+145,by+65,'16',31,CORAL,100)+s.t(x+150 if p else x+330,by-65 if p else y-130,'|F|/A ∝ 1/d⁴',30,INK,330)
  s.note(('Cùng diện tích · mô hình lý tưởng','Same area · ideal model'))
 elif i==7:
  s.action+=rect(x-300,y+15,600,150,'#66737d')
  coords=[(x-300+k*10,y-20+14*math.sin(k*1.8)+8*math.cos(k*.7)) for k in range(61)]
  s.action+=path('M'+'L'.join(f'{xx} {yy}' for xx,yy in coords),stroke='#dce2e4',sw=7)
  s.g(path(f'M{x-260} {y-135}l80 95l80 -95',stroke=CYAN,sw=5),'material-response');s.mv('material-response',{'x':0},{'x':310});s.overlay+=s.t(x,y+270,('Độ nhám · vật liệu · nhiệt độ','Roughness · material · temperature'),31,GOLD);s.note(('Mặt cắt minh họa · không phải ảnh bề mặt thật','Illustrative section · not an actual surface image'))
 elif i==8:
  # Figure 1 of Bressi: detection fiber behind cantilever, source/PZT in front.
  s.action+=rect(x-125,y-180,22,350,'#b9c5cb')+rect(x-165,y+170,110,35,'#7c8d8d')+path(f'M{x-310} {y-75}h175',stroke=CYAN,sw=8)
  s.g(s.plate(x+15,y-100,145,32)+rect(x+33,y-120,130,35,'#6b9290'),'pzt-source');s.mv('pzt-source',{'x':55},{'x':0})
  s.g(path(f'M{x-310} {y-90}h170M{x-310} {y-60}h170',stroke=GOLD,sw=3),'detector-readout');s.mv('detector-readout',{'opacity':.1},{'opacity':1})
  s.overlay+=s.t(x+145,y-220,'PZT',31,INK,160)+s.t(x-215,y-125,('Sợi quang','Optical fiber'),28,CYAN,270)+s.t(x+155,y+170,('Dầm silic','Si cantilever'),30,INK,300)
  s.g(s.waves(x-230,y+270,460,8,20),'frequency-response');s.mv('frequency-response',{'scaleX':.75},{'scaleX':1},reason='Qualitative resonance readout changes as the controlled source approaches; this curve is not measured data.')
  s.overlay+=s.t(x,y+325,('Tín hiệu minh họa','Schematic readout'),28,CYAN,490)
  s.note(('Bressi 2002 · sơ đồ phép đo tần số','Bressi 2002 · frequency-measurement schematic'))
 elif i==9:
  left=x-250;top=y-110;s.action+=path(f'M{left} {top}v330h520',stroke=MUTED,sw=3)
  s.action+=path('M'+'L'.join(f'{left+20+k*4.8} {top+40+250*((k-50)/50)**2}' for k in range(101)),stroke=CYAN,sw=4)
  s.g(path(f'M{left+20} {top+20}v300',stroke=GOLD,sw=4),'bias-scan');s.mv('bias-scan',{'x':0},{'x':240});s.overlay+=s.t(x,top+400,('Điện áp bù →','Counterbias →'),31,GOLD)+s.t(x,top-70,('Δν² · dịch bình phương tần số','Δν² · squared-frequency shift'),30,CYAN)
  s.note(('0,5–3 μm · đường định tính, không phải dữ liệu','0.5–3 μm · qualitative curve, not measured data'))
 elif i==10:
  s.plates(200)
  for side in (-1,1):
   xx=x+side*155;s.action+=path(f'M{xx} {y}'+''.join(f'l{side*12} {18 if k%2==0 else -18}' for k in range(8)),stroke=CYAN,sw=5)
   s.action+=s.arrow(x+side*70,y,-side*50)
  s.g(s.arrow(x-200,y+220,-90,GOLD)+s.arrow(x+200,y+220,90,GOLD),'supplied-work');s.mv('supplied-work',{'opacity':.1,'scaleX':.3},{'opacity':1,'scaleX':1});s.overlay+=s.t(x,y+310,('Công cấp vào khi tách','Work supplied to separate'),31,GOLD);s.note(('Giá đỡ / đàn hồi có thể giữ khe hở','Supports / elasticity can maintain the gap'))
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
   s=draw(i,fmt,summary['language'],v);before,after=CHANGES[i];sid=f'casimir-{i:02d}-{v}'
   if ca or cb<1:
    clipped=[]
    for m in s.motions:
     a,b=m['start'],m['end'];af=m['from'].copy();bf=m['to'].copy()
     def at(t):
      f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
     if i==5:
      if b<=ca or a>=cb:continue
      m.update({'from':at(max(a,ca)),'to':at(min(b,cb)),'start':max(0,(a-ca)/(cb-ca)),'end':min(1,(b-ca)/(cb-ca))})
     else:m.update({'from':at(ca),'to':at(cb),'start':0,'end':1})
     clipped.append(m)
    s.motions=clipped
   graph=s.write(project,sid,before,after,summary['beats'][local]['narration'])
   zoom=.18 if i in (0,2,3,5,10,11) else .10
   graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*zoom},'to':{'cx':.5,'cy':.5,'zoom':1+cb*zoom},'reason':'Inspect the conducting faces, boundary nodes or apparatus response as the causal action progresses; fixed reading overlays stay outside the camera.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (1,10,12,18) else 'action','subject':A.HEAD[i][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[i]+'-authored','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert' if i not in (0,1,10,12,18) else 'wide','palette':'casimir-evidence','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#c9e8ff','intensity':.01,'reason':'Upper-left lab illumination defines metal edges; diagram light is symbolic.'},'camera':{'view':'front','axis':'neutral','reason':'Keep the two conducting faces, force direction and measured gap clear.'},'acting':{'intent':after,'eyeline':'Follow plate separation, allowed mode, energy slope or measured cantilever response.','continuity':'Coral arrows are force, blue curves are one-dimensional mode illustrations, gap enlarged.','object_action':before+' → '+after},'transition':'cut','transition_reason':'A new physical question or stage of the same controlled plate motion motivates the cut.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+after.lower()+'; reveal and outcome belong to one physical explanation.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' episode-specific native scientific setting','continuity':'Blue field modes, coral inward forces, gold gap and neutral metal retain meaning.','layers':['Original apparatus and vacuum schematic','Boundary-constrained modes, energy gradient and cantilever inference','Fixed readable text-only heading and explicit epistemic limit']} for i in indices},'palettes':{'casimir-evidence':{'wall':BG,'floor':'#16283d','sky':'#141329','trim':CYAN,'meaning':'Neutral analytical vacuum; metal conducting faces, blue field modes and coral attractive forces.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'An empty gap still changes a quantum interaction.','mechanism':'Conducting boundaries change modes and separation-dependent interaction energy; its slope gives attraction.','payoff':summary['retention']['resolution'],'limits':'Ideal perfect plates at zero temperature; qualitative diagrams not data; real materials and electrostatic backgrounds matter.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':CYAN,'listener_color':GOLD},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timeline['durationMs'],flush=True)
def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(12)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/casimir/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Preserve initial narration during picture revisions'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
