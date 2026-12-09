"""Original light-time direction: observations, travelling signals and cosmic epochs."""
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
sp=importlib.util.spec_from_file_location('lookback_author',ROOT/'scripts/trending/examples/lookback-time/author.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
R=ROOT/'outputs/lookback-time'
BG='#171626';INK='#faf5ef';MUT='#c7bfd2';VIOLET='#b7a2ee';LIGHT='#f5deb0';RED='#efab9c';BLUE='#9dc9e6'
SPACES=['observed-deep-field','solar-light-route','one-year-distance','four-year-message','collecting-aperture','emission-reception-epoch','spectral-line-pattern','expanding-wavelength','time-versus-present-separation','cluster-and-foreground','population-samples','newer-message-still-travelling']
CHANGES=[('A real NIRCam field arrives at the observer','Inspection reveals sources with different emission epochs'),('A pulse leaves the Sun surface','The same pulse reaches enlarged Earth after a finite delay'),('One light-year is defined by a one-year journey','A moving packet traces a distance, not a unit of time'),('A hypothetical star emits one flash','Four years separate emission from detection in the fixed-distance model'),('Weak light arrives across an aperture','A larger collector intercepts more rays, with unchanged propagation speed'),('The emission epoch is far before reception','A hypothetical ten-billion-year-old message is received now'),('A model spectrum contains a known line pattern','The same pattern shifts together toward longer wavelengths'),('Comoving separation grows','The wavelength stretches in an expanding-space schematic'),('A clock measures travel duration','A separate present-day ruler grows with expansion, requiring a model'),('Cluster light and foreground starlight share a field','The actual cluster lookback is distinguished from foreground and background'),('Different galaxy populations are observed','Separate samples at different epochs are compared without a same-galaxy time-lapse'),('An older packet reaches the receiver','A newer packet remains in flight, resolving why the remote present is unavailable')]

def arrow(x,y,dx,dy,c=LIGHT,sw=4):
 n=math.hypot(dx,dy);u,v=dx/n,dy/n;ex,ey=x+dx,y+dy
 return path(f'M{x} {y}L{ex} {ey}M{ex-u*17-v*9} {ey-v*17+u*9}L{ex} {ey}L{ex-u*17+v*9} {ey-v*17-u*9}',stroke=c,sw=sw)

def galaxy(x,y,r=50,c=VIOLET,kind=0):
 b=''
 if kind==0:
  for k in range(12):
   a=k*2.4;rr=r*(.23+.05*k);b+=circle(x+math.cos(a)*rr,y+math.sin(a)*rr*.6,r*.15,c)
 else:
  b+=ellipse(x,y,r,r*.4,'#56506a')
  for offset in (0,math.pi):
   pts=[(x+math.cos(t*.1+offset)*r*t/32,y+math.sin(t*.1+offset)*r*t/75) for t in range(3,34)]
   b+=path('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in pts),stroke=c,sw=5)
 return b+circle(x,y,r*.15,INK)

class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.en=lang=='en';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.x=470 if self.p else 960;self.y=760 if self.p else 465
  self.bg=rect(0,0,self.w,self.h,BG);self.action='';self.overlay='';self.motions=[];self.rasters=[]
  rng=random.Random(824)
  for k in range(70):self.bg+=circle(rng.uniform(25,self.w-25),rng.uniform(30,self.h-35),rng.uniform(.7,1.8),'#393247')
 def t(self,x,y,t,size=32,c=INK,width=None):
  return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,c,width or (690 if self.p else 1580)).replace('<text ','<text style="text-shadow:0 2px 4px #0a0810" ')
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.01,end=.99,reason='The narrated signal, collection or measurement visibly progresses.'):
  self.motions.append({'target':'.'+n,'from':a,'to':b,'start':start,'end':end,'origin':'50% 50%','ease':'none','reason':reason})
 def note(self,t):self.overlay+=self.t(self.x,1165 if self.p else 845,t,28,MUT)
 def packet(self,x,y,n='signal',color=LIGHT):
  self.g(f'<g opacity=".25">'+ellipse(x,y,85,43,color)+'</g>'+f'<g opacity=".5">'+ellipse(x,y,48,25,color)+'</g>'+circle(x,y,20,color)+path(f'M{x-60} {y}h28M{x-88} {y}h12',stroke=color,sw=7),n)
 def receiver(self,x,y):
  self.action+=rect(x-18,y-65,36,130,'#8999b2',7)+rect(x+18,y-25,37,50,'#505c76',5)+path(f'M{x+34} {y+26}v45',stroke='#8999b2',sw=6)
 def photo(self):
  a=json.loads((R/'media/manifest.json').read_text())['deep-field'];self.rasters.append(a)
  px,py,pw,ph=(100,435,780,650) if self.p else (330,160,1260,565)
  self.g(f'<svg x="{px}" y="{py}" width="{pw}" height="{ph}" viewBox="0 0 1470 1500" preserveAspectRatio="xMidYMid slice" overflow="hidden"><image href="{a["file"]}" width="1470" height="1500"/></svg>','observed-field')
  self.overlay+=self.t(self.x,1120 if self.p else 780,'NASA, ESA, CSA, and STScI',28,MUT)
  return px,py,pw,ph
 def write(self,p,sid,text):
  self.overlay+=self.t(self.x,325 if self.p else 85,A.HEAD[self.i],37 if self.p else 44)
  d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[]
  for a in self.rasters:
   dest=p/a['file'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/'media'/Path(a['file']).name,dest)
  for name,role,b in [('sky','background',self.bg),('light-and-evidence','action',self.action),('depth','foreground',rect(0,self.h-10,self.w,10,BG)),('text-only','overlay',self.overlay)]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':name,'role':role,'svg_asset':str(f.relative_to(p)),'raster_assets':[a for a in self.rasters if a['file'] in b],'provenance':'Original commissioned light-time diagrams or explicitly licensed NIRCam observation; schematic signal routes are not experimental measurements or old episode scenes.'})
  cp={'version':1,'name':'cosmic-observation-and-plum-analysis','reason':'Observed NIRCam colors remain unchanged. Plum diagrams separate schematic light paths from real imagery; emission violet, received light warm white, wavelength shift coral.','continuity':'Symbol colors keep their meaning; no arbitrary episode-index recoloring.','context':{'mode':'diagram','time':'not-applicable','light_source':'Self-luminous stars and emitted light; explanatory lines are symbolic.','sky_colors':[]},'protected':[INK,LIGHT,VIOLET,RED,BLUE],'roles':{'background':{},'action':{},'foreground':{},'overlay':{}}}
  return {'version':1,'space':SPACES[self.i],'before':CHANGES[self.i][0],'after':CHANGES[self.i][1],'narration_link':text,'layers':layers,'contacts':[],'color_direction':cp,
          'picture_viewport':[70,420,830,690] if self.p else [150,145,1620,600]}

def draw(i,fmt,lang):
 s=Scene(i,fmt,lang);x,y=s.x,s.y;p=s.p;half=300 if p else 600
 if i in (0,9):
  px,py,pw,ph=s.photo()
  if i==0:
   s.note(('Ảnh Webb · màu gán từ các bộ lọc hồng ngoại','Webb observation · assigned infrared-filter colors'))
   # A pointer moves across the observed field, without assigning unsourced ages.
   s.g(path(f'M{px+pw*.7} {py+ph*.27}h38m-19 -19v38',stroke=INK,sw=3),'inspect-field');s.mv('inspect-field',{'x':0,'y':0},{'x':-pw*.3,'y':ph*.35})
  else:
   s.overlay+=s.t(x,410 if p else 135,('SMACS 0723 · cụm: khoảng 4,6 tỷ năm','SMACS 0723 · cluster: about 4.6 billion years'),29,LIGHT)
   s.g(path(f'M{px+pw*.49} {py+ph*.6}q50 -55 110 -10',stroke=LIGHT,sw=4),'cluster-pointer');s.mv('cluster-pointer',{'opacity':.25},{'opacity':1})
   s.note(('Sao tiền cảnh và thiên hà nền có thời điểm khác','Foreground stars and background galaxies have other epochs'))
 elif i==1:
  sx,ex=x-half,x+half
  s.action+=circle(sx,y,100,'#d9974b')+circle(sx,y,81,'#f4cf88')+circle(ex,y,49,'#598caf')+path(f'M{ex-18} {y-33}l28 12l-9 28l-23 -11Z','#829c76',stroke='#829c76')
  s.action+=path(f'M{sx+105} {y}H{ex-54}',stroke='#5c5065',sw=3)
  s.packet(sx+110,y);s.mv('signal',{'x':0},{'x':2*half-170})
  s.overlay+=s.t(x,y+210,('≈ 8 phút 20 giây','≈ 8 minutes 20 seconds'),40,LIGHT)+s.t(sx+(40 if p else 0),y+145,('Mặt Trời','Sun'),29,INK,230)+s.t(ex-(65 if p else 0),y+145,('Trái Đất','Earth'),29,INK,230)
  s.note(('Sơ đồ · phóng đại Trái Đất, nén khoảng cách','Schematic · Earth enlarged, distance compressed'))
 elif i in (2,3,5,11):
  sx,ex=x-half,x+half
  s.action+=galaxy(sx,y,47) if i in (5,11) else circle(sx,y,35,VIOLET)
  s.receiver(ex,y);s.action+=path(f'M{sx+50} {y}H{ex-30}',stroke='#5c5065',sw=3)
  s.packet(sx+55,y);s.mv('signal',{'x':0},{'x':2*half-84})
  if i==2:
   for k in range(5):
    xx=sx+k*half/2;s.action+=path(f'M{xx} {y+83}v20',stroke=MUT,sw=3)
   s.overlay+=s.t(x,y-130,'c ≈ 300 000 km/s',38,LIGHT)+s.t(x,y+180,('1 năm ánh sáng = quãng đường','1 light-year = a distance'),35,VIOLET)
   s.note(('Ví dụ đường đi trong 1 năm · không phải đơn vị thời gian','One-year path example · not a unit of time'))
  elif i==3:
   s.overlay+=s.t(sx+(40 if p else 0),y+160,('Phát','Emit'),32,VIOLET,230)+s.t(ex-(65 if p else 0),y+160,('Nhận','Receive'),32,LIGHT,230)+s.t(x,y-150,('4 năm ánh sáng → chờ 4 năm','4 light-years → a 4-year wait'),35,INK)
   s.note(('Ví dụ khoảng cách cố định · không theo tỷ lệ','Fixed-distance example · not to scale'))
  elif i==5:
   s.overlay+=s.t(sx+(40 if p else 0),y+150,('Lúc phát','Emission'),30,VIOLET,250)+s.t(ex-(65 if p else 0),y+150,('Bây giờ','Now'),30,LIGHT,250)+s.t(x,y-160,('Ví dụ: ánh sáng đi 10 tỷ năm','Example: 10 billion years of travel'),35,INK)
   s.note(('Thông tin lúc phát sáng · người xem vẫn ở hiện tại','Information from emission · observer remains in the present'))
  else:
   s.packet(sx+55,y+80,'newer',VIOLET);s.mv('newer',{'x':0},{'x':half*.65})
   s.overlay+=s.t(x,y-160,('Tin cũ đến · tin mới còn trên đường','Old light arrives · newer light is still travelling'),35,LIGHT)
   s.note(('Không thấy ngay trạng thái hiện tại của nguồn xa','The distant source’s present state is not instantly visible'))
 elif i==4:
  # Front-on aperture comparison, not a fabricated telescope optical route.
  a,b=x-(170 if p else 380),x+(170 if p else 380)
  s.action+=ellipse(a,y,60,95,'#99a1b6')+ellipse(b,y,100,180,'#99a1b6')+ellipse(a,y,12,20,BG)+ellipse(b,y,20,35,BG)
  for j in range(7):
   yy=y-140+j*46
   if abs(yy-y)<85:s.g(arrow(a-100,yy,85,0,LIGHT,16 if p else 12),f'small-ray-{j}');s.mv(f'small-ray-{j}',{'x':-100 if p else -240},{'x':0})
   s.g(arrow(b-140,yy,120,0,LIGHT,16 if p else 12),f'large-ray-{j}');s.mv(f'large-ray-{j}',{'x':-100 if p else -240},{'x':0})
  s.overlay+=s.t(a,y+245,('Gương nhỏ','Small mirror'),29,INK,290)+s.t(b,y+245,('Gom nhiều hơn','Collect more'),29,INK,290)
  s.note(('So diện tích hứng sáng · cùng tốc độ ánh sáng','Collecting-area schematic · same light speed'))
 elif i==6:
  left=x-310;right=x+310
  s.action+=arrow(left,y+220,620,0,MUT,3)
  for j in range(90):
   c='#6e76a1' if j<35 else '#ab869f' if j<60 else '#b27b72';s.action+=rect(left+j*6.8,y-95,7,40,c)+rect(left+j*6.8,y+85,7,40,c)
  for k,xx in enumerate([left+65,left+120,left+220]):
   s.action+=path(f'M{xx} {y-120}v90',stroke=INK,sw=12);s.g(path(f'M{xx} {y+60}v90',stroke=INK,sw=12),f'line-{k}');s.mv(f'line-{k}',{'x':0},{'x':(xx-left)*.8})
  s.overlay+=s.t(x,y-175,('Mẫu chuẩn','Reference pattern'),31,VIOLET)+s.t(x,y+180,('Mẫu quan sát','Observed pattern'),31,RED)+s.t(x,y+280,('Bước sóng dài hơn →','Longer wavelength →'),29,MUT)
  s.note(('Vạch phổ minh họa · không phải dữ liệu đo','Illustrative spectral lines · not measured data'))
  s.action='<g data-hold="Hold the reference pattern for comparison while three spectral lines move slowly; deliberate analytical reading, not a frozen render.">'+s.action+'</g>'
 elif i==7:
  for k in range(5):
   xx=x-260+k*130;s.g(path(f'M{xx} {y-200}v400',stroke='#594963',sw=3),f'grid-{k}');s.mv(f'grid-{k}',{'x':(k-2)*130*(.72-1)},{'x':(k-2)*130*(1.42-1)})
  s.action+=path(f'M{x-395} {y-190}h790M{x-395} {y+190}h790',stroke='#594963',sw=3)
  pts=[(x-215+k*4.3,y+55*math.sin(k*math.pi/12.5)) for k in range(101)]
  s.g(path('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in pts),stroke=RED,sw=6),'wavelength');s.mv('wavelength',{'scaleX':.72},{'scaleX':1.42})
  s.overlay+=s.t(x,y+285,('λ nhận > λ phát','λ received > λ emitted'),34,RED)
  s.note(('Giãn nở theo mô hình · không làm c chậm đi tại chỗ','Expansion schematic · light is not locally slowed'))
 elif i==8:
  s.action+=circle(x-190,y-15,95,'#31263c');s.g(path(f'M{x-190} {y-95}v80l55 30',stroke=LIGHT,sw=8),'elapsed-clock');s.mv('elapsed-clock',{'rotation':0},{'rotation':155});s.motions[-1]['pivot']=[x-190,y-15]
  s.g(path(f'M{x+20} {y-75}v150M{x+185} {y-75}v150M{x+20} {y}h165',stroke=VIOLET,sw=6),'present-ruler');s.mv('present-ruler',{'scaleX':.7},{'scaleX':1.5})
  s.overlay+=s.t(x-190,y+170,('Thời gian đi','Travel time'),30,LIGHT,300)+s.t(x+(135 if p else 185),y+170,('Khoảng cách nay','Distance now'),30,VIOLET,330)+s.t(x,y-190,('Cần lịch sử giãn nở','Expansion history is needed'),34,INK)
  s.note(('Không đồng nhất khoảng cách hiện nay với c × thời gian','Present distance is not simply c × lookback time'))
 elif i==10:
  positions=[(x-230,y-130),(x,y+40),(x+230,y-130)] if p else [(x-500,y),(x,y),(x+500,y)]
  for k,(xx,yy) in enumerate(positions):
   s.g(''.join(galaxy(xx+(j-1)*(65 if p else 100),yy+((j%2)*80),(65 if p else 90),VIOLET if not k else LIGHT,k%2) for j in range(3)),f'population-{k}')
   s.overlay+=s.t(xx,yy+170,[('Mẫu xa','Distant sample'),('Mẫu khác','Another sample'),('Mẫu gần','Nearby sample')][k],28,INK,270)
  focus_x=x-(230 if p else 500);focus_y=y-30 if p else y+20;radius=105 if p else 125
  if p:
   marker=path(f'M{focus_x-52} {y-245}h104L{focus_x} {y-160}Z',LIGHT,LIGHT,3)
  else:
   marker=f'<circle cx="{focus_x}" cy="{focus_y}" r="{radius}" fill="none" stroke="{LIGHT}" stroke-width="8"/>'+path(f'M{focus_x-18} {focus_y}h36M{focus_x} {focus_y-18}v36',stroke=LIGHT,sw=4)
  s.g(marker,'sample-inspection');s.mv('sample-inspection',{'x':0},{'x':460 if p else 1000},reason='An observational inspection cursor compares separate, stationary galaxy samples; no galaxy is evolving or travelling between populations.')
  s.g(path(f'M{x-320} {y+270}h640',stroke=RED,sw=6),'comparison');s.mv('comparison',{'scaleX':.1},{'scaleX':1})
  s.note(('Quần thể khác nhau · không phải cùng thiên hà tua nhanh','Different populations · not one galaxy in time-lapse'))
 return s

def make_plan(p,indices):
 summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,i in enumerate(indices):
  a=timing['cues'][local]['startMs'];b=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=b-a
  edges=[0,1]
  if local==0 and duration>3000:
   first=2400/duration;n=max(1,math.ceil((duration-2400)/8500));edges=[0,first]+[first+(1-first)*k/n for k in range(1,n+1)]
  elif duration>9400:
   n=math.ceil(duration/8500);edges=[k/n for k in range(n+1)]
  out=[]
  for v,(ca,cb) in enumerate(zip(edges,edges[1:])):
   s=draw(i,fmt,summary['language']);sid=f'lookback-{i:02d}-{v}';clipped=[]
   for m in s.motions:
    start,end=m['start'],m['end'];af,bf=m['from'],m['to']
    if end<=ca or start>=cb:
     state=bf if end<=ca else af;m.update({'from':dict(state),'to':dict(state),'start':0,'end':1});clipped.append(m);continue
    def at(t):
     f=max(0,min(1,(t-start)/(end-start)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
    m.update({'from':at(max(start,ca)),'to':at(min(end,cb)),'start':max(0,(start-ca)/(cb-ca)),'end':min(1,(end-ca)/(cb-ca))});clipped.append(m)
   s.motions=clipped;graph=s.write(p,sid,summary['beats'][local]['narration'])
   if i in (0,9):graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1+ca*.12},'to':{'cx':.5,'cy':.5,'zoom':1+cb*.12},'reason':'Inspect faint galaxies in the actual observed field while the fixed credit and epistemic label remain readable.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (4,9,10) else 'action','subject':A.HEAD[i][1],'action':CHANGES[i][1],'motivation':summary['beats'][local]['narration'],'new_information':CHANGES[i][1],'visual_family':SPACES[i],'weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'wide' if i in (0,9,10) else 'insert','palette':'light-archive','scene_graph':graph,'motion':s.motions,
    'lighting':{'source':'ambient','side':'left','color':'#eee1ff','intensity':.01,'reason':'Sources emit their own light; observation keeps assigned infrared colors; explanatory strokes are symbolic.'},
    'camera':{'view':'front','axis':'neutral','reason':'Separate emission from reception and observed images from hypothetical signal diagrams.'},
    'acting':{'intent':CHANGES[i][1],'eyeline':'Follow the emitted packet, received signal or measured line pattern.','continuity':'Packets retain identity across the route; schematic scale is explicitly qualified.','object_action':CHANGES[i][0]+' → '+CHANGES[i][1]},'transition':'cut','transition_reason':'A new causal stage, measurement or scale warrants a cut; ongoing physical states continue across subdivided cuts.'}
   if duration*(cb-ca)>7000:q['hold_reason']='Continuous '+CHANGES[i][1].lower()+'; preserve full signal travel or measurement.'
   out.append(q)
  shots.append(out)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' authored for light-travel-time explanation','continuity':'Emission violet, received light warm white; actual observation colors unchanged.','layers':['Deep plum sky or licensed observation','Original packet trajectories, spectra or population samples','Fixed text-only annotations and source credit']} for i in indices},
  'palettes':{'light-archive':{'wall':BG,'floor':'#21192b','sky':BG,'trim':VIOLET,'meaning':'Dark plum analytical sky; observed field retains assigned scientific filter colors.'}},
  'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],
  'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'A picture received now carries information emitted long ago.','mechanism':'Finite light speed separates emission and reception; cosmic expansion changes wavelength and the time-distance relation.','payoff':summary['retention']['resolution'],'limits':'Simplified fixed-distance examples, qualitative spectra, expansion model, populations not the same galaxy time-lapse, NIRCam mapped colors.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':VIOLET,'listener_color':LIGHT},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 pp=p/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(p/'summary.json',p,pp,None);print('COMPOSED',p,timing['durationMs'],flush=True)

def build():
 initial=[]
 for lang in ('vi','en'):
  master=R/lang/'youtube/project';make_plan(master,list(range(12)));initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/lookback-time/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==initial,'Picture revision must preserve narration'
 else:out.write_text(json.dumps({'editions':initial},indent=2)+'\n')
if __name__=='__main__':build()
