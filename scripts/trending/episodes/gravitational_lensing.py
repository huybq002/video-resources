#!/usr/bin/env python3
"""Original light-path, image-plane and inference direction; credited real observations."""
import sys,json,math,random,shutil,importlib.util,hashlib
from pathlib import Path
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from stagecraft import rect,circle,ellipse,path,label,group
from compose import compose
from direction import digest
from assemble_editions import assemble
from retention import finish_narration
from batch import check_excerpt
spec=importlib.util.spec_from_file_location('lens_author',ROOT/'scripts/trending/examples/gravitational-lensing/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
R=ROOT/'outputs/gravitational-lensing';BG='#10121e';INK='#fff5e7';MUT='#c6c4d4';SOURCE='#f691b3';MASS='#d7b878';RAY='#a7c4ff';MODEL='#bda5ee'
SPACES=['webb-arc-question','three-depth-planes','curved-light-path','mass-without-glass','two-light-routes','back-projected-directions','same-source-images','observed-einstein-ring','alignment-response','arc-mechanism-resolution','webb-detail-question','angular-area-magnification','distorted-detail','spectral-identification','time-delay-inference','constrained-mass','model-uncertainty','weak-lensing-statistics','image-and-diagram-limits','lensing-resolution']
CHANGES=[('The observed Webb field contains a thin orange arc','An explanatory pointer isolates the arc without deforming the data'),('The sky field hides its depths','Source, foreground cluster and observer are separated into depth planes'),('A straight no-lens reference is visible','Two deflected routes pass on opposite sides of foreground mass'),('Cluster members are visible','The extended inferred matter field is distinguished from a glass surface'),('One source emits light','Separate visible wavefronts travel through lens-plane waypoints to one observer'),('Bent paths reach the observer','Backward straight direction extensions reveal two apparent source directions'),('One source has a recognisable clump pattern','Two distorted images retain the same clump fingerprint'),('A near-complete observed ring surrounds a foreground galaxy','An alignment schematic relates this observation to the source-lens-observer condition'),('A centered circular model forms a ring','Offset source models give separated asymmetric images'),('The background source retains one physical position','Arrival paths connect it to arc-like apparent images'),('An actual Webb arc is located','Its resolved knots are inspected in a distinct source crop'),('An unlensed source occupies a small angular area','Lensed images distribute the same source structure over larger apparent area'),('Small source features are unresolved at the displayed scale','A warped model reveals separated source knots with unequal enlargement'),('Two example images resemble each other','Matching source-clump spectra build the evidence beyond mere resemblance'),('A single source variation begins','Two delayed image light curves receive the same variation at distinct times'),('Several image positions surround a lens','Model mass contours are constrained by the illustrative image geometry'),('A single inferred mass contour looks precise','Alternative model contours expose uncertainty rather than a direct dark-matter photo'),('Unlensed galaxy orientations vary','A small coherent shear and an ensemble average distinguish weak from dramatic strong lensing'),('A colour-composite observation and a model look similar','Their different provenance and unscaled diagram geometry are made explicit'),('A background source shines behind foreground matter','Multiple routes and image-plane arcs resolve the opening without physical copies')]

def model_file(beta=(.28,.07),no_lens=False):
 key=hashlib.sha256(str((beta,no_lens,'SIS-v2-brighter-crop')).encode()).hexdigest();p=R/'artwork'/f'{key}.png';p.parent.mkdir(exist_ok=True)
 if not p.exists():
  n=700;yy,xx=np.mgrid[-1.4:1.4:complex(n),-1.4:1.4:complex(n)];rr=np.maximum(np.hypot(xx,yy),1e-4);bx=xx if no_lens else xx-.85*xx/rr;by=yy if no_lens else yy-.85*yy/rr;u=bx-beta[0];v=by-beta[1];phi=.45;u,v=u*np.cos(phi)+v*np.sin(phi),-u*np.sin(phi)+v*np.cos(phi)
  I=.5*np.exp(-.5*((u/.14)**2+(v/.075)**2))
  for dx,dy,a in [(-.1,-.02,.85),(.025,.045,1),(.11,-.025,.75)]:I+=a*np.exp(-.5*(((u-dx)/.025)**2+((v-dy)/.018)**2))
  I=np.clip(I*2.5,0,1);im=np.zeros((n,n,4),np.uint8);im[:,:,:3]=np.array([246,145,179]);im[:,:,3]=(I*255).astype(np.uint8);Image.fromarray(im).save(p)
 return {'file':'assets/original/'+p.name,'sha256':digest(p),'source':'Project original: scripts/trending/episodes/gravitational_lensing.py; singular isothermal sphere thin-lens equation beta=theta-theta_E*theta/abs(theta); illustrative source, not a fitted cluster','creator':'Original commissioned gravitational-lensing artwork','license':'Original project artwork, owner use permitted','adaptation':'Original qualitative analytic lens-equation illustration; no external image pixels; no measured geometry or magnification'}

class Scene:
 def __init__(self,i,fmt,lang):
  self.i=i;self.p=fmt=='tiktok';self.en=lang=='en';self.w,self.h=(1080,1920) if self.p else (1920,1080);self.x=self.w*(.43 if self.p else .5);self.y=790 if self.p else 460;self.bg=rect(0,0,self.w,self.h,"#262938" if i==14 or (self.p and i not in (0,7,10,18)) else BG);self.action='';self.overlay='';self.motions=[];self.rasters=[]
  rng=random.Random(711)
  for k in range(65):self.bg+=circle(rng.uniform(0,self.w),rng.uniform(0,self.h),rng.uniform(.6,1.2),'#444451')
 def text(self,x,y,t,size=30,col=INK,width=None):return label(x,y,t[self.en] if isinstance(t,tuple) else t,max(28,size),col,width or (690 if self.p else 1450)).replace('<text ','<text style="text-shadow:0 2px 4px #000" ')
 def note(self,t):self.overlay+=self.text(self.x,1190 if self.p else 805,t,26,MUT)
 def g(self,b,n):self.action+=group(b,n)
 def mv(self,n,a,b,start=.01,end=.99,why='The narrated light geometry or measurement evidence changes visibly.',pivot=None):
  d={'target':'.'+n,'start':start,'end':end,'from':a,'to':b,'origin':'50% 50%','ease':'none','reason':why}
  if pivot is not None:d['pivot']=pivot
  self.motions.append(d)
 def image(self,a,x,y,w,h,n):
  self.rasters.append(a);self.g(f'<image href="{a["file"]}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet"/>',n)
 def photo(self,name='smacs',crop=None):
  a=json.loads((R/'media/manifest.json').read_text())[name];self.rasters.append(a);f=R/'media'/Path(a['file']).name;W,H=Image.open(f).size
  box=(65,450,800,610) if self.p else (200,170,1520,570);px,py,pw,ph=box
  if crop is None:crop=(W*.34,H*.08,W*.48,H*.48) if name=='smacs' else (W*.28,H*.22,W*.4,H*.48)
  cx,cy,cw,ch=crop;self.g(f'<svg x="{px}" y="{py}" width="{pw}" height="{ph}" viewBox="{cx} {cy} {cw} {ch}" preserveAspectRatio="xMidYMid slice" overflow="hidden"><image href="{a["file"]}" width="{W}" height="{H}"/></svg>','observed-'+name)
  credit=a['creator'];self.overlay+=self.text(self.x,1120 if self.p else 765,credit,20 if name=='ring' else 23,MUT,720 if self.p else 1550)
  self.overlay+=self.text(self.x,410 if self.p else 140,('Observation · Hubble' if name=='ring' else 'Observation · Webb'),26,MUT)
  return box,crop
 def write(self,project,sid,narration):
  d=project/'resources'/sid;d.mkdir(parents=True,exist_ok=True)
  for a in self.rasters:
   src=R/('media' if a['file'].startswith('assets/licensed') else 'artwork')/Path(a['file']).name;dst=project/a['file'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
  self.overlay+=self.text(self.x,322 if self.p else 84,A.HEAD[self.i],32 if self.p else 44)
  layers=[]
  for name,role,b in [('environment','background',self.bg),('optics-and-evidence','action',self.action),('depth','foreground',rect(0,self.h-12,self.w,12,BG)),('annotations','overlay',self.overlay)]:
   f=d/(name+'.svg');f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{b}</svg>');layers.append({'id':name,'role':role,'svg_asset':str(f.relative_to(project)),'raster_assets':[a for a in self.rasters if a['file'] in b],'provenance':'Original commissioned lensing geometry or explicitly declared licensed astronomical observation. No old episode scene reuse. Sources and limits in research ledger.'})
  return {'version':1,'space':SPACES[self.i],'before':CHANGES[self.i][0],'after':CHANGES[self.i][1],'narration_link':narration,'layers':layers,'contacts':[]}

def galaxy(x,y,r=24,c=SOURCE):
 b=''
 for j in range(8,0,-1):b+=ellipse(x,y,r*(1+j*.15),r*(.40+j*.05),f'rgba({"246,145,179" if c==SOURCE else "215,184,120"},{.03+j*.005})')
 b+=ellipse(x,y,r,r*.4,c)+circle(x,y,r*.14,INK)
 for dx,dy,rr in [(-.48,-.1,.09),(.25,.17,.12),(.66,-.08,.08)]:b+=circle(x+r*dx,y+r*dy,r*rr,INK)
 return b

def arrow(x,y,dx,dy,c=RAY,sw=4):
 n=math.hypot(dx,dy);u,v=dx/n,dy/n;ex,ey=x+dx,y+dy;return path(f'M{x} {y}L{ex} {ey}M{ex-u*16-v*9} {ey-v*16+u*9}L{ex} {ey}L{ex-u*16+v*9} {ey-v*16-u*9}',stroke=c,sw=sw)
def wave(x,y,c=RAY):return ''.join(path(f'M{x+k*12} {y-26}Q{x+k*12+14} {y} {x+k*12} {y+26}',stroke=c,sw=7) for k in [-1,0,1])
def geometry(s,extensions=False):
 x,y=s.x,s.y;dx=250 if s.p else 680;sx,ox=x-dx,x+dx;L=110 if s.p else 165
 s.action+=galaxy(sx,y,32)+galaxy(x,y,52,MASS)+path(f'M{ox-18} {y-36}L{ox+17} {y-25}V{y+25}L{ox-18} {y+36}Z',c=RAY,stroke=RAY)
 for j,(xx,t,c) in enumerate([(sx,('Nguồn','Source'),SOURCE),(x,('Khối lượng','Lens mass'),MASS),(ox,('Ta','Us'),RAY)]):s.action+=s.text(xx,y+(160 if s.p else 225),t,23 if s.p else 29,c,200 if s.p else 390)
 for j,sign in enumerate([-1,1]):
  ly=y+sign*L;s.action+=path(f'M{sx} {y}L{x} {ly}L{ox} {y}',stroke='#64708c',sw=4)
  n='light-'+str(j);s.g(wave(sx,y),n);s.mv(n,{'x':0,'y':0},{'x':dx,'y':sign*L},.01,.50,why='Light from a single source reaches opposite sides of the lens plane in a thin-lens schematic.');s.mv(n,{'x':dx,'y':sign*L},{'x':2*dx,'y':0},.50,.99,why='Both deflected routes terminate at the same telescope, not separate observers.')
  if extensions:
   ext=path(f'M{ox} {y}L{sx} {y+sign*2*L}',stroke=SOURCE,sw=5);ext=ext.replace('/>',' stroke-dasharray="10 10"/>');s.g(ext,'backprojection-'+str(j));s.mv('backprojection-'+str(j),{'opacity':.05},{'opacity':1},.01,.99,why='Extend incoming directions backward as straight dotted sight lines, not as a second physical light trajectory.');s.g(galaxy(sx,y+sign*2*L,25),'apparent-'+str(j));s.mv('apparent-'+str(j),{'opacity':0},{'opacity':.9},.1,.99)
 s.note(('Mô hình thấu kính mỏng · góc phóng đại','Thin-lens schematic · angles exaggerated'))

def draw(i,fmt,lang):
 s=Scene(i,fmt,lang);x,y=s.x,s.y;p=s.p
 if i in (0,10,18):
  name='smacs';box,crop=s.photo(name);px,py,pw,ph=box
  # A pointer follows a short arc-adjacent inspection route. Observation pixels stay fixed.
  W,H=Image.open(R/'media/smacs.jpg').size;cx,cy,cw,ch=crop;scale=max(pw/cw,ph/ch);tx=px+(pw-cw*scale)/2+(.60*W-cx)*scale;ty=py+(ph-ch*scale)/2+(.265*H-cy)*scale
  pointer=arrow(tx+100,ty-70,-100,70,SOURCE,5)
  s.g(pointer,'arc-inspection')
  # One parent transform keeps pointer and observed pixels registered, including reverse seeks.
  s.action=group(s.action,'inspection-field')
  s.mv('inspection-field',{'scale':1},{'scale':1.13},pivot=[x,y],why='Editorial inspection magnification preserves the pointer-to-observed-pixel registration; no deformation of the observation.')
  s.note(('SMACS 0723 · ảnh tổng hợp dải hồng ngoại','SMACS 0723 · infrared-band colour composite') if i!=18 else ('Ảnh quan sát ≠ sơ đồ đường ánh sáng','Observation ≠ a light-path diagram'))
 elif i in (1,2,4,5,9,19):
  geometry(s,i==5)
  if i==1:
   for j,xx in enumerate([x-(250 if p else 680),x,x+(250 if p else 680)]):
    s.g(path(f'M{xx} {y-240}V{y+180}',stroke=[SOURCE,MASS,RAY][j],sw=4),'depth-plane-'+str(j));s.mv('depth-plane-'+str(j),{'opacity':.1},{'opacity':.8})
  if i==2:s.action+=path(f'M{x-(250 if p else 680)} {y}H{x+(250 if p else 680)}',stroke=MUT,sw=2)
  if i in (9,19):
   s.overlay+=s.text(x,y-260,('Một nguồn thật → nhiều hướng ảnh','One physical source → multiple image directions'),28,SOURCE)
 elif i==3:
  rng=random.Random(51)
  for k in range(16):s.action+=galaxy(x+rng.gauss(0,150),y+rng.gauss(0,115),rng.uniform(12,28),MASS)
  halo=''
  for j in range(8,0,-1):halo+=ellipse(x,y,35*j,26*j,'rgba(165,138,205,0.025)')
  halo+=f'<ellipse cx="{x}" cy="{y}" rx="300" ry="225" fill="none" stroke="{MODEL}" stroke-width="4" stroke-dasharray="9 12"/>'
  s.g(halo,'inferred-halo');s.mv('inferred-halo',{'opacity':.05,'scale':.6},{'opacity':1,'scale':1},pivot=[x,y],why='Reveal the extended inferred mass component around visible member galaxies; the violet field is symbolic, not visible dark matter.')
  s.note(('Tím: khối lượng suy ra · không có tấm kính','Violet: inferred mass · no glass surface'))
 elif i in (6,8,11,12):
  if i==8:
   positions=[(x,y-250),(x,y+120)] if p else [(580,y),(1340,y)];betas=[(0,0),(.30,.08)]
   for j,(cx,cy) in enumerate(positions):
    a=model_file(betas[j]);size=450 if p else 600;s.image(a,cx-size/2,cy-size/2,size,size,'alignment-'+str(j));s.action+=galaxy(cx,cy,28,MASS);s.mv('alignment-'+str(j),{'opacity':.15},{'opacity':1});s.overlay+=s.text(cx,cy+size*.38,('Gần thẳng hàng','Near alignment') if j==0 else ('Lệch hàng','Offset source'),25)
   s.note(('Mô hình đối xứng · không phải quan sát','Symmetric model · not observation'))
  elif i==11:
   positions=[(x,y-220),(x,y+160)] if p else [(570,y),(1350,y)];size=500 if p else 680
   for j,(cx,cy) in enumerate(positions):
    a=model_file(no_lens=j==0);s.image(a,cx-size/2,cy-size/2,size,size,'area-'+str(j));s.mv('area-'+str(j),{'opacity':.2},{'opacity':1})
    if j:s.action+=galaxy(cx,cy,30,MASS)
    s.overlay+=s.text(cx,cy+size*.32,('Không có thấu kính','Without lens') if j==0 else ('Có thấu kính','With lens'),25)
   s.note(('Hai hình cùng thang góc · mô hình đơn giản','Same angular scale · simplified model'))
  else:
   a=model_file();size=1100 if i==12 and not p else 940 if i==12 else 820 if p else 1000;s.image(a,x-size/2,y-size/2,size,size,'lensed-model');s.action+=galaxy(x,y,40,MASS);s.mv('lensed-model',{'opacity':.35,'scale':.78},{'opacity':1,'scale':1},pivot=[x,y],why='Graphical reveal and inspection of the lens-equation image plane, not physical expansion or an observed evolution.')
   s.note(('Mô hình phương trình thấu kính · hình/góc phóng đại','Lens-equation model · sizes/angles exaggerated'))
 elif i==7:
  s.photo('ring');s.g(arrow(x-310,y-50,160,90,SOURCE,5),'ring-pointer');s.mv('ring-pointer',{'opacity':.1},{'opacity':1});s.note(('GAL-CLUS-022058s · gần thẳng hàng','GAL-CLUS-022058s · near alignment'))
 elif i==13:
  positions=[(x-190,y-160),(x+190,y-160)]
  for j,(xx,yy) in enumerate(positions):
   s.action+=galaxy(xx,yy,75);s.action+=s.text(xx,yy+90,('Ảnh A','Image A') if j==0 else ('Ảnh B','Image B'),28)
   # Same spectral fingerprint, not an invented measured wavelength scale.
   b=''
   for k,off in enumerate([-150,-60,45]):b+=path(f'M{xx+off} {y+30}V{y+155-20*k}',stroke=[SOURCE,RAY,MASS][k],sw=10)
   s.g(b,'fingerprint-'+str(j));s.mv('fingerprint-'+str(j),{'opacity':.1,'scaleY':.4},{'opacity':1,'scaleY':1},pivot=[xx,y+155],why='Reveal matching illustrative spectral fingerprints; this is an evidence checklist, not measured spectra.')
  s.overlay+=s.text(x,y+275,('Màu + phổ + cấu trúc + mô hình','Colour + spectra + structure + model'),27)
  s.note(('So khớp minh họa · không phải số đo','Illustrative comparison · not measured spectra'))
 elif i==14:
  for j,delay in enumerate([0,160]):
   yy=y-100+j*230;s.action+=arrow(x-330,yy,660,0,MUT,3);curve=''
   for k in range(80):
    t=k/79;xx=x-310+t*570;vy=yy-130*math.exp(-((t-(.32+j*.25))/.11)**2);curve+=('M' if k==0 else 'L')+f'{xx} {vy}'
   s.g(path(curve,stroke=SOURCE if j==0 else RAY,sw=6),'delay-curve-'+str(j));s.mv('delay-curve-'+str(j),{'opacity':.1},{'opacity':1},.01,.99);s.g(circle(x-300,yy,18,SOURCE if j==0 else RAY),'clock-'+str(j));s.mv('clock-'+str(j),{'x':0},{'x':580},.01,.99,why='Move a graphical time cursor through two illustrative delayed light curves; this is not a measured event or equal travel-time assertion.');s.action+=s.text(x-(240 if p else 300),yy+50,('Ảnh A','Image A') if j==0 else ('Ảnh B','Image B'),25)
  s.note(('Cùng biến đổi · độ trễ minh họa, không có số đo','Same variation · schematic delay, no measured value'))
 elif i in (15,16):
  rng=random.Random(81)
  for k in range(8):
   a=k*math.tau/8;xx=x+260*math.cos(a);yy=y+180*math.sin(a);s.action+=galaxy(xx,yy,18,SOURCE)
  for j in range(3):
   contour=''
   for k in range(101):
    a=k*math.tau/100;rr=((110+j*65)*(1+.12*math.cos(3*a+j)) if i==15 else (185+j*13)*(1+.10*math.cos(2*a+j*.7)));xx=x+rr*math.cos(a)+(0 if i==15 else (j-1)*22);yy=y+.72*rr*math.sin(a)+(0 if i==15 else (j-1)*-15);contour+=('M' if k==0 else 'L')+f'{xx:.2f} {yy:.2f}'
   s.g(path(contour,stroke=MODEL if i==15 else [MODEL,MASS,RAY][j],sw=5),'mass-contour-'+str(j));s.mv('mass-contour-'+str(j),{'opacity':.1,'scale':.72},{'opacity':.9,'scale':1},pivot=[x,y],why='Reveal candidate inferred mass contours constrained by image geometry; schematic alternatives are not observed dark-matter surfaces.')
  s.action+=galaxy(x,y,45,MASS);s.note(('Mô hình khối lượng · không phải ảnh vật chất tối','Inferred mass model · not a dark-matter photo'))
 elif i==17:
  rng=random.Random(9)
  for k in range(24):
   xx=x-280+(k%6)*110;yy=y-180+(k//6)*105;ang=rng.uniform(-70,70);b=galaxy(0,0,20);s.g(f'<g transform="translate({xx} {yy}) rotate({ang})">{b}</g>','weak-'+str(k));s.mv('weak-'+str(k),{'scaleX':1,'scaleY':1},{'scaleX':1.16,'scaleY':.88},pivot=[xx,yy],why='Exaggerated weak-shear shape change applied across a varied ensemble; an individual intrinsic ellipse is not proof of lensing.')
  s.g(ellipse(x,y+235,70,25,RAY),'ensemble-mean');s.mv('ensemble-mean',{'scaleX':1,'scaleY':1},{'scaleX':1.5,'scaleY':.8},pivot=[x,y+235],why='An explicitly illustrative ensemble-mean shape develops a coherent shear signal; not a fitted measurement or a claim that intrinsic shapes are identical.');s.overlay+=s.text(x,1120 if p else 765,('Trung bình tập hợp · minh họa','Ensemble mean · illustrative'),28);s.note(('Biến dạng phóng đại để nhìn rõ','Shear exaggerated for clarity'))
 return s

# Deliberate inserts after rejecting long static whole diagrams in encoded v1.
# Foci follow actual evidence (member galaxies / inferred outskirts / images / arrival paths).
def evidence_views(i,p):
 y=.42 if p else .43
 if i in (4,19) or (p and i in (1,2,5,9)):return [( .5,.5,1),(.27,y,1.95),(.5,y-.07,1.8),(.5,y+.07,1.8),(.73,y,1.95),(.5,.5,1.05)]
 if i==3:return [(.5,y,1.65),(.40,y,1.9),(.60,y,1.9),(.5,y,1.2),(.5,.5,1.05)]
 if i==7:return [(.5,.5,1),(.39,y,1.7),(.5,y,1.85),(.61,y,1.7),(.5,.5,1.05)]
 if p and i in (11,12):return [(.5,.5,1),(.30,y,1.7),(.62,y,1.65),(.5,.5,1.05)]
 if i==13:return [(.5,.5,1),(.39,y-.07,1.9),(.61,y-.07,1.9),(.40,y+.08,1.9),(.60,y+.08,1.9),(.5,.5,1.05)]
 if i==14:return [(.5,.5,1),(.5,y-.09,1.85),(.5,y+.11,1.85),(.41,y,1.8),(.59,y,1.8),(.5,.5,1.05)]
 if i in (15,16):return [(.5,.5,1),(.42,y,1.9),(.5,y-.08,1.9),(.58,y,1.9),(.5,y+.08,1.9),(.5,.5,1.05)]
 if i==17:return [(.5,.5,1),(.39,y-.04,1.9),(.61,y-.04,1.9),(.5,y+.03,1.7),(.5,y+.15,1.8),(.5,.5,1.05)]
 return None

def make_plan(project,indices):
 summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];shots=[]
 for local,i in enumerate(indices):
  start=timing['cues'][local]['startMs'];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];dur=end-start;pieces=[(0,1)]
  if local==0 and dur>3000:pieces=[(0,2400/dur),(2400/dur,1)]
  elif dur>10800:pieces=[(0,.5),(.5,1)]
  views=evidence_views(i,fmt=='tiktok')
  if views:
   count=math.ceil(dur/1750);pieces=[(v/count,(v+1)/count) for v in range(count)]
  authored=[]
  for v,(ca,cb) in enumerate(pieces):
   s=draw(i,fmt,summary['language']);sid=f'lens-{i:02d}-{v}'
   if ca or cb<1:
    original_motions=s.motions
    s.motions=[]
    for m in original_motions:
     # Outside holds must not overwrite an active segment on the same target/property.
     if (m['end']<=ca or m['start']>=cb) and any(q is not m and q['target']==m['target'] and q['end']>ca and q['start']<cb and set(q['from']) & set(m['from']) for q in original_motions):continue
     s.motions.append(m)
     a,b=m['start'],m['end'];af=m['from'].copy();bf=m['to'].copy()
     def at(t):
      f=max(0,min(1,(t-a)/(b-a)));return {k:af.get(k,0)+(bf.get(k,af.get(k,0))-af.get(k,0))*f for k in af.keys()|bf.keys()}
     if b<=ca:m.update({'from':bf,'to':bf,'start':0,'end':1})
     elif a>=cb:m.update({'from':af,'to':af,'start':0,'end':1})
     else:
      lo,hi=max(a,ca),min(b,cb);m.update({'from':at(lo),'to':at(hi),'start':(lo-ca)/(cb-ca),'end':(hi-ca)/(cb-ca)})
   if views and v not in (0,len(pieces)-1):
    # Detail inserts omit spatial labels whose off-screen objects are outside the viewport.
    import re
    s.action=re.sub(r'<text\b[^>]*>.*?</text>','',s.action,flags=re.S)
   graph=s.write(project,sid,summary['beats'][local]['narration'])
   if views:
    # Native camera pans into the actual evidence while continuous object states keep progressing.
    k=round(v*(len(views)-1)/max(1,len(pieces)-1))
    if v and k==round((v-1)*(len(views)-1)/max(1,len(pieces)-1)):k=0 if k else 1
    cx,cy,z=views[k]
    if fmt=='tiktok' and z>1.1:cy+=215/(1920*z) # Focus inside the420–1070 picture region, not the whole-frame center.
    z2=min(2,z+.035);edge=.5/z;cx=max(edge,min(1-edge,cx));cy=max(edge,min(1-edge,cy))
    graph['picture_viewport']=[0,420,1080,650] if fmt=='tiktok' else [0,160,1920,570]
    graph['camera_path']={'from':{'cx':cx,'cy':cy,'zoom':z},'to':{'cx':cx,'cy':cy,'zoom':z2},'reason':'Inspect the actual '+(['source emission','lens-plane deflection','arrival directions'][min(2,k//2)] if i in (4,19) else CHANGES[i][1].lower())+' detail, then relate it to the whole evidence. This is an editorial camera view, not cosmic evolution.'}
   q={'id':sid,'role':'hook' if local==0 and v==0 else 'ending' if local==len(indices)-1 else 'b-roll' if i in (0,7,10,18) else 'action','subject':A.HEAD[i][1],'action':CHANGES[i][1],'motivation':summary['beats'][local]['narration'],'new_information':CHANGES[i][1],'visual_family':SPACES[i]+'-original','weight':cb-ca,'set':SPACES[i],'light':'night','emotion':'curious','pose':'rest','framing':'wide' if i in (1,4,9,19) else 'insert','palette':'lens-observation','scene_graph':graph,'motion':s.motions,'lighting':{'source':'ambient','side':'left','color':'#e6dbf2','intensity':.01,'reason':'Observed image photons retain their source colour composite; schematic source/mass/ray colors encode roles, not physically rendered ambient illumination.'},'camera':{'view':'front','axis':'neutral','reason':'Use native sky projection or explicitly side-on depth geometry. Fixed source/lens/observer order; observation inspection is editorial, not cosmic motion.'},'acting':{'intent':CHANGES[i][1],'eyeline':'Follow the source, foreground mass, actual ray arrival direction or observational feature relevant to this sentence.','continuity':'Pink source and its images, warm foreground mass, periwinkle light propagation, violet inferred mass. Observations retain original pixels and source credit.','object_action':CHANGES[i][0]+' → '+CHANGES[i][1]},'transition':'cut','transition_reason':('Motivated detail insert within continuous evidence, preserving time and source identity. ' if views else '')+'Change between observed sky, side-view causal geometry, image-plane consequences and inferential evidence; retain source/lens identity.'}
   if dur*(cb-ca)>7000:q['hold_reason']='Continuous '+CHANGES[i][1].lower()+', including the explanatory consequence.'
   authored.append(q)
  shots.append(authored)
 direction={'version':1,'sets':{SPACES[i]:{'kind':'custom','identity':SPACES[i]+' original commissioned geometry/credited observation','continuity':'One source remains behind the foreground mass; observational pixels are not distorted; schematic image-plane and side-view geometry are distinct.','layers':['Dark astronomical observation or neutral diagram field','Actual light/source/image/mass-inference action or credited photo','Text-only explanatory labels and native spatial references']} for i in indices},'palettes':{'lens-observation':{'wall':BG,'floor':BG,'sky':BG,'trim':SOURCE,'meaning':'Physical astronomical darkness with source colour-composite observations; diagram pink source, warm mass, blue light, violet inference consistently encode roles.'}},'claims':[{'id':f'claim-{i}','text':A.TEXT[i][1],'source':summary['sources'][A.SOURCE_MAP[i]]} for i in indices],'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'One galaxy appears as curved arcs or multiple images without physical copies or a glass lens.','mechanism':'Foreground mass curves spacetime and light paths; arrival directions, source alignment and mass distribution determine images. Magnification and distortions constrain source and lens properties.','payoff':summary['retention']['resolution'],'limits':'Real credited observations are color composites; diagrams are qualitative, unscaled, simplified thin-lens geometry, not measured trajectories or fitted mass maps. Weak lensing needs ensemble inference; time delays depend on geometry and potential.','beats':[{'purpose':CHANGES[i][1],'visual_evidence':CHANGES[i][0]+' → '+CHANGES[i][1],'cause_from':[] if j==0 else [j-1],'claim_ids':[f'claim-{i}']} for j,i in enumerate(indices)]}}
 plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':summary['language'],'cast':{'hero_color':SOURCE,'listener_color':MASS},'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}};pp=project/'input-plan.json';pp.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n');compose(project/'summary.json',project,pp,None);print('COMPOSED',project,timing['durationMs'],flush=True)
def build():
 rows=[]
 for lang in ['vi','en']:
  master=R/lang/'youtube/project';make_plan(master,list(range(20)));rows.append({'language':lang,'edition':'youtube','narration_sha256':digest(master/'voiceover.wav')})
  for part,(a,b) in enumerate(A.RANGES,1):
   cut=f'shorts/part-{part:02d}';p=R/lang/cut/'project';summary=json.loads((ROOT/f'scripts/trending/examples/gravitational-lensing/short-{part}-{lang}.json').read_text());assemble([(master,i) for i in range(a,b)],summary,p);t=finish_narration(p,json.loads((p/'timeline.json').read_text()),summary['retention']['tail_ms']);(p/'timeline.json').write_text(json.dumps(t,ensure_ascii=False,indent=2));shutil.copyfile(master/'voice.json',p/'voice.json');check_excerpt(master,p,{'start_beat':a,'end_beat':b});make_plan(p,list(range(a,b)));rows.append({'language':lang,'edition':cut,'narration_sha256':digest(p/'voiceover.wav')})
 out=R/'production-plan.json'
 if out.exists():assert json.loads(out.read_text())['editions']==rows,'Picture revision cannot change narration'
 else:out.write_text(json.dumps({'editions':rows},indent=2))
if __name__=='__main__':build()
