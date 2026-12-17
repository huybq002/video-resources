"""Commissioned Vietnamese time-perception explainer, original animated models."""
import json,sys,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'scripts/trending'))
from episodes.notification_attention import rect,text,path,circle,group,motion
from compose import compose
HERE=Path(__file__).parent
OUT=ROOT/'outputs/time-perception/vi/tiktok'
SOURCES=['https://doi.org/10.2466/pr0.97.3.921-935','https://doi.org/10.1037/0096-3445.132.4.543']
LINES=[
'Một năm với đứa trẻ năm tuổi dài gấp bốn lần với người hai mươi tuổi?',
'Đúng nếu nói về tỷ lệ cuộc đời đã sống. Còn cảm giác thời gian thì không đơn giản như vậy.',
'Ở tuổi năm, một năm bằng hai mươi phần trăm cuộc đời. Ở tuổi hai mươi, chỉ còn năm phần trăm.',
'Đến tuổi năm mươi, tỷ lệ ấy còn hai phần trăm. Thanh thời gian nhỏ dần, dù một năm vẫn dài như cũ.',
'Nhưng đây chỉ là phép so sánh. Nó không chứng minh trẻ cảm thấy một năm dài gấp bốn lần người lớn.',
'Một cách giải thích khác nằm ở ký ức. Khi nhìn lại, những ngày lặp lại có thể trở nên khó phân biệt.',
'Thức dậy, đi làm, về nhà. Khi nhiều ngày giống nhau, ta có thể nhớ ít dấu mốc riêng biệt hơn.',
'Ngược lại, một chuyến đi hay lần đầu học điều mới có thể cho ta nhiều dấu mốc để nhớ lại.',
'Cũng cần phân biệt lúc đang sống và lúc nhìn lại. Một buổi chờ đợi có thể rất lâu, dù chẳng có mấy chuyện để kể.',
'Vậy tuổi tác không phải chiếc nút tua nhanh duy nhất. Chiếc đồng hồ vẫn chạy đều; cách ta trải nghiệm và nhớ lại mới khác nhau.'
]
TITLES=['Một năm dài gấp bốn?','Tỷ lệ ≠ cảm giác','20% và 5%','Tuổi tăng • tỷ lệ giảm','Một mô hình, có giới hạn','Khi nhìn lại','Những ngày giống nhau','Những dấu mốc mới','Đang sống / nhìn lại','Đồng hồ vẫn chạy đều']
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def summary():
 d={'genre':'explainer','content_id':'time-perception-2026-12-02','language':'vi','title':'Vì sao ta thấy thời gian trôi nhanh hơn khi già đi?','caption':'Minh họa tỷ lệ 1/tuổi, không phải định luật về cảm giác. Ký ức và bối cảnh cũng góp phần; tuổi tác không giải thích tất cả. Hình và giọng đọc được tạo với công cụ AI; nguồn nghiên cứu trong sources.','sources':SOURCES,'video_format':'tiktok','visual_style':'layered-cutout-explainer-v1','retention':{'version':1,'tail_ms':1800,'hook_payoff':'Distinguish proportional arithmetic from subjective time','resolution':'The clock is constant; experiences and recollection vary.'},'beats':[{'narration':s,'pause_after_ms':180} for s in LINES]};dump(HERE/'summary.json',d)
def draw(i):
 W,H=1080,1920; ink='#183e49';paper='#f8f0df';teal='#208b88';amber='#eeb44e';red='#c45f4b'
 b=rect(0,0,W,H,paper)+circle(830,260,220,'#e7dfcc')+path('M90 1490H940', '#d2c8af',3)
 b+=text(90,220,'THỜI GIAN & KÝ ỨC',30,teal)
 # Two lines max, native portrait margin avoids right-side controls.
 title=TITLES[i]
 b+=text(90,325,title,44,ink)
 m=[]
 def anim(t,a,z,s=.04,e=.60):m.append(motion(t,a,z,s,e,'Show the actual changing quantity or memory state','0% 50%'))
 def bar(y,age,color):
  nonlocal b
  b+=text(90,y-42,f'{age} tuổi',42,ink)+rect(90,y,780,65,'#ded8c8',12)
  b+=group(rect(90,y,780,65,color,12),f'bar{age}')
  anim(f'bar{age}',{'scaleX':1 if age==5 else .2 if age==20 else .05},{'scaleX':1/age})
  b+=text(90,y+125,f'1 / {age} = {100/age:g}%',50,color)
 if i in (0,2):
  bar(570,5,teal);bar(930,20,red)
  b+=text(90,1270,'20% ÷ 5% = 4',60,ink)+text(90,1370,'Tỷ lệ cuộc đời đã sống',32,ink)
 elif i==1:
  b+=rect(90,500,780,290,'#dbe8dc',26)+text(130,610,'TỶ LỆ',50,teal)+text(130,715,'Tính được bằng 1 / tuổi',33,ink)
  b+=group(rect(90,930,780,290,'#e8d6ce',26)+text(130,1040,'CẢM GIÁC',50,red)+text(130,1145,'Không suy ra từ phép chia',32,ink),'distinction');anim('distinction',{'opacity':0,'y':70},{'opacity':1,'y':0})
  b+=text(470,875,'≠',80,ink,'middle')
 elif i==3:
  for y,a,c in [(520,5,teal),(840,20,red),(1160,50,'#99782a')]:bar(y,a,c)
 elif i==4:
  b+=circle(480,740,195,'#dbe8dc')+text(480,770,'× 4',110,teal,'middle')
  b+=group(path('M310 570L650 910',red,17),'cross');anim('cross',{'opacity':0},{'opacity':1},.3,.65)
  b+=text(90,1120,'Không phải phép đo',46,ink)+text(90,1200,'cảm nhận thời gian',46,ink)+text(90,1350,'Một năm vẫn là một năm.',35,teal)
 elif i in (5,6,7):
  b+=path('M115 760H875',ink,7)
  for j in range(5):
   x=100+j*155;y=570+(j%2)*310
   color=('#eeb44e','#208b88','#c45f4b','#697caa','#d6a77f')[j] if i==7 else '#b7c6b8'
   label=(['Đi xa','Học vẽ','Bạn mới','Đọc sách','Lần đầu'][j] if i==7 else ['Thứ hai','Thứ ba','Thứ tư','Thứ năm','Thứ sáu'][j])
   card=rect(x,y,135,190,color,12)+circle(x+68,y+65,28,paper)+path(f'M{x+30} {y+145}h75',ink,6)
   b+=text(x+68,1190,label,23,ink,'middle')
   b+=group(card,f'card{j}')
   if i==5:anim(f'card{j}',{'x':0,'opacity':1},{'x':(2-j)*135,'opacity':.38},.15,.85)
   elif i==6:anim(f'card{j}',{'opacity':0},{'opacity':1},.08+j*.12,.25+j*.12)
   else:anim(f'card{j}',{'y':80,'opacity':0},{'y':0,'opacity':1},.08+j*.12,.25+j*.12)
  b+=text(90,1300,'Nhiều ngày • ít nét riêng' if i!=7 else 'Nhiều dấu mốc để nhớ',42,ink)
  b+=text(90,1400,'Minh họa ký ức, không phải số liệu',26,teal)
 else:
  b+=circle(480,710,215,'#dbe8dc')+circle(480,710,190,paper)
  for j in range(12):
   import math
   a=j*math.pi/6;b+=circle(480+167*math.sin(a),710-167*math.cos(a),6,ink)
  b+=path('M480 710V595',ink,12)+group(path('M480 710V550',teal,50)+circle(480,550,45,teal),'hand')
  m.append(motion('hand',{'rotation':0},{'rotation':300},0,1,'Constant clock speed, independent of age','50% 100%'));m[-1]['ease']='none'
  if i==8:
   b+=text(90,1080,'Đang chờ: thấy lâu',43,red)+text(90,1200,'Nhìn lại: ít chuyện để kể',39,ink)
  else:
   b+=text(90,1080,'Thời gian không đổi.',48,ink)+group(text(90,1200,'Trải nghiệm và ký ức đổi.',40,teal),'answer');anim('answer',{'opacity':0},{'opacity':1})
 if i in (8,9):b+=text(90,1360,'1 giây vẫn là 1 giây',36,teal)
 import re
 count=[0]
 def mark(match):
  n=count[0];count[0]+=1;return '<text class="label-'+str(n)+'"'
 b=re.sub(r'<text(?= )',mark,b)
 n=count[0]-2
 for j in range(n):
  start=.02+j*.78/max(1,n-1)
  m.append(motion('label-'+str(j+2),{'opacity':0},{'opacity':1},start,min(.99,start+.14),'Reveal the next explanatory label as the narrated explanation progresses'))
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">'+rect(0,0,1080,1920,paper)+'<g transform="translate(100 260) scale(.67)">'+b+'</g></svg>',m

def build():
 p=json.loads((ROOT/'scripts/trending/examples/call-back/plan-vi.json').read_text());p['content_id']='time-perception-2026-12-02';p['captions']={'phrase_layout':True};p['editions']={'tiktok':[]}
 d=p['direction'];d['claims']=[{'id':'age','text':'Age effects are small to moderate, not a fourfold perceptual law.','source':SOURCES[0]},{'id':'memory','text':'Routine and temporal judgment depend on prospective versus retrospective context.','source':SOURCES[1]}]
 d['script']={'opening_question':'Does a year feel four times longer at five?','contradiction':'Arithmetic is precise but is not a perceptual measurement.','mechanism':'Proportion of lived life; retrospective differentiation of memories.','payoff':'Clock time is unchanged; experience and recollection differ.','limits':'No universal fourfold sensation; memory examples conceptual, no trend or clinical claims.','beats':[{'purpose':s,'visual_evidence':TITLES[i],'cause_from':[i-1] if i else [],'claim_ids':['age'] if i<5 else ['memory']} for i,s in enumerate(LINES)]}
 d['sets']={'model':{'kind':'custom','identity':'Original paper editorial model of proportions and recollection','continuity':'Teal age 5, rust age 20, ochre age 50; life denominator fixed at 100% per bar.','layers':['Paper field and contour','Quantitative bars or conceptual memory cards','Labels and constant clock']}}
 d['palettes']={'paper':{'wall':'#f8f0df','floor':'#ded8c8','sky':'#dbe8dc','trim':'#208b88','meaning':'Clear distinction between proportional quantity and remembered events'}}
 for i in range(10):
  svg,m=draw(i);rel=f'resources/beat-{i:02}.svg';(HERE/'resources').mkdir(exist_ok=True);(HERE/rel).write_text(svg)
  # Opening cut ends within three seconds; same graph then adds arithmetic.
  shots=[]
  for k in range(2 if i==0 else 1):
   sh=copy.deepcopy(p0);sh.update(id=f'time-{i}-{k}',role='hook' if i==0 and k==0 else 'ending' if i==9 else 'b-roll',subject=TITLES[i],action=LINES[i],motivation=TITLES[i],weight=1,set='model',light='day',palette='paper',emotion='curious',pose='rest',framing='insert',svg_asset=rel,provenance='Original authored vector model by author.py; memory cards are conceptual, not measured data.',held_prop='none',motion=m,visual_family='life-proportion' if i<5 else 'memory-cards' if i<8 else 'clock',new_information=TITLES[i],transition='cut',transition_reason='Compare model construction with its resulting state',acting={'intent':TITLES[i],'eyeline':'Not applicable: object model','continuity':'Stable scale, consistent quantity colors','object_action':LINES[i]})
   sh['hold_reason']='Continuous model demonstration and its explanation, without restarting the animation.'
   sh.pop('labels',None);sh['camera']={'view':'front','axis':'left','reason':'Native portrait model with readable arithmetic'}
   sh['lighting']={'source':'ambient','side':'left','color':'#fff0c7','intensity':.02,'reason':'Even diagram legibility'}
   if k==1:
    sh['motion']=copy.deepcopy(m)
    for mm in sh['motion']:mm['from']=copy.deepcopy(mm['to'])
    sh['hold_reason']='Keep the completed mathematical model visible while its meaning is explained.'
   if i==0:
    sh['weight']=.25 if k==0 else .75
    if k==0:
     hook='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">'+rect(0,0,1080,1920,'#183e49')+text(110,520,'MỘT NĂM',76,'#f8f0df')+text(470,850,'× 4?',200,'#eeb44e','middle')+text(110,1130,'5 tuổi / 20 tuổi',64,'#f8f0df')+'</svg>'
     (HERE/'resources/hook.svg').write_text(hook);sh['svg_asset']='resources/hook.svg';sh['motion']=[];sh['action']='Pose the fourfold proportion question';sh['new_information']='Question to be answered by the comparison'
    else:sh['motion']=m
   shots.append(sh)
  p['editions']['tiktok'].append(shots)
 import shutil
 shutil.copytree(HERE/'resources',OUT/'project/resources',dirs_exist_ok=True)
 dump(HERE/'shot-plan.json',p);compose(OUT/'project/summary.json',OUT/'project',HERE/'shot-plan.json',None)
p0=json.loads((ROOT/'scripts/trending/examples/call-back/plan-vi.json').read_text())['editions']['tiktok'][0][0]
if __name__=='__main__':
 if '--summary' in sys.argv:summary()
 else:build()
