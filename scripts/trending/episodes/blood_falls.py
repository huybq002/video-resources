#!/usr/bin/env python3
"""Original glacier, hydrology and particle illustrations for commissioned Blood Falls."""
import argparse,importlib.util,json,math,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import Stage,rect,circle,ellipse,path,poly,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('blood_author',ROOT/'scripts/trending/examples/blood-falls/author.py');author=importlib.util.module_from_spec(spec);spec.loader.exec_module(author)
RANGES=author.RANGES;CHANGES=author.CHANGES
SPACES=['glacier-face','dry-valley','basal-cutaway','brine-chemistry','surface-inference','radar-section','pressure-conduit','freezing-comparison','latent-heat-boundary','connected-outlet','air-interface','oxidation-boundary','rust-comparison','microscope-sample','amorphous-structure','outlet-color-origin','marine-history','reservoir-alternatives','episodic-apron','glacier-resolution']
INK='#132c40';RUST='#a63e23';IRON='#93411f';SALT='#6033a3';ICE='#dcecf0';WATER='#16749b';PAPER='#fffdf7'
def drawing(i,fmt,lang,variant=0):
 p=fmt=='tiktok';en=lang=='en';s=Stage(fmt,'lab',author.HEAD[i][en],lang);s.space=SPACES[i];w,h=s.w,s.h;x=w*(.43 if p else .5);y=h*(.52 if p else .51);left=w*.15;right=w*(.73 if p else .86);uw=right-left
 s.bg=rect(0,0,w,h,PAPER);s.fg=path(f'M0 {h*.84}H{w}',stroke='#d8d6d0',sw=3);s.action='';s.overlay=''
 def tx(xx,yy,a,size=38,col=INK,width=None):return label(xx,yy,a[en] if isinstance(a,tuple) else a,size,col,width or uw)
 def g(body,n):s.action+=group(body,n)
 def mv(n,a,b,start=0,end=.95,why=None,origin='50% 50%'):
  # A reveal must become legible promptly, rather than wash out for a whole sentence.
  if 'opacity' in a and 'opacity' in b and b['opacity']>a['opacity']:
   end=min(end,start+.22)
  s.move(n,a,b,start,end,why,origin=origin)
 def note(a):
  yy=430 if p else h*.19
  s.overlay+=rect(w*.06,yy-44,w*.84,110 if p else 90,'#fffdf7',12,INK,2)+tx(x,yy,a,38)
 def glacier(cut=False):
  # Field reference: Sklute 2022 Fig 1A,C. Broad ice cliff behind a low,
  # irregular ochre apron; no pointed red cone, vent or erupting mountain.
  s.bg=rect(0,0,w,h,'#c8e4f3')
  s.bg+=path(f'M0 {h*.34}Q{w*.17} {h*.25} {w*.32} {h*.34}T{w*.61} {h*.35}L{w} {h*.30}V{h}H0Z','#475866','#475866',2)
  s.bg+=path(f'M0 {h*.39}Q{w*.20} {h*.31} {w*.40} {h*.39}Q{w*.57} {h*.33} {w*.74} {h*.40}L{w*.93} {h*.45}L{w*.92} {h*.65}L{w*.70} {h*.66}L{w*.54} {h*.62}L{w*.31} {h*.65}L0 {h*.67}Z','#f1faff','#6b91a7',3)
  for k in range(22):
   xx=w*(.02+k*.041);top=h*(.39+.018*math.sin(k*.8));bottom=h*(.64+.014*math.cos(k))
   s.bg+=path(f'M{xx} {top}q{-w*.012} {h*.08} 0 {h*.14}L{xx-w*.006} {bottom}',stroke=['#7193a7','#9cb9c8','#60859c'][k%3],sw=3+k%3)
  s.bg+=path(f'M0 {h*.68}L{w*.31} {h*.64}L{w*.52} {h*.61}L{w*.71} {h*.67}L{w} {h*.67}V{h}H0Z','#b4a797','#796b5e',3)
  for k in range(20):
   xx=w*((k*.137)%1);yy=h*(.70+((k*.061)% .22));s.bg+=ellipse(xx,yy,8+k%4*4,4+k%3*3,['#7b807e','#c6c7bf','#8f9089'][k%3])
  s.fg=path(f'M0 {h*.88}Q{w*.22} {h*.85} {w*.48} {h*.90}T{w} {h*.87}V{h}H0Z','#d9ddda','#c5cece',3)
  if cut:
   s.bg+=rect(left,h*.48,uw*.75,h*.21,'#dfedf8',3)+rect(left,h*.68,uw*.75,h*.065,'#776452',3)
 def fan(n='fan'):
  # A low rough-edged surface deposit, not a growing red triangular solid.
  b=path(f'M{w*.51} {h*.61}Q{w*.47} {h*.63} {w*.44} {h*.65}L{w*.37} {h*.68}L{w*.41} {h*.70}L{w*.30} {h*.74}L{w*.38} {h*.76}L{w*.28} {h*.79}Q{w*.52} {h*.84} {w*.83} {h*.79}L{w*.75} {h*.76}L{w*.79} {h*.73}L{w*.67} {h*.72}L{w*.64} {h*.67}L{w*.56} {h*.65}Z','#a94827','#a94827',3)
  for k in range(13):
   xx=w*(.37+k*.027);yy=h*(.72+.035*math.sin(k*1.3));b+=ellipse(xx,yy,w*.025,h*.009,['#cf8750','#893c25','#d3a778'][k%3])
  for k in range(4):
   b+=path(f'M{w*.52} {h*.62}Q{w*(.43+k*.05)} {h*.70} {w*(.36+k*.12)} {h*.79}',stroke=['#754b35','#c28e61'][k%2],sw=5+k)
  g(b,n)
 def route(n='route'):
  g(path(f'M{left+35} {h*.71}L{w*.34} {h*.70}L{w*.39} {h*.59}L{w*.47} {h*.60}L{w*.52} {h*.61}',stroke=WATER,sw=18),n);mv(n,{'opacity':.1},{'opacity':1},end=.82)
 if i in (0,1,2,4,5,6,9,15,18,19):
  glacier(i in (2,4,5,6,9,15,19))
  if i in (0,1,18,19):fan();mv('fan',{'opacity':.55},{'opacity':1},end=.9,origin='0% 0%')
  if i==0:
   g(path(f'M{w*.52} {h*.61}Q{w*.48} {h*.68} {w*.42} {h*.72}T{w*.36} {h*.79}',stroke='#6f4632',sw=7),'seeping-water');mv('seeping-water',{'opacity':.1},{'opacity':1},end=.9)
  elif i==1:
   s.overlay+=tx(x,h*.30,('Thung lũng khô McMurdo','McMurdo Dry Valleys'),32)
   g(path(f'M{left} {h*.65}L{w*.61} {h*.69}',stroke=INK,sw=4),'locator');mv('locator',{'opacity':0},{'opacity':1},start=.2)
  elif i in (2,6,9,19):
   route();g(ellipse(left+uw*.25,h*.73,uw*.25,30,WATER),'basal-liquid');mv('basal-liquid',{'scaleX':.5},{'scaleX':1},end=.85)
   note(('Mặt cắt minh họa · không đúng tỷ lệ','Schematic cutaway · not to scale'))
  elif i==4:
   s.action+=rect(left,h*.40,90,45,INK,6)+path(f'M{left+45} {h*.44}V{h*.50}',stroke=INK,sw=8)
   g(ellipse(x,h*.72,uw*.30,45,WATER),'inferred-zone');mv('inferred-zone',{'opacity':0},{'opacity':.65},start=.4)
   note(('Đo tín hiệu → diễn giải','Measure signals → interpret'))
  elif i==5:
   s.action+=rect(left,h*.42,95,38,INK,6)
   g(path(f'M{left+45} {h*.46}L{x} {h*.70}L{right-45} {h*.46}',stroke='#6033a3',sw=7),'radar-pulse');mv('radar-pulse',{'opacity':.05},{'opacity':1},end=.7)
   g(ellipse(x,h*.70,uw*.23,24,WATER),'radar-return');mv('radar-return',{'opacity':0},{'opacity':1},start=.4)
   note(('Tín hiệu radar minh họa','Illustrative radar signal'))
  elif i==15:
   route();fan();mv('fan',{'opacity':0},{'opacity':1},start=.4);note(('Đỏ tại cửa thoát ≠ hồ đỏ bên dưới','Red outlet ≠ red lake underneath'))
  elif i==18:
   g(path(f'M{w*.52} {h*.61}Q{w*.54} {h*.70} {w*.66} {h*.78}',stroke='#dd6a43',sw=19),'new-pulse');mv('new-pulse',{'scaleY':.02},{'scaleY':1},end=.7,origin='0% 0%')
   g(ellipse(w*.76,h*.79,w*.045,h*.015,'#c3cbc8'),'eroded-edge');mv('eroded-edge',{'opacity':0},{'opacity':1},start=.6)
 elif i==3:
  s.action+=path(f'M{left} {y-190}V{y+190}Q{x} {y+245} {right} {y+190}V{y-190}',stroke=INK,sw=9)+rect(left+7,y-70,uw-14,260,'#dceef9',12)
  for k in range(16):
   xx=left+40+(k%4)*(uw-80)/3;yy=y-30+(k//4)*55;col=IRON if k%2 else SALT;n='ion'+str(k);g(circle(xx,yy,13,col),n);mv(n,{'x':-12,'y':5},{'x':12,'y':-6},end=.95)
  note(('Sắt hòa tan · muối · ký hiệu phóng đại','Dissolved iron · salt · enlarged symbols'))
 elif i==7:
  for k in range(2):
   xx=left+k*uw*.54;s.action+=rect(xx,y-160,uw*.44,310,'#e9f4fc',12,INK,5)+tx(xx+uw*.22,y-200,('Nước ngọt' if k==0 else 'Nước mặn') if not en else ('Fresh' if k==0 else 'Salty'),30,width=uw*.45)
   g(rect(xx+7,y-150,uw*.44-14,290,ICE if k==0 else WATER,8),'freezing'+str(k));mv('freezing'+str(k),{'opacity':0},{'opacity':1 if k==0 else .6},start=.15)
   if k:
    for j in range(9):s.action+=circle(xx+20+j%3*uw*.12,y-100+j//3*90,9,SALT)
  crystal=''
  for row in range(3):
   for col in range(3):
    xx=left+uw*(.07+col*.14);yy=y-100+row*95
    crystal+=path(f'M{xx-15} {yy}h30m-15-22v44m-13-34l26 24m-26 0l26-24',stroke='#65818c',sw=4)
  g(crystal,'ice-structure');mv('ice-structure',{'opacity':0},{'opacity':1},start=.2)
  for k in range(3):
   yy=y-100+k*100;g(path(f'M{left+uw*.59} {yy}q35 -12 70 0t70 0',stroke='#426d84',sw=4),'liquid-ripple'+str(k));mv('liquid-ripple'+str(k),{'x':-8},{'x':8},end=.95)
  note(('So sánh định tính · không phải số đo','Qualitative comparison, not measurements'))
 elif i==8:
  s.action+=rect(left,y-170,uw,340,'#b6d8ee',14)+path(f'M{x} {y-170}V{y+170}',stroke=INK,sw=5)
  g(rect(left,y-170,uw*.45,340,ICE,12),'growing-ice');mv('growing-ice',{'scaleX':.2},{'scaleX':1},end=.85,origin='0% 50%')
  for k in range(3):
   yy=y-100+k*100;g(path(f'M{x-30} {yy}h{uw*.30}l-25 -20m25 20l-25 20',stroke='#b65822',sw=9),'heat'+str(k));mv('heat'+str(k),{'x':-35,'opacity':0},{'x':35,'opacity':1},start=.12+k*.1)
  note(('Nhiệt truyền ra khi đóng băng','Heat leaves the freezing boundary'))
 elif i==11:
  s.action+=rect(left,y-180,uw,360,'#f0e8dc',14)+tx(x,y-230,('Sau khi gặp không khí','After air contact'),32)
  for k in range(8):
   xx=left+uw*(.12+(k%4)*.24);yy=y-70+(k//4)*140
   g(circle(xx,yy,10,IRON),'dissolved'+str(k));mv('dissolved'+str(k),{'opacity':1},{'opacity':0},end=.65)
   cluster=''.join(circle(xx+math.cos(j)*18,yy+math.sin(j)*18,12,RUST) for j in range(5))
   g(cluster,'aggregate'+str(k));mv('aggregate'+str(k),{'scale':.05,'opacity':0},{'scale':1,'opacity':1},start=.15+k*.03)
  note(('Hạt chứa sắt · sơ đồ phóng đại','Iron-bearing particles · enlarged schematic'))
 elif i==10:
  s.bg+=rect(left,y-220,uw*.45,440,ICE,14)+rect(left+uw*.45,y-220,uw*.55,440,'#f0e8dc',14)
  s.action+=tx(left+uw*.22,y-260,('Ít oxy','Oxygen-poor'),30,width=uw*.45)+tx(left+uw*.75,y-260,('Không khí','Air'),30,width=uw*.45)
  s.action+=path(f'M{left} {y+45}H{right}',stroke=WATER,sw=60)
  for k in range(7):
   n='crossing'+str(k);xx=left+uw*.06+k*uw*.10;g(circle(xx,y+45,12,IRON),n);mv(n,{'x':0},{'x':uw*.2},end=.8)
  for k in range(6):
   xx=left+uw*(.57+(k%3)*.14);yy=y+(k//3)*70;g(circle(xx,yy,18,RUST),'oxidized'+str(k));mv('oxidized'+str(k),{'opacity':0,'scale':.1},{'opacity':1,'scale':1},start=.25+k*.06)
  for k in range(4):
   xx=left+uw*.55+k*uw*.12;g(circle(xx,y-140,12,'#4b6475')+circle(xx+16,y-140,12,'#4b6475'),'oxygen'+str(k));mv('oxygen'+str(k),{'y':-30},{'y':75},end=.8)
  note(('Sơ đồ phản ứng · hạt không đúng tỷ lệ','Reaction schematic · particles not to scale'))
 elif i==12:
  # A visibly different shortcut: a generic corroding iron plate, not a claimed Blood Falls mineral.
  s.action+=rect(left,y-130,uw*.40,260,'#777d7b',18,INK,5)
  for k in range(10):
   xx=left+30+k%3*uw*.12;yy=y-100+k//3*58
   g(ellipse(xx,yy,25,17,RUST),'rust-patch'+str(k));mv('rust-patch'+str(k),{'opacity':0},{'opacity':1},start=k*.05)
  g(circle(right-110,y,100,'#eee2d8')+tx(right-110,y+20,'?',70),'shortcut-limit');mv('shortcut-limit',{'opacity':0},{'opacity':1},start=.35)
  note(('Gỉ quen thuộc chỉ là phép so sánh','Familiar rust is only an analogy'))
 elif i==14:
  for row in range(4):
   for col in range(4):
    xx=left+30+col*uw*.12;yy=y-150+row*90;s.action+=circle(xx,yy,15,'#68594e')
    if col<3:s.action+=path(f'M{xx+16} {yy}h{uw*.12-32}',stroke='#68594e',sw=4)
  for k in range(10):
   xx=x+uw*.12+(k%3)*uw*.10+math.sin(k)*12;yy=y-130+k//3*95;g(circle(xx,yy,17+k%3*5,RUST),'amorphous'+str(k));mv('amorphous'+str(k),{'opacity':0},{'opacity':1},start=k*.045)
  s.action+=path(f'M{x-20} {y-210}V{y+210}',stroke=INK,sw=3)
  note(('Mạng đều / vô định hình · sơ đồ','Ordered / amorphous · schematic'))
 elif i==13:
  s.action+=path(f'M{left+80} {y+180}H{left+250}M{left+165} {y+180}V{y+90}Q{left+280} {y-20} {left+120} {y-160}',stroke=INK,sw=24)+rect(left+50,y+60,240,18,'#7e8586',4)
  s.action+=circle(right-100,y-20,145,'#ece5dd')+circle(right-100,y-20,145,'none')
  for k in range(9):
   xx=right-170+(k%3)*55+math.sin(k*2)*17;yy=y-90+k//3*55+math.cos(k)*18;g(circle(xx,yy,19+k%2*6,RUST),'nano'+str(k));mv('nano'+str(k),{'opacity':0},{'opacity':1},start=k*.055)
  note(('Phóng đại minh họa · không phải ảnh kính hiển vi','Illustrated magnification · not a micrograph'))
 elif i==16:
  s.action+=rect(left,y-190,uw,140,'#c8dae0',12)+poly([(left,y-40),(right,y-40),(right,y+170),(left,y+220)],'#a69b88')
  for k in range(8):s.action+=path(f'M{left} {y+10+k*24}H{right}',stroke='#817767',sw=3)
  g(tx(x,y+85,'?',92,INK),'age-question');mv('age-question',{'opacity':0},{'opacity':1},start=.35)
  note(('Lịch sử địa chất ≠ tuổi từng giọt','Geological history ≠ age of each drop'))
 elif i==17:
  for k in range(3):
   yy=y-220+k*170;s.action+=rect(left,yy,uw,135,'#d6cdc0',12)
   b=''
   if k==0:
    for j in range(12):b+=circle(left+30+j*(uw-60)/11,yy+70+(j%2)*20,13,WATER)
   elif k==1:b=ellipse(x-uw*.20,yy+70,uw*.15,30,WATER)+ellipse(x+uw*.20,yy+70,uw*.12,23,WATER)
   else:b=path(f'M{left+20} {yy+90}H{right-20}',stroke=WATER,sw=12)
   g(b,'reservoir'+str(k));mv('reservoir'+str(k),{'opacity':0},{'opacity':1},start=k*.2)
  note(('Các dạng phù hợp dữ liệu · chưa phân biệt hết','Compatible forms · not fully distinguished'))
 else:raise ValueError(i)
 s.color_direction={'version':1,'name':'Antarctic daylight and analytical paper','reason':'Material colors distinguish ice, valley stone and neutral explanatory diagrams.','continuity':'Rust is confined to surface particles; muted blue remains brine and purple remains salt.','context':{'mode':'physical' if i in (0,1,18) else 'diagram','time':'day' if i in (0,1,18) else 'not-applicable','light_source':'Diffuse daytime Antarctic sky' if i in (0,1,18) else 'Neutral schematic illustration, not underground light','sky_colors':['#c7dce5'] if i in (0,1,18) else []},'protected':[RUST,SALT,WATER],'roles':{}}
 if i==6:
  s.bg=rect(0,0,w,h,'#dcecf0');s.fg=poly([(0,h*.81),(w,h*.78),(w,h),(0,h)],'#8b8378');s.action='';s.motions=[]
  d=f'M{left} {y+180}L{x-70} {y+150}L{x-20} {y+30}L{right-70} {y+70}L{right} {y-180}'
  s.action+=path(d,stroke='#89a9c0',sw=42)+path(d,stroke=WATER,sw=20)
  for k,(xx,yy) in enumerate([(left+uw*.18,y+165),(x-55,y+110),(x+uw*.2,y+50),(right-25,y-70)]):
   g(circle(xx,yy,9,'#f1f7f8'),'brine-front'+str(k));mv('brine-front'+str(k),{'opacity':0},{'opacity':1},start=k*.18)
  s.overlay=tx(x,1180 if p else h*.72,('Áp lực đẩy qua khe · sơ đồ','Pressure through crevasses · schematic'),30)
 if i==9:
  g(circle(w*.67,h*.48,45,'none')+path(f'M{w*.52-50} {h*.48}h100',stroke=INK,sw=6),'outlet-focus');mv('outlet-focus',{'opacity':0},{'opacity':1},start=.3)
 if p and i in (3,13):s.action=group(s.action,'raised-object',transform='translate(0 -90)')
 return s

def make_plan(project,indices,gsap=None):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
  cuts=[(0,1,0)] if local or duration<=3000 else [(0,2400/duration,0),(2400/duration,1,1)]
  authored=[]
  for ca,cb,variant in cuts:
   stage=drawing(index,fmt,summary['language'],variant);before,after=CHANGES[index];sid=f'blood-falls-{index:02d}-{variant}'
   # Carry each physical action through the opening cut without replaying its start.
   if ca or cb<1:
    for m in stage.motions:
     a,b=m['start'],m['end'];old_from=m['from'].copy();old_to=m['to'].copy()
     def at(t):
      f=max(0,min(1,(t-a)/(b-a)));return {k:old_from.get(k,0)+(old_to.get(k,old_from.get(k,0))-old_from.get(k,0))*f for k in set(old_from)|set(old_to)}
     m['from']=at(ca);m['to']=at(cb);m['start']=0;m['end']=1
   graph=stage.write(project,sid,before,after,summary['beats'][local]['narration'])
   graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.5,'cy':.5,'zoom':1.08},'reason':'Approach the changing material boundary while preserving the full native scientific comparison.'}
   if index==8 and fmt=='tiktok' and summary['language']=='en':
    graph['camera_path']['to']['zoom']=1.25
    graph['camera_path']['reason']='Move closer to the advancing freezing boundary and outward heat arrows during the longer English explanation; keep the native comparison visible.'
   shot={'id':sid,'role':'hook' if local==0 and variant==0 else 'ending' if local==len(indices)-1 else 'b-roll' if index in (1,15,20,25,27,29) else 'action','subject':author.HEAD[index][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[index]+'-authored','weight':cb-ca,'set':SPACES[index],'light':'day','emotion':'curious','pose':'rest','framing':'wide' if index in (0,3,7,9,12,13,18,26,30,31) else 'close-up' if index in (1,4,5,15,20,21,25) else 'insert','palette':'ice-chemistry','scene_graph':graph,'motion':stage.motions,
    'lighting':{'source':'ambient','side':'left','color':'#ffffff','intensity':.015,'reason':'Diffuse Antarctic daytime sky lights the valley; neutral analytical views are diagrams, not underground illumination.'},
    'camera':{'view':'front','axis':'neutral','reason':'Maintain a readable native source, changing boundary and receiver; separate observations from causal models.'},
    'acting':{'intent':after,'eyeline':'Follow the brine route, freezing boundary or emerging particle relevant to this sentence.','continuity':'Original illustrative scientific geometry; no archival footage, measured micrograph or mapped subsurface reconstruction.','object_action':before+' → '+after},
    'transition':'cut','transition_ms':250,'transition_reason':'A time, scale or evidence change motivates the next view; a continuous object action is never replayed just to add cuts.'}
   if duration*(cb-ca)>7000:shot['hold_reason']='Continuous '+after.lower()+'; one evolving source-to-outcome explanation, without repeating a completed motion.'
   authored.append(shot)
  shots.append(authored)
 claims=[{'id':f'claim-{i}','text':author.TEXT[i][1],'source':summary['sources'][author.SOURCE_MAP[i]]} for i in indices]
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' original blood-falls geometry','continuity':'Taylor ice and valley stone, muted blue brine, purple salt and rust-red surface particles persist as consistent material symbols.','layers':['Original environmental or scientific cross-section geometry','Changing narrated objects and pressure/evidence actions','Original foreground/support geometry and fixed readable heading']} for i in indices},'palettes':{'ice-chemistry':{'wall':'#fffdf7','floor':'#a29a8a','sky':'#c7dce5','trim':'#b94127','meaning':'Ice whites and stone gray describe the valley; rust red is reserved for surface iron deposits, purple for salt, muted blue for brine. Analytical scenes use neutral paper.'}},'claims':claims,
  'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Red surface color does not prove a red underground lake; ancient salt does not date each water drop.','mechanism':'Salinity and latent heat sustain liquid pathways; exposure to air oxidizes dissolved iron, forming colored amorphous iron-bearing particles.','payoff':summary['retention']['resolution'],'limits':'Original schematic graphics, not radar data, micrographs or measured reservoir geometry. Exact water age and reservoir form are not established.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if local==0 else [local-1],'claim_ids':[f'claim-{i}']} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':'#739c9a','listener_color':'#bb936c'},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,project/'input-plan.json',gsap);print('COMPOSED',project,timing['durationMs'],len(shots),flush=True)

def build(root,gsap=None):
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(len(author.TEXT))),gsap);initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(RANGES,1):
   cut=f'shorts/part-{part:02d}';p=root/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/blood-falls/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json')
   assert timing['durationMs']<=180000;check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)),gsap);initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 record=root/'production-plan.json'
 if record.exists():assert json.loads(record.read_text())['editions']==initial,'Picture-only revisions must preserve initial narration'
 else:record.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT/'outputs/blood-falls');p.add_argument('--gsap',type=Path);a=p.parse_args();build(a.root,a.gsap)
