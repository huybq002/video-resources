#!/usr/bin/env python3
"""Commissioned evidence-led Voynich documentary, not a reusable topic template.

Authentic public-domain manuscript scans are embedded in native compositions.
Abstract tests are explicitly illustrative; no invented translation, glyph or result.
Narration is prepared independently and retained byte-for-byte during picture work.
"""
import argparse,base64,html,io,json,math,shutil,sys
from pathlib import Path
from PIL import Image,ImageFont
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from compose import compose
from episodes.after_breakup import tween
INK='#102c32';PAPER='#efe3c8';GOLD='#d6af69';GREEN='#86aa93';RUST='#d89577'
IMAGES=ROOT/'outputs/voynich/research/images'

def rect(x,y,w,h,c,r=0,stroke='none',sw=2):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x,y,x2,y2,c=GOLD,sw=3,dash=''):return f'<path d="M{x} {y}L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-dasharray="{dash}"/>'
def tx(x,y,t,size=32,color=PAPER,anchor='start',weight=400):return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{max(30,size)}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{html.escape(t)}</text>'
def group(body,cl):return f'<g class="{cl}">{body}</g>'
def label(x,y,s,color=GOLD,size=27):return tx(x,y,s,size,color,'middle',600)
def arrow(x,y,x2,y2):
 a=math.atan2(y2-y,x2-x);q=15
 return line(x,y,x2,y2)+line(x2,y2,x2-q*math.cos(a-.5),y2-q*math.sin(a-.5))+line(x2,y2,x2-q*math.cos(a+.5),y2-q*math.sin(a+.5))

CACHE={}
def scan(name,x,y,w,h,crop=None):
 key=(name,str(crop))
 if key not in CACHE:
  im=Image.open(IMAGES/(name+'.jpg')).convert('RGB')
  if crop:
   a,b,c,d=crop;im=im.crop((int(a*im.width),int(b*im.height),int(c*im.width),int(d*im.height)))
  im.thumbnail((1000,1300));buf=io.BytesIO();im.save(buf,format='JPEG',quality=80)
  CACHE[key]=base64.b64encode(buf.getvalue()).decode()
 return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" href="data:image/jpeg;base64,{CACHE[key]}"/>'

PURPOSE=[
 'Reveal visible ink before asking why meaning remains inaccessible',
 'Compare the botanical whole, flower and adjacent authentic handwriting',
 'Locate the actual object in Yale MS408, separating catalog identity from unknown author',
 'Split physical-object evidence from linguistic-meaning evidence',
 'Place the material finding in the fifteenth century without inventing an exact writing date',
 'Detach parchment age from authorship and translation',
 'Examine material evidence without pretending it yields a word meaning',
 'Move through authentic botanical, astronomical and pharmaceutical-like illustration sections',
 'Separate a recognizable drawing from an unverified reading of its label',
 'Follow the invitation of flowers, labels and another line while withholding an invented answer',
 'Keep three candidate explanations visibly hypothetical',
 'Resolve what is known while leaving the translation gap intact',
 'Replace the promise of a beautiful translation with the question of a testable solution',
 'Demonstrate a fixed rule on explicitly illustrative geometric tokens',
 'Compare visible script patterns without inventing a statistical or linguistic result',
 'Demonstrate an explicitly hypothetical withheld-page test',
 'Contrast accumulating exceptions with testing a stable rule, without claiming a successful Voynich result',
 'Expose a reproducible chain from mark to sound to word to meaning',
 'Contrast a computer-generated fluent output with a verified manuscript translation',
 'Keep meaningless-text and meaningful-text possibilities open to evidence',
 'Separate the namesake bookseller in 1912 from the unidentified writer',
 'Return to the checked Yale description; a new announcement remains a claim to test',
 'Collect material, provenance and page-structure gains without calling them a decipherment',
 'Return from close ink to the physical book, preserving the unanswered human question']
HEAD=[('CHỮ CÒN. NGHĨA Ở ĐÂU?','THE INK SURVIVES.'),('Một trang có thật','An actual page'),('MS 408 · Yale','MS 408 · Yale'),('Hai câu hỏi khác nhau','Two different questions'),('Manh mối từ vật liệu','A material clue'),('Tuổi da ≠ ngày viết','Skin age ≠ writing date'),('Vật chất, chưa phải từ','Matter before meaning'),('Hình vẽ chia các phần','Illustrations mark sections'),('Hình cây ≠ tên cây','Plant image ≠ plant name'),('Gần hiểu — rồi lại xa','Almost familiar'),('Giả thuyết, chưa là lời giải','Hypotheses, not solutions'),('Biết gì? Chưa biết gì?','Known? Still unknown?'),('Một lời giải cần điều gì?','What would a solution need?'),('Quy tắc phải đứng vững','Rules must hold'),('Mẫu lặp ≠ nghĩa của từ','Pattern ≠ meaning'),('Thử trên trang chưa dùng','Try an unseen page'),('Ngoại lệ hay nhất quán?','Exceptions or consistency?'),('Để người khác kiểm tra','Let others test it'),('Trôi chảy ≠ đúng','Fluent ≠ verified'),('Chưa đọc ≠ vô nghĩa','Unread ≠ meaningless'),('Một cái tên từ năm 1912','A name from 1912'),('Tuyên bố cần kiểm chứng','A claim needs testing'),('Hiểu thêm phần đã biết','Learning around the gap'),('Nét mực vẫn ở đây','The ink is still here')]


def artwork(index,v,fmt,lang,count=1):
 p=fmt=='tiktok';W,H=(1080,1920) if p else (1920,1080);L=0 if lang=='vi' else 1
 # Portrait intentionally recomposes diagrams vertically; it is never a center crop.
 x0,x1=(140,760) if p else (150,1770);cx=(x0+x1)/2;top=470 if p else 175;bottom=1100 if p else 800
 span=x1-x0;mid=(top+bottom)/2;title=HEAD[index][L]
 def label(x,y,s,color=GOLD,size=30):
  # Reading annotations have a measured native type floor and an opaque
  # archive backing; parchment photos must never become their background.
  size=max(30,size);font=ImageFont.truetype('DejaVuSans-Bold.ttf',size)
  words=s.split();lines=[''];limit=span-28
  for word in words:
   trial=(lines[-1]+' '+word).strip()
   if font.getlength(trial)>limit:lines.append(word)
   else:lines[-1]=trial
  assert len(lines)<=2,('Annotation needs a new layout',s)
  width=max(font.getlength(t) for t in lines)+24;leading=size*1.22
  back=rect(x-width/2,y-size-5,width,size+16+leading*(len(lines)-1),INK,6)
  return back+''.join(tx(x,y+i*leading,t,size,color,'middle',600) for i,t in enumerate(lines))
 b=rect(0,0,W,H,INK)
 b+=f'<defs><radialGradient id="glow"><stop stop-color="#31534f"/><stop offset="1" stop-color="{INK}"/></radialGradient></defs>'+rect(0,0,W,H,'url(#glow)')
 # Archive measurement lines form a quiet background, not a fake artifact.
 b+=line(x0,top-65,x1,top-65,'#58716a',1)+line(x0,bottom+30,x1,bottom+30,'#58716a',1)
 fs=34 if p else 43
 b+=tx(cx,top-100,title,fs,PAPER,'middle',600)
 motions=[];kind='archive';info=PURPOSE[index]
 def anim(cl,a,z,start=0,end=.8,why='Reveal the relevant physical or logical evidence'):
  motions.append(tween(cl,a,z,start,end,why))
 def plate(name,crop=None,cl='document',full=True):
  nonlocal b
  b+=group(scan(name,x0,top,span,bottom-top,crop),cl)
  if crop:anim(cl,{'scale':1},{'scale':1.035},0,1,'Magnify authentic ink or drawn detail; no invented glyphs')
 def pair(a,at,bname,bt,crops=(None,None)):
  nonlocal b
  if p:
   boxh=(bottom-top-80)/2
   b+=group(scan(a,x0,top,span,boxh,crops[0]),'first-sample')+label(cx,top+boxh+35,at,size=25)
   b+=group(scan(bname,x0,top+boxh+95,span,boxh,crops[1]),'evidence')+label(cx,bottom+28,bt,size=30)
  else:
   b+=group(scan(a,x0,top,span*.44,bottom-top-100,crops[0]),'first-sample')+label(x0+span*.22,bottom-40,at)
   b+=group(scan(bname,x0+span*.56,top,span*.44,bottom-top-100,crops[1]),'evidence')+label(x0+span*.78,bottom-40,bt)
  anim('evidence',{'opacity':0},{'opacity':1},.08,.23,'Disclose the second evidence category after the first is established')
  anim('first-sample',{'scale':1},{'scale':1.075},0,1,'Inspect the first physical sample closely while retaining the comparison label')
  anim('evidence',{'scale':1},{'scale':1.075},0,1,'Inspect the second physical sample without implying its text has been read')
 def note(s,color=GOLD):
  nonlocal b
  b+=label(cx,bottom+80 if p else bottom+15,s,color,30)
 def box(x,y,w,h,s,color=PAPER):
  return rect(x,y,w,h,'#173940',16,'#69877c',2)+tx(x+w/2,y+h/2+10,s,29 if p else 35,color,'middle',600)
 def pathnodes(labels,illustration=False,linked=True):
  nonlocal b
  # Actual ink remains the question under examination. Keep its inspection
  # separate from the explanatory cards, never put guessed words on the scan.
  evidence_name='plant' if index in (10,19) else 'text'
  evidence_crop=(.10,.17,.90,.29) if index in (10,19) else (.10,.10+.012*(index%5),.92,.20+.012*(index%5))
  n=len(labels)
  ey=top if p else top+10;eh=155 if p else 180
  b+=group(scan(evidence_name,x0,ey,span,eh,evidence_crop),'examined-ink')
  anim('examined-ink',{'scale':1,'x':-12},{'scale':1.12,'x':12},0,1,'Inspect authentic source marks while considering this explicitly explanatory test; no decoded words are overlaid')
  if p:
   # Keep the inspected ink above every card. Compacting the portrait safe
   # area must not cause a method card to cover the manuscript evidence.
   card_top=top+230;card_bottom=bottom-50;bh=80
   gap=(card_bottom-card_top)/(n-1) if n>1 else 0
   for j,s in enumerate(labels):
    yy=card_top+j*gap;b+=group(box(x0,yy,span,bh,s),f'node-{j}')
    if j and linked:
     b+=group(arrow(cx,yy-gap+bh+6,cx,yy-6),f'link-{j}')
     motions.append({**tween(f'link-{j}',{'scaleY':0},{'scaleY':1},max(0,(j-1)*.18),min(.98,.72+(j-1)*.13),'Follow the testing chain between already legible steps'),'origin':'0% 0%'})
    if j and not linked:anim(f'node-{j}',{'opacity':.35},{'opacity':1},0,.9,'Consider another independent possibility, without a causal arrow')
  else:
   bw=span/(n+(n-1)*.3);gap=bw*1.3
   for j,s in enumerate(labels):
    xx=x0+j*gap;b+=group(box(xx,mid-70,bw,140,s),f'node-{j}')
    if j and linked:
     b+=group(arrow(xx-gap+bw+10,mid,xx-12,mid),f'link-{j}')
     motions.append({**tween(f'link-{j}',{'scaleX':0},{'scaleX':1},max(0,(j-1)*.18),min(.98,.72+(j-1)*.13),'Follow the testing chain between already legible steps'),'origin':'0% 50%'})
    if j and not linked:anim(f'node-{j}',{'opacity':.35},{'opacity':1},0,.9,'Consider another independent possibility, without a causal arrow')
  if illustration:note(('Minh họa phương pháp' if L==0 else 'Method illustration'),GREEN)
  if linked:
   # A reading guide follows the narrated test chain. It never represents a
   # deciphered word or a successful experiment, and never loops/restarts.
   gx=x0+38 if p else x0+45;gy=card_top+bh/2 if p else mid+48
   b+=group(f'<circle cx="{gx}" cy="{gy}" r="30" fill="{GOLD}"/>','test-guide')
   anim('test-guide',{'y':0} if p else {'x':0},{'y':card_bottom-card_top} if p else {'x':span-90},0,1,'Follow the sequence of conditions being narrated, without inventing a test outcome')
 def symbolrow(y,variant=0):
  nonlocal b
  for j in range(4):
   xx=x0+span*(j+.5)/4;shape=(j+variant)%3
   radius=52 if p else 78
   if shape==0:s=f'<circle cx="{xx}" cy="{y}" r="{radius}" fill="{GOLD}"/>'
   elif shape==1:s=rect(xx-radius,y-radius,radius*2,radius*2,GREEN,8)
   else:s=f'<path d="M{xx} {y-radius}l{radius} {radius*2}h{-radius*2}Z" fill="{RUST}"/>'
   b+=group(s,f'token-{j}')
   target=100 if p else 190
   b+=rect(xx-radius-8,y+target-radius-8,radius*2+16,radius*2+16,'none',12,'#637c70',2)
   b+=label(xx,y+target+radius+36,'ABC'[shape],GREEN,27)
   anim(f'token-{j}',{'y':0},{'y':target},0,1,'Apply one fixed illustrative A/B/C mapping to each geometric token; these are not Voynich characters')
 if index==0:
  plate('cover' if v else 'text',None if v else (.10,.10,.85,.36))
  if v:note('MS 408 · Beinecke Library, Yale')
 elif index==1:
  if v==0:plate('botanical')
  elif v==1:plate('botanical',(.40,.18,.96,.73));note('Hình vẽ gốc' if L==0 else 'Original drawing')
  else:plate('botanical',(.10,.12,.65,.48));note('Nét chữ gốc · chưa dịch' if L==0 else 'Original script · untranslated')
 elif index==2:
  if not v:
   plate('cover');note('Beinecke Library · Yale · MS 408')
  else:
   pair('cover','MS 408','text','Tác giả?' if L==0 else 'Author?',(None,(.08,.08,.90,.42)))
 elif index==3:
  pair('edge','Vật thể · thời đại' if L==0 else 'Object · period','text','Chữ viết · ý nghĩa' if L==0 else 'Script · meaning',(None,(.1,.1,.9,.65)))
  if v:note('Hai loại bằng chứng' if L==0 else 'Two kinds of evidence',GREEN)
 elif index==4:
  if not v:
   plate('roots');note('Yale · vật liệu phù hợp thế kỷ XV' if L==0 else 'Yale · materials consistent with the 1400s')
  else:
   kind='evidence';b+=scan('edge',x0,top,span,(bottom-top)*.44)
   yy=top+(bottom-top)*.67;b+=line(x0,yy,x1,yy)
   for j,t in enumerate(('XIV','XV','XVI')):
    xx=x0+span*(.14+.36*j);b+=line(xx,yy-15,xx,yy+15)+label(xx,yy+65,t,GOLD if j==1 else '#77928a',50 if j==1 else 30)
   b+=group(rect(cx-80,yy-26,160,52,'none',12,GOLD,3),'period');anim('period',{'opacity':.15},{'opacity':1},0,.95,'Emphasize the full century interval, without pretending to measure an exact year')
   b+=group(scan('edge',x0,top,span,(bottom-top)*.44),'material-inspection')
   anim('material-inspection',{'scale':1},{'scale':1.07},0,1,'Inspect the parchment edges while showing the broad material-period finding')
 elif index==5:
  pair('edge','Tuổi tấm da' if L==0 else 'Parchment age','text','Ngày viết? Người viết?' if L==0 else 'Writing date? Writer?',(None,(.1,.1,.9,.55)))
  if v:note('Không suy ra bản dịch' if L==0 else 'Does not yield a translation',RUST)
 elif index==6:
  if not v:
   plate('text',(.05,.03,.96,.43));note('McCrone · phân tích vật liệu · 2009' if L==0 else 'McCrone · materials analysis · 2009')
  else:
   pair('edge','Da · vật mang chữ' if L==0 else 'Vellum · substrate','text','Mực · dấu vật chất' if L==0 else 'Ink · physical mark',(None,(.12,.15,.85,.33)))
 elif index==7:
  names=['plant','astral','jars'];labels=[('Cây cỏ','Botanical'),('Hình thiên văn','Astronomical'),('Bình và cây','Jars and plants')]
  plate(names[min(v,2)]);note(labels[min(v,2)][L])
 elif index==8:
  if not v:plate('plant',(.38,.12,.98,.90));note('Thấy hình cây' if L==0 else 'Seeing a plant')
  else:plate('plant',(.08,.08,.60,.48));note('Chưa đọc được tên' if L==0 else 'Still not reading its name',RUST)
 elif index==9:
  choices=[('botanical',(.48,.18,.97,.5)),('plant',(.08,.08,.72,.40)),('text',(.12,.37,.93,.69))]
  name,crop=choices[min(v,2)];plate(name,crop)
 elif index==10:
  kind='hypothesis';labs=[('Ngôn ngữ?','Language?'),('Viết tắt?','Abbreviation?'),('Mã hóa?','Encoding?')]
  if v==0:
   plate('text',(.12,.08,.85,.48));note('Các khả năng để kiểm tra' if L==0 else 'Possibilities to test',GREEN)
  else:pathnodes([q[L] for q in labs],linked=False);note('GIẢ THUYẾT' if L==0 else 'HYPOTHESES',RUST)
 elif index==11:
  if not v:pair('cover','Vật thể có thật' if L==0 else 'A physical object','astral','Trang có thể quan sát' if L==0 else 'Observable pages')
  else:plate('text',(.08,.08,.92,.55));note('Chưa có cách đọc được chấp nhận' if L==0 else 'No accepted reading',RUST)
 elif index==12:
  if not v:plate('cover');note('Một lời giải hay một lời hứa?' if L==0 else 'A solution or a promise?')
  elif v==1:pathnodes([('Tuyên bố','Claim')[L],('Quy tắc','Rules')[L],('Kiểm tra','Test')[L]])
  else:plate('text',(.10,.1,.90,.46));note('Đọc được vài từ đã đủ chưa?' if L==0 else 'Are a few words enough?',RUST)
 elif index==13:
  kind='method';symbolrow(top+130,v);yy=top+460 if p else mid+120
  b+=group(box(x0,yy,span,130,'1 quy tắc → mọi lần thử' if L==0 else '1 rule → every test',GREEN),'rule')
  anim('rule',{'opacity':0},{'opacity':1},.18,.4,'A fixed abstract rule applies to all tokens; no Voynich reading is shown')
  if v: b+=label(cx,bottom-40,'Không đổi theo đáp án muốn có' if L==0 else 'Do not tailor rules to a wanted answer',RUST,26)
  note('Minh họa · không phải chữ Voynich' if L==0 else 'Illustration · not Voynich symbols',GREEN)
 elif index==14:
  if not v:plate('text',(.10,.1,.94,.35));note('Quan sát nét chữ gốc' if L==0 else 'Observe the original writing')
  else:
   pair('text','Một vùng chữ' if L==0 else 'One script region','text','Một vùng chữ khác' if L==0 else 'Another script region',((.12,.1,.93,.28),(.12,.45,.93,.63)))
   note('Không gán nghĩa cho dấu' if L==0 else 'No meanings assigned',RUST)
 elif index==15:
  kind='method'
  if count>1:
   if v==0:pair('plant','Trang đã dùng' if L==0 else 'Used page','botanical','Trang đã dùng' if L==0 else 'Used page')
   else:plate('text')
   b+=label(cx,bottom+80 if p else bottom+15,'Minh họa · chưa giải mã' if L==0 else 'Illustration · not a decipherment',GREEN,30)
  elif p:
   ph=(bottom-top-150)/2
   b+=group(scan('plant',x0,top,span*.47,ph)+scan('botanical',cx+10,top,span*.47,ph),'reference-pages')
   anim('reference-pages',{'scale':1},{'scale':1.10},0,1,'Inspect the two reference pages continuously while comparing them with the hypothetical withheld page; no decoded result is claimed')
   b+=label(cx,top+ph+35,'Trang đã dùng → quy tắc' if L==0 else 'Used pages → rules',GREEN,27)
   b+=group(scan('text',x0,top+ph+130,span,ph),'unseen')
  else:
   pw=span*.24;b+=scan('plant',x0,top,pw,bottom-top-100)+scan('botanical',x0+pw+20,top,pw,bottom-top-100)
   b+=label(x0+pw,bottom-30,'Trang đã dùng' if L==0 else 'Used pages',GREEN)
   b+=arrow(cx+30,mid,x1-pw-20,mid)
   b+=group(scan('text',x1-pw,top,pw,bottom-top-100)+label(x1-pw/2,bottom-30,'Trang chưa dùng' if L==0 else 'Withheld page',GREEN),'unseen')
  if count==1:
   anim('unseen',{'opacity':.1},{'opacity':1},.1,.95,'Apply the hypothetical rule to previously withheld material; no decoded result is supplied')
   note('Minh họa phép thử · chưa giải mã' if L==0 else 'Test illustration · not a decipherment',GREEN)
 elif index==16:
  kind='method'
  if not v:pathnodes([('Trang mới','New page')[L],('Thêm ngoại lệ?','More exceptions?')[L],('Yếu đi','Weaker')[L]],True)
  else:pathnodes([('Trang mới','New page')[L],('Giữ quy tắc','Stable rule')[L],('Kiểm tra sâu','Test further')[L]],True)
 elif index==17:
  kind='method'
  labs=[('Dấu mực','Mark')[L],('Âm','Sound')[L],('Từ','Word')[L],('Ý nghĩa','Meaning')[L]]
  if not v:
   pathnodes(labs,True)
  else:pathnodes([('Phương pháp','Method')[L],('Người khác thử','Others test')[L],('Đối chiếu','Compare')[L]],True)
 elif index==18:
  kind='method'
  if not v:
   b+=rect(x0,top+10,span,bottom-top-100,'#071c24',26,'#8aa59b',5)
   b+=group(scan('text',x0+35,top+45,span-70,bottom-top-200,(.12,.1,.9,.55)),'data-view')
   anim('data-view',{'scale':1,'y':10},{'scale':1.06,'y':-10},0,1,'Inspect digitized marks as data without displaying an invented machine translation')
   note('Máy tính có thể tìm mẫu' if L==0 else 'Computers can find patterns',GREEN)
  else:pathnodes([('Văn bản trôi chảy','Fluent output')[L],('≠','≠')[L],('Bản dịch xác nhận','Verified translation')[L]],linked=False)
 elif index==19:
  kind='hypothesis'
  if not v:plate('text',(.12,.2,.90,.60));note('Chưa hiểu nội dung' if L==0 else 'Meaning still unknown')
  else:pathnodes([('Có thông điệp?','A message?')[L],('Cần bằng chứng','Evidence needed')[L],('Không thông điệp?','No message?')[L]],linked=False)
 elif index==20:
  if not v:plate('cover');note('1912 · Wilfrid Voynich')
  else:pair('cover','Người buôn sách · 1912' if L==0 else 'Bookseller · 1912','text','Tác giả chưa rõ' if L==0 else 'Writer unidentified',(None,(.1,.08,.9,.42)))
 elif index==21:
  kind='evidence'
  if not v:plate('text',(.08,.05,.94,.90));note('Yale · MS 408 · chưa giải mã' if L==0 else 'Yale · MS 408 · undeciphered',GREEN)
  else:pathnodes([('Tuyên bố mới','New claim')[L],('Đối chiếu','Examine')[L],('Xác nhận?','Confirmed?')[L]])
 elif index==22:
  names=['edge','cover','astral'];labs=[('Vật liệu','Materials'),('Lịch sử lưu giữ','Provenance'),('Cấu trúc trang','Page structure')]
  plate(names[min(v,2)]);note(labs[min(v,2)][L],GREEN)
 else:
  if not v:plate('text',(.10,.12,.91,.39));note('Nét mực vẫn còn' if L==0 else 'The marks remain')
  elif v==1:plate('botanical');note('Ý nghĩa vẫn đang được tìm kiếm' if L==0 else 'The meaning is still being sought')
  else:plate('edge');note('Voynich · MS 408')
 # A documentary photo hold still has a narrated inspection: slight movement follows
 # the document itself, never repeated actor gestures or fabricated hand action.
 if not motions and 'class="document"' in b:
  anim('document',{'scale':1},{'scale':1.02},0,1,'A slow archive inspection keeps the physical page legible through this spoken evidence')
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{b}</svg>'
 return svg,motions,kind,info


def make_plan(project,indices,gsap):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];lang=summary['language'];shots=[]
 (project/'resources').mkdir(exist_ok=True)
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
  count=max(math.ceil(duration/6500),3 if index in (1,7,9,22) else 2 if index in (3,5,8,10,11,12,13,14,15,16,17,18,19,20,21,23) else 1)
  count=min(3,count)
  continuous=index in (3,5,13,15) and duration<=11000
  if continuous:count=1
  if local==0 and duration>3000:count=max(count,1+math.ceil((duration-2400)/6500))
  beat=[]
  for v in range(count):
   svg,motions,kind,info=artwork(index,v,fmt,lang,count);sid=f'voynich-{index:02d}-{v}';rel=f'resources/{sid}.svg';(project/rel).write_text(svg)
   s={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 and v==count-1 else 'b-roll' if index in (1,6,7,9,14,20,22) else 'action',
    'subject':HEAD[index][1]+f' — evidence view {v+1}','action':info+f'; evidence step {v+1}','motivation':info,'weight':1,
    'set':kind,'light':'warm','emotion':'curious','pose':'point','framing':'insert','palette':'archive',
    'svg_asset':rel,'provenance':'Original documentary SVG layout and method graphics; embedded public-domain Yale Beinecke MS408 scans from archive.org/voynich_MS_408. Exact source-page and derivative hashes in outputs/voynich/research/asset-provenance.json. No reconstructed glyphs or claimed decoded text.',
    'lighting':{'source':'ambient','side':'left','color':'#fff2d5','intensity':.025,'reason':'Neutral archive illumination preserves actual scan colors; green distinguishes method illustration, rust marks inferential limits'},
    'camera':{'view':'front','axis':'neutral','reason':'Orthographic manuscript inspection; native portrait rearranges evidence vertically, landscape side-by-side'},
    'acting':{'intent':info,'eyeline':'Viewer tracks authentic ink, drawing, material or the next explicitly hypothetical test step','continuity':'Same authenticated manuscript; drawn arrows and method tokens remain visibly separate from its actual ink','object_action':info},
    'motion':motions,'transition':'dissolve' if index in (9,23) and local>0 and v==0 else 'cut','transition_reason':'Return to the tangible manuscript after evaluating evidence' if index==23 else 'Disclose another source detail or the next logical test without implying a successful decipherment',
    'new_information':info+f'; view {v+1}','visual_family':kind+f'-{index}'}
   if s['transition']!='cut':s['transition_ms']=300
   if continuous and duration>7000:s['hold_reason']='One continuous comparison or hypothetical test must complete without resetting the same image/action merely to add a cut; actual document inspection or guide motion continues throughout'
   beat.append(s)
  if local==0 and duration>3000:
   beat[0]['weight']=2400
   for s in beat[1:]:s['weight']=(duration-2400)/(len(beat)-1)
  shots.append(beat)
 claim_defs=[('identity',2,'Yale Beinecke holds the unidentified-script manuscript as MS408; author and meaning unidentified.',0),('material-period',4,'Yale says scientific testing finds materials consistent with a fifteenth-century manuscript; this is not an exact writing date.',0),('physical',6,'The 2009 McCrone report describes vellum and brown/black writing; no word meanings follow from that description.',2),('sections',7,'Yale describes six illustration-based sections; drawings do not independently establish readings of text.',0),('unread',11,'No accepted decipherment is reported in the consulted Yale description.',0),('namesake',20,'Yale records appearance on the rare-book market in 1912 through Wilfrid Voynich, the bookseller.',0),('status',21,'The checked Yale highlight describes an undeciphered script and disputed meaning; new claims require evidence.',0)]
 claims=[{'id':k,'text':t,'source':summary['sources'][source]} for k,i,t,source in claim_defs if i in indices]
 sets={k:{'kind':'custom','identity':k+' original documentary inspection field','continuity':'Authentic public-domain manuscript scans retain ink and material; green method cards do not pretend to be translations','layers':['Background dark archival field with measurement rules','Middle authenticated page, crop, or explicit hypothetical method graphic','Foreground annotation and evidence highlight; captions below']} for k in ('archive','evidence','method','hypothesis')}
 d={'version':1,'sets':sets,'palettes':{'archive':{'wall':INK,'floor':'#183e43','sky':PAPER,'trim':GOLD,'meaning':'Warm parchment is observed evidence, navy is the archive, green indicates a test, rust marks an inference not licensed by evidence'}},'claims':claims,
  'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Visible writing and familiar pictures do not supply a defensible meaning','mechanism':'Separate material dating, interpretation and reproducible testing of an explicitly hypothetical reading','payoff':summary['retention']['resolution'],'limits':'Primary-source documentary, not market-selected trend evidence. No translated Voynich words, exact writing date, author identification, claimed solved cipher or authentic laboratory procedure is depicted. Method diagrams illustrate principles only.',
  'beats':[{'purpose':PURPOSE[index],'visual_evidence':HEAD[index][1]+' through authentic manuscript detail or labeled illustrative method','cause_from':[] if local==0 else [local-1],'claim_ids':[k for k,i,t,s in claim_defs if i==index]} for local,index in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':lang,'cast':{'hero_color':'#86aa93','listener_color':'#d89577'},'captions':{'phrase_layout':True},'direction':d,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));compose(project/'summary.json',project,project/'input-plan.json',gsap)
 print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),'shots',flush=True)

def build(root,gsap):
 from assemble_editions import assemble
 from retention import finish_narration
 from batch import check_excerpt
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(24)),gsap)
  for part,(a,b) in enumerate(((0,12),(12,24)),1):
   short=root/lang/f'shorts/part-{part:02d}/project';summary=json.loads((ROOT/f'scripts/trending/examples/voynich/short-{part}-{lang}.json').read_text())
   assemble([(master,i) for i in range(a,b)],summary,short)
   timing=finish_narration(short,json.loads((short/'timeline.json').read_text()),summary['retention']['tail_ms']);(short/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2))
   shutil.copyfile(master/'voice.json',short/'voice.json');check_excerpt(master,short,{'start_beat':a,'end_beat':b});make_plan(short,list(range(a,b)),gsap)

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT/'outputs/voynich');p.add_argument('--gsap',type=Path);a=p.parse_args();build(a.root.resolve(),a.gsap)
