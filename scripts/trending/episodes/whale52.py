#!/usr/bin/env python3
"""Commissioned 52 Hz science film. Original schematic marine artwork, not an identified animal."""
import sys,json,math,argparse,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from episodes.bermuda import rect,path,line,group,tx,arrow,NAVY,DEEP,SEA,FOAM,WHITE,GOLD,MINT,RUST
from episodes.after_breakup import tween
from compose import compose
HEAD=['Khác giọng = cô đơn?','Một tín hiệu khác thường','Âm thanh ≠ cảm xúc','52 dao động mỗi giây','Một con số, nhiều giới hạn','Năng lượng đi, nước dao động','Khoảng 1.500 m/s','Truyền xa không phải vô hạn','Máy thu không đọc tâm trí','Giả thuyết chưa xác nhận','Thanh quản tạo âm','Nghe · nhận ra · đáp lại','Câu chuyện ta nhìn thấy','Khác biệt, và chưa biết']
PURPOSE=['Question whether an unusual voice establishes loneliness','Reveal a hydrophone recording schematic, not an identified whale','Separate an acoustic trace from an unknown emotional state','Compare equal-amplitude low and higher frequency conceptual waves','Show frequency as a changing measured quantity rather than an immutable identity','Show locally oscillating particles and a separately propagating pressure pulse','Compare equal-time water and air wave travel schematically','Show a spreading and weakening sound field, not an infinite reach claim','Reveal only the limited observation at a hydrophone','Keep hybrid and anatomy hypotheses unresolved, with missing DNA and anatomy evidence','Show a conceptual vibrating tissue and airflow model, not 52 Hz animal anatomy','Separate detection, recognition and response as three distinct questions','Reveal human interpretation as a reflection, not whale emotion','Return to a moving illustrative whale and a propagating call without asserting isolation']
CLAIMS=[('signal',1,0,'NOAA reports mean center 51.75 Hz, 5–7 second tones in groups of 2–6.'),('tracking',2,1,'Watkins et al. 2004 published twelve years of tracking calls from a unique source; acoustic tracking is not direct emotional observation.'),('frequency',3,2,'Frequency is cycles per second; pitch and amplitude are distinct.'),('pressure',5,2,'Sound propagates through a medium, with particle oscillation rather than bulk travel with the wave.'),('speed',6,5,'Sound speed depends on material properties; representative seawater speed is about 1500 m/s.'),('range',7,6,'NOAA describes blue whale long-range sound under appropriate ocean conditions, not unlimited range.'),('larynx',10,3,'Elemans et al. 2024 demonstrate specialized mysticete laryngeal sound production; this is not an examination of the 52 Hz source.')]

def artwork(i,v,fmt,lang):
 p=fmt=='tiktok';W,H=(1080,1920) if p else (1920,1080);x0,x1=(130,790) if p else (180,1740);cx=(x0+x1)/2;top=480 if p else 220;bot=1100 if p else 760;cy=(top+bot)/2;span=x1-x0
 b=rect(0,0,W,H,NAVY);motions=[]
 def label(x,y,s,n=34,c=WHITE):return tx(x,y,s,n,c)
 b+=label(cx,350 if p else 115,HEAD[i],36 if p else 46)
 b+=rect(0,top-30,W,bot-top+80,DEEP)
 for k in range(9):b+=path(f'M0 {top+k*75}Q{W/2} {top+k*75-35} {W} {top+k*75}',stroke='#123e55',sw=2)
 def anim(cl,a,z,reason,start=0,end=1):motions.append({**tween(cl,a,z,start,end,reason),'ease':'none'})
 def whale(x,y,scale=1,cl='whale'):
  nonlocal b
  body=path('M-210 0C-140 -110 55 -110 170 -25Q200 -38 245 -85L230 -20L275 15Q210 20 170 5C80 100 -110 95 -210 0Z','#448a9b',FOAM,4)+path('M-150 35Q0 95 130 20',stroke='#a0c7c5',sw=10)+path('M-30 35Q10 125 65 88L30 25','#35758b',FOAM,3)+f'<circle cx="-150" cy="-12" r="6" fill="{NAVY}"/>'+path('M-185 20Q-150 36 -100 23',stroke=NAVY,sw=3)
  b+=f'<g transform="translate({x} {y}) scale({scale})">'+group(body,cl)+'</g>'
 def rings(x,y):
  nonlocal b
  for k in range(3):
   b+=group(f'<ellipse cx="{x}" cy="{y}" rx="{65+k*70}" ry="{45+k*45}" fill="none" stroke="{GOLD}" stroke-width="5"/>',f'call-{k}')
   anim(f'call-{k}',{'scale':.5,'opacity':.9},{'scale':1.8,'opacity':.08},'Pressure-field illustration spreads and weakens; not a measured distance')
 def hydro(x,y):
  nonlocal b
  b+=line(x,top-25,x,y,FOAM,3)+rect(x-26,y,52,95,GOLD,18)+line(x-15,y+30,x+15,y+30,NAVY,4)
  b+=label(x,y+145,'Hydrophone',26,GOLD)
 def wave(y,n,cl,c=GOLD):
  nonlocal b
  d='M'+'L'.join(f'{x0+span*k/240} {y-55*math.sin(k/240*math.pi*2*n)}' for k in range(241))
  b+=line(x0,y,x1,y,'#3e6372',2)+group(path(d,stroke=c,sw=5),cl);anim(cl,{'x':-18},{'x':18},'Wave phase advances with equal illustrated amplitude; schematic not a recording')
 family='whale-at-sea'
 if i in (0,1,13):
  whale(cx-60,cy,1.0 if p else 1.65);anim('whale',{'x':40,'y':-8},{'x':-55,'y':8},'Illustrative animal continues through water; no claim of known external appearance')
  rings(cx+100,cy)
  if i==1:hydro(x1-15,top+90)
  b+=label(cx,bot+100,'Minh họa · không nhận dạng cá thể',26,FOAM)
 elif i in (2,8):
  family='observation';hydro(x0+90,top+120);wave(cy+110,4,'trace')
  b+=label(cx,top+45,'Ghi được âm thanh',36,GOLD)+label(cx,bot+80,'Cảm xúc: chưa biết',36,MINT)
  b+=group(label(x1-80,top+180,'?',110,RUST),'unknown');anim('unknown',{'opacity':.3},{'opacity':1},'Reveal the unanswered inference separately from the recorded trace')
 elif i==4:
  family='frequency-change';wave(cy,5,'changing');b+=label(cx,top+60,'Tần số không phải căn cước',32)
  for k in range(4):
   xx=x0+span*k/4;b+=group(line(xx,cy-100,xx,cy+100,MINT,5),f'measure-{k}');anim(f'measure-{k}',{'x':0},{'x':60 if k%2 else -60},'Illustrative spacing changes to question a fixed-frequency identity, not a measured time series')
  b+=label(cx,bot+90,'Sơ đồ khái niệm · không số đo',28)
 elif i==3:
  family='frequency';wave(top+150,3,'low',MINT);wave(top+420,8,'higher')
  b+=label(cx,top+60,'Cùng biên độ · khác tần số',30)+label(cx,bot+110,'Đồ thị khái niệm · không bản ghi',26,FOAM)
 elif i==5:
  family='particle-pressure'
  for k in range(12):
   xx=x0+span*k/12;b+=line(xx,cy-35,xx,cy+35,'#31596a',2)+group(f'<circle cx="{xx}" cy="{cy}" r="17" fill="{MINT}"/>',f'particle-{k}')
   
   for z in range(3):anim(f'particle-{k}',{'x':-16 if z%2==0 else 16},{'x':16 if z%2==0 else -16},'A slowed local oscillation reverses about its fixed reference while pressure propagates',z/3,(z+1)/3)
  b+=group(rect(x0,cy-75,80,150,GOLD,35),'pressure');anim('pressure',{'x':0,'opacity':.65},{'x':span-80,'opacity':.25},'A pressure region advances across locally displaced particles')
  b+=arrow(x0,top+70,x1,top+70,GOLD)+label(cx,bot+80,'Hạt nước dao động tại chỗ',32,MINT)
 elif i==6:
  family='speed-comparison'
  for k,(name,c,f) in enumerate([('Nước biển',MINT,1),('Không khí',GOLD,.23)]):
   y=top+150+k*260;b+=label(cx,y-55,name,34,c)+line(x0,y,x1,y,FOAM,3)+group(f'<circle cx="{x0}" cy="{y}" r="32" fill="{c}"/>',f'speed-{k}');anim(f'speed-{k}',{'x':0},{'x':span*f},'Equal-time schematic travel, not live ocean measurement')
  b+=label(cx,bot+100,'So sánh trong cùng khoảng thời gian',26)
 elif i==7:
  family='sound-spreading';rings(cx,cy);b+=label(cx,bot+80,'Tản năng lượng · hấp thụ · tiếng ồn',30)
 elif i==9:
  family='hypotheses'
  for k,s in enumerate(['Lai giống?','Bộ máy phát âm?','Chưa có xác nhận']):
   y=top+k*210;b+=group(rect(x0,y,span,135,'#194b61',15)+label(cx,y+82,s,34,GOLD if k<2 else RUST),f'hyp-{k}');anim(f'hyp-{k}',{'opacity':.15,'x':-40},{'opacity':1,'x':0},'Present an open hypothesis; no diagnostic evidence or inferred anatomy',k*.14,.7+k*.14)
 elif i==10:
  family='larynx-model'
  b+=rect(cx-170,top+70,340,450,'#28566a',65)+rect(cx-65,top+80,130,430,NAVY,35)
  for k in range(2):
   x=cx-115 if k==0 else cx+70;b+=group(rect(x,top+180,45,240,MINT,22),f'tissue-{k}');
   for z in range(8):anim(f'tissue-{k}',{'x':-20 if z%2==0 else 20},{'x':20 if z%2==0 else -20},'Slow conceptual vibration reverses visibly; not anatomy or a real-time 52 Hz vibration',z/8,(z+1)/8)
  b+=group(arrow(cx,bot-45,cx,top+100,GOLD,8),'air');anim('air',{'y':35,'opacity':.3},{'y':-25,'opacity':1},'Airflow excites tissue in a deliberately simplified sound-production model')
  b+=label(cx,bot+100,'Cơ chế chung · không khám cá thể',28)
 elif i==11:
  family='hearing-inference'
  b+=group(rect(x0,top+10,32,500,GOLD,12),'inference-scan');anim('inference-scan',{'x':0},{'x':span-32},'A reading cursor connects three open questions, never indicating a positive behavioral response')
  for k,s in enumerate(['Nghe thấy?','Nhận ra?','Đáp lại?']):
   y=top+80+k*200;b+=group(label(cx,y,s,46,[GOLD,MINT,FOAM][k]),f'question-{k}');anim(f'question-{k}',{'opacity':.1},{'opacity':1},'Distinguish successive unanswered behavioral questions',k*.15,.65+k*.15)
 else:
  family='human-interpretation';whale(cx,cy-80,.85 if p else 1.25);anim('whale',{'x':35},{'x':-35},'The whale illustration remains an animal, without tears or a human facial emotion')
  b+=line(x0,bot-90,x1,bot-90,FOAM,3)+group(label(cx,bot+30,'Ta đang kể câu chuyện của ai?',32,GOLD),'reflection');anim('reflection',{'opacity':.2},{'opacity':1},'Reveal the human interpretive question without claiming a whale mental state')
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{b}</svg>',motions,family

def slice_motion(motions,lo,hi):
 """Retain active motion windows, with one static state only for idle targets."""
 active=[];idle={}
 for original in motions:
  m={**original,'from':original['from'].copy(),'to':original['to'].copy()}
  start,end=m['start'],m['end'];a=max(start,lo);z=min(end,hi)
  def state(f):return {k:m['from'][k]+(m['to'][k]-m['from'][k])*f for k in m['from']}
  if z>a:
   before=state((a-start)/(end-start));after=state((z-start)/(end-start))
   m.update(start=(a-lo)/(hi-lo),end=(z-lo)/(hi-lo),**{'from':before,'to':after});active.append(m)
  else:
   value=m['from'] if hi<=start else m['to']
   if m['target'] not in idle or end<=lo:idle[m['target']]={**m,'start':0,'end':1,'from':value.copy(),'to':value.copy()}
 targets={m['target'] for m in active}
 return active+[m for target,m in idle.items() if target not in targets]

def make_plan(project,indices,gsap):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 (project/'resources').mkdir(exist_ok=True)
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs'];count=max(1,math.ceil(duration/11000))
  if local==0 and duration>3000:count=1+math.ceil((duration-2400)/8500)
  beat=[]
  for v in range(count):
   svg,motions,family=artwork(index,v,fmt,summary['language']);sid=f'whale52-{index:02d}-{v}';rel=f'resources/{sid}.svg';(project/rel).write_text(svg)
   # Only active sub-intervals may tween a property; whole-shot static holds
   # would otherwise overlap the next local oscillation after a split.
   if count>1:
    if local==0 and duration>3000:
     lengths=[2400]+[(duration-2400)/(count-1)]*(count-1)
     lo=sum(lengths[:v])/duration;hi=sum(lengths[:v+1])/duration
    else:lo=v/count;hi=(v+1)/count
    motions=slice_motion(motions,lo,hi)
   shot={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 and v==count-1 else 'b-roll' if index in (3,5,7,9,10) else 'action','subject':HEAD[index],'action':PURPOSE[index],'motivation':PURPOSE[index],'new_information':PURPOSE[index],'visual_family':family,'weight':1,'set':family,'light':'night','emotion':'curious','pose':'point','framing':'insert','palette':'marine-acoustics','svg_asset':rel,'provenance':'Original schematic whale and acoustics SVG. No identified animal likeness, measured waveform, competitor assets or recorded whale sound.','lighting':{'source':'ambient','side':'left','color':'#e9f6ff','intensity':.02,'reason':'Restrained marine ambient light preserves the vector and evidence colors; storm and harbor light are drawn in the authored scene.'},'camera':{'view':'front','axis':'neutral','reason':'Native orthographic acoustic schematic or illustrative animal. Portrait is laid out independently; no cropping from the landscape export.'},'acting':{'intent':PURPOSE[index],'eyeline':'Track the named physical object, vector direction or missing evidence field','continuity':'Stable blue whale silhouette, gold sound and mint reference quantities. No drawing is an identified animal or calibrated measurement.','object_action':PURPOSE[index]},'motion':motions,'transition':'dissolve' if index==13 and v==0 else 'cut','transition_reason':'Return from inference limits to an illustrative animal and its call' if index==13 else 'Disclose the next acoustic mechanism or inference limit.'}
   if shot['transition']!='cut':shot['transition_ms']=300
   if duration/count>7000:shot['hold_reason']='A continuous physical demonstration or evidence comparison completes without restarting merely to create a cut; inspect its actual intermediate states.'
   beat.append(shot)
  if local==0 and duration>3000:
   beat[0]['weight']=2400
   for shot in beat[1:]:
    shot['weight']=(duration-2400)/(len(beat)-1)
    if shot['weight']>7000:shot['hold_reason']='Continuous spreading pressure demonstration resolves its measured cue without restarting.'
  shots.append(beat)
 families={s['set'] for beat in shots for s in beat}
 claims=[{'id':cid,'text':text,'source':summary['sources'][src]} for cid,i,src,text in CLAIMS if i in indices]
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f+' original marine explanation','continuity':'Gold marks sound pressure, mint reference quantities; whale is illustrative, not an identified individual.','layers':['Dark marine field and horizon or geographic grid','Authored physical object, coastline, wave component or evidence ledger','Readable native annotations, vector/evidence highlights; bottom narration captions separately']} for f in families},'palettes':{'marine-acoustics':{'wall':NAVY,'floor':DEEP,'sky':'#31576b','trim':GOLD,'meaning':'Mint is a reference quantity; gold is sound pressure; rust is an unresolved inference.'}},'claims':claims,'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'An unusual acoustic signal does not establish loneliness.','mechanism':'Pressure propagation, frequency, speed, signal range, laryngeal mechanism and inference limits are explained separately.','payoff':summary['retention']['resolution'],'limits':'Commissioned science illustration. No verified whale identity, anatomy, hybrid diagnosis or emotional state. Sources accessed directly; Nature abstract only, Watkins bibliographic metadata only.','beats':[{'purpose':PURPOSE[i],'visual_evidence':HEAD[i]+' shown by the original marine-acoustics model, with its limitations stated','cause_from':[] if local==0 else [local-1],'claim_ids':[cid for cid,idx,src,t in CLAIMS if idx==i]} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':GOLD,'listener_color':MINT},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));compose(project/'summary.json',project,project/'input-plan.json',gsap)
 print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),'shots',flush=True)


def build(root):
 from assemble_editions import assemble
 from retention import finish_narration
 from batch import check_excerpt
 master=root/'vi/youtube/project'
 summary=json.loads((master/'summary.json').read_text())
 for u in ['https://resource.npl.co.uk/acoustics/techguides/soundseawater/','https://resource.npl.co.uk/acoustics/techguides/seaabsorption/']:
  if u not in summary['sources']:summary['sources'].append(u)
 (master/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
 make_plan(master,list(range(14)),None)
 for part,(a,b) in enumerate(((0,7),(7,14)),1):
  summary=json.loads((master/'summary.json').read_text());summary['video_format']='tiktok';summary['beats']=summary['beats'][a:b];summary['title']+=f' · Phần {part}';summary['retention']['resolution']='Sound propagates through water, but an acoustic trace is not a measure of loneliness.' if part==1 else 'An unusual voice deserves curiosity, without unsupported diagnosis or emotional certainty.'
  short=root/f'vi/shorts/part-{part:02d}/project';assemble([(master,i) for i in range(a,b)],summary,short);timing=finish_narration(short,json.loads((short/'timeline.json').read_text()),1800);(short/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2));shutil.copyfile(master/'voice.json',short/'voice.json');check_excerpt(master,short,{'start_beat':a,'end_beat':b});make_plan(short,list(range(a,b)),None)
if __name__=='__main__':build(ROOT/'outputs/whale52')
