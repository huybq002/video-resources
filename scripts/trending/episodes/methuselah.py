"""Original HD140283 measured-property, model and uncertainty scenes; no old episode composer."""
import sys,json,math,shutil,random,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
sp=importlib.util.spec_from_file_location('author',ROOT/'scripts/trending/examples/methuselah/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/methuselah';BG='#211923';INK='#fff5ee';STAR='#f6e5bc';CORAL='#eb9d98';BLUE='#afc9ef';MUT='#d8c9d3'
F=['headline-and-estimate','unresolved-old-star','inference-not-birthday','parallax-baseline','inverse-square-light','subgiant-model-track','oxygen-model-sensitivity','total-uncertainty','overlap-not-hard-bound','tess-oscillations','independent-cosmic-clock','number-uncertainty-assumptions']
def glow(x,y,r=25,c=STAR):return f'<g opacity=".10">'+circle(x,y,r*2.3,c)+'</g><g opacity=".24">'+circle(x,y,r*1.5,c)+'</g>'+circle(x,y,r,c)+path(f'M{x-r*2.6} {y}H{x+r*2.6}M{x} {y-r*2.6}V{y+r*2.6}',stroke=c,sw=2)
class S:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.en=lang=='en';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.x=465 if self.p else 960;self.y=780 if self.p else 465;self.bg=rect(0,0,self.w,self.h,BG);self.a='';self.o='';self.m=[]
  rng=random.Random(140283)
  if i in [0,1,11]:
   for j in range(150):
    x=rng.uniform(30,self.w-30);y=rng.uniform(160 if not self.p else 430,730 if not self.p else 1100);self.bg+=circle(x,y,rng.uniform(.8,2.4),['#a5a0b4','#d7d7df','#82778f'][j%3])
  else:
   for j in range(9):self.bg+=path(f'M{80+j*(self.w-160)/8} {400 if self.p else 160}V{1110 if self.p else 740}',stroke='#302735',sw=1)
 def t(self,x,y,t,size=34,c=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,c,width or (720 if self.p else 1640)).replace('<text ','<text style="text-shadow:0 2px 3px #130f19" ')
 def g(self,b,n):self.a+=group(b,n)
 def mv(self,n,fr,to,reason):self.m.append({'target':'.'+n,'start':0,'end':1,'from':fr,'to':to,'origin':'50% 50%','ease':'none','reason':reason})
 def moving(self,b,n,fr,to,reason):self.g(b,n);self.mv(n,fr,to,reason)
 def note(self,t):self.o+=self.t(self.x,1160 if self.p else 825,t,28,MUT)
 def axis(self,lo=12.5,hi=15.8,yy=None):
  y=yy or self.y+70;left=self.x-(325 if self.p else 650);span=650 if self.p else 1300
  self.a+=path(f'M{left} {y}h{span}',stroke=MUT,sw=3)
  for v in [13,14,15]:
   xx=left+(v-lo)/(hi-lo)*span;self.a+=path(f'M{xx} {y-12}v24',stroke=MUT,sw=3);self.o+=self.t(xx,y+55,str(v),29)
  self.o+=self.t(self.x,y+105,('Tỷ năm · trục tuổi','Billion years · age axis'),28,MUT)
  return lambda v:left+(v-lo)/(hi-lo)*span,y
 def save(self,p,sid,narr):
  if self.i in [1,2,7,8,9,10]:
   self.a=self.a.replace('<path ','<path data-hold="Fixed reference geometry for comparison while the named measurement marker progresses" ',1)
  self.o+=self.t(self.x,325 if self.p else 85,A.HEAD[self.i],37 if self.p else 44)
  layers=[];d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True)
  for n,role,b in [('context','background',self.bg),('stellar-evidence','action',self.a),('depth-anchor','foreground',path(f'M70 {self.h-15}H{self.w-70}',stroke=BG,sw=8)),('plain-annotations','overlay',self.o)]:
   f=d/(n+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':n,'role':role,'svg_asset':str(f.relative_to(p)),'provenance':'Original topic-specific HD140283 schematic artwork, based on cached NASA/Bond2013/Lundkvist2025 evidence; no external pixels or resolved star surface.'})
  cp={'version':1,'name':'warm-stellar-light-and-wine-analysis','reason':'Unresolved warm-white stellar light on deep wine night, blue universe-age references and coral stellar model estimates stay distinct. Analytical grid is symbolic, no false surface colors.','continuity':'Universe blue, stellar age coral, observed light warm-white; color is never the only numerical distinction.','context':{'mode':'diagram','time':'not-applicable','light_source':'Emitted stellar light; model axes and uncertainty bars symbolic.','sky_colors':[]},'protected':[INK,STAR,CORAL,BLUE],'roles':{'background':{},'action':{},'foreground':{},'overlay':{}}}
  return {'version':1,'space':F[self.i],'before':'Measured properties and model assumptions remain separate','after':A.HEAD[self.i][1]+' explained visually','narration_link':narr,'layers':layers,'contacts':[],'color_direction':cp,'picture_viewport':[70,420,830,690] if self.p else [100,135,1720,615]}
def draw(i,fmt,lang):
 s=S(i,fmt,lang);x,y=s.x,s.y;p=s.p;half=280 if p else 550
 if i==0:
  s.a+=glow(x-half,y-80,40)
  left=x-(135 if p else 160);span=420 if p else 860
  for name,age,yy,cc in [('stellar',14.5,y-80,CORAL),('universe',13.8,y+90,BLUE)]:
   s.moving(path(f'M{left} {yy}h{span*age/16}',stroke=cc,sw=65),'central-age-'+name,{'scaleX':.05},{'scaleX':1},'Reveal both central-estimate bars at the same fraction, preserving14.5:13.8 length ratio; this is chart construction, not stellar/cosmic ageing.')
   s.m[-1]['origin']='0% 50%'
  s.o+=s.t(left+span*.45,y-155,('Sao: 14,5?','Star: 14.5?'),38,CORAL,500)
  s.o+=s.t(left+span*.45,y+180,('Vũ trụ ≈ 13,8','Universe ≈ 13.8'),34,BLUE,500)
  s.note(('Ước tính trung tâm năm 2013 · chưa gồm bất định','2013 central estimates · uncertainty follows'))
 elif i==1:
  s.a+=glow(x,y,28)
  # Chemically old is inferred from spectra, not a visibly aged surface.
  for j in range(3):s.a+=path(f'M{x-half} {y+150+j*16}h{half*2}',stroke=['#76537e','#ad6f83','#b99494'][j],sw=7)
  s.moving(path(f'M{x-half} {y+133}v67',stroke=STAR,sw=32),'spectral-measurement',{'x':0},{'x':half*2},'A measurement sweep of a symbolic spectral strip indicates low heavy-element content, not visible stellar wrinkles.')
  s.o+=s.t(x,y-180,'HD 140283',50,STAR);s.note(('Chấm sáng chưa phân giải · dải phổ minh họa','Unresolved point of light · illustrative spectral strip'))
 elif i==2:
  # Three real observable icons pass into an explicitly schematic model locus.
  yy=y-60
  for j,(cc,rr) in enumerate([(STAR,35),(CORAL,24),(BLUE,19)]):s.a+=glow(x-half,yy+(j-1)*115,rr,cc)
  s.a+=path(f'M{x+half-100} {y+140}Q{x+half-240} {y-30} {x+half+10} {y-150}',stroke=CORAL,sw=10)
  s.moving(path(f'M{x-half+90} {y}h130',stroke=INK,sw=32),'properties-enter-model',{'x':0},{'x':half*1.4},'Measured properties are mapped into a model; this is inference rather than a directly read birthday.')
  s.note(('Dữ kiện → mô hình → ước tính','Measurements → model → estimate'))
 elif i==3:
  # Top-down geometry: fixed near star, moving observer baseline, projected apparent shift.
  sy=y-80;ey=y+140;ty=y-240;span=half
  s.a+=ellipse(x,ey,span,85,'none').replace('/>',' stroke="#74637b" stroke-width="3"/>')+glow(x,ey,24)+glow(x,sy,27)
  for k in range(5):s.a+=glow(x+(k-2)*half*.45,ty,4,BLUE)
  s.g(circle(x-span,ey,36,BLUE),'observer')
  # A half orbit stays outside the Sun; observer and apparent position are
  # sampled from the SAME perspective geometry, rather than moving through it.
  project=lambda ex,oy:x+ex*(ty-sy)/(oy-sy)
  initial=project(-span,ey)
  s.g(circle(initial,ty,27,CORAL),'apparent-shift')
  for k in range(12):
   def key(u):
    th=math.pi*(1-u);return span*math.cos(th),ey+85*math.sin(th)
   ex0,oy0=key(k/12);ex1,oy1=key((k+1)/12)
   for name,fr,to,why in [('observer',{'x':ex0+span,'y':oy0-ey},{'x':ex1+span,'y':oy1-ey},'Observer follows the illustrated half orbit, remaining outside the Sun, between opposite baseline endpoints.'),('apparent-shift',{'x':project(ex0,oy0)-initial},{'x':project(ex1,oy1)-initial},'Projected position derives from the same moving viewpoint against physically fixed background markers.')]:
    s.m.append({'target':'.'+name,'start':k/12,'end':(k+1)/12,'from':fr,'to':to,'origin':'50% 50%','ease':'none','reason':why})
  for e in [-span,span]:
   proj=project(e,ey);s.a+=path(f'M{x+e} {ey}L{proj} {ty}',stroke='#c2b0c9',sw=3)
  s.o+=s.t(x,ty-40,('Nền xa · vị trí biểu kiến','Background · apparent position'),28,BLUE)
  s.o+=s.t(x,y+295,('Quỹ đạo và góc phóng đại','Orbit and angles exaggerated'),28,MUT);s.note(('Sao đứng yên trong mô hình · góc nhìn đổi','Star fixed in this model · viewpoint changes'))
 elif i==4:
  s.a+=glow(x-half,y,46)
  for k in [-1,0,1]:s.a+=path(f'M{x-half+60} {y}L{x+half} {y+k*160}',stroke='#8b7189',sw=3)
  s.a+=rect(x+half-14,y-65,28,130,BLUE,7)
  s.moving(ellipse(x-half+95,y,80,60,STAR),'light-travel',{'x':0,'scaleY':.8,'opacity':1},{'x':2*half-160,'scaleY':2.4,'opacity':.4},'Spreading light lowers intercepted flux at distance; source luminosity stays unchanged, schematic not a quantitative inverse-square dataset.')
  s.note(('Nguồn giữ nguyên · ánh sáng lan ra','Same source · light spreads out'))
 elif i==5:
  # Qualitative HR track, no counterfeit measured ages/temperatures.
  s.a+=path(f'M{x-half} {y+180}V{y-210}M{x-half} {y+180}H{x+half}',stroke=MUT,sw=4)
  s.a+=path(f'M{x-half+90} {y+100}L{x+half-30} {y-115}',stroke=CORAL,sw=12)
  s.moving(glow(x-half+90,y+100,28),'model-fit',{'x':0,'y':0},{'x':2*half-120,'y':-215},'A point follows a qualitative subgiant track; it illustrates model comparison, not the observed star evolving during the film.')
  s.o+=s.t(x,y+245,('Nhiệt độ giảm → · độ sáng ↑','Temperature decreases → · luminosity ↑'),28,MUT)
  s.note(('Đường mô hình định tính · không phải dữ liệu đo','Qualitative model track · not measured data'))
 elif i==6:
  s.a+=circle(x-half*.65,y,125,'#795a77')+circle(x-half*.65,y,60,CORAL)
  for j in range(3):
   xx=x+half*.35+j*45;s.moving(path(f'M{xx} {y+160}Q{xx+100} {y} {xx-20} {y-150}',stroke=[BLUE,STAR,CORAL][j],sw=12),f'model-sensitivity-{j}',{'x':0},{'x':60+j*18},'Changing a model assumption shifts qualitative tracks; this is a model comparison, not the observed stellar interior changing in seconds.')
  s.moving(circle(x-half*.65,y-110,24,STAR),'interior-transport',{'y':0},{'y':100},'Schematic inward transport illustrates model sensitivity, not a measured interior image.')
  s.o+=s.t(x,y+245,('Oxy · cấu trúc · vận chuyển vật chất','Oxygen · structure · transport'),30,INK)
  s.note(('Mặt cắt minh họa · không phải ảnh bề mặt sao','Illustrative cutaway · not a stellar surface image'))
 elif i in [7,8]:
  xx,ay=s.axis();yy=ay-130;center=xx(14.5);left=xx(13.7);right=xx(15.3)
  s.a+=path(f'M{left} {yy}H{right}M{left} {yy-22}v44M{right} {yy-22}v44',stroke=CORAL,sw=14)+circle(center,yy,17,CORAL)
  uv=xx(13.8);s.a+=path(f'M{uv} {yy-105}V{ay+12}',stroke=BLUE,sw=9)
  s.o+=s.t(x,yy-150,('14,5 ± 0,8 · bất định tổng','14.5 ± 0.8 · total uncertainty'),33,CORAL)
  s.o+=s.t(uv,ay+160,('≈13,8: vũ trụ','≈13.8: universe'),28,BLUE,400)
  s.moving(path(f'M{center} {yy-95}v190',stroke=STAR,sw=34),'read-the-interval',{'x':0},{'x':left-center},'Read from the reported central age to its lower uncertainty extent; the numerical age itself is not changing.')
  s.note(('Khoảng bất định không phải giới hạn chắc chắn','Uncertainty interval is not a guaranteed boundary'))
 elif i==9:
  # Bounded illustrative light curve, with observation scan, not reproduced TESS photometry.
  pts=[]
  for j in range(141):
   u=j/140;pts.append((x-half+2*half*u,y-80+35*math.sin(u*math.pi*26)+14*math.sin(u*math.pi*43)))
  s.a+=path('M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in pts),stroke=STAR,sw=6)
  s.moving(path(f'M{x-half} {y-160}v170',stroke=BLUE,sw=34),'seismic-scan',{'x':0},{'x':half*2},'Observation scan follows a symbolic oscillation trace, not changing the measured TESS result.')
  s.o+=s.t(x,y+130,('2025: 14,2 ± 0,4 tỷ năm','2025: 14.2 ± 0.4 billion years'),34,CORAL)
  s.note(('Dao động minh họa · ±0,4 chỉ là bất định nội bộ mô hình','Illustrative oscillations · ±0.4 is internal model uncertainty only'))
 elif i==10:
  # Independent channels: stellar model on left, sky microwave fluctuation oval on right.
  s.a+=glow(x-half*.75,y-60,42)
  for j in range(45):
   theta=j*2.399;rr=math.sqrt((j+.5)/45);sx=x+half*.65+math.cos(theta)*rr*(160 if p else 270);sy=y-60+math.sin(theta)*rr*130
   s.a+=ellipse(sx,sy,28,19,[BLUE,CORAL,'#bfa5b8'][j%3])
  for name,sign,cc in [('stellar',-1,CORAL),('cosmic',1,BLUE)]:
   sx=x+sign*half*.75;finish=x+sign*25
   s.a+=path(f'M{sx} {y+20}L{finish} {y+180}',stroke=cc,sw=4)
   s.moving(circle(sx,y+20,50,cc),'independent-'+name,{'x':0,'y':0},{'x':finish-sx,'y':160},'Separate stellar/cosmological measurement symbols arrive along independent routes for comparison, not a physical merger or a reproduced dataset.')
  s.o+=s.t(x,y+260,('Đối chiếu hai ước tính','Compare the two estimates'),31,INK)
  s.note(('Mô hình sao và vũ trụ học · hình ký hiệu','Stellar and cosmological models · symbolic illustration'))
 else:
  s.a+=glow(x,y-200,42)
  xx,ay=s.axis(yy=y+140);yy=y+70;center=xx(14.5);left=xx(13.7);right=xx(15.3);uv=xx(13.8)
  s.a+=path(f'M{left} {yy}H{right}M{left} {yy-20}v40M{right} {yy-20}v40',stroke=CORAL,sw=14)+circle(center,yy,17,CORAL)
  s.a+=path(f'M{uv} {yy-70}V{ay+12}',stroke=BLUE,sw=9)
  s.o+=group(s.t(x,yy-110,('14,5 ± 0,8 · tổng','14.5 ± 0.8 · total'),32,CORAL),'closing-age-label')
  s.moving(path(f'M{center} {yy-60}v120',stroke=STAR,sw=40),'closing-uncertainty-reading',{'x':0},{'x':left-center},'Return to the actual2013 uncertainty range and read its lower extent against13.8, resolving the headline rather than adding a decorative progress line.')
  s.o+=s.t(x,y+300,('Con số + bất định + giả định','Number + uncertainty + assumptions'),30,INK)
  s.note(('Sao cổ · không chứng minh sao có trước vũ trụ','Ancient star · no evidence of a star preceding the universe'))
 return s

def plan(p):
 d=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());shots=[]
 for i in range(12):
  dur=(t['cues'][i+1]['startMs'] if i<11 else t['durationMs'])-t['cues'][i]['startMs'];n=math.ceil(dur/6500);parts=[(j/n,(j+1)/n) for j in range(n)]
  if i==0:parts=[(0,min(.3,2300/dur)),(min(.3,2300/dur),.65),(.65,1)]
  rows=[]
  for j,(a,b) in enumerate(parts):
   s=draw(i,d['video_format'],d['language']);sid=f'methuselah-{i:02}-{j}'
   clipped=[]
   for m in s.m:
    ma,mb=m['start'],m['end'];left=max(a,ma);right=min(b,mb)
    if right<=left:continue
    fr=m['from'].copy();to=m['to'].copy();u=(left-ma)/(mb-ma);v=(right-ma)/(mb-ma)
    m['from']={k:fr.get(k,0)+(to.get(k,fr.get(k,0))-fr.get(k,0))*u for k in fr.keys()|to.keys()};m['to']={k:fr.get(k,0)+(to.get(k,fr.get(k,0))-fr.get(k,0))*v for k in fr.keys()|to.keys()}
    m['start']=(left-a)/(b-a);m['end']=(right-a)/(b-a);clipped.append(m)
   s.m=clipped
   graph=s.save(p,sid,d['beats'][i]['narration'])
   rows.append({'id':sid,'role':'hook' if i==j==0 else 'ending' if i==11 else 'b-roll' if i in [1,9,10] else 'action','subject':A.HEAD[i][1],'action':A.TEXT[i][1],'motivation':A.TEXT[i][1],'new_information':A.TEXT[i][1],'visual_family':F[i],'weight':b-a,'set':F[i],'light':'warm','emotion':'curious','pose':'rest','framing':'wide' if not j else 'insert','palette':'stellar-wine','scene_graph':graph,'motion':s.m,'lighting':{'source':'ambient','side':'left','color':STAR,'intensity':.015,'reason':'Star emission is drawn locally; analytical traces use symbolic light, not a simulated resolved surface.'},'camera':{'view':'front','axis':'neutral','reason':'Stable native geometry makes comparisons legible without replacing scientific action with camera drift.'},'acting':{'intent':A.HEAD[i][1],'eyeline':'Follow the actual observer, signal, model or uncertainty extent.','continuity':'Universe age blue, stellar estimate coral, light warm-white; uncertainty changes interpretation not stellar physical age.','object_action':A.TEXT[i][1]},'transition':'cut','transition_reason':'Advance the measurement/model argument; continuous action states persist across subdivided cuts.'})
  shots.append(rows)
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f,'continuity':'HD140283 measurement/model illustration with fixed numerical and color meaning.','layers':['Starfield or analytical coordinate context','Actual star, observer, model or uncertainty motion','Fixed text-only qualifications']} for f in F},'palettes':{'stellar-wine':{'wall':BG,'floor':BG,'sky':BG,'trim':CORAL,'meaning':'Warm-white light on deep wine; blue universe age versus coral stellar age with explicit numbers.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':A.SOURCES[A.CLAIM_SOURCES[i]]} for i in range(12)],'script':{'opening_question':A.TEXT[0][1],'contradiction':'Central stellar age can exceed central cosmological age without establishing a star older than the universe.','mechanism':'Parallax, intrinsic luminosity, stellar evolution and composition determine uncertain model ages.','payoff':d['retention']['resolution'],'limits':'2013 rounded central value with total uncertainty; 2025 value is one modelling analysis with internal-only uncertainty. All spectra/tracks/oscillations/CMB symbols are qualitative original illustrations.','beats':[{'purpose':A.HEAD[i][1],'visual_evidence':A.TEXT[i][1],'cause_from':[] if i==0 else [i-1],'claim_ids':[f'claim-{i}']} for i in range(12)]}}
 q=p/'input-plan.json';q.write_text(json.dumps({'style_id':d['visual_style'],'content_id':d['content_id'],'language':d['language'],'cast':{'hero_color':CORAL,'listener_color':BLUE},'captions':{'phrase_layout':True},'direction':direction,'editions':{d['video_format']:shots}},ensure_ascii=False,indent=2));compose(p/'summary.json',p,q,None)
def build():
 for lang in ['vi','en']:
  master=R/lang/'youtube/project';plan(master);portrait=R/lang/'portrait/project';portrait.mkdir(parents=True,exist_ok=True)
  for n in ['voiceover.wav','timeline.json','voice.json','script.txt']:shutil.copyfile(master/n,portrait/n)
  d=json.loads((master/'summary.json').read_text());d['video_format']='tiktok';(portrait/'summary.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');plan(portrait)
if __name__=='__main__':build()
