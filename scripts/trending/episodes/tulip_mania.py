"""Original object-led historical documentary: bulbs, contracts, quoted and paid value."""
import sys,json,math,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,path,label,group
from compose import compose
from direction import digest
spec=importlib.util.spec_from_file_location('author',ROOT/'scripts/trending/examples/tulip-mania/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/tulip-mania';BG='#202b31';PAPER='#ddcba7';RED='#cb6c69';GOLD='#d5b36b';GREEN='#89a98f';INK='#f5ebd8'
FAMILIES=['house-price-question','collector-garden','selected-varieties','winter-delivery-contract','quoted-versus-paid','expectations-and-bloom','buyer-withdrawal','contract-dispute','pamphlet-transmission','limited-trading-network','historical-label','four-distinct-objects']
def tulip(x,y,k=1):
 b=path(f'M{x} {y+125*k}Q{x+15*k} {y+40*k} {x} {y-10*k}',stroke=GREEN,sw=10*k)
 b+=path(f'M{x} {y+105*k}Q{x-100*k} {y+55*k} {x-77*k} {y-30*k}Q{x-25*k} {y+30*k} {x} {y+105*k}',c='#6f9679')
 b+=path(f'M{x+3*k} {y+90*k}Q{x+90*k} {y+50*k} {x+65*k} {y-15*k}Q{x+25*k} {y+30*k} {x+3*k} {y+90*k}',c='#9cb394')
 b+=path(f'M{x-68*k} {y-110*k}Q{x-105*k} {y+15*k} {x} {y+25*k}Q{x+95*k} {y+10*k} {x+67*k} {y-112*k}Q{x+30*k} {y-95*k} {x} {y-145*k}Q{x-30*k} {y-90*k} {x-68*k} {y-110*k}Z',c='#f0dfbc',stroke='#c1ae90',sw=2)
 for a in [-48,-23,2,27,47]:b+=path(f'M{x+a*k} {y-98*k}Q{x+(a+12)*k} {y-45*k} {x+a*.35*k} {y+12*k}',stroke='#a53d47',sw=(9 if a%2 else 15)*k)
 return b
def bulb(x,y,k=1):
 b=path(f'M{x} {y-70*k}C{x-20*k} {y-30*k} {x-65*k} {y-15*k} {x-52*k} {y+40*k}Q{x} {y+88*k} {x+52*k} {y+40*k}C{x+65*k} {y-15*k} {x+20*k} {y-30*k} {x} {y-70*k}Z',c='#bd8a66',stroke='#e5c39c',sw=3)
 for j in [-32,-15,8,28]:b+=path(f'M{x+j*.2*k} {y-48*k}Q{x+j*1.6*k} {y+15*k} {x+j*.7*k} {y+58*k}',stroke='#8e6048',sw=3*k)
 for j in range(7):b+=path(f'M{x+(j-3)*9*k} {y+65*k}q{(j-3)*4*k} {15*k} {(j-3)*7*k} {28*k}',stroke='#c9bc95',sw=2*k)
 return b
def house(x,y,k=1):
 b=path(f'M{x-85*k} {y+130*k}V{y-80*k}L{x-40*k} {y-80*k}V{y-120*k}H{x+40*k}V{y-80*k}H{x+85*k}V{y+130*k}Z',c='#876d60',stroke=PAPER,sw=3)
 for xx in [-45,35]:
  for yy in [-40,25,90]:b+=rect(x+xx*k,y+yy*k,27*k,35*k,'#b8c1af')
 return b
class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.en=lang=='en';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.x=465 if self.p else 960;self.y=790 if self.p else 480;self.bg=rect(0,0,self.w,self.h,BG);self.body='';self.overlay='';self.motions=[];self.rasters=[]
  # Object-led historical plate; no full-width table/backplate behind annotations.
  self.bg+=path(f'M{self.x-370} {self.y+260}H{self.x+370}',stroke='#756758',sw=3)
 def text(self,x,y,t,size=35,c=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,size,c,width or (590 if self.p else 1650))
 def add(self,b,n,to,start=0,end=1,fr=None):
  self.body+=group(b,n);self.motions.append({'target':'.'+n,'start':start,'end':end,'from':fr or {k:0 for k in to},'to':to,'origin':'50% 50%','ease':'none','reason':'Progress of '+FAMILIES[self.i]+' follows narrated conceptual comparison; symbolic illustration, not measured prices or a documented transaction.'})
 def paper(self,x,y,n='contract'):
  b=rect(x-120,y-145,240,290,PAPER,4)
  for k in range(5):b+=path(f'M{x-85} {y-85+k*35}H{x+65-10*(k%2)}',stroke='#6b655a',sw=5)
  b+=circle(x+55,y+105,20,RED);return b
 def write(self,p,sid,narr):
  self.overlay+=self.text(self.x,320 if self.p else 85,A.HEAD[self.i],34 if self.p else 44)
  self.overlay+=self.text(self.x,1165 if self.p else 835,('Minh họa lịch sử · không phải giao dịch được phục dựng','Historical illustration · not a reconstructed transaction'),28,'#cfbc9e')
  layers=[];
  for a in self.rasters:
   dest=p/a['file'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/'research/semper-augustus.jpg',dest)
  d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True)
  for n,role,b in [('historical-setting','background',self.bg),('objects-and-promises','action',self.body),('object-reference','foreground',path(f'M{self.x-15} {self.y+275}H{self.x+15}',stroke=GOLD,sw=2)),('text-only-annotations','overlay',self.overlay)]:
   f=d/(n+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':n,'role':role,'svg_asset':str(f.relative_to(p)),'raster_assets':[a for a in self.rasters if a['file'] in b],'provenance':'Original code-drawn botanical, architectural and contractual illustrations for Tulip Mania; no external pixels or copied historical transaction.'})
  return {'version':1,'space':FAMILIES[self.i],'before':'Objects and promises remain distinct','after':A.HEAD[self.i][1]+' becomes visible through object progression','narration_link':narr,'layers':layers,'contacts':[]}
def draw(i,fmt,lang):
 s=Scene(i,fmt,lang);x,y=s.x,s.y;p=s.p;gap=215 if p else 420
 if i==11:s.bg=rect(0,0,s.w,s.h,BG)
 if i==0:
  s.body+=bulb(x-gap,y,1.2)+house(x+gap,y,.8);s.add(s.text(x,y,'?',100,GOLD),'question',{'opacity':1},fr={'opacity':.2});s.overlay+=s.text(x,y+190,('So sánh ≠ giao dịch','Comparison ≠ transaction'),30,GOLD)
 elif i==1:
  meta=json.loads((R/'research/botanical-asset.json').read_text());s.rasters=[{'file':'assets/licensed/semper-augustus.jpg','sha256':meta['sha256'],'creator':'Unknown seventeenth-century illustrator; scan shared by James St. John','license':'Public domain; PD-old-100-expired','source':meta['url']}]
  px,py,pw,ph=(225,440,475,640) if p else (700,145,420,620)
  # Preserve the complete historical illustration instead of presenting a modern live flower.
  s.body+=f'<image href="assets/licensed/semper-augustus.jpg" x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid meet"/>'
  s.add(path(f'M{px+pw*.8} {py+ph*.16}h45m-22 -22v44',stroke=RED,sw=7),'botanical-inspection',{'x':-pw*.48,'y':ph*.22})
  s.overlay+=s.text(x,1120 if p else 795,('Minh họa thế kỷ 17 · phạm vi công cộng','17th-century illustration · public domain'),28)
 elif i==2:
  for k in range(3):
   xx=x+(k-1)*(220 if p else 400);s.body+=rect(xx-70,y+135,140,65,'#715744',8)+tulip(xx,y,.85 if k!=1 else 1.2)
  s.add(path(f'M{x-260} {y-205}h110m-55 -22v44',stroke=GOLD,sw=8),'variety-inspection',{'x':520 if p else 800})
 elif i==3:
  s.body+=rect(x-340,y+95,300,115,'#695446')+bulb(x-190,y+135,.7);s.add(s.paper(x+160,y-55),'future-contract',{'x':40},fr={'x':-40});s.overlay+=s.text(x,y+330,('Dưới đất → giao về sau','Underground → later delivery'),30,GOLD)
 elif i==4:
  s.body+=s.paper(x-gap,y);s.add(circle(x+gap,y,65,GOLD),'actual-payment',{'opacity':.25},fr={'opacity':1});s.overlay+=s.text(x,y+210,('Giá ghi trên giấy ≠ khoản đã trả','Written price ≠ payment'),34,GOLD)
 elif i==5:
  s.body+=tulip(x-gap,y,1.1)
  for k in range(4):s.add(s.paper(x+gap-50,y+30-k*8),'promise-'+str(k),{'x':k*20,'y':-k*25},fr={'x':-60,'y':70})
 elif i==6:
  s.body+=bulb(x-gap,y,1.2)+s.paper(x,y);s.add(circle(x+gap,y,65,GOLD),'withdrawn-payment',{'x':170,'opacity':0},fr={'x':0,'opacity':1});s.overlay+=s.text(x,y+215,('Người bán còn củ · người mua không trả','Seller keeps bulb · buyer will not pay'),30,GOLD)
 elif i==7:
  s.body+=s.paper(x-gap*.65,y)+s.paper(x+gap*.65,y)
  s.add(s.text(x,y,'?',90,RED),'debt-question',{'opacity':1},fr={'opacity':.15});s.add(path(f'M{x-250} {y+205}H{x+250}',stroke=GOLD,sw=6),'unsettled-time',{'scaleX':1},fr={'scaleX':.1})
 elif i==8:
  for k in range(3):s.add(s.paper(x+(k-1)*(200 if p else 360),y),'retelling-'+str(k),{'opacity':1},k*.2,1,{'opacity':.1})
  s.overlay+=s.text(x,y+230,('Châm biếm → kể lại → kiểm chứng?','Satire → retelling → evidence?'),30,GOLD)
 elif i==9:
  pts=[(-160,-100),(120,-140),(-100,100),(170,75)]
  for k,(a,b) in enumerate(pts):
   s.body+=circle(x+a,y+b,30,GOLD);s.add(path(f'M{x+a} {y+b}L{x} {y}',stroke=GREEN,sw=7),'trade-link-'+str(k),{'opacity':1},fr={'opacity':.1})
  s.body+=bulb(x,y,.7)
 elif i==10:
  s.body+=s.paper(x,y);s.add(s.text(x,y,'1?',110,RED),'first-question',{'opacity':1},fr={'opacity':.2});s.overlay+=s.text(x,y+220,('Tên gọi cần định nghĩa và tư liệu','Labels need definitions and evidence'),30,GOLD)
 else:
  # Native portrait uses a square arrangement, landscape a horizontal comparison.
  pts=[(x-190,y-155),(x+190,y-155),(x-190,y+155),(x+190,y+155)] if p else [(x-570,y),(x-190,y),(x+190,y),(x+570,y)]
  for k,(xx,yy) in enumerate(pts):
   b=bulb(xx,yy,.85) if k==0 else s.paper(xx,yy) if k in [1,2] else circle(xx,yy,65,GOLD)
   if k==1:b+=s.text(xx,yy-110,('Giá chào','Quote'),28,'#554533',220)
   if k==2:b+=s.text(xx,yy-110,('Hợp đồng','Contract'),28,'#554533',220)
   s.add(b,'distinction-'+str(k),{'y':0},0,1,{'y':-65+10*k})
  s.overlay+=s.text(x,1160 if p else y+235,('Bốn điều khác nhau','Four different things'),32,GOLD)
 # Explicit documentary inspection sweeps the displayed object/evidence. Not a price trace.
 if i not in [1,2]:
  yy=y+165 if i!=11 else (1090 if p else y+160)
  s.add(path(f'M{x-280} {yy}h65m-32 -14v28',stroke=GOLD,sw=9),'evidence-inspection',{'x':560})
 return s

def plan(p):
 d=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());shots=[]
 for i in range(12):
  dur=(t['cues'][i+1]['startMs'] if i<11 else t['durationMs'])-t['cues'][i]['startMs'];n=math.ceil(dur/2800);pieces=[(k/n,(k+1)/n) for k in range(n)]
  if i==0:pieces=[(0,min(.3,2400/dur)),(min(.3,2400/dur),.65),(.65,1)]
  rows=[]
  for j,(a,b) in enumerate(pieces):
   s=draw(i,d['video_format'],d['language']);sid=f'tulip-{i:02}-{j}'
   for m in s.motions:
    lo,hi=m['start'],m['end'];fr=m['from'].copy();to=m['to'].copy()
    def state(q):
     z=max(0,min(1,(q-lo)/(hi-lo)));return {k:fr.get(k,0)+(to.get(k,fr.get(k,0))-fr.get(k,0))*z for k in fr.keys()|to.keys()}
    m.update(start=0,end=1,**{'from':state(a),'to':state(b)})
   graph=s.write(p,sid,d['beats'][i]['narration'])
   # Inspect the specific comparison and paper details, preserving action phase across cuts.
   # Fixed text remains outside magnification. No arbitrary shake or pan.
   if s.p:
    z0,zend=(1.02,1.16) if i==11 else (1.05,1.40)
    graph['picture_viewport']=[0,410,1080,720]
   else:
    z0,zend=(1.08,1.31) if i==11 else (1.45,1.95)
    graph['picture_viewport']=[0,165,1920,600]
   def view(q):
    z=z0+(zend-z0)*q
    return {'cx':s.x/s.w,'cy':(s.y+(s.h/2-s.y)/z)/s.h,'zoom':z}
   graph['camera_path']={'from':view(a),'to':view(b),'reason':'Inspect '+A.HEAD[i][1]+': bring the flower markings, contractual document or distinct payment into legible view, preserving chronological progress; fixed qualification stays outside the picture viewport.'}
   rows.append({'id':sid,'role':'hook' if i==0 and j==0 else 'ending' if i==11 else 'b-roll' if i in (1,8) else 'action','subject':A.HEAD[i][1],'action':A.TEXT[i][1],'motivation':A.TEXT[i][1],'new_information':A.TEXT[i][1],'visual_family':FAMILIES[i],'weight':b-a,'set':FAMILIES[i],'light':'warm','emotion':'curious','pose':'rest','framing':'wide' if j==0 else 'insert','palette':'dutch-doc','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':PAPER,'intensity':.02,'reason':'Warm still-life illustration on a dark historical documentary field, not a period photograph.'},'camera':{'view':'front','axis':'neutral','reason':'Keep bulb, contract and payment visible in native layout without decorative zoom.'},'acting':{'intent':A.HEAD[i][1],'eyeline':'Follow the physical object or contract named in narration.','continuity':'Bulb brown, paper parchment, payment gold; no people or fabricated historical actions.','object_action':A.TEXT[i][1]},'transition':'cut','transition_reason':'Advance historical evidence or conceptual distinction while preserving continuous object progression.'})
  shots.append(rows)
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f,'continuity':'Original Tulip Mania object illustrations; no documented transaction reconstruction.','layers':['Dark historical still-life ground','Bulbs, papers, payment or evidence action','Fixed text-only qualification']} for f in FAMILIES},'palettes':{'dutch-doc':{'wall':BG,'floor':BG,'sky':BG,'trim':GOLD,'meaning':'Parchment contracts, brown bulbs, red petals and gold payment distinguish object roles.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':A.SOURCES[0]} for i in range(12)],'script':{'opening_question':A.TEXT[0][1],'contradiction':'A legendary quoted price is not proof of completed payment or nationwide ruin.','mechanism':'Rare collectors objects, future-delivery contracts, rising expectations and nonpayment.','payoff':d['retention']['resolution'],'limits':'Original symbolic diagrams, no numerical price dataset or reconstructed merchant. Historiography informed by publicly read Goldgar introduction, not full book.','beats':[{'purpose':A.HEAD[i][1],'visual_evidence':A.TEXT[i][1],'cause_from':[] if i==0 else [i-1],'claim_ids':[f'claim-{i}']} for i in range(12)]}}
 q=p/'input-plan.json';q.write_text(json.dumps({'style_id':d['visual_style'],'content_id':d['content_id'],'language':d['language'],'cast':{'hero_color':RED,'listener_color':GREEN},'captions':{'phrase_layout':True},'direction':direction,'editions':{d['video_format']:shots}},ensure_ascii=False,indent=2));compose(p/'summary.json',p,q,None)
def build():
 for lang in ['vi','en']:
  master=R/lang/'youtube/project';plan(master);portrait=R/lang/'portrait/project';portrait.mkdir(parents=True,exist_ok=True)
  for n in ['voiceover.wav','timeline.json','voice.json','script.txt']:shutil.copyfile(master/n,portrait/n)
  d=json.loads((master/'summary.json').read_text());d['video_format']='tiktok';(portrait/'summary.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));plan(portrait)
if __name__=='__main__':build()
