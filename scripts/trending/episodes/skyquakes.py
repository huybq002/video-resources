#!/usr/bin/env python3
"""Original sky/sea/ground investigation, with bespoke geometry for each causal step."""
import argparse,importlib.util,json,math,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import Stage,rect,circle,ellipse,path,poly,label,group,person
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('skyquakes_author',ROOT/'scripts/trending/examples/skyquakes/author.py');author=importlib.util.module_from_spec(spec);spec.loader.exec_module(author)
RANGES=author.RANGES
INK='#193c50';PAPER='#e2e9d8';GOLD='#efbf75';TEAL='#86d7d0';BLUE='#4b94bc';ORANGE='#e5a06b';RED='#d3746a'
SPACES=['night-neighborhood','window-interior','evidence-desk','coastal-path','pressure-bench','frequency-studio','air-column','night-land-section','inversion-rays','distant-harbor','source-isolation','changing-weather','supersonic-coast','shock-arrival','meteor-entry','camera-evidence','meteor-size','source-route','ocean-ground-horizon','wave-interaction','ocean-station','playback-studio','shallow-fault','surface-coupling','seismic-comparison','field-notebook','recorder-array','observation-desk','waveform-limits','historical-observations','source-landscape','dawn-neighborhood']
CHANGES=[
('An empty night sky hangs above a still neighborhood','A window and suspended lamp respond to an unseen pressure disturbance'),
('The window is still beside a household lamp','A trembling pane draws attention outward to an empty skyline'),
('A labelled observation sits in an incomplete field notebook','Separate unresolved source marks appear beside the observation'),
('An unseen source and listener lie on opposite shores','A travelling pulse connects the source with the listener along a separate route'),
('Air particles are evenly spaced beside a loudspeaker','Compression and rarefaction move through the air rather than transporting all particles'),
('A frequency ruler contains two distinct bands','An audible low tone and infrasonic band are explicitly separated'),
('An atmospheric column looks uniform','A temperature profile reveals vertically different sound-speed regions'),
('The ground remains warmer after daytime','The ground and surface air cool while warmer air remains above'),
('A sound path leaves a low source','The illustrated ray curves toward the ground through an inversion'),
('A harbor source is hidden beyond a ridge','A refracted route reaches a listener on the near shore'),
('An inversion route is drawn without a source','The route remains silent until a separate source is present'),
('One temperature profile supports a downward path','A changing profile lifts the path away from the receiver'),
('A fast aircraft overtakes successive pressure fronts','The fronts form a trailing shock cone above the coast'),
('The aircraft and wave are above the coast','The wave reaches the ground listener after the aircraft has advanced'),
('An intact meteoroid enters the upper atmosphere','The body fragments and a schematic pressure front expands'),
('A dated fireball observation is isolated','Camera geometry and a recorded shock arrival align as independent evidence'),
('A small shooting star and a major airburst are conflated','Their illustrative scales and the requirement for matching evidence separate'),
('A source and an atmospheric path could be merged','Both remain visible as separately testable parts of the investigation'),
('A coast lies between the air and underground strata','The view descends toward the ocean and ground as candidate sources'),
('Two offshore wave trains approach each other','Their interaction coincides with conceptual atmospheric pressure fluctuations'),
('An isolated ocean sensor is quiet','A receiver trace responds to atmospheric waves above the sea'),
('An original low-frequency trace occupies a long time axis','A compressed playback axis is shown separately from the original'),
('A shallow fault lies beneath a small town','A small slip produces ground motion and an illustrative local acoustic pulse'),
('Ground motion reaches the surface boundary','A coupled pressure disturbance propagates into the overlying air'),
('An acoustic trace alone appears to explain a quake','The separate seismic trace remains unconfirmed, exposing missing evidence'),
('A detached clip is missing its context','A field notebook restores a source file, clock and location marker'),
('Three separated recorders await a passing wave','The same pulse reaches them at different marked arrival times'),
('Weather, flight, meteor and seismic observations lie apart','A common event-time cursor aligns the relevant observations'),
('One attractive waveform fills the display','Different physical sources remain possible behind the same incomplete trace'),
('A historical boom report appears complete','Blank source and measurement fields remain visibly unresolved'),
('A landscape contains several distinct physical sources','Aircraft, atmosphere, ocean and shallow ground retain separate causal routes'),
('The night neighborhood has become quiet dawn','A saved recording and mapped sound path replace an unsupported final guess'),
]

def wave(xx,yy,ww,amp=45,cycles=3,col=TEAL,sw=6):
 pts=[(xx+ww*k/100,yy+amp*math.sin(k/100*cycles*math.tau)) for k in range(101)]
 return path('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in pts),stroke=col,sw=sw)
def speaker(x,y,s=1):
 b=rect(-60,-85,120,170,'#284853',16,'#aac5c3',5)+circle(0,20,42,'#152d3c')+circle(0,20,20,'#8baeb2')+circle(0,-51,15,'#abc2b5')
 return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def plane(x,y,s=1):
 b=poly([(-130,-15),(-15,-32),(15,-110),(55,-110),(40,-28),(160,0),(40,25),(55,95),(15,95),(-15,25),(-130,12),(-160,55),(-180,55),(-162,0),(-180,-55),(-160,-55)],'#d5ddd0')
 return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def mic(x,y,s=1):
 b=path('M0 0V-180M0 -55L-65 0M0 -55L65 0',stroke='#3d5962',sw=14)+rect(-30,-225,60,70,'#d7e2d3',16,'#3b6975',5)
 return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def trace_card(x,y,w,h,title,offset=0):
 return rect(x,y,w,h,'#183c50',12,'#6b9da8',4)+label(x+w/2,y+43,title,29,'#e4ead6',width=w*.88)+wave(x+25,y+h*.64,w-50,h*.14,4,TEAL)

class SkyStage(Stage):
 def scenery(self,space):
  w,h,p=self.w,self.h,self.p;ground=h*(.76 if p else .82)
  night=space in ('night-neighborhood','window-interior','night-land-section','historical-observations')
  sky='#102735' if night else '#527e96' if 'meteor' not in space else '#142538'
  self.bg=rect(0,0,w,h,sky)
  if night or 'meteor' in space:
   for k in range(25):self.bg+=circle(w*((k*.177+.12)%1),h*(.07+(k*.133)% .38),2+k%2,'#b9d3cd')
  if space in ('night-neighborhood','dawn-neighborhood'):
   dawn=space.startswith('dawn');self.bg=rect(0,0,w,h,'#93b5b2' if dawn else '#102735')+circle(w*.79,h*.20,75,'#efce98' if dawn else '#b4c8c2')
   self.bg+=poly([(0,h*.62),(w*.22,h*.54),(w*.44,h*.64),(w*.68,h*.51),(w,h*.61),(w,h),(0,h)],'#467b83' if dawn else '#1c4352')
   for k in range(5):
    xx=w*(k*.22-.04);yy=h*(.56+(k%2)*.08);self.bg+=rect(xx,yy,w*.19,h*.28,'#687d75' if dawn else '#294d59')+poly([(xx-w*.02,yy),(xx+w*.10,yy-h*.10),(xx+w*.21,yy)],'#475a54' if dawn else '#203943')
    for j in (0,1):self.bg+=rect(xx+w*(.035+j*.08),yy+h*.07,w*.045,h*.065,'#e7bd75' if not dawn else '#b6c8bc',5)
   self.bg+=rect(0,ground,w,h-ground,'#6a8c87' if dawn else '#263e48')
   self.fg=poly([(0,h),(0,h*.89),(w*.15,h*.82),(w*.33,h*.9),(w*.66,h*.88),(w,h*.92),(w,h)],'#375b60' if dawn else '#132d3a')+path(f'M0 {h*.90}H{w}',stroke='#72928c',sw=6)
  elif space=='window-interior':
   self.bg+=rect(0,0,w*.12,h,'#695a53')+rect(w*.83,0,w*.17,h,'#574d4a')+rect(w*.12,h*.20,w*.71,h*.52,'#243b4c',12,'#8b8b75',18)
   self.bg+=path(f'M{w*.48} {h*.2}V{h*.72}M{w*.12} {h*.47}H{w*.83}',stroke='#918d7a',sw=22)
   self.fg=rect(w*.08,h*.73,w*.80,45,'#baa27c',6)+poly([(0,0),(w*.17,h*.12),(w*.18,h*.77),(0,h*.85)],'#4a6265')+rect(0,h*.88,w,h*.12,'#302e35')
  elif space in ('air-column','night-land-section','inversion-rays','changing-weather','source-isolation'):
   for k in range(5):self.bg+=rect(0,h*(.2+k*.105),w,h*.106,['#c28c72','#a79a87','#7aa4a8','#6996a8','#568796'][k])
   self.bg+=poly([(0,ground),(w*.20,ground-40),(w*.48,ground+20),(w*.75,ground-60),(w,ground),(w,h),(0,h)],'#456c62')
   self.fg=rect(0,h*.91,w,h*.09,'#2a524e')+path(f'M0 {ground}H{w}',stroke='#bdc4a2',sw=9)
  elif space in ('coastal-path','distant-harbor','supersonic-coast','shock-arrival','source-route','source-landscape'):
   self.bg+=circle(w*.83,h*.18,60,'#e8c99a')+poly([(0,h*.64),(w*.28,h*.46),(w*.48,h*.64),(w*.68,h*.53),(w,h*.62),(w,h),(0,h)],'#527575')+rect(0,h*.67,w,h*.22,'#2e657c')
   for k in range(6):self.bg+=path(f'M{w*(.04+k*.18)} {h*(.71+(k%2)*.06)}h{w*.10}',stroke='#72a3a9',sw=6)
   # Portrait action uses the middle of a much taller frame. Its banks must
   # reach the authored source/listener feet, rather than leave them over water.
   self.bg+=poly([(0,h*(.66 if p else .76)),(w*(.24 if p else .22),h*(.60 if p else .71)),(w*(.38 if p else .32),h),(0,h)],'#738c76')+poly([(w,h*(.62 if p else .71)),(w*(.63 if p else .73),h*(.67 if p else .76)),(w*(.54 if p else .62),h),(w,h)],'#6a806b')
   self.fg=poly([(0,h),(0,h*.90),(w*.18,h*.84),(w*.30,h),(w*.70,h),(w*.89,h*.86),(w,h*.91),(w,h)],'#294e56')
  elif space in ('ocean-ground-horizon','wave-interaction','ocean-station'):
   self.bg+=poly([(0,h*.3),(w*.18,h*.27),(w*.36,h*.32),(w*.7,h*.25),(w,h*.30),(w,h*.36),(0,h*.36)],'#abc6be')+rect(0,h*.60,w,h*.40,'#245d77')
   for k in range(6):self.bg+=wave(-50,h*(.64+k*.05),w+100,10+k*3,3,'#438697',5)
   self.fg=poly([(0,h),(0,h*.91),(w*.25,h*.89),(w*.55,h*.95),(w,h*.90),(w,h)],'#153e55')
  elif space in ('shallow-fault','surface-coupling','seismic-comparison'):
   self.bg+=rect(0,h*.59,w,h*.41,'#ad9a7e')
   for k in range(4):self.bg+=poly([(0,h*(.64+k*.09)),(w*.43,h*(.66+k*.08)),(w*.52,h*(.63+k*.09)),(w,h*(.65+k*.085)),(w,h*(.73+k*.085)),(0,h*(.73+k*.09))],['#b9aa86','#8e8571','#6d796b','#51655f'][k])
   self.bg+=path(f'M{w*.53} {h*.94}L{w*.39} {h*.64}',stroke='#354c4d',sw=12)
   for k in range(3):self.bg+=rect(w*(.12+k*.3),h*.49,w*.13,h*.10,'#d1d2b6',4)+poly([(w*(.1+k*.3),h*.49),(w*(.185+k*.3),h*.43),(w*(.27+k*.3),h*.49)],'#5b6c6e')
   self.fg=rect(0,h*.94,w,h*.06,'#314e4e')
  elif space in ('meteor-entry','meteor-size'):
   self.bg+=ellipse(w*.43,h*1.24,w*.98,h*.64,'#386c85')+ellipse(w*.43,h*1.26,w*.98,h*.64,'#224e66')
   self.fg=path(f'M0 {h*.82}Q{w*.45} {h*.54} {w} {h*.85}',stroke='#77b9c1',sw=22)+path(f'M0 {h*.86}Q{w*.45} {h*.58} {w} {h*.89}',stroke='#4c8d9f',sw=12)
  elif space in ('recorder-array','field-notebook'):
   field_ground=h*.73 if space=='recorder-array' and not p else ground
   self.bg+=circle(w*.77,h*.22,65,'#d9cfab')+poly([(0,h*.62),(w*.35,h*.46),(w*.58,h*.64),(w*.87,h*.49),(w,h*.57),(w,h),(0,h)],'#658b84')+rect(0,field_ground,w,h-field_ground,'#789478')
   self.fg=poly([(0,h),(0,h*.91),(w*.32,h*.85),(w*.62,h*.95),(w,h*.88),(w,h)],'#385f59')+path(f'M0 {h*.92}H{w}',stroke='#a5baa0',sw=8)
  else:
   # Different working spaces carry different physical architecture, not renamed labels.
   self.bg=rect(0,0,w,h,'#263f50')+poly([(0,h*.14),(w*.88,h*.21),(w,h*.77),(0,h*.83)],'#36586a')
   for k in range(5):self.bg+=path(f'M0 {h*(.26+k*.11)}L{w} {h*(.31+k*.09)}',stroke='#456c7a',sw=3)
   self.fg=poly([(0,h),(0,h*.87),(w*.17,h*.81),(w*.88,h*.81),(w,h*.89),(w,h)],'#182f40')+path(f'M0 {h*.88}H{w}',stroke='#728d96',sw=9)
   if space=='pressure-bench':
    for k in range(8):self.bg+=poly([(w*.03,h*(.2+k*.07)),(w*.15,h*(.23+k*.07)),(w*.03,h*(.27+k*.07))],'#577b85')
    self.bg+=rect(w*.78,h*.2,w*.18,h*.53,'#18384d',12)
    for k in range(5):self.bg+=circle(w*.87,h*(.28+k*.08),18,'#91ac9e')
   elif space=='frequency-studio':
    for k in range(5):self.bg+=rect(w*(.04+k*.22),h*.14,w*.08,h*.62,'#1b3448',10)+path(f'M{w*(.08+k*.22)} {h*.20}v{h*.43}',stroke='#547c87',sw=7)
   elif space=='evidence-desk':
    self.bg+=poly([(w*.08,h*.14),(w*.91,h*.26),(w*.84,h*.85),(w*.03,h*.74)],'#4f6e75')+path(f'M{w*.15} {h*.15}L{w*.10} {h*.73}',stroke='#b5b79f',sw=20)
    for k in range(5):self.bg+=circle(w*.12,h*(.27+k*.09),12,'#d2c8a9')
   elif space=='camera-evidence':
    for k in range(2):self.bg+=rect(w*(.03+k*.52),h*.23,w*.42,h*.36,'#172e43',14,'#6c8993',8)+poly([(w*(.05+k*.52),h*.25),(w*(.43+k*.52),h*.25),(w*(.05+k*.52),h*.55)],'#294e63')
   elif space=='playback-studio':
    for k in range(2):
     self.bg+=circle(w*(.2+k*.58),h*.22,w*.10,'#456874')+circle(w*(.2+k*.58),h*.22,w*.035,'#1c3d50')
    self.bg+=path(f'M{w*.2} {h*.26}L{w*.35} {h*.74}H{w*.68}L{w*.78} {h*.26}',stroke='#a9b6a6',sw=12)
   elif space=='observation-desk':
    self.bg+=rect(w*.05,h*.15,w*.17,h*.56,'#8b9e96',8)
    for k in range(6):self.bg+=rect(w*.065,h*(.18+k*.08),w*.14,h*.055,'#c9ceb5',4)
    self.bg+=path(f'M{w*.85} {h*.78}V{h*.31}L{w*.74} {h*.23}',stroke='#a8b6a3',sw=15)+ellipse(w*.73,h*.24,65,28,GOLD)
   elif space=='waveform-limits':
    self.bg+=rect(w*.04,h*.17,w*.90,h*.59,'#426476',25,'#8ca8ab',7)
    for k in range(6):self.bg+=circle(w*(.15+k*.14),h*.73,13,'#b8c6ac')
   elif space=='historical-observations':
    self.bg+=rect(w*.08,h*.13,w*.84,h*.69,'#635d55',12)+rect(w*.12,h*.16,w*.76,h*.62,'#b1b29a',8)
    for k in range(4):self.bg+=path(f'M{w*.08} {h*(.22+k*.14)}h{w*.09}',stroke='#d0bb8d',sw=17)

def drawing(i,fmt,lang,variant=0):
 s=SkyStage(fmt,SPACES[i],author.HEAD[i][lang=='en'],lang);w,h,p,x,y=s.w,s.h,s.p,s.x,s.y;en=lang=='en';uw=w*(.65 if p else .79);left=x-uw/2;right=x+uw/2
 def tx(xx,yy,t,size=31,c=PAPER,width=None):return label(xx,yy,t[int(en)] if isinstance(t,tuple) else t,size,c,width=width or uw*.90)
 def g(b,n):s.action+=group(b,n)
 def mv(n,a,b,start=0,end=1,why=None,origin='50% 50%',pivot=None):s.move(n,a,b,start,end,why,origin,pivot=pivot)
 def ring(xx,yy,n,r=70,col=TEAL,end=.95):
  g(circle(xx,yy,r,'none')+f'<circle cx="{xx}" cy="{yy}" r="{r}" fill="none" stroke="{col}" stroke-width="8"/>',n);mv(n,{'scale':.12,'opacity':.95},{'scale':2.3,'opacity':.08},end=end)
 def ray(name,down=True,col=GOLD):
  yy=y+170;d=f'M{left+35} {yy}Q{x} {y-420} {right-25} {yy if down else y-350}';s.action+=path(d,stroke=col,sw=12)
  # The moving marker follows a native quadratic curve, expressed as authored keys.
  for k in range(4):
   a=k/4;b=(k+1)/4
   def pos(t):return ((1-t)**2*(left+35)+2*(1-t)*t*x+t*t*(right-25),(1-t)**2*yy+2*(1-t)*t*(y-420)+t*t*(yy if down else y-350))
   ax,ay=pos(a);bx,by=pos(b);n=name+str(k);g(circle(ax,ay,15,col),n);mv(n,{'x':0,'y':0,'opacity':0},{'x':bx-ax,'y':by-ay,'opacity':1},start=a,end=b)
 def axis():s.action+=path(f'M{left} {y+200}H{right}M{left} {y+200}V{y-220}',stroke='#b2c9c2',sw=5)
 def finish():
  if s.overlay:
   import re
   ys=[float(v) for v in re.findall(r'<text[^>]*\by="([\d.-]+)"',s.overlay)];base=490 if p else 250
   if ys:
    note=s.overlay.replace(INK,PAPER);rows=len(ys);s.overlay=rect(left-15,base-40,uw+30,max(65,rows*40+20),'#18384b',10)+f'<g transform="translate(0 {base-min(ys)})">{note}</g>'
  return s
 if variant:
  # New close inserts continue the opening question; do not replay the hook action.
  if i==0:
   s.bg=rect(0,0,w,h,'#122e40')+poly([(0,h*.78),(w*.2,h*.67),(w*.4,h*.80),(w*.70,h*.69),(w,h*.77),(w,h),(0,h)],'#264b5a')
   s.fg=rect(0,h*.91,w,h*.09,'#102a3b')+path(f'M0 {h*.91}H{w}',stroke='#829e9b',sw=9)
   g(wave(left,y,uw,65,2,GOLD),'unlocated-pressure');mv('unlocated-pressure',{'x':-35,'opacity':.25},{'x':35,'opacity':1},end=.95)
   s.action+=tx(x,y+200,('Không thấy nguồn phát','The source is out of sight'),34)
  elif i==18:
   s.bg=rect(0,0,w,h,'#325c75')+rect(0,h*.58,w,h*.42,'#1f4f6b')
   s.fg=poly([(0,h),(0,h*.88),(w*.20,h*.85),(w*.6,h*.95),(w,h*.86),(w,h)],'#697562')
   s.action+=wave(left,y-100,uw,60,3,TEAL,12)
   ring(x,y-200,'surface-to-air',90,GOLD)
   s.action+=tx(x,y+15,('Sóng trong nước, đất và không khí','Waves in water, ground and air'),34)
  else:raise ValueError('Author a new first-beat insert for this source')
  return finish()
 if i==0:
  wx=w*.52;wy=h*.67;s.action+=rect(wx-90,wy-100,180,160,'#f1cc8b',7,'#122c3b',15)
  g(path(f'M{wx} {wy-90}V{wy+52}M{wx-75} {wy-20}H{wx+75}',stroke='#405565',sw=12),'rattling-pane');mv('rattling-pane',{'x':-4},{'x':4},end=.78)
  ring(wx,wy,'unseen-arrival',60,GOLD);s.overlay+=tx(x,1200 if p else 870,('Âm minh họa tự tạo','Original illustrative sound'),28,GOLD)
 elif i==1:
  g(rect(w*.27,h*.29,w*.38,h*.32,'#31495a',5,'#97a797',10)+path(f'M{w*.46} {h*.29}V{h*.61}',stroke='#8aa49b',sw=12),'window-vibration');mv('window-vibration',{'x':-3},{'x':3},end=.76)
  s.action+=person(w*.65,h*.88,.95,color='#739c9a',woman=True,expression='concerned')
  s.action+=path(f'M{w*.08} {h*.49}H{w*.18}',stroke='#8d9a8b',sw=13)
  g(path(f'M{w*.18} {h*.49}V{h*.64}',stroke='#d2b98e',sw=12)+ellipse(w*.18,h*.64,45,30,GOLD),'hanging-lamp');mv('hanging-lamp',{'rotation':-3},{'rotation':3},end=.94,pivot=[w*.18,h*.49],why='The suspended lamp sways around its fixed visible wall bracket, never around its center.')
 elif i==2:
  s.action+=rect(left,y-270,uw,490,PAPER,12)+tx(x,y-200,('Skyquake: tiếng nổ chưa rõ nguồn','Skyquake: an unexplained boom'),34,INK)
  for k in range(3):
   xx=left+uw*(.18+.32*k);g(circle(xx,y+30,65,'#789ca0')+tx(xx,y+50,'?',54,INK,width=130),'unknown-source'+str(k));mv('unknown-source'+str(k),{'opacity':0,'y':50},{'opacity':1,'y':0},start=k*.15,end=.6+k*.15)
 elif i==3:
  s.action+=speaker(left+80,y+150,.9)+person(right-60,y+255,.85,color='#739c9a',woman=True)
  ray('route');s.action+=tx(left+uw*.16,y+70,('Nguồn','Source'),30,width=uw*.3)+tx(x,y-160,('Đường truyền','Propagation'),30)
 elif i==4:
  s.action+=speaker(left+75,y,1.1)
  for k in range(8):
   xx=left+uw*.25+k*uw*.09;name='air-column'+str(k)
   g(''.join(circle(xx,y-135+row*95,15,PAPER) for row in range(3)),name)
   for a,b,v0,v1 in [(0,.15,0,-13),(.15,.45,-13,13),(.45,.75,13,-13),(.75,.85,-13,0)]:
    mv(name,{'x':v0},{'x':v1},start=a+k*.02,end=b+k*.02,why='Air particles move back and forth near their starting positions while the pressure disturbance travels across the diagram.')
  g(rect(left+uw*.24,y-195,uw*.14,340,'#6faab3',12),'compression-packet');mv('compression-packet',{'x':0,'opacity':.28},{'x':uw*.57,'opacity':.28},end=.95)
  s.overlay+=tx(x,y+255,('Các phần tử chỉ dao động quanh vị trí','Particles oscillate near their positions'),30)
 elif i==5:
  axis();s.action+=rect(left,y-200,uw*.28,350,'#3b717c',5)+rect(left+uw*.30,y-200,uw*.70,350,'#55786d',5)
  s.action+=tx(left+uw*.14,y-100,('Hạ âm','Infrasound'),30,width=uw*.27)+tx(left+uw*.65,y-100,('Vùng thường nghe được','Usual hearing range'),30,width=uw*.62)+tx(x,y+(50 if p else 130),('Tần số tăng →','Frequency increases →'),31)
  g(wave(left+uw*.35,y+40,uw*.38,45,2,GOLD),'audible-bass');mv('audible-bass',{'opacity':.12},{'opacity':1},end=.8)
 elif i==6:
  s.action+=path(f'M{left+80} {y+220}V{y-260}M{left+80} {y+220}H{right}',stroke=PAPER,sw=6)
  for k in range(5):g(rect(left+100,y+155-k*95,uw*.65,68,['#729eb0','#8db2b2','#a9b6a5','#c4ac8c','#db9f7d'][k],6),'air-layer'+str(k));mv('air-layer'+str(k),{'scaleX':.05},{'scaleX':1},start=k*.08,end=.6+k*.08,origin='0% 50%')
  s.overlay+=tx(x,y+290,('Nhiệt độ thay đổi theo độ cao','Temperature varies with height'),30)
 elif i==7:
  s.action+=circle(right-75,y-280,65,'#cfdbcd')+path(f'M{left} {y+225}H{right}',stroke='#b5bea0',sw=14)
  g(rect(left,y-50 if p else y+95,uw,120,'#76bfc2',10),'cooling-surface');mv('cooling-surface',{'opacity':0},{'opacity':.85},end=.9)
  s.action+=tx(x,y-140,('Không khí ấm bên trên','Warmer air above'),33,INK)+tx(x,y+(20 if p else 165),('Không khí lạnh sát đất','Colder air near the ground'),33,INK)
 elif i==8:
  ray('bent-wave');s.action+=speaker(left+40,y+170,.6)+rect(right-50,y+150,90,90,'#f1d098',8)
  s.action+=tx(x,y-235,('Ấm hơn → âm truyền nhanh hơn','Warmer air → faster sound'),30,INK)
 elif i==9:
  for k in range(3):s.action+=rect(left+k*70,y+15,65,120,'#a5a39a',3)+rect(left+10+k*70,y-65,22,80,'#7f9695',3)
  s.action+=path(f'M{left+30} {y-75}L{left+190} {y-165}V{y+50}',stroke='#a6b2a3',sw=10)
  ray('harbor-path');s.action+=person(right-30,y+310,.78,color='#739c9a',woman=True)
  s.overlay+=tx(x,y-220,('Nguồn xa, bị địa hình che khuất','A distant source hidden by terrain'),30)
 elif i==10:
  ray('silent-route',col='#a8bbba');g(speaker(left+60,y+170,.8),'separate-source');mv('separate-source',{'opacity':0},{'opacity':1},start=.45)
  s.overlay+=tx(x,y-180,('Cần có nguồn âm','A source is still required'),38,INK)
 elif i==11:
  s.action+=speaker(left+40,y+180,.7)+rect(right-50,y+180,80,90,PAPER,8)
  down=path(f'M{left+45} {y+160}Q{x} {y-420} {right} {y+160}',stroke=GOLD,sw=11);g(down,'old-path');mv('old-path',{'opacity':1},{'opacity':.08},end=.64)
  up=path(f'M{left+45} {y+160}Q{x} {y-70} {right} {y-350}',stroke=TEAL,sw=11);g(up,'changed-path');mv('changed-path',{'opacity':0},{'opacity':1},start=.2)
  g(path(f'M{left+120} {y-190}H{right-80}',stroke='#e4dfbd',sw=9),'wind-change');mv('wind-change',{'x':-80},{'x':50},start=.1)
 elif i==12:
  nose=left+uw*.48+136
  cone=path(f'M{nose} {y-100}L{left-20} {y+165}M{nose} {y-100}L{left-20} {y-350}',stroke=GOLD,sw=10)
  g(plane(left+uw*.48,y-100,.85)+cone,'fast-aircraft');mv('fast-aircraft',{'x':-uw*.18},{'x':uw*.23},end=.95)
  for k in range(4):g(path(f'M{left+uw*(.2+k*.12)} {y-240}Q{left+uw*(.05+k*.12)} {y-105} {left+uw*(.2+k*.12)} {y+40}',stroke=TEAL,sw=6),'pressure-front'+str(k));mv('pressure-front'+str(k),{'x':0},{'x':uw*.23},end=.95)
 elif i==13:
  listener_floor=y+(320 if p else 185)
  s.action+=poly([(x-100,listener_floor),(x+105,listener_floor-20),(w,listener_floor-80),(w,h),(x+20,h)],'#748b70')
  s.action+=person(x,listener_floor,.74,color='#739c9a',woman=True)
  g(plane(x,y-220,.72),'departing-aircraft');mv('departing-aircraft',{'x':0},{'x':uw*.40},end=.82)
  g(path(f'M{left+80} {listener_floor-400}L{x} {listener_floor-80}L{right-80} {listener_floor-400}',stroke=GOLD,sw=10),'arriving-shock');mv('arriving-shock',{'y':-150,'opacity':.2},{'y':80,'opacity':1},end=.82)
 elif i==14:
  g(path(f'M{left} {y-310}L{x} {y-100}',stroke='#d9a575',sw=36)+circle(x,y-100,45,GOLD),'entering-body');mv('entering-body',{'x':-90,'y':-100},{'x':40,'y':35},end=.46)
  for k in range(5):g(poly([(x,y-80),(x+24,y-62),(x+5,y-32)],ORANGE),'fragment'+str(k));mv('fragment'+str(k),{'x':0,'y':0,'opacity':0},{'x':(k-2)*65,'y':120+k*30,'opacity':1},start=.4)
  ring(x,y-50,'airburst-front',125,GOLD)
 elif i==15:
  s.action+=tx(x,y-280,'Chelyabinsk · 2013',42,GOLD)
  for k in range(2):
   xx=left+uw*(.24+.52*k);s.action+=rect(xx-85,y-130,170,115,'#6e9395',12)+circle(xx,y-73,35,'#172f43')+path(f'M{xx} {y-10}V{y+120}M{xx} {y+40}l-65 80M{xx} {y+40}l65 80',stroke='#8faeaa',sw=12)
  g(circle(x,y-170,45,GOLD),'recorded-flash');mv('recorded-flash',{'opacity':0,'scale':.1},{'opacity':1,'scale':1},end=.45)
  g(trace_card(left,y+(-30 if p else 55),uw,150,'Sóng xung kích' if not en else 'Shock-wave observation'),'recorded-wave');mv('recorded-wave',{'opacity':0},{'opacity':1},start=.4)
  s.overlay+=tx(x,1200 if p else 850,('Sơ đồ bằng chứng, không phải tư liệu gốc','Evidence schematic, not archival footage'),30,GOLD)
 elif i==16:
  g(circle(left+uw*.20,y-70,13,PAPER)+path(f'M{left} {y-150}L{left+uw*.20} {y-70}',stroke=PAPER,sw=5),'small-meteor');mv('small-meteor',{'x':-20,'y':-30},{'x':40,'y':30},end=.6)
  g(circle(left+uw*.75,y-40,70,ORANGE),'large-airburst');mv('large-airburst',{'scale':.1},{'scale':1},start=.28)
  s.action+=rect(left,y-265,uw*.40,95,'#17364a',8)+rect(left+uw*.53,y-265,uw*.45,95,'#17364a',8)+tx(left+uw*.20,y-220,('Vệt nhỏ','Small trail'),30,width=uw*.4)+tx(left+uw*.75,y-220,('Vụ nổ lớn','Major airburst'),30,width=uw*.4)
  s.overlay+=tx(x,y+280,('Không cùng quy mô · cần dấu vết khớp','Different scales · matching evidence required'),30)
 elif i==17:
  s.action+=speaker(left+65,y+105,.8)+mic(right-45,y+230,.7)
  ray('separate-test');g(circle(left+65,y+105,95,'none')+path(f'M{left} {y+245}H{left+150}',stroke=GOLD,sw=9),'source-test');mv('source-test',{'opacity':0},{'opacity':1},start=.2)
  s.overlay+=tx(x,y-220,('Xác minh nguồn và đường truyền','Verify both source and route'),33)
 elif i==18:
  s.action+=poly([(left,y+100),(x,y+50),(right,y+130),(right,y+340),(left,y+340)],'#7f8a77')+wave(left,y+70,uw,35,3,TEAL,12)
  g(path(f'M{x} {y+160}l-55 80m55-80l70 90',stroke=GOLD,sw=12),'hidden-depth');mv('hidden-depth',{'opacity':0},{'opacity':1},start=.25)
  s.overlay+=tx(x,y-140,('Hai vùng phát sinh, hai loại bằng chứng','Two source regions, different evidence'),32)
 elif i==19:
  for k,sign in enumerate((1,-1)):
   yy=y+(30 if k else -80);g(wave(left,yy,uw,55,3,TEAL if not k else GOLD,10),'opposing-wave'+str(k));mv('opposing-wave'+str(k),{'x':-40*sign},{'x':40*sign},end=.9)
  for k in range(3):ring(x,y-160,'ocean-pressure'+str(k),55+k*40,TEAL,end=.7+k*.1)
  s.overlay+=tx(x,y+270,('Tương tác sóng · hình minh họa','Wave interaction · schematic'),30)
 elif i==20:
  s.action+=mic(x,y+250,1.15)+rect(left,y-210,uw,150,'#153c51',12)
  g(wave(left+25,y-135,uw-50,35,2,TEAL),'ocean-receiver-trace');mv('ocean-receiver-trace',{'scaleY':.02},{'scaleY':1},end=.9)
  s.action+=path(f'M{x} {y-20}V{y-60}',stroke=GOLD,sw=6)
  s.overlay+=tx(x,y+330,('Máy ghi hạ âm · không phải tai người','Infrasound sensor · not a human ear'),30)
 elif i==21:
  for k in range(2):
   yy=y-240+k*270;s.action+=rect(left,yy,uw,220,'#183c50',12,'#6b9da8',4)+tx(x,yy+43,('Bản gốc' if k==0 else 'Phát nhanh') if not en else ('Original' if k==0 else 'Sped-up playback'),29)
   g(wave(left+35,yy+145,uw-70,35,1 if k==0 else 5,GOLD),'playback'+str(k));mv('playback'+str(k),{'opacity':.1},{'opacity':1},start=k*.25,end=.6+k*.25)
  s.overlay+=tx(x,y+345,('Trục thời gian khác nhau','Different time scales'),30,GOLD)
 elif i==22:
  g(poly([(w*.39,h*.64),(w*.53,h*.94),(w*.74,h*.94),(w*.74,h*.64)],'#8f8f77'),'slipping-block');mv('slipping-block',{'y':0},{'y':-24},end=.46)
  ring(w*.43,h*.68,'shallow-slip',55,GOLD);s.overlay+=tx(x,1200 if p else 850,('Spokane · sự kiện đã được nghiên cứu','Spokane · a studied event'),31)
 elif i==23:
  for k in range(7):
   xx=left+k*uw/6;yy=h*.59;g(rect(xx-20,yy,40,95,'#96b8aa',4),'surface-cell'+str(k));mv('surface-cell'+str(k),{'y':8},{'y':-14},start=k*.06,end=.6+k*.06)
  g(path(f'M{left} {h*.55}Q{x} {h*.38} {right} {h*.55}',stroke=GOLD,sw=11),'air-coupled-front');mv('air-coupled-front',{'y':0,'opacity':.15},{'y':-125,'opacity':1},start=.2)
  s.overlay+=tx(x,1200 if p else 850,('Trao đổi năng lượng qua bề mặt','Energy crosses the surface boundary'),31)
 elif i==24:
  s.action+=trace_card(left,y-245,uw,220,'Acoustic signal' if en else 'Tín hiệu âm thanh')+rect(left,y+35,uw,200,'#193d50',12)+tx(x,y+105,('Dữ liệu địa chấn: ?','Seismic evidence: ?'),34)
  g(path(f'M{left+40} {y+170}H{right-40}',stroke='#8ea7a4',sw=8),'unconfirmed-seismic');mv('unconfirmed-seismic',{'opacity':.15},{'opacity':1},end=.86)
 elif i==25:
  s.action+=rect(left,y-280,uw,550,PAPER,12)+path(f'M{x} {y-260}V{y+245}',stroke='#9cab9d',sw=6)
  for k,t in enumerate([('Bản gốc','Original file'),('Giờ ghi','Recording time'),('Vị trí','Location')]):
   yy=y-140+k*150;g(circle(left+70,yy,25,'#659a91')+tx(x+25,yy+12,t,32,INK,width=uw*.66),'restored-context'+str(k));mv('restored-context'+str(k),{'x':40,'opacity':0},{'x':0,'opacity':1},start=k*.15,end=.6+k*.15)
 elif i==26:
  sensor_floor=h*(.76 if p else .73)+(35 if p else 15)
  for k in range(3):
   xx=left+uw*(.12+.36*k);yy=sensor_floor+(k%2)*(30 if p else 15);s.action+=mic(xx,yy,.62)
   marker_y=yy-(300 if p else 160)
   leader=path(f'M{xx} {marker_y+34}V{yy-145}',stroke='#b7cbbb',sw=4) if p else ''
   g(leader+circle(xx,marker_y,34,GOLD)+tx(xx,marker_y+12,str(k+1),30,INK,width=100),'arrival'+str(k));mv('arrival'+str(k),{'opacity':0},{'opacity':1},start=.10+k*.25,end=.2+k*.25)
  g(path(f'M{left-25} {sensor_floor-300}V{sensor_floor+80}',stroke=TEAL,sw=10),'sweeping-front');mv('sweeping-front',{'x':0},{'x':uw+50},end=.94)
  s.overlay+=tx(x,y+320,('Cùng một sóng, tới khác thời điểm','One wave, different arrival times'),30)
 elif i==27:
  types=[('Khí quyển','Atmosphere'),('Chuyến bay','Flight'),('Thiên thạch','Meteor'),('Địa chấn','Seismic')]
  for k,t in enumerate(types):
   yy=y-300+k*140;s.action+=rect(left,yy,uw,120,'#163a4d',9)+tx(left+uw*.24,yy+45,t,29,width=uw*.43)+wave(left+uw*.48,yy+70,uw*.45,20,2+k%2,TEAL)
  g(path(f'M{x+uw*.20} {y-300}V{y+300}',stroke=GOLD,sw=10),'event-time-cursor');mv('event-time-cursor',{'x':-uw*.22},{'x':uw*.13},end=.95)
 elif i==28:
  s.action+=trace_card(left,y-280,uw,250,'Observed signal' if en else 'Tín hiệu quan sát')
  s.action+=speaker(left+uw*.15,y+170,.65)+plane(left+uw*.65,y+95,.46)
  g(path(f'M{x} {y-20}V{y+40}M{x} {y+40}L{left+uw*.15} {y+100}M{x} {y+40}L{left+uw*.65} {y+100}',stroke=GOLD,sw=7),'ambiguous-branches');mv('ambiguous-branches',{'opacity':0},{'opacity':1},start=.3)
  s.overlay+=tx(x,y+310,('Dạng sóng chưa định danh nguồn','A waveform does not identify the source'),30)
 elif i==29:
  s.action+=rect(left,y-290,uw,540,'#c9c5ac',12)+tx(x,y-200,('Hồ sơ tiếng nổ lịch sử','Historical boom report'),34,INK)
  for k,t in enumerate([('Nguồn phát: ?','Source: ?'),('Đo đồng thời: ?','Synchronized data: ?')]):
   yy=y-65+k*150;g(rect(left+35,yy-55,uw-70,105,'#aeb7a1',6)+tx(x,yy+10,t,31,INK),'missing-field'+str(k));mv('missing-field'+str(k),{'opacity':0},{'opacity':1},start=k*.25,end=.65+k*.25)
 elif i==30:
  s.action+=plane(x,y-240,.55)+speaker(left+80,y+110,.62)+wave(left+uw*.38,y+120,uw*.48,30,2,TEAL)
  for k in range(3):
   xx=left+uw*(.12+k*.35);col=[GOLD,TEAL,ORANGE][k]
   g(path(f'M{xx} {y-80}v100',stroke=col,sw=9),'distinct-route'+str(k));mv('distinct-route'+str(k),{'opacity':0},{'opacity':1},start=k*.16,end=.65+k*.16)
   g(circle(xx,y-80,17,PAPER),'route-arrival'+str(k));mv('route-arrival'+str(k),{'y':0},{'y':100},start=k*.16,end=.68+k*.16,why='Separate arrivals progress along distinct schematic routes; no single source is asserted for every report.')
  s.overlay+=tx(x,y+290,('Nhiều nguồn · điều tra từng sự kiện','Many sources · investigate each event'),32)
 elif i==31:
  observer_floor=h*.76+60 if p else y+235;receiver_floor=h*(.76 if p else .82)+40
  s.action+=person(left+uw*.16,observer_floor,.93,color='#739c9a',woman=True)+mic(right-70,receiver_floor,.8)
  g(rect(x-90,y-120,180,270,'#234a5a',20,'#a9c7bd',7)+wave(x-68,y+10,135,30,3,TEAL),'saved-recording');mv('saved-recording',{'opacity':0,'y':40},{'opacity':1,'y':0},end=.8)
  s.action+=path(f'M{x+100} {y-30}Q{x+150} {y-150} {right-70} {receiver_floor-150}',stroke=GOLD,sw=8)
 else:raise ValueError(i)
 return finish()

def make_plan(project,indices,gsap=None):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,index in enumerate(indices):
  cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
  cuts=[(0,1,0)] if local or duration<=3000 else [(0,2400/duration,0),(2400/duration,1,1)]
  authored=[]
  for ca,cb,variant in cuts:
   stage=drawing(index,fmt,summary['language'],variant);before,after=CHANGES[index];sid=f'skyquakes-{index:02d}-{variant}'
   graph=stage.write(project,sid,before,after,summary['beats'][local]['narration'])
   if index in (0,1,2,4,5,6,7,8,9,10,12,14,15,16,18,19,20,22,23,24,25,26,27,28,29,31):
    graph['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.49 if fmt=='youtube' else .47,'cy':.52,'zoom':1.10},'reason':'Move from the authored environment toward the newly changing object or causal boundary: '+after}
   if index in (3,11,17,21,30):
    # These comparisons had near-static wide pictures in the rejected encoded
    # export. Follow the causal relationship continuously, without replaying it.
    camera_from,camera_to,reason={
     3:({'cx':.5,'cy':.5,'zoom':1},{'cx':.52,'cy':.52,'zoom':1.13},'Follow the source-to-receiver relationship while the narrated questions separate.'),
     11:({'cx':.5,'cy':.5,'zoom':1},{'cx':.52,'cy':.47,'zoom':1.12},'Track the change from the old low return path toward the raised route.'),
     17:({'cx':.5,'cy':.5,'zoom':1},{'cx':.49,'cy':.52,'zoom':1.13},'Approach the separate source and propagation tests at the end of the first explanation.'),
     21:({'cx':.5,'cy':.5,'zoom':1},{'cx':.49,'cy':.53,'zoom':1.12},'Move from the original slow trace toward its separately labelled faster playback.'),
     30:({'cx':.5,'cy':.5,'zoom':1},{'cx':.49,'cy':.52,'zoom':1.13},'Approach the distinct source routes while the narrator rules out a universal cause.'),
    }[index]
    graph['camera_path']={'from':camera_from,'to':camera_to,'reason':reason}
   shot={'id':sid,'role':'hook' if local==0 and variant==0 else 'ending' if local==len(indices)-1 else 'b-roll' if index in (1,15,20,25,27,29) else 'action','subject':author.HEAD[index][1],'action':after,'motivation':summary['beats'][local]['narration'],'new_information':after,'visual_family':SPACES[index]+'-authored','weight':cb-ca,'set':SPACES[index],'light':'night' if index in (0,1,7,14,16,29) else 'day','emotion':'curious','pose':'rest','framing':'wide' if index in (0,3,7,9,12,13,18,26,30,31) else 'close-up' if index in (1,4,5,15,20,21,25) else 'insert','palette':'sky-science','scene_graph':graph,'motion':stage.motions,
    'lighting':{'source':'window' if index==1 else 'ambient','side':'left','color':'#eec791' if index in (0,1,7,29) else '#bde6df','intensity':.035,'reason':'Night windows, daytime sky and illuminated instrument surfaces establish the local light; conceptual cutaways are not physical measurements.'},
    'camera':{'view':'front','axis':'neutral','reason':'Maintain a readable native source, changing boundary and receiver; separate observations from causal models.'},
    'acting':{'intent':after,'eyeline':'Follow the pressure front, surface boundary or evidence marker relevant to this sentence.','continuity':'Original ordinary illustrative observer and geometry; no claimed real eyewitness, archival video, measured waveform or reconstructed event.','object_action':before+' → '+after},
    'transition':'dissolve' if index in (7,18,29,31) and local else 'cut','transition_ms':250,'transition_reason':'A time, scale or evidence change motivates the next view; a continuous object action is never replayed just to add cuts.'}
   if duration*(cb-ca)>7000:shot['hold_reason']='Continuous '+after.lower()+'; one evolving source-to-outcome explanation, without repeating a completed motion.'
   authored.append(shot)
  shots.append(authored)
 claims=[{'id':f'claim-{i}','text':author.TEXT[i][1],'source':summary['sources'][author.SOURCE_MAP[i]]} for i in indices]
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' original skyquakes geometry','continuity':'The ordinary observer, coast, air/ground boundaries and gold acoustic markers persist only where the explanation requires them.','layers':['Original environmental or scientific cross-section geometry','Changing narrated objects and pressure/evidence actions','Original foreground/support geometry and fixed readable heading']} for i in indices},'palettes':{'sky-science':{'wall':'#263f50','floor':'#789478','sky':'#527e96','trim':'#86d7d0','meaning':'Dark blue frames uncertainty, teal marks pressure/receivers, gold marks visible arrival or evidence; cold and warm atmosphere have explicit labels.'}},'claims':claims,
  'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'An overhead impression does not locate a source; an inversion changes propagation without creating sound.','mechanism':'Separate atmospheric refraction from supersonic shocks, meteoroid airbursts, ocean infrasound and seismoacoustic coupling.','payoff':summary['retention']['resolution'],'limits':'No single cause for all reports; no authentic skyquake field recording or data. Microbaroms are usually inaudible, schematic ray paths are not event-specific predictions, and some historical booms remain unidentified.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if local==0 else [local-1],'claim_ids':[f'claim-{i}']} for local,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':'#739c9a','listener_color':'#bb936c'},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
 (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,project/'input-plan.json',gsap);print('COMPOSED',project,timing['durationMs'],len(shots),flush=True)

def build(root,gsap=None):
 initial=[]
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';make_plan(master,list(range(len(author.TEXT))),gsap);initial.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(RANGES,1):
   cut=f'shorts/part-{part:02d}';p=root/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/skyquakes/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p)
   timing=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2)+'\n');shutil.copyfile(master/'voice.json',p/'voice.json')
   assert timing['durationMs']<=180000;check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)),gsap);initial.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 record=root/'production-plan.json'
 if record.exists():assert json.loads(record.read_text())['editions']==initial,'Picture-only revisions must preserve initial narration'
 else:record.write_text(json.dumps({'editions':initial},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT/'outputs/skyquakes');p.add_argument('--gsap',type=Path);a=p.parse_args();build(a.root,a.gsap)
