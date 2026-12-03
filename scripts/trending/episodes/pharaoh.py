#!/usr/bin/env python3
"""Authored tomb, press, cohort and respiratory evidence illustrations."""
import argparse,html,json,math,re,shutil,sys
from pathlib import Path
from PIL import ImageFont
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books'),str(Path(__file__).parent)]
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
from sleep_paralysis import slice_motion
RANGES=((0,12),(12,24));BG='#18242e';PANEL='#293b46';WHITE='#f4e9d2';WATER='#78bbb6';ICE='#d8b775';HEAT='#c98978';SEED='#baadd3';MUTED='#b4c5c6'
HEAD=[('Cánh cửa và một cái chết','A doorway and a death'),('Tháng 11 · 1922','November · 1922'),('Sau đó ≠ vì thế','After does not mean because'),('Một bệnh sử cụ thể','A specific illness history'),('Danh sách thiếu mẫu số','A list needs a denominator'),('44 người trong hồ sơ','44 documented people'),('25 tiếp xúc · 19 so sánh','25 exposed · 19 comparison'),('Có ngày mất: 25 và 11','Death dates: 25 and 11'),('Không thấy liên hệ rõ','No clear association detected'),('Mẫu nhỏ · hồ sơ thiếu','Small sample · missing records'),('Những người bị bỏ quên','The people left off the page'),('Không ủng hộ lời nguyền','The curse is not supported'),('Nguy cơ thật ≠ thủ phạm','A hazard is not a culprit'),('Bào tử trong môi trường','Spores in the environment'),('Tiếp xúc ≠ mắc bệnh','Exposure is not illness'),('Nguy cơ không đồng đều','Risk is not uniform'),('Ba bước cần bằng chứng','Three steps need evidence'),('Cần chứng cứ lâm sàng','Clinical evidence is needed'),('Hàng nghìn năm: đã chứng minh?','Millennia: established?'),('Có mặt · có từ bao giờ?','Present since when?'),('Không cần chọn hai cực','Beyond two easy answers'),('Mang cả dữ liệu trở lại','Bring the whole record'),('Hai kết luận riêng','Two separate conclusions'),('Câu chuyện trở thành niềm tin','How a story becomes belief')]
PURPOSE=['Open a schematic stone door with a widening pool of lamplight; a death is not causal proof.','Reveal descending steps and a sealed chamber, clearly labeled an original historical illustration.','Unfold a newspaper beside a dated tomb card; keep a visible gap between event and causal inference.','Trace the documented bite-site infection, systemic infection and pneumonia without replacing it with fungal diagnosis.','Widen the selected death register to reveal the missing population.','Build a grid of forty-four record icons, not all Egyptian excavation workers.','Separate twenty-five exposed from nineteen comparison records using fixed icon positions and a reading highlight.','Mark eight missing comparison death dates; compare documented ages seventy and seventy-five on a common zero baseline.','Keep both documented groups visible under a moving evidence-reading field; report non-detection rather than equality.','Show missing records and a limited observation window, not certainty about absent risk.','Restore survivor records beside the selected obituary page.','Close the supernatural claim folder while leaving an ordinary-hazard folder open.','Match a real spore hazard with an unfilled historical diagnosis field.','Carry schematic spores through an ordinary ventilation field, not out of a magically sealed tomb.','Show most inhaled particles intercepted at the respiratory defense boundary; no claim of zero individual risk.','Show a vulnerable respiratory boundary and conceptual fungal growth, not historical case reconstruction.','Trace presence, exposure and disease as separate evidence stations; the missing links remain visibly dashed.','Slide a blank clinical record under a magnifying field; do not invent a positive test.','Move an undated sample along a clearly unresolved age bracket, never claim ancient viability.','Separate object age, present environment and cause-of-death folders.','Balance supported general hazard against an unproven attribution; neither supernatural nor a new certainty.','Return all forty-four records including gaps to the doorway.','Resolve the two distinct evidence questions with cohort and respiratory panels side by side.','Close the register after showing the full record; end on an illuminated doorway rather than a horror revelation.']
CLAIMS=[(f'evidence-{i}',i,2 if i==1 else 1 if i in (13,14,15,16,17) else 0,PURPOSE[i]) for i in range(24)]
def rect(x,y,w,h,c,r=0,stroke='none',sw=3):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def circle(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def path(d,c='none',stroke=WHITE,sw=6):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def group(b,n):return f'<g class="{n}">{b}</g>'
def artwork(index,fmt,lang):
 p=fmt=='tiktok';en=lang=='en';W,H=(1080,1920) if p else (1920,1080);x0,x1=(140,800) if p else (180,1740);span=x1-x0;cx=(x0+x1)/2;top,bot=(450,1140) if p else (210,780);mid=(top+bot)/2;b=rect(0,0,W,H,BG);motions=[]
 def text(x,y,val,size=32,col=WHITE,width=None):
  v=val[int(en)] if isinstance(val,tuple) else val;f=ImageFont.truetype('DejaVuSans-Bold.ttf',size);rows=[''];width=width or span
  for word in v.split():
   t=(rows[-1]+' '+word).strip()
   if f.getlength(t)>width-20 and rows[-1]:rows.append(word)
   else:rows[-1]=t
  return ''.join(f'<text x="{x}" y="{y+j*size*1.25}" text-anchor="middle" fill="{col}" font-family="DejaVu Sans,sans-serif" font-weight="600" font-size="{size}">{html.escape(row)}</text>' for j,row in enumerate(rows))
 def anim(n,a,z,start=0,end=1,why=None,origin='50% 50%'):
  motions.append({'target':'.'+n,'start':start,'end':end,'from':a,'to':z,'origin':origin,'ease':'none','reason':why or PURPOSE[index]})
 def note(v):
  nonlocal b
  b+=text(cx,1150 if p else 850,v,30,MUTED)
 def reading(y,h=110):
  nonlocal b
  b+=group(rect(x0,y,span,h,ICE,14),'reading-window');anim('reading-window',{'scaleX':.02,'opacity':.12},{'scaleX':1,'opacity':.30},origin='0% 50%',why='Progressive reading emphasis, not a measured biological or survival time series')
 def tomb():
  nonlocal b
  b+=rect(x0,top,span,bot-top,'#53483d',12)
  # Receding masonry, an original floor plan rather than an authentic tomb reconstruction.
  for row in range(5):
   y=top+row*(bot-top)/5
   for col in range(7):
    x=x0+col*span/6-(row%2)*span/12
    if x>=x0 and x+span/6<=x1:b+=rect(x+3,y+3,span/6-6,(bot-top)/5-6,'#70614c' if (row+col)%3 else '#7e6c51',4)
  dw=span*.38;dx=cx-dw/2
  b+=rect(dx-22,top+25,dw+44,bot-top-60,'#aa9162',5)+rect(dx,top+48,dw,bot-top-105,'#0b1219',4)
  for j in range(5):
   w=dw*(.5+j*.1);b+=rect(cx-w/2,bot-130+j*18,w,14,'#635d50',2)
  beam=path(f'M{cx-10} {top+80}L{x1-25} {bot-20}L{x0+25} {bot-20}Z',ICE,'none')
  b+=group(beam,'lamp-beam');anim('lamp-beam',{'opacity':.03},{'opacity':.30})
  stone=rect(dx,top+48,dw,bot-top-105,'#a18c67',5)
  for j in range(5):stone+=path(f'M{dx+10} {top+100+j*(bot-top-130)/5}H{dx+dw-10}',stroke='#746650',sw=7)
  b+=group(stone,'stone-door');anim('stone-door',{'x':0},{'x':dw*.94})
  # Foreground lantern has visible handle, glass and foot, not a floating disc.
  lx=x0+span*.13;ly=bot-110
  lamp=path(f'M{lx-24} {ly-40}Q{lx-24} {ly-95} {lx+24} {ly-40}',stroke=ICE,sw=9)+rect(lx-34,ly-40,68,95,'#342d26',10,ICE,7)+rect(lx-20,ly-25,40,60,ICE,7)+rect(lx-47,ly+55,94,12,'#b09259',4)
  b+=lamp
  if index in (21,23):
   # The return brings the actual record into view, instead of replaying an opening door.
   motions[:]=[m for m in motions if m['target']!='.stone-door']
   anim('stone-door',{'x':dw*.94},{'x':dw*.94})
   sheet=rect(cx-span*.18,mid-70,span*.36,260,'#ddcfb0',8)
   for j in range(5):sheet+=rect(cx-span*.14,mid-35+j*38,span*.28,14,'#635d50',3)
   b+=group(sheet,'returned-record');anim('returned-record',{'y':160,'opacity':.1},{'y':0,'opacity':1})
 def register(selected=False):
  nonlocal b
  b+=rect(x0,top,span,bot-top,PANEL,16)
  cols=11;step=span/12;yy=top+65;rowh=(bot-top-150)/4
  for n in range(44):
   x=x0+step*(n%cols+1);y=yy+(n//cols)*rowh;col=ICE if n<25 else MUTED
   if index in (7,9) and n>=36:col='#596875'
   token=circle(x,y,step*.23,col)+rect(x-step*.30,y+step*.27,step*.60,rowh*.40,col,8)
   b+=group(token,f'record-{n}')
   if selected and n>=25:anim(f'record-{n}',{'opacity':.1},{'opacity':1})
  reading(top+30,bot-top-90)
 def lungs():
  nonlocal b
  b+=rect(x0,top,span,bot-top,PANEL,25)
  lx=x0+span*.27;rx=x0+span*.73;yy=top+210
  b+=path(f'M{cx} {top+25}V{yy-90}L{lx} {yy}',stroke=MUTED,sw=35)+path(f'M{cx} {yy-90}L{rx} {yy}',stroke=MUTED,sw=35)
  for x in (lx,rx):b+=path(f'M{x} {yy-70}C{x-span*.25} {yy-60} {x-span*.18} {bot-55} {x} {bot-55}C{x+span*.12} {bot-55} {x+span*.15} {yy-30} {x} {yy-70}Z','#587f87',MUTED,5)
  for j in range(8):
   x=x0+40+(j%4)*span*.23;y=top+35+(j//4)*85;b+=group(circle(x,y,34,SEED),f'spore-{j}');anim(f'spore-{j}',{'y':0,'opacity':.9},{'y':(bot-top)*(.63 if index in (13,15) else .30),'opacity':.8 if index in (12,13,15) else .1})
  if index==15:
   b+=group(path(f'M{rx} {yy+80}l-70 50m70-50l65 65m-65-65v150',stroke=SEED,sw=25),'fungal-branch');anim('fungal-branch',{'scale':.05},{'scale':1.2})
  elif index==14:
   b+=group(rect(x0+20,yy-50,span-40,100,WATER,25),'defense');anim('defense',{'scaleX':.2,'opacity':.2},{'scaleX':1,'opacity':.8})
 b+=text(cx,335 if p else 105,HEAD[index],36 if p else 44)
 family=''
 if index in (0,1,21,23):
  family='illuminated-original-tomb';tomb();note(('Minh họa gốc · không phải phục dựng','Original illustration · not a reconstruction'))
  if index==21:pass
 elif index in (2,3,10):
  family='press-and-record-desk';b+=rect(x0,top,span,bot-top,'#574d43',20)
  if index==3:
   # Three concrete clinical stages. This is the reported history, not a proved fungal diagnosis.
   stages=[('Vết muỗi đốt','Bite-site infection'),('Nhiễm trùng huyết','Septicaemia'),('Viêm phổi','Pneumonia')]
   for j,label in enumerate(stages):
    yy=top+j*(bot-top)/3;hh=(bot-top)/3-12;start_body=len(b)
    b+=rect(x0+15,yy+6,span-30,hh,'#34464d',14)+text(cx,yy+44,label,32)
    ix=x0+span*.20;iy=yy+hh*.64
    if j==0:
     icon=circle(ix,iy,42,'#c98978')+circle(ix,iy,12,'#70392f')+path(f'M{ix+65} {iy-25}l55-35m-28 18l-12-30m12 30l38 5',stroke=MUTED,sw=7)
    elif j==1:
     icon=path(f'M{ix-60} {iy-20}Q{ix} {iy+45} {ix+70} {iy-20}',stroke=HEAT,sw=20)+''.join(circle(ix-40+k*35,iy-8,10,HEAT) for k in range(4))
    else:
     icon=path(f'M{ix} {iy-35}V{iy}M{ix} {iy}l-40 30m40-30l40 30',stroke=MUTED,sw=12)+circle(ix-45,iy+25,33,HEAT)+circle(ix+45,iy+25,33,HEAT)
    b+=group(icon,f'history-{j}');anim(f'history-{j}',{'x':-25,'opacity':1},{'x':25,'opacity':1},start=j*.12,end=1)
    b=b[:start_body]+group(b[start_body:],f'clinical-card-{j}');anim(f'clinical-card-{j}',{'y':-55},{'y':0},why='Bring the three separate clinical history cards onto the desk in order; the paper movement is not a biological time scale')
   note(('Bệnh sử được thuật lại ≠ xác nhận nấm','Reported illness ≠ confirmed fungus'))
  else:
   start_sheet=len(b)
   sheetw=span*.72 if index==2 else span*.44
   b+=rect(x0+15,top+15,sheetw,bot-top-30,'#d7c8a9',10)
   b+=text(x0+15+sheetw/2,top+70,('HỒ SƠ · 1923','RECORD · 1923'),34,BG,width=sheetw-20)
   for j in range(5):b+=rect(x0+40,top+115+j*65,sheetw-50,22,'#756e60',5)
   if index==10:
    b=b[:start_sheet]+group(b[start_sheet:],'selected-obituary');anim('selected-obituary',{'x':0},{'x':-45 if p else -180},why='Move the selected death-list page aside to make physical room for the returning survivor records')
   if index==2:
    b+=group(rect(x0+25,top+105,sheetw-20,100,ICE,10),'press-selection');anim('press-selection',{'y':0,'opacity':.20},{'y':(bot-top)*.48,'opacity':.5})
    # A tomb card and an explicit question stand across a causal gap.
    tx=x0+span*.86;ty=mid
    b+=rect(tx-70,ty-70,140,190,'#9a825c',6)+rect(tx-42,ty-35,84,125,BG,3)+text(tx,ty-100,'?',72,ICE,width=160)
   else:
    for j in range(4):
     yy=top+45+j*125;xx=x0+span*.53
     record=rect(xx,yy,span*.42,100,'#c1d2c7',8)+circle(xx+42,yy+32,16,BG)+rect(xx+20,yy+55,44,27,BG,5)+rect(xx+80,yy+25,span*.22,14,'#587f78',4)+rect(xx+80,yy+55,span*.18,14,'#587f78',4)
     b+=group(record,f'survivor-{j}');anim(f'survivor-{j}',{'x':80 if p else 200,'opacity':1},{'x':0,'opacity':1},start=j*.12)
   if index==2:
    b=b[:start_sheet]+group(b[start_sheet:],'news-sheet');anim('news-sheet',{'x':-45 if p else -130},{'x':0},why='Slide the press account beside the separate tomb card to inspect the unproved causal link')
   note(('Sau đó không tự chứng minh nguyên nhân','Sequence alone does not establish cause'))
 elif index in (4,5,6,7,8,9):
  family='documented-cohort-records'
  if index in (4,5):
   register(True)
   if index==4:
    # Start with a narrow selected list, then reveal the denominator beneath it.
    motions[:]=[m for m in motions if m['target']!='.reading-window']
    anim('reading-window',{'scaleX':.02,'opacity':.35},{'scaleX':1,'opacity':.10},origin='0% 50%')
  elif index==6:
   for j,(count,col) in enumerate(((25,ICE),(19,WATER))):
    yy=top+35+j*(bot-top)/2;rh=(bot-top)/2-25;start_card=len(b)
    b+=rect(x0,yy,span,rh,PANEL,15)+text(x0+span*.16,yy+rh*.56,str(count),65,col)
    for k in range(count):
     xx=x0+span*.35+(k%9)*span*.067;y=yy+45+(k//9)*60
     token=circle(xx,y,14,col)+rect(xx-13,y+18,26,26,col,5)
     b+=group(token,f'group-{j}-{k}')
     if k%3==0:anim(f'group-{j}-{k}',{'opacity':.15,'y':20},{'opacity':1,'y':0},start=.4*k/count)
    b=b[:start_card]+group(b[start_card:],f'cohort-card-{j}');anim(f'cohort-card-{j}',{'x':(-55 if p else -110)*(1 if j==0 else -1)},{'x':0},why='Bring the two documented cohort cards into a side-by-side reading relationship, without changing their membership')
  elif index==8:
   # A comparison sheet, not another array of the same people.
   b+=rect(x0,top,span,bot-top,PANEL,18)
   b+=text(cx,top+75,('BMJ · 2002 · nghiên cứu hồi cứu','BMJ · 2002 · retrospective study'),32)
   for j,(v,col) in enumerate(((70,ICE),(75,WATER))):
    yy=top+135+j*145;b+=path(f'M{x0+60} {yy+50}H{x1-60}',stroke='#627079',sw=4)+circle(x0+60+(span-120)*v/100,yy+50,24,col)
   # The scan is a reader's guide across the full comparison, not a data series.
   b+=group(rect(x0+50,top+110,12,bot-top-150,WHITE,4)+text(x0+130,bot-65,('Đọc hồ sơ','Record review'),30,MUTED,width=245),'comparison-guide');anim('comparison-guide',{'x':0},{'x':span-260},why='A reading cursor inspects the fixed documented comparison; it represents no change in mortality')
  elif index==9:
   b+=rect(x0,top,span,bot-top,PANEL,18)
   for j in range(19):
    xx=x0+70+(j%7)*(span-140)/7;yy=top+85+(j//7)*(145 if p else 125);missing=j>=11
    card=rect(xx,yy,(span-140)/7-12,110,'#344650' if missing else WATER,8,HEAT if missing else 'none',4)
    if missing:card+=text(xx+((span-140)/7-12)/2,yy+75,'?',55,HEAT,width=110)
    else:card+=path(f'M{xx+15} {yy+35}h30m-30 25h25',stroke=BG,sw=7)
    b+=group(card,f'missing-{j}')
    if missing:anim(f'missing-{j}',{'y':90,'opacity':1},{'y':0,'opacity':1},why='Bring the eight unresolved death-date cards into the comparison register, without fabricating a death date')
   b+=text(cx,bot-50 if p else bot-20,('8 ngày mất chưa tìm thấy','8 death dates unavailable'),34,HEAT)
  else:pass
  if index==7:
   # Two true common-baseline mean-age comparisons, with labels independent of animated reading emphasis.
   motions.clear()
   b=rect(0,0,W,H,BG)+text(cx,335 if p else 105,HEAD[index],36 if p else 44)
   for j,(v,col,n) in enumerate([(70,ICE,25),(75,WATER,11)]):
    yy=top+90+j*270;b+=text(cx,yy-30,('Tiếp xúc: n = 25' if j==0 else 'So sánh: n = 11') if not en else ('Exposed: n = 25' if j==0 else 'Comparison: n = 11'),32,col)
    b+=rect(x0,yy,span,110,PANEL,15)+group(rect(x0,yy,span*v/100,110,col,15),f'age-{j}')+text(cx,yy+170,str(v)+' '+('tuổi' if not en else 'years'),42,col);anim(f'age-{j}',{'scaleX':.03},{'scaleX':1},origin='0% 50%',why='Reveal documented mean ages on one zero-to-one-hundred baseline; not simulated survival data')
   note(('Tuổi mất trung bình · thiếu 8 hồ sơ so sánh','Mean age at death · 8 comparison records missing'))
  elif index==6:note(('25 + 19 = 44 · không phải đo liều','25 + 19 = 44 · not measured dose'))
  elif index==9:note(('Không phát hiện ≠ chứng minh bằng nhau','Non-detection ≠ proof of equality'))
  else:note(('Hồ sơ phương Tây được nghiên cứu · mẫu hạn chế','Documented Western cohort · limited sample'))
 elif index in (12,13,14,15):
  family='respiratory-risk-cutaway';lungs();note(('Mô hình cơ chế · không chẩn đoán năm 1923','Mechanism model · not a 1923 diagnosis'))
 elif index in (11,16,17,18,19,20,22):
  family='evidence-archive-table';labels={11:[('Lời nguyền: không bằng chứng','Curse: unsupported'),('Nguy cơ: câu hỏi khác','Hazard: separate question')],16:[('Hiện diện','Presence'),('Phơi nhiễm','Exposure'),('Gây bệnh','Causation')],17:[('Bệnh sử','History'),('Mẫu bệnh phẩm','Clinical sample'),('Xét nghiệm','Testing')],18:[('Tuổi mộ','Tomb age'),('Tuổi bào tử: chưa xác định','Spore age: not established')],19:[('Vật cổ','Ancient object'),('Môi trường','Environment'),('Nguyên nhân chết','Cause of death')],20:[('Nguy cơ có thật','Real hazard'),('Quy kết chưa xác nhận','Unconfirmed attribution')],22:[('Thống kê: không ủng hộ lời nguyền','Cohort: curse unsupported'),('Nấm: nguy cơ, chưa quy kết','Mold: hazard, no case attribution')]}[index]
  h=(bot-top-60)/len(labels)
  for j,l in enumerate(labels):
   yy=top+j*(h+20);card=rect(x0,yy,span,h,'#d7c8a9' if j==0 else '#b2c9c5',22)+text(cx,yy+65,l,32,BG)
   icx=cx;icy=yy+h*.73;r=min(h*.18,70 if p else 90);col='#514b42' if j==0 else '#435976'
   if (index,j) in ((16,0),(11,1),(19,1)):
    icon=''.join(circle(icx+math.cos(k*1.2)*r*.9,icy+math.sin(k*1.2)*r*.6,r*.23,col) for k in range(5))
   elif (index,j) in ((16,1),(15,0)):
    icon=path(f'M{icx-r*.6} {icy-r}Q{icx+r*.6} {icy-r} {icx+r*.4} {icy}L{icx+r*.9} {icy+r*.2}L{icx+r*.4} {icy+r*.4}V{icy+r}',stroke=col,sw=15)+circle(icx-r,icy,20,SEED)
   elif index==17 and j==1:
    icon=rect(icx-r*.55,icy-r,r*1.1,r*2,'none',16,col,9)+rect(icx-r*.7,icy-r*1.2,r*1.4,20,col,4)+rect(icx-r*.4,icy,r*.8,r*.8,WATER,8)
   elif index==17 and j==2:
    icon=path(f'M{icx-r} {icy+r}H{icx+r}M{icx} {icy+r}V{icy}Q{icx+r} {icy} {icx+r*.5} {icy-r}M{icx+r*.5} {icy-r}L{icx} {icy-r*.5}',stroke=col,sw=16)
   elif index==18:
    icon=(circle(icx,icy,r,ICE)+text(icx,icy+20,'?',60,BG,width=r*2)) if j else (rect(icx-r,icy-r,r*2,r*2,'#8b7858',6)+rect(icx-r*.50,icy-r*.65,r,r*1.65,BG,4))
   elif index==19 and j==0:
    icon=path(f'M{icx-r*.5} {icy-r}H{icx+r*.5}L{icx+r*.7} {icy+r}H{icx-r*.7}Z','none',col,12)
   elif index==22 and j==0:
    icon=''.join(circle(icx+(k-2)*r*.65,icy-20,19,BG)+rect(icx+(k-2)*r*.65-17,icy+5,34,50,BG,6) for k in range(5))
   elif index==22:
    icon=path(f'M{icx} {icy-r}V{icy}M{icx} {icy}L{icx-r} {icy+r}M{icx} {icy}L{icx+r} {icy+r}',stroke='#335e64',sw=27)+circle(icx-r,icy+r*.5,r*.6,'#335e64')+circle(icx+r,icy+r*.5,r*.6,'#335e64')
   else:
    icon=rect(icx-r*.85,icy-r,r*1.7,r*2,'none',12,col,9)+path(f'M{icx-r*.5} {icy-r*.4}H{icx+r*.5}M{icx-r*.5} {icy}H{icx+r*.5}M{icx-r*.5} {icy+r*.4}H{icx+r*.2}',stroke=col,sw=10)
    if index in (16,19,20):icon+=text(icx+r,icy+25,'?',65,'#7e3e36',width=120)
   b+=group(card+icon,f'evidence-card-{j}');anim(f'evidence-card-{j}',{'y':(-60 if index==18 else -80) if p else -70},{'y':0},why='Bring this distinct evidence card onto the archive desk for comparison; no camera drift or measured clinical time series is represented')
  note(('Từng liên kết đều cần bằng chứng','Each link needs evidence'))
 else:raise ValueError(index)
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{b}</svg>',motions,family

def make_plan(project,indices,gsap=None):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 (project/'resources').mkdir(exist_ok=True)
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
  if local==0 and duration>3000:
   n=max(1,math.ceil((duration-2400)/10500));bounds=[0,2400/duration]+[2400/duration+(1-2400/duration)*j/n for j in range(1,n+1)]
  else:
   n=max(1,math.ceil(duration/10500));bounds=[j/n for j in range(n+1)]
  svg,motions,family=artwork(index,fmt,summary['language']);beat=[]
  for v,(a,z) in enumerate(zip(bounds,bounds[1:])):
   sid=f'pharaoh-{index:02d}-{v}';rel=f'resources/{sid}.svg'
   # All shots coexist in one DOM. A hidden shot's animated clip must never
   # become another shot's mask through a document-global duplicate SVG ID.
   scoped=svg
   for ident in re.findall(r'\bid="([^"]+)"',svg):
    scoped=scoped.replace(f'id="{ident}"',f'id="{sid}-{ident}"').replace(f'url(#{ident})',f'url(#{sid}-{ident})')
   (project/rel).write_text(scoped)
   shot={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 and v==len(bounds)-2 else 'b-roll' if index in (4,9,10,21,22,25,26) else 'payoff' if index in (11,22,23) else 'action',
    'subject':HEAD[index][1],'action':PURPOSE[index],'motivation':PURPOSE[index],'new_information':PURPOSE[index],
    'visual_family':family,'weight':z-a,'set':family,'light':'night','emotion':'curious','pose':'rest','framing':'insert','palette':'pharaoh',
    'svg_asset':rel,'provenance':'Original schematic tomb, newspaper, documented cohort icons and respiratory evidence diagrams. No historical photographs or alleged authentic curse inscription.',
    'lighting':{'source':'ambient','side':'left','color':'#e3faf5','intensity':.02,'reason':'Warm schematic lamplight on the original tomb, diffuse archive lighting for records and cool clinical light for respiratory models; not reconstructed measurements.'},
    'camera':{'view':'front','axis':'neutral','reason':'Native original tomb inserts and orthographic evidence models keep records and clinical distinctions legible.'},
    'acting':{'intent':PURPOSE[index],'eyeline':'Object demonstration: follow the door, selected record or evidence link; no character dialogue.',
     'continuity':'Gold historical records, teal comparison records and violet conceptual spores remain distinct. None of the respiratory diagrams depicts a diagnosed historical patient.',
     'object_action':PURPOSE[index]},'motion':slice_motion(motions,a,z),
    'transition':'dissolve' if index==23 and v==0 and local>0 else 'cut',
    'transition_reason':'Return from the evidence archive to the original doorway with the case resolved' if index==23 else 'Reveal the next causal step, comparison or evidence limit without restarting motion within a beat.'}
   if shot['transition']!='cut':shot['transition_ms']=300
   if duration*(z-a)>7000:shot['hold_reason']='Continue the same motivated record reading or physical illustration without resetting the action.'
   beat.append(shot)
  shots.append(beat)
 families={s['set'] for beat in shots for s in beat}
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f+' original pharaoh scene','continuity':'Original tomb stones and lamp; archive records retain gold/teal identities; violet denotes conceptual spores.',
  'layers':['Original tomb, press desk or evidence archive','Original historical register or clinical model','Mechanism labels and explicit conceptual/calculated qualifiers; narration captions separately below']} for f in families},
  'palettes':{'pharaoh':{'wall':BG,'floor':PANEL,'sky':'#244a50','trim':HEAT,'meaning':'Gold historical records, teal comparison, violet spores; no measured heat or hazard map.'}},
  'claims':[{'id':cid,'text':value,'source':summary['sources'][source]} for cid,i,source,value in CLAIMS if i in indices],
  'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'A death after a tomb opening is memorable, but temporal sequence is not causal proof.',
  'mechanism':'Compare the full documented cohort including missing data; distinguish known Aspergillus risk from evidence establishing a historical infection.',
  'payoff':summary['retention']['resolution'],'limits':'Limited historical cohort, not an equivalence test; general fungal risks do not prove historical infection or millennia-long spore viability.',
  'beats':[{'purpose':PURPOSE[i],'visual_evidence':HEAD[i][1]+' shown by the original object process or explicitly bounded model','cause_from':[] if local==0 else [local-1],
   'claim_ids':[cid for cid,idx,source,value in CLAIMS if idx==i]} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':WATER,'listener_color':SEED},
  'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
 compose(project/'summary.json',project,project/'input-plan.json',gsap)
 print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),'shots',flush=True)

def build(root,gsap=None):
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(24)),gsap)
  initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(RANGES,1):
   cut=f'shorts/part-{part:02d}';project=root/lang/cut/'project'
   summary=json.loads((ROOT/f'scripts/trending/examples/pharaoh/short-{part}-{lang}.json').read_text())
   assemble([(master,i) for i in range(a,b)],summary,project)
   timing=finish_narration(project,json.loads((project/'timeline.json').read_text()),summary['retention']['tail_ms'])
   if timing['durationMs']>180000:raise ValueError(f'Portrait chapter too long: {lang} {part} {timing["durationMs"]}; revise chapter coverage explicitly')
   (project/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',project/'voice.json')
   check_excerpt(master,project,{'start_beat':a,'end_beat':b});make_plan(project,list(range(a,b)),gsap)
   initial.append({'language':lang,'edition':cut,'narration_sha256':digest(project/'voiceover.wav')})
 target=root/'production-plan.json'
 if target.exists():assert json.loads(target.read_text())['editions']==initial,'Picture revision changed narration'
 else:target.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=ROOT/'outputs/pharaoh');ap.add_argument('--gsap',type=Path)
 a=ap.parse_args();build(a.root.resolve(),a.gsap)
