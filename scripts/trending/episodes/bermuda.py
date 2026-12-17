#!/usr/bin/env python3
"""Original maritime models for the commissioned Bermuda explainer.

Maps, traffic, weather, experiments and ships are authored illustrations, never
AIS records, reconstructed accidents, CFD results or calibrated navigation charts.
Preserves prepared narration through every picture-only revision.
"""
import argparse,html,json,math,shutil,sys
from pathlib import Path
from PIL import ImageFont
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from compose import compose
from episodes.after_breakup import tween

NAVY='#071e32';DEEP='#082b45';SEA='#15556d';FOAM='#a4dcd9';WHITE='#f0f3e9'
GOLD='#f1c676';RUST='#ee977c';MINT='#8bd3ad';LAND='#446a66'
HEAD=[('Đường kẻ hay đại dương?','A line, or an ocean?'),('Một ranh giới do ta vẽ','A boundary we draw'),('Bao nhiêu chuyến đi?','How many journeys?'),('Đếm cả mức phơi nhiễm','Count the exposure'),('NOAA: chưa có bằng chứng','NOAA: no evidence'),('Bỏ đường kẻ, nhìn vào biển','Remove the line'),('Thời tiết thay đổi cuộc chơi','Weather changes the voyage'),('Nguy hiểm dưới mặt nước','Hazards below the surface'),('Nước đang chuyển động','The water is moving'),('Hướng đi ≠ đường thực','Course ≠ ground track'),('Dấu vết cũng trôi đi','Evidence can drift'),('Hai hướng Bắc khác nhau','Two kinds of north'),('Độ lệch từ ≠ kim quay loạn','Declination ≠ a spinning needle'),('Nguy hiểm có thể nghiên cứu','Hazards we can investigate'),('Một bong bóng, một con tàu?','One bubble, one vessel?'),('Điều gì nâng con tàu?','What supports the vessel?'),('Mô hình có giới hạn','A model has limits'),('Thí nghiệm, không phải tai nạn','An experiment, not an incident'),('Có thể ≠ đã xảy ra','Possible ≠ established'),('Sóng bất thường có thật','Rogue waves are real'),('Khi các đỉnh sóng gặp nhau','When crests meet'),('Sóng gặp dòng chảy ngược','Waves meet a current'),('Không riêng Bermuda','Not unique to Bermuda'),('Một chuỗi sự cố','A chain of pressures'),('Dựng lại hành trình','Reconstruct the voyage'),('Khoảng trống vẫn là khoảng trống','A gap remains a gap'),('Xóa đường tam giác','Erase the triangle'),('Hiểu biển, không cần lời nguyền','Understand the sea')]
PURPOSE=[
 'Question the map outline rather than inventing a disappearance',
 'Locate Florida, Bermuda and Puerto Rico on an explicitly schematic western Atlantic map',
 'Show ships moving along distinct illustrative routes; no traffic counts claimed',
 'Compare equal per-journey risk with unequal exposure using schematic bars, not accident statistics',
 'Show NOAA evidence status without translating no extra mysterious risk into zero danger',
 'Replace the triangle with a vessel and observable marine pressures',
 'Let an approaching rain front visibly reduce the clear horizon',
 'Reveal the seabed and submerged shoal below an apparently clear horizon',
 'Follow an illustrative Gulf Stream route north past Florida then northeast',
 'Add through-water and current vectors to form one ground-track displacement',
 'Let floating search markers drift from an identified last-known-position mark',
 'Compare geographic true north with one stable local magnetic bearing',
 'Bring the two north directions into alignment without spinning the compass needle',
 'Resolve the first part with observed weather, terrain, current and bearing models',
 'Open the second part with a clearly labeled conceptual bubble below a vessel',
 'Balance downward weight with upward support on a displaced-water cross-section',
 'Compare a simple force model with a rising gas region without asserting a CFD result',
 'Present a schematic laboratory tank and publisher-deposited study scope, not a filmed experiment',
 'Separate conditional experiment from missing incident-specific place, time and scale evidence',
 'Compare an illustrative extreme wave with smaller surrounding waves',
 'Combine two explicitly sinusoidal component crests into their plotted sum',
 'Contrast a propagating wave with an opposing current; avoid claiming universal rogue-wave formation',
 'Move from an illustrative wave back to multiple ocean locations, without placing actual incidents',
 'Accumulate distinct weather, equipment and navigation pressures around an illustrative vessel',
 'Reveal a voyage evidence ledger with a deliberately missing record, not fabricated case facts',
 'Leave the missing record empty and separate unsupported supernatural and natural-cause conclusions',
 'Remove the same opening map outline while keeping wind and current motion unchanged',
 'Return an intact illustrative vessel toward a distant harbor light; resolve respect without a curse']
CLAIMS=[('boundaries',1,0,'NOAA states the Bermuda Triangle has no officially delineated map boundaries.'),('traffic',2,0,'Compare disappearance claims with other large well-traveled ocean areas; no traffic volume is asserted.'),('risk-status',4,0,'NOAA reports no evidence that mysterious disappearances occur more frequently than in comparable well-traveled areas.'),('weather',6,0,'Tropical storms and hurricanes affect the region; historical forecasting limitations matter.'),('shoals',7,0,'Caribbean islands create shallow-water navigation hazards.'),('current',8,2,'The Gulf Stream is an intense warm western North Atlantic current, north along Florida then northeast.'),('declination',11,1,'Declination is the local angle between true and magnetic north and changes with place and time.'),('zero',12,1,'Zero declination aligns the two bearings; it is not compass malfunction or a unique Bermuda force.'),('buoyancy',15,5,'Buoyant force equals the weight of displaced fluid; equilibrium balances weight.'),('bubble-limits',16,5,'A simple force illustration does not simulate gas-water dynamic flow.'),('experiment',17,4,'May and Monaghan 2003 studied a floating body over a large gas bubble with experiments and simulations; North Sea motivation, conditional sinking.'),('methane-status',18,0,'NOAA distinguishes scientifically framed methane speculation from incident evidence.'),('rogue',19,3,'NOAA describes unpredictable extreme waves greater than twice surrounding waves.'),('interference',20,3,'Constructive interference can reinforce wave crests; two sine components here are an illustration.'),('opposition',21,3,'An opposing current can focus wave energy; it is not a Bermuda-only process.'),('human',23,0,'NOAA emphasizes environmental forces and human fallibility rather than supernatural causes.')]

def rect(x,y,w,h,c,r=0,stroke='none',sw=2):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def path(d,c='none',stroke=FOAM,sw=3):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def line(x,y,a,b,c=FOAM,sw=3):return path(f'M{x} {y}L{a} {b}',stroke=c,sw=sw)
def group(b,c):return f'<g class="{c}">{b}</g>'
def tx(x,y,t,size=32,color=WHITE,anchor='middle'):
 return f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="600" text-anchor="{anchor}">{html.escape(t)}</text>'
def arrow(x,y,a,b,c=GOLD,sw=5):
 angle=math.atan2(b-y,a-x);q=19
 return line(x,y,a,b,c,sw)+line(a,b,a-q*math.cos(angle-.5),b-q*math.sin(angle-.5),c,sw)+line(a,b,a-q*math.cos(angle+.5),b-q*math.sin(angle+.5),c,sw)
def ship(x,y,s=1,cl='vessel',top=False):
 if top:b=path('M0 -52L26 -12L22 52L-22 52L-26 -12Z',WHITE,NAVY,3)+rect(-12,-10,24,38,GOLD,3)
 else:b=path('M-115 0L117 0L81 43L-80 43Z',WHITE,NAVY,3)+rect(-67,-35,118,35,GOLD,4)+rect(15,-70,40,35,WHITE,3)+rect(32,-95,9,25,WHITE)+rect(-54,-24,22,15,SEA)+rect(-20,-24,22,15,SEA)
 # Position belongs to an unanimated parent. GSAP x/y then describe only the
 # authored displacement, rather than replacing the vessel's world position.
 return f'<g transform="translate({x} {y}) scale({s})"><g class="{cl}">{b}</g></g>'

def artwork(index,v,fmt,lang):
 p=fmt=='tiktok';W,H=(1080,1920) if p else (1920,1080);L=0 if lang=='vi' else 1
 x0,x1=(140,760) if p else (150,1770);span=x1-x0;cx=(x0+x1)/2;top=460 if p else 190;bot=1100 if p else 790;mid=(top+bot)/2
 motions=[];b=rect(0,0,W,H,NAVY)
 b+='<defs><linearGradient id="water" x2="0" y2="1"><stop stop-color="#15556d"/><stop offset="1" stop-color="#082b45"/></linearGradient><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#16384c"/><stop offset="1" stop-color="#31576b"/></linearGradient></defs>'
 def words(t):return t[L] if isinstance(t,tuple) else t
 def label(x,y,t,size=32,color=WHITE,width=None,back=True):
  t=words(t);width=width or span;f=ImageFont.truetype('DejaVuSans-Bold.ttf',size);rows=['']
  for word in t.split():
   a=(rows[-1]+' '+word).strip()
   if f.getlength(a)>width-24:rows.append(word)
   else:rows[-1]=a
  if len(rows)>3:raise ValueError(('Reauthor label',t,width))
  bw=max(f.getlength(a) for a in rows)+20;bh=size*1.25*len(rows)+8
  out=rect(x-bw/2,y-size-5,bw,bh,NAVY,5) if back else ''
  return out+''.join(tx(x,y+j*size*1.25,a,size,color) for j,a in enumerate(rows))
 b+=label(cx,350 if p else 103,HEAD[index],36 if p else 46,back=False)
 def note(t,color=MINT):
  nonlocal b
  b+=label(cx,1190 if p else 838,t,30,color)
 def anim(cl,a,z,start=0,end=1,reason=None):
  motions.append({**tween(cl,a,z,start,end,reason or PURPOSE[index]),'ease':'none'})
 def ocean(storm=False,shoal=False):
  nonlocal b
  horizon=top+140 if p else top+120
  b+=rect(0,top-35,W,horizon-top+35,'url(#sky)')+rect(0,horizon,W,bot-horizon+40,'url(#water)')
  # Advect actual water streaks through the scene; not camera drift.
  streak=''
  for row in range(7):
   yy=horizon+35+row*(bot-horizon)/7
   for col in range(7):
    xx=x0-120+col*span/5+row*18
    streak+=path(f'M{xx} {yy}q25 -9 50 0t50 0',stroke=FOAM if row<3 else SEA,sw=3)
  b+=group(streak,'sea-flow');anim('sea-flow',{'x':-30},{'x':60},reason='Surface-wave streaks travel across the vessel field to show moving water')
  if storm:
   clouds=''.join(f'<ellipse cx="{x0+j*span/5}" cy="{top+70+(j%2)*12}" rx="{110 if p else 175}" ry="60" fill="#23303d"/>' for j in range(6))
   b+=group(clouds,'front');anim('front',{'x':60},{'x':-40},reason='A rain front passes into the vessel horizon')
   rain=''.join(line(x0+j*span/23,top+130+(j%3)*60,x0+j*span/23-40,top+225+(j%3)*60,'#b5c9d2',3) for j in range(25))
   b+=group(rain,'rain');anim('rain',{'x':40,'y':-25,'opacity':.3},{'x':-30,'y':40,'opacity':.9},reason='The approaching rain curtain increasingly obscures the horizon')
  if shoal:
   reef=path(f'M{x0} {bot}L{x0+span*.25} {bot-25}L{cx} {mid+25}L{x0+span*.65} {mid+110}L{x1} {bot}Z',LAND,GOLD,4)
   b+=group(reef,'seabed');anim('seabed',{'opacity':.1},{'opacity':1},0,.75,'Reveal submerged terrain that is invisible from the surface viewpoint')
  return horizon
 def chartmap(triangle=True,traffic=False,current=False):
  nonlocal b
  # Hand-authored schematic geographic projection; not navigational coastline data.
  mh=bot-top;mw=span
  def pt(lon,lat):return x0+(lon+89)/31*mw,top+(39-lat)/25*mh
  def land(points):return path('M'+'L'.join(f'{a:.1f} {z:.1f}' for a,z in [pt(*q) for q in points])+'Z',LAND,'#73978a',2)
  b+=rect(x0-15,top-15,span+30,mh+30,DEEP,20)
  for j in range(1,5):
   b+=line(x0,top+mh*j/5,x1,top+mh*j/5,'#28516a',1)+line(x0+mw*j/5,top,x0+mw*j/5,bot,'#28516a',1)
  b+=land([(-89,39),(-78,39),(-77,35),(-81,30),(-80,26),(-81.1,24),(-82.6,27),(-83,29),(-86,30),(-89,30)])
  b+=land([(-85,22),(-82,23),(-78,22),(-75,20),(-78,20),(-82,21)])+land([(-72,20),(-68,19),(-69,18),(-72,18)])+land([(-67.4,18.5),(-65.5,18.5),(-65.5,17.9),(-67.4,17.9)])
  points=[pt(-80.2,25.8),pt(-64.75,32.3),pt(-66.1,18.45)]
  poly=path('M'+'L'.join(f'{a} {z}' for a,z in points)+'Z',GOLD,GOLD,12).replace('fill="'+GOLD+'"','fill="'+GOLD+'" fill-opacity=".16"')
  if triangle:
   b+=group(poly,'triangle');anim('triangle',{'opacity':.9,'scale':1} if index==26 else {'opacity':1,'scale':.5},{'opacity':0,'scale':1} if index==26 else {'opacity':1,'scale':1},0,1,'Remove the human-drawn boundary while leaving the same geographic water and current intact' if index==26 else 'Construct the familiar illustrative outline, not an official sea boundary')
  for j,(xx,yy) in enumerate(points):
   b+=f'<circle cx="{xx}" cy="{yy}" r="8" fill="{GOLD}"/>'
   dx=[-4,-28,5][j];dy=[-30,-30,52][j]
   b+=label(xx+dx,yy+dy,['Florida','Bermuda','Puerto Rico'][j],30,width=250)
  if traffic:
   for j in range(4):
    xx=x0+span*(.24+.13*j);yy=top+mh*(.37+.13*j)
    b+=line(xx-100,yy+100,xx+160,yy-100,'#64889b',2)+ship(xx,yy,.85 if p else 1.15,f'route-{j}',True)
    anim(f'route-{j}',{'x':-100,'y':100},{'x':160,'y':-100},reason='Move an illustrative journey along its own route; not recorded traffic or an incident')
  if current:
   route=[pt(-82.5,24),pt(-79,27),pt(-77,32),pt(-70,36),pt(-60,37)]
   b+=path('M'+'L'.join(f'{a} {z}' for a,z in route),stroke=RUST,sw=17)
   for j,(xx,yy) in enumerate(route[:-1]):
    a,z=route[j+1];b+=arrow(xx,yy,a,z,RUST,5)
   a,z=route[1];c,d=route[3];b+=group(f'<circle cx="{a}" cy="{z}" r="{36 if p else 50}" fill="{GOLD}"/>','current-parcel');anim('current-parcel',{'x':0,'y':0},{'x':c-a,'y':d-z},reason='Track a schematic water parcel north and northeast along the current; not a measured trajectory')
  return points
 def dial(zero=False):
  nonlocal b
  radius=215 if p else 245;cy=mid
  b+=f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{DEEP}" stroke="{FOAM}" stroke-width="5"/>'
  for j in range(24):
   a=j*math.pi/12;b+=line(cx+math.sin(a)*(radius-13),cy-math.cos(a)*(radius-13),cx+math.sin(a)*radius,cy-math.cos(a)*radius,FOAM,2)
  b+=arrow(cx,cy,cx,cy-radius+40,MINT,7)+label(cx-115,cy-radius-35,('Bắc thật','True north'),30,MINT,width=270)
  # A visible compass needle pivots at its actual tail. An arbitrary example
  # angle is disclosed linearly, never jittered to imply geomagnetic trouble.
  needle=rect(-radius,-radius,radius*2,radius*2,'none')+path(f'M0 {-radius+36}L55 0L0 0L-55 0Z',GOLD,GOLD,3)
  # Four field vectors give the needle a visible physical cause. A symmetric
  # unpainted extent fixes the rotation at the compass center, not its tip.
  for xx,yy in ((-100,-10),(100,-10),(-85,130),(85,130)):
   needle+=arrow(xx,yy,xx,yy-95,GOLD,5)
  b+=f'<g transform="translate({cx} {cy})">'+group(needle,'magnetic')+'</g>';anim('magnetic',{'rotation':55 if zero else 0},{'rotation':0 if zero else 55},0,1,'Compare illustrative local field directions, ending at zero declination; no Bermuda field measurement or random needle spin' if zero else 'Disclose the angular separation of the local field from true north; this arbitrary example is not a Bermuda measurement')
  b+=label(cx+105,cy+radius+60,('Bắc từ','Magnetic north'),30,GOLD,width=320)
 def components():
  nonlocal b
  # Exact plotted sum: sin components and a 2*sin resultant, arbitrary model units.
  ys=[top+95,top+295,top+500] if p else [top+80,top+275,top+475]
  for j,y in enumerate(ys):
   amp=32 if j<2 else 64
   d='M'+'L'.join(f'{x0+span*k/100:.2f} {y-amp*math.cos(k/100*math.pi*4):.2f}' for k in range(101))
   b+=line(x0,y,x1,y,'#497486',2)+group(path(d,stroke=[GOLD,MINT,WHITE][j],sw=6),f'component-{j}')
   anim(f'component-{j}',{'x':-12},{'x':12},reason='Propagate all three equal-phase wave curves together; the third is the exact sum of the two illustrated components')
   b+=label(cx,y+88,[('Sóng A','Wave A'),('Sóng B','Wave B'),('A + B','A + B')][j],30,[GOLD,MINT,WHITE][j])
 def ledger(missing=False):
  nonlocal b
  items=[('Vị trí','Position'),('Thời điểm','Time'),('Thời tiết','Weather'),('Tình trạng tàu','Vessel condition')]
  h=(bot-top-45)/4
  for j,t in enumerate(items):
   yy=top+j*(h+12);paper=rect(x0,yy,span,h,'#dfe8df',12,'#527486',2)+label(x0+span*(.38 if p else .30),yy+h*.6,t,30,width=span*.56)
   if j==3:
    paper+=label(x0+span*.82,yy+h*.6,'?',50,RUST,width=span*.25)
   else:
    paper+=line(x0+span*.66,yy+h*.40,x0+span*.91,yy+h*.40,'#719093',5)+line(x0+span*.66,yy+h*.65,x0+span*.85,yy+h*.65,'#719093',5)
   b+=group(paper,f'record-{j}')
   if missing and j==3:anim(f'record-{j}',{'x':-70},{'x':75},0,1,'Pull out the unresolved record without filling its question mark or inventing case facts')
   else:anim(f'record-{j}',{'x':-90},{'x':0},j*.12,.55+j*.12,'Assemble the physical record categories; placeholder rules are not recorded observations or checked facts')

 family='ocean'
 if index in (0,1,2,8,26):
  family='geographic-map';chartmap(index in (0,1,26),index==2,index in (8,26))
  note(('Bản đồ sơ đồ · không dùng dẫn đường','Schematic map · not for navigation'))
 elif index==3:
  family='exposure';rows=[top+150,top+420]
  for j,y in enumerate(rows):
   b+=label(cx,y-70,('Tuyến A','Route A') if j==0 else ('Tuyến B','Route B'),34)
   b+=rect(x0,y,span,65,DEEP,8)+group(rect(x0,y,span*(.30 if j==0 else .88),65,GOLD,8),f'journeys-{j}')
   anim(f'journeys-{j}',{'scaleX':.05},{'scaleX':1},0,1,'Show different journey exposure while the same per-journey risk remains stated; no actual accident counts');motions[-1]['origin']='0% 50%'
  b+=label(cx,bot-5,('Cùng rủi ro mỗi chuyến','Same risk per journey'),32,MINT)
  note(('Ví dụ khái niệm · không phải số liệu','Conceptual example · not statistics'))
 elif index==4:
  family='evidence-status';chartmap(False,True,False)
  b+=label(cx,top-(45 if p else 20),('Chưa thấy tần suất bí ẩn cao hơn','No evidence of more frequent mysteries'),34,WHITE,width=span-50)
  note(('Theo NOAA · không có nghĩa rủi ro bằng 0','NOAA · does not mean zero risk'))
 elif index in (5,6,7,13,23,27):
  family='seabed' if index==7 else 'weather' if index==6 else 'harbor' if index==27 else 'vessel-at-sea'
  ocean(index in (6,23),index==7)
  sx=cx-35;sy=mid+40;scale=.85 if p else 1.45
  b+=ship(sx,sy,scale);anim('vessel',{'x':-35,'rotation':-2},{'x':50,'rotation':2},reason='The intact illustrative vessel makes continuous headway through the water; no disappearance is depicted')
  if index in (5,13,23):
   tags=[('Gió','Wind'),('Dòng chảy','Current'),('Hướng đi','Course')]
   for j,t in enumerate(tags):
    xx=x0+span*(j+.5)/3;yy=bot-15
    b+=group(label(xx,yy,t,30,width=span/3-6,color=[RUST,MINT,GOLD][j]),f'pressure-{j}')
    anim(f'pressure-{j}',{'opacity':.15},{'opacity':1},j*.12,.65+j*.12,'Identify a distinct pressure without assigning it to a real incident')
  if index==27:
   hx=x1-65;hy=top+160;b+=path(f'M{hx-22} {hy+70}L{hx-12} {hy-10}L{hx+12} {hy-10}L{hx+22} {hy+70}Z',WHITE,NAVY,3)+rect(hx-18,hy-25,36,20,GOLD,3)
   beam=path(f'M{hx} {hy-15}L{x0} {hy-100}L{x0} {hy+40}Z',GOLD,'none')
   b+=group(beam,'harbor-beam');anim('harbor-beam',{'opacity':.08},{'opacity':.23},0,1,'A distant harbor light becomes visible as the intact vessel continues its voyage')
  note(('Hành trình minh họa · không tái dựng tai nạn','Illustrative voyage · not an accident reconstruction'))
 elif index==9:
  family='vector-model';ox=x0+span*.22;oy=bot-80;dx=span*.52;dy=-(bot-top)*.65
  b+=line(ox,oy,ox,top,'#345b70',2)+line(ox,oy,x1,oy,'#345b70',2)
  b+=group(arrow(ox,oy,ox,oy+dy,MINT,8),'through-water');anim('through-water',{'scaleY':.05},{'scaleY':1},0,.35,'Reveal through-water displacement first');motions[-1]['origin']='50% 100%'
  b+=group(arrow(ox,oy+dy,ox+dx,oy+dy,GOLD,8),'current-vector');anim('current-vector',{'scaleX':.05},{'scaleX':1},.35,.75,'Add the current displacement tip to tail');motions[-1]['origin']='0% 50%'
  b+=arrow(ox,oy,ox+dx,oy+dy,WHITE,7)+ship(ox,oy,1.0 if p else 1.4,'track-vessel',True);anim('track-vessel',{'x':0,'y':0},{'x':dx,'y':dy},0,1,'Move the model vessel along the resultant over-ground displacement, rather than along heading alone')
  b+=label(cx,top+30,('Xanh: so với nước','Green: through water'),30,MINT)+label(cx,bot-25,('Vàng: nước chảy ngang','Gold: sideways current'),30,GOLD)
  note(('Cộng véc-tơ · không phải dự báo hành trình','Vector addition · not a voyage prediction'))
 elif index==10:
  family='search-drift';ocean();xx=x0+80;yy=mid
  b+=line(xx-18,yy-18,xx+18,yy+18,RUST,5)+line(xx-18,yy+18,xx+18,yy-18,RUST,5)
  b+=label(cx,top+20,('Vị trí cuối được biết','Last known position'),30,RUST)
  markers=''.join(rect(xx+40+j*29,yy+40+(j%3)*35,15,15,GOLD,3) for j in range(8));b+=group(markers,'drift')
  anim('drift',{'x':0,'y':0},{'x':span*.42,'y':90},0,1,'Transport illustrative floating markers away from a fixed last-known point; not an actual debris field')
  note(('Mô hình trôi dạt · không phải hồ sơ tìm kiếm','Drift model · not a search record'))
 elif index in (11,12):
  family='bearing';dial(index==12)
  note(('Góc minh họa · không phải số đo tại Bermuda','Illustrative angle · not a Bermuda reading'))
 elif index in (14,15,16,17):
  family='laboratory' if index==17 else 'buoyancy-model';water=top+215 if p else top+170
  b+=rect(x0,top,span,bot-top,DEEP,18,FOAM,3)+rect(x0+5,water,span-10,bot-water-5,'url(#water)')
  b+=ship(cx,water-20,.8 if p else 1.25)
  if index in (14,16,17):
   radius=115 if p else 155;cy=bot-140
   gas_alpha='.45' if index==17 else '.23'
   b+=group(f'<ellipse cx="{cx}" cy="{cy}" rx="{radius}" ry="{radius*.60}" fill="#9cd9de" fill-opacity="{gas_alpha}" stroke="{FOAM}" stroke-width="4"/>','bubble')
   anim('bubble',{'y':30,'scale':.75},{'y':-(bot-water)*.51,'scale':1.08},0,1,'A conceptual large gas bubble rises beneath an intact floating model; no full-scale sinking prediction')
   anim('vessel',{'y':0},{'y':35 if index==17 else 12 if index==16 else -9},0 if index==17 else .3,1,'Show a qualitative model-body response from the start of the experiment schematic, not a documented Bermuda sinking')
  if index==15:
   b+=group(arrow(cx-100,water+150,cx-100,water-100,MINT,10),'support')+group(arrow(cx+100,water-150,cx+100,water+100,GOLD,10),'weight')
   anim('support',{'opacity':.2},{'opacity':1},0,1,'Read the upward displaced-water support while weight stays balanced')
   anim('weight',{'opacity':.2},{'opacity':1},0,1,'Read the equal downward weight; the vessel remains at the surface')
   anim('vessel',{'y':-15},{'y':30},0,1,'A qualitative loading demonstration increases immersion toward a supported equilibrium; not a calibrated dynamics simulation')
   displaced=rect(cx-(90 if p else 140),water,180 if p else 280,100,'#f1c676',4).replace('fill="#f1c676"','fill="#f1c676" fill-opacity=".35"')
   b+=group(displaced,'displaced-water');anim('displaced-water',{'scaleY':.10},{'scaleY':1},0,1,'Reveal the displaced fluid volume beneath the hull to connect support with the volume it replaces');motions[-1]['origin']='50% 100%'
   b+=label(cx,bot-40,('Cân bằng: lực đẩy = trọng lượng','At equilibrium: buoyancy = weight'),32,MINT)
  if index==17:
   b+=label(cx,top+65,'May & Monaghan · 2003',32,GOLD)+label(cx,bot-20,('Động cơ nghiên cứu: Biển Bắc','Research motivation: North Sea'),30,MINT)
   note(('Sơ đồ theo tóm tắt · không tái hiện thí nghiệm','Abstract-based schematic · not experiment footage'))
  else:note(('Mô hình vật lý đơn giản · không phải mô phỏng dòng','Simple physical model · not a flow simulation'))
 elif index==18:
  family='causal-evidence';items=[('Đúng nơi?','Right place?'),('Đúng lúc?','Right time?'),('Đủ quy mô?','Sufficient scale?')]
  for j,t in enumerate(items):
   yy=top+j*205;paper=rect(x0,yy,span,145,'#dfe8df',12,'#648398',2)+label(cx,yy+85,t,36,RUST)
   b+=group(paper,'condition-'+str(j));anim('condition-'+str(j),{'y':60,'opacity':.15},{'y':0,'opacity':1},j*.16,.6+j*.16,'Bring in a required evidence question as a whole record; never fabricate a positive observation')
  note(('Khả năng vật lý ≠ nguyên nhân đã xác nhận','Physical possibility ≠ confirmed cause'))
 elif index in (19,20,21,22):
  family='wave-components' if index==20 else 'wave-current' if index==21 else 'extreme-wave'
  if index==20:components()
  else:
   ocean();y=mid+20;amplitude=145 if p else 170
   d=f'M{x0-100} {bot+20}V{y}';n=130
   for k in range(n+1):
    xx=x0-100+(span+200)*k/n;z=y-amplitude*math.exp(-((k/n-.57)/.12)**2)+24*math.sin(k/n*math.pi*6);d+=f'L{xx:.2f} {z:.2f}'
   d+=f'L{x1+100} {bot+20}Z';b+=group(path(d,SEA,FOAM,5),'wave-front');anim('wave-front',{'x':-50},{'x':60},0,1,'An illustrative large crest travels through the surrounding smaller sea, without implying observed dimensions')
   b+=ship(x0+span*.25,y-10,.60 if p else .9);anim('vessel',{'y':10,'rotation':-3},{'y':-15,'rotation':5},0,1,'The intact model vessel responds to a passing crest; no particular lost vessel is depicted')
   if index==21:
    b+=arrow(x1-35,bot-55,x0+35,bot-55,RUST,8)+label(cx,bot+10,('Dòng chảy ngược','Opposing current'),30,RUST)
  note(('Mô hình sóng · không phải quan trắc Bermuda','Wave model · not a Bermuda observation'))
 elif index in (24,25):
  family='investigation';ledger(index==25)
  note(('Các mục hồ sơ · không có dữ liệu vụ án giả','Evidence categories · no invented case data'))
 else:raise ValueError(index)
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{b}</svg>',motions,family

def make_plan(project,indices,gsap):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 (project/'resources').mkdir(exist_ok=True)
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs'];count=max(1,math.ceil(duration/11000))
  if local==0 and duration>3000:count=1+math.ceil((duration-2400)/8500)
  beat=[]
  for v in range(count):
   svg,motions,family=artwork(index,v,fmt,summary['language']);sid=f'bermuda-{index:02d}-{v}';rel=f'resources/{sid}.svg';(project/rel).write_text(svg)
   # A longer explanation continues from the prior state instead of replaying it.
   if count>1:
    for m in motions:
     start,end=m['start'],m['end'];a=max(start,v/count);z=min(end,(v+1)/count)
     def state(f):return {k:m['from'][k]+(m['to'][k]-m['from'][k])*f for k in m['from']}
     if z>a:
      before=(a-start)/(end-start);after=(z-start)/(end-start);m.update(start=(a-v/count)*count,end=(z-v/count)*count,**{'from':state(before),'to':state(after)})
     elif (v+1)/count<=start:m.update(start=0,end=1,to=m['from'].copy())
     else:m.update(start=0,end=1,**{'from':m['to'].copy()})
   shot={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 and v==count-1 else 'b-roll' if index in (7,10,17,24) else 'action','subject':HEAD[index][1],'action':PURPOSE[index],'motivation':PURPOSE[index],'new_information':PURPOSE[index],'visual_family':family,'weight':1,'set':family,'light':'night','emotion':'curious','pose':'point','framing':'insert','palette':'maritime','svg_asset':rel,'provenance':'Original native SVG maritime illustrations authored for this commissioned explainer. No competitor assets, recorded AIS, incident photographs or calibrated scientific simulation. Scientific claims bound to the source ledger.','lighting':{'source':'ambient','side':'left','color':'#e9f6ff','intensity':.02,'reason':'Restrained marine ambient light preserves the vector and evidence colors; storm and harbor light are drawn in the authored scene.'},'camera':{'view':'front','axis':'neutral','reason':'Native orthographic map, cross-section or maritime model. Portrait is laid out independently; no cropping from the landscape export.'},'acting':{'intent':PURPOSE[index],'eyeline':'Track the named physical object, vector direction or missing evidence field','continuity':'Gold vessel and magnetic bearing; mint support and true north; rust hazards and unresolved evidence. No model is an accident reconstruction.','object_action':PURPOSE[index]},'motion':motions,'transition':'dissolve' if index==27 and v==0 else 'cut','transition_reason':'Return from explanation to an intact vessel and a harbor light' if index==27 else 'Disclose the next causal mechanism or evidence limit without claiming a historical incident.'}
   if shot['transition']!='cut':shot['transition_ms']=300
   if duration/count>7000:shot['hold_reason']='A continuous physical demonstration or evidence comparison completes without restarting merely to create a cut; inspect its actual intermediate states.'
   beat.append(shot)
  if local==0 and duration>3000:
   beat[0]['weight']=2400
   for shot in beat[1:]:shot['weight']=(duration-2400)/(len(beat)-1)
  shots.append(beat)
 families={s['set'] for beat in shots for s in beat}
 claims=[{'id':cid,'text':text,'source':summary['sources'][src]} for cid,i,src,text in CLAIMS if i in indices]
 direction={'version':1,'sets':{f:{'kind':'custom','identity':f+' original marine explanation','continuity':'Same gold illustrative vessel and fixed scientific color meanings; sketches never substitute for accident records.','layers':['Dark marine field and horizon or geographic grid','Authored physical object, coastline, wave component or evidence ledger','Readable native annotations, vector/evidence highlights; bottom narration captions separately']} for f in families},'palettes':{'maritime':{'wall':NAVY,'floor':DEEP,'sky':'#31576b','trim':GOLD,'meaning':'Mint is a reference/support quantity; gold is vessel/observed bearing; rust is a pressure or missing evidence. Colors retain meaning across native editions.'}},'claims':claims,'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'A frightening map outline does not establish an exceptional accident rate or a cause.','mechanism':'Exposure, weather, shoals, current-vector addition, local magnetic declination, conditional bubble experiments and wave mechanisms are evaluated separately.','payoff':summary['retention']['resolution'],'limits':'Owner-commissioned, not market-trend evidence. No actual AIS, accident statistics, reconstructed disappearance, measured Bermuda declination, full CFD or universal cause. Bubble study checked via publisher-deposited abstract only.','beats':[{'purpose':PURPOSE[i],'visual_evidence':HEAD[i][1]+' shown by the original maritime model, with its limitations stated','cause_from':[] if local==0 else [local-1],'claim_ids':[cid for cid,idx,src,t in CLAIMS if idx==i]} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':GOLD,'listener_color':MINT},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));compose(project/'summary.json',project,project/'input-plan.json',gsap)
 print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),'shots',flush=True)

def build(root,gsap):
 from assemble_editions import assemble
 from retention import finish_narration
 from batch import check_excerpt
 from direction import digest
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project'
  # Source-link corrections never require another synthesis.
  authored=json.loads((ROOT/f'scripts/trending/examples/bermuda/summary-{lang}.json').read_text());prepared=json.loads((master/'summary.json').read_text());assert authored['beats']==prepared['beats'];prepared['sources']=authored['sources'];(master/'summary.json').write_text(json.dumps(prepared,ensure_ascii=False,indent=2)+'\n')
  make_plan(master,list(range(28)),gsap)
  initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(((0,14),(14,28)),1):
   cut=f'shorts/part-{part:02d}';short=root/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/bermuda/short-{part}-{lang}.json').read_text())
   assemble([(master,i) for i in range(a,b)],summary,short)
   timing=finish_narration(short,json.loads((short/'timeline.json').read_text()),summary['retention']['tail_ms']);(short/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2));shutil.copyfile(master/'voice.json',short/'voice.json')
   check_excerpt(master,short,{'start_beat':a,'end_beat':b});make_plan(short,list(range(a,b)),gsap);initial.append({'language':lang,'edition':cut,'narration_sha256':digest(short/'voiceover.wav')})
 target=root/'production-plan.json'
 if target.exists():
  if json.loads(target.read_text())['editions']!=initial:raise ValueError('Narration changed from the initial production manifest')
 else:target.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT/'outputs/bermuda');p.add_argument('--gsap',type=Path);a=p.parse_args();build(a.root.resolve(),a.gsap)
