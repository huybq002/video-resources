"""Frame-dragging demo (VI): original native diagrams. Differential rotation of a spacetime grid, nodal precession,
ergosphere, and the Gravity Probe B measured-vs-predicted drift. All shapes schematic, not measurements."""
import sys,json,math,random,shutil,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
spec=importlib.util.spec_from_file_location('author',ROOT/'scripts/trending/examples/frame-dragging/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/frame-dragging';INK='#f6efe0';BG='#0b0f1d';AMB='#f2a65a';VIO='#9b7ad8';CY='#5cc8d8'
SPACES=['rotating-black-hole','orbit-node-drift','ergosphere-section','gravity-probe-b-data']
CHANGES=[('A rotating black hole sits beside a faint non-rotating reference grid','Rings near the hole turn faster than distant rings; the grid is dragged, differentially'),
('A satellite orbit has a fixed line of nodes at the equator of a spinning body','The line of nodes slowly turns in the direction of the body\'s spin'),
('Outside the ergosphere a marker can stay put; inside it cannot','Inside the ergosphere every marker and light ray is swept around with the hole'),
('Earth with a polar-orbit gyroscope and a predicted drift','Measured drift lands inside its error bar around the predicted value')]
def line(x,y,xx,yy,c=INK,sw=3):return path(f'M{x} {y}L{xx} {yy}',stroke=c,sw=sw)
class Scene:
 def __init__(s,i,fmt,lang):
  s.i=i;s.p=fmt=='tiktok';s.w,s.h=(1080,1920) if s.p else (1920,1080);s.x=s.w*.5;s.y=900 if s.p else 410;s.action='';s.overlay='';s.motions=[];s.bg=rect(0,0,s.w,s.h,BG);rng=random.Random(5+i)
  for j in range(120):s.bg+=circle(rng.uniform(30,s.w-30),rng.uniform(30,s.h-30),rng.uniform(.5,1.8),'#6f7e9c')
  s.fg=rect(s.w*.3,s.h*.5-1,s.w*.4,2,'#2c3550')+''.join(rect(s.w*.3+k*(s.w*.4)/8-1,s.h*.5-7,2,14,'#2c3550') for k in range(9)) if False else rect(0,s.h-10,s.w,10,'#141a2e')
 def t(s,x,y,t,size=34,c=INK,width=None):return label(x,y,t,size,c,width or (900 if s.p else 1500))
 def g(s,body,name):s.action+=group(body,name)
 def mv(s,name,a,b,start=.03,end=.97,why='The narrated quantity changes in a schematic illustration.'):s.motions.append({'target':'.'+name,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':why})
 def note(s,t):s.overlay+=s.t(s.x,(s.h-330) if s.p else 835,t,28,'#aab6cc',900 if s.p else 1500)
 def write(s,p,sid,narr):
  s.overlay+=s.t(s.x,330 if s.p else 90,A.HEAD[s.i],40 if s.p else 46)
  d=p/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[]
  for name,role,b in [('space','background',s.bg),('physics-objects','action',s.action),('reference','foreground',s.fg),('reading','overlay',s.overlay)]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}">{b}</svg>');layers.append({'id':name,'role':role,'svg_asset':str(f.relative_to(p)),'provenance':'Original frame-dragging schematic after Everitt et al. 2011 (arXiv:1105.3456), Ciufolini et al. 2016 (arXiv:1603.09674) and Kerr geometry; not a measured or simulated image.','raster_assets':[]})
  return {'version':1,'space':SPACES[s.i],'before':CHANGES[s.i][0],'after':CHANGES[s.i][1],'narration_link':narr,'layers':layers,'contacts':[]}
def hole(s,r=70):
 s.action+='<defs><radialGradient id="bh"><stop stop-color="#000"/><stop offset=".8" stop-color="#05060c"/><stop offset="1" stop-color="#2a1e3a"/></radialGradient></defs>'
 return circle(s.x,s.y,r,'url(#bh)')+f'<circle cx="{s.x}" cy="{s.y}" r="{r+6}" fill="none" stroke="{AMB}" stroke-width="5" opacity=".9"/>'
def swirl(s,v):
 R0=[90,150,210,270] if not s.p else [110,180,250,320]
 ref=''.join(f'<circle cx="{s.x}" cy="{s.y}" r="{r}" fill="none" stroke="#4b5878" stroke-width="2" stroke-dasharray="3 9"/>' for r in R0)
 s.action+=ref
 for k,r in enumerate(R0):
  body=f'<circle cx="{s.x}" cy="{s.y}" r="{r}" fill="none" stroke="{VIO}" stroke-width="4" opacity="{.95-k*.15:.2f}"/>'+''.join(line(s.x+r*math.cos(a),s.y+r*math.sin(a),s.x+(r-30)*math.cos(a),s.y+(r-30)*math.sin(a),AMB if k==0 else CY,5) for a in [0,math.pi/2,math.pi,3*math.pi/2])
  s.g(body,f'ring{k}');spin=[260,150,80,35][k]*(1 if v==0 else 1.4);s.mv(f'ring{k}',{'rotation':0},{'rotation':spin},why='Differential rotation: rings nearer the rotating hole are dragged through a larger angle than distant rings; schematic angular rates, not metric values.')
 s.action+=hole(s,62)
 s.overlay+=s.t(s.x,s.y+(335 if not s.p else 395),'Vòng gần hố đen quay nhanh hơn · lưới chấm: không-thời gian không kéo',30,INK)
 s.note('Sơ đồ khái niệm · tốc độ quay không đúng tỷ lệ')
def node(s,v):
 s.action+='<defs><radialGradient id="pl"><stop stop-color="#9fd7e8"/><stop offset="1" stop-color="#2b6f93"/></radialGradient></defs>'
 s.action+=circle(s.x,s.y,92,'url(#pl)')+f'<ellipse cx="{s.x}" cy="{s.y}" rx="330" ry="95" fill="none" stroke="#7184a6" stroke-width="3" stroke-dasharray="6 8"/>'
 s.action+=path(f'M{s.x-130} {s.y-60}Q{s.x-170} {s.y} {s.x-130} {s.y+60}',stroke=AMB,sw=7)+path(f'M{s.x-130} {s.y+60}l-4-26M{s.x-130} {s.y+60}l24-12',stroke=AMB,sw=7)
 orbit=f'<ellipse cx="{s.x}" cy="{s.y}" rx="260" ry="165" fill="none" stroke="{VIO}" stroke-width="5"/><circle cx="{s.x+260}" cy="{s.y}" r="13" fill="{AMB}"/><circle cx="{s.x-260}" cy="{s.y}" r="13" fill="{INK}"/>'+line(s.x-260,s.y,s.x+260,s.y,'#9d8ae0',2)+circle(s.x,s.y-165,16,CY)
 s.g(orbit,'orbit');s.mv('orbit',{'rotation':0},{'rotation':38 if v==0 else 72},why='The line of nodes (where the orbit crosses the equator) turns slowly in the spin direction: the Lense-Thirring effect, exaggerated for visibility.')
 s.overlay+=s.t(s.x+400,s.y-250,'nút quỹ đạo',30,AMB,360)+s.t(s.x,s.y+318,'Vật quay → đường nút trôi theo chiều quay (đã phóng đại)',30,INK)
 s.note('Sơ đồ khái niệm · độ trôi thật nhỏ hơn rất nhiều')
def ergo(s,v):
 er,hr=235,110
 s.action+=f'<circle cx="{s.x}" cy="{s.y}" r="{er}" fill="{VIO}" opacity=".28" stroke="{VIO}" stroke-width="4"/>'
 s.action+=hole(s,hr)
 s.action+=circle(s.x+420,s.y-20,14,CY)+path(f'M{s.x+420} {s.y-55}l0-60',stroke=CY,sw=4)
 sw=f'<circle cx="{s.x+175}" cy="{s.y}" r="20" fill="{AMB}"/><circle cx="{s.x}" cy="{s.y}" r="175" fill="none" stroke="none"/>'
 s.g(sw,'swept');s.mv('swept',{'rotation':0},{'rotation':300 if v==0 else 560},why='Inside the ergosphere no observer can stay at rest relative to distant stars; the marker is swept around with the hole. Schematic angular rate.')
 for k,(rr,spin) in enumerate([(70,520),(150,300),(215,180)]):
  arcs=''.join(f'<path d="M{s.x+rr*math.cos(a)} {s.y+rr*math.sin(a)}A{rr} {rr} 0 0 1 {s.x+rr*math.cos(a+.9)} {s.y+rr*math.sin(a+.9)}" fill="none" stroke="#c9b6f5" stroke-width="5" stroke-linecap="round" opacity=".75"/>' for a in (0,2.1,4.2))
  s.g(arcs+f'<circle cx="{s.x}" cy="{s.y}" r="{rr}" fill="none" stroke="none"/>',f'drag{k}');s.mv(f'drag{k}',{'rotation':0},{'rotation':spin*(1 if v==0 else 1.6)},why='Spacetime streaks inside the ergosphere are carried around the hole, faster nearer the horizon; schematic angular rates, not metric values.')
 s.g(circle(s.x+205,s.y,7,INK)+'<circle cx="%s" cy="%s" r="205" fill="none" stroke="none"/>'%(s.x,s.y),'photon');s.mv('photon',{'rotation':40},{'rotation':420},why='Even a light ray is carried around inside this region; the co-rotation is schematic.')
 s.overlay+=s.t(s.x-420,s.y-170,'ergosphere',34,VIO,300)+s.t(s.x+420,s.y+60,'đứng yên được',28,CY,300)+s.t(s.x,s.y+300,'Bên trong: mọi vật và ánh sáng bị cuốn quay theo',30,INK)
 s.note('Mặt cắt xích đạo khái niệm · hố đen quay gần cực đại')
def gpb(s,v):
 x,y=s.x,s.y
 if v==0:
  s.action+='<defs><radialGradient id="pl"><stop stop-color="#9fd7e8"/><stop offset="1" stop-color="#2b6f93"/></radialGradient></defs>'+circle(x,y,105,'url(#pl)')+f'<circle cx="{x}" cy="{y}" r="235" fill="none" stroke="#7184a6" stroke-width="3" stroke-dasharray="6 8"/>'
  trail=f'<path d="M{x-235*math.sin(1.4)} {y-235*math.cos(1.4)}A235 235 0 0 1 {x} {y-235}" fill="none" stroke="{AMB}" stroke-width="12" stroke-linecap="round" opacity=".55"/>'
  s.g(trail+f'<circle cx="{x}" cy="{y-235}" r="18" fill="{AMB}"/>'+f'<circle cx="{x}" cy="{y}" r="235" fill="none" stroke="none"/>','probe')
  swirl=''.join(f'<path d="M{x+155*math.cos(a)} {y+155*math.sin(a)}A155 155 0 0 1 {x+155*math.cos(a+.8)} {y+155*math.sin(a+.8)}" fill="none" stroke="#c9b6f5" stroke-width="6" stroke-linecap="round" opacity=".7"/>' for a in (0,2.1,4.2))
  s.g(swirl+f'<circle cx="{x}" cy="{y}" r="155" fill="none" stroke="none"/>','earthdrag');s.mv('earthdrag',{'rotation':0},{'rotation':40},why='Faint streaks around Earth show the weak frame-dragging by its rotation, exaggerated; real drag is far smaller.');s.mv('probe',{'rotation':0},{'rotation':330},why='The probe travels along a polar orbit; schematic, one orbit is about 97 minutes in reality.')
  s.g(path(f'M{x} {y-60}L{x+50} {y-95}',stroke=AMB,sw=7)+circle(x,y-60,8,AMB),'gyro');s.mv('gyro',{'rotation':0},{'rotation':35},why='The gyroscope axis stays near fixed against distant stars while the planet beneath turns; the tiny drift is exaggerated.')
  s.overlay+=s.t(x+420,y-60,'Con quay giữ hướng, lệch cực nhỏ',28,AMB,420)+s.t(x,y+300,'Vệ tinh quay quanh Trái Đất qua hai cực',30,INK)
 else:
  bx=x-300;base=y+250;sc=5.5
  s.action+=line(bx-80,base,bx+700,base,'#68789c',3)
  m=37.2*sc;e=7.2*sc;pr=39.2*sc
  s.g(rect(bx+40,base-m,120,m,AMB,6),'bar-meas');s.mv('bar-meas',{'scale':.01},{'scale':1})
  s.action+=line(bx+100,base-m-e,bx+100,base-m+e,INK,5)+line(bx+80,base-m-e,bx+120,base-m-e,INK,5)+line(bx+80,base-m+e,bx+120,base-m+e,INK,5)
  s.action+=line(bx-20,base-pr,bx+520,base-pr,CY,5)
  s.overlay+=s.t(bx+100,base+50,'Đo được',30,AMB,200)+s.t(bx+100,base-m-e-40,'37,2 ± 7,2',34,INK,300)+s.t(bx+420,base-pr-20,'dự đoán 39,2',34,CY,300)+s.t(x,y-250,'mili-giây cung mỗi năm',30,INK,800)
 s.note('Số liệu: Everitt và cộng sự 2011 · sơ đồ nguyên bản')
def draw(i,fmt,v):
 s=Scene(i,fmt,'vi');[swirl,node,ergo,gpb][i](s,v);return s
def clip(motions,ca,cb):
 out=[]
 groups={}
 for m in motions:groups.setdefault(m['target'],[]).append(m)
 for target,seq in groups.items():
  for m in seq:
   a,b=m['start'],m['end'];af=m['from'];bf=m['to']
   def at(t):
    f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
   lo=max(a,ca);hi=min(b,cb)
   if hi>lo:out.append({**m,'from':at(lo),'to':at(hi),'start':(lo-ca)/(cb-ca),'end':(hi-ca)/(cb-ca)})
 return out
def make_plan(p):
 summary=json.loads((p/'summary.json').read_text());summary['sources']=A.SOURCES;(p/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');t=json.loads((p/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for i,cue in enumerate(t['cues']):
  end=t['cues'][i+1]['startMs'] if i+1<len(t['cues']) else t['durationMs'];dur=end-cue['startMs'];authored=[]
  pts=[0,min(.35,2400/dur),.65,1] if i==0 else [0,.5,1]
  for v,(ca,cb) in enumerate(zip(pts,pts[1:])):
   s=draw(i,fmt,0 if ca<.5 else 1);sid=f'fd-{i:02d}-{v}';s.motions=clip(s.motions,ca,cb)
   graph=s.write(p,sid,summary['beats'][i]['narration'])
   q={'id':sid,'role':'hook' if i==v==0 else 'ending' if i==3 and v==1 else 'b-roll' if i==3 else 'action','subject':A.HEAD[i],'action':CHANGES[i][1],'motivation':summary['beats'][i]['narration'],'new_information':CHANGES[i][1]+(' (second view)' if v else ''),'visual_family':SPACES[i]+'-original','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'insert','palette':'spacetime','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#edf5ff','intensity':.01,'reason':'Deep-space schematic with semantic accent colours; no physical lighting simulated.'},'camera':{'view':'front','axis':'neutral','reason':'Full schematic objects and fixed reading labels stay inside the native frame.'},'acting':{'intent':CHANGES[i][1],'eyeline':'Follow the rotating rings, node, marker and bar.','continuity':'Violet = spacetime/orbit, amber = rotating hole or measured value, cyan = reference/prediction.','object_action':CHANGES[i][0]+' -> '+CHANGES[i][1]},'transition':'cut','transition_reason':'Move from the black-hole mechanism to the orbit effect, the ergosphere limit and the Earth measurement.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+CHANGES[i][1].lower()+'.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' original schematic','continuity':CHANGES[i][0]+' -> '+CHANGES[i][1],'layers':['Starfield','Physical objects with narrated state','Fixed text-only reading']} for i in range(4)},'palettes':{'spacetime':{'wall':BG,'floor':BG,'sky':BG,'trim':VIO,'meaning':'Violet spacetime/orbit, amber rotating source or measured value, cyan reference or prediction.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][0],'source':summary['sources'][[3,1,2,0][i]]} for i in range(4)],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Rotation of a body is usually thought to affect only the body itself.','mechanism':'Mass currents twist nearby spacetime; orbits and gyroscopes are dragged, and inside the ergosphere nothing stays static.','payoff':summary['retention']['resolution'],'limits':'Diagrams are schematic and exaggerated; Gravity Probe B confirmed frame-dragging to about 19 percent.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' -> '+CHANGES[i][1],'cause_from':[] if i==0 else [i-1],'claim_ids':[f'claim-{i}']} for i in range(4)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':AMB,'listener_color':CY},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}};pp=p/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(p/'summary.json',p,pp,None);print('COMPOSED',p,t['durationMs'],flush=True)
if __name__=='__main__':make_plan(R/'vi/youtube/project')
