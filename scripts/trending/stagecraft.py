"""Code-native scenic construction tools. Sets support staging; they do not choose a story.

Coordinates are native in each aspect. Drawings have a distant architecture, a
supported action plane, and a foreground frame; authors supply object actions.
"""
import html,math
from pathlib import Path
from PIL import ImageFont

def rect(x,y,w,h,c,r=0,stroke='none',sw=2):return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def ellipse(x,y,rx,ry,c):return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{c}"/>'
def circle(x,y,r,c):return ellipse(x,y,r,r,c)
def path(d,c='none',stroke='#f0ddad',sw=6):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def poly(points,c):return '<polygon points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+f'" fill="{c}"/>'
def group(s,n,transform=''):return f'<g class="{n}" transform="{transform}">{s}</g>'
def label(x,y,text,size=30,col='#f3ead7',width=1000):
    font=ImageFont.truetype('DejaVuSans-Bold.ttf',size);lines=['']
    for word in text.split():
        t=(lines[-1]+' '+word).strip()
        if font.getlength(t)>width and lines[-1]:lines.append(word)
        else:lines[-1]=t
    return ''.join(f'<text x="{x:.2f}" y="{y+i*size*1.25:.2f}" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-weight="600" font-size="{size}" fill="{col}">{html.escape(t)}</text>' for i,t in enumerate(lines))

def person(x,y,s=1,color='#43817e',skin='#c78f68',pose='stand',woman=False,expression='neutral',right_hand=None):
    """Simple illustrative adult, feet/seat position authored by the caller. No inferred identity."""
    b=ellipse(0,0,63,15,'#27373c')
    if pose=='seated':
        b+=path('M-24 -155L-45 -75L22 -62L42 -5',stroke='#403b3a',sw=27)+path('M24 -155L35 -90L83 -70L97 -5',stroke='#514746',sw=25)
    else:b+=path('M-22 -150L-34 -5M23 -150L35 -5',stroke='#49413b',sw=29)
    b+=path('M-58 -290Q0 -320 58 -290L43 -145H-42Z',color,color,5)
    b+=path('M-53 -277L-88 -210L-70 -150',stroke=color,sw=27)
    hx,hy=right_hand or (74,-145);sx,sy=53,-277;dx,dy=hx-sx,hy-sy;distance=math.hypot(dx,dy)
    if not 15<distance<230:raise ValueError('Author a reachable wrist instead of stretching the actor')
    along=(120**2-110**2+distance**2)/(2*distance);bend=math.sqrt(max(0,120**2-along**2));ex=sx+along*dx/distance-bend*dy/distance;ey=sy+along*dy/distance+bend*dx/distance
    b+=path(f'M{sx} {sy}L{ex} {ey}L{hx} {hy}',stroke=color,sw=27)
    b+=circle(-70,-145,17,skin)+circle(hx,hy,17,skin)+rect(-17,-333,34,40,skin,8)
    if woman:b+=path('M-55 -364Q-20 -442 41 -385L62 -294H-57Z','#443932','#443932')
    b+=ellipse(0,-365,49,62,skin)+path('M-48 -373Q-50 -433 10 -430Q61 -422 50 -365L32 -397Q-10 -383 -48 -373Z','#443932','#443932')
    b+=circle(-17,-369,5,'#283335')+circle(19,-369,5,'#283335')
    b+=path('M-15 -338Q0 -329 17 -339' if expression=='warm' else 'M-13 -335Q0 -342 15 -335' if expression=='concerned' else 'M-12 -337H14',stroke='#684940',sw=4)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'

class Stage:
    def __init__(self,fmt,space,title,lang='vi',layout='wide'):
        self.w,self.h=(1080,1920) if fmt=='tiktok' else (1920,1080)
        self.p=self.h>self.w;self.space=space;self.layout=layout;self.title=title
        self.bg='';self.action='';self.fg='';self.overlay='';self.motions=[];self.contacts=[]
        self.x=self.w*(.43 if self.p else .5);self.y=self.h*(.57 if self.p else .60)
        self.scale=1.15 if self.p else 1.25
        self.scenery(space)
    def move(self,target,before,after,start=0,end=1,why=None,origin='50% 50%',ease='none',pivot=None):
        self.motions.append({'target':'.'+target,'start':start,'end':end,'from':before,'to':after,'origin':origin,'ease':ease,'reason':why or f'{self.title}: the visible object changes state to explain the narration.'})
        if pivot is not None:self.motions[-1]['pivot']=pivot
    def scenery(self,space):
        w,h=self.w,self.h;p=self.p;floor=h*(.75 if p else .80);x=self.x
        def lines(col):return ''.join(path(f'M{w*.5} {floor}L{w*k/8} {h}',stroke=col,sw=2) for k in range(9))
        if space=='desert':
            self.bg=rect(0,0,w,h,'#a9bec2')+circle(w*.81,h*.19,90,'#f5dca0')+poly([(0,h*.39),(w*.22,h*.24),(w*.52,h*.46),(w*.78,h*.32),(w,h*.43),(w,h),(0,h)],'#b88b56')+poly([(0,h*.55),(w*.36,h*.4),(w*.7,h*.63),(w,h*.5),(w,h),(0,h)],'#d4ad70')
            self.bg+=poly([(w*.2,h*.6),(w*.7,h*.53),(w*.88,h*.77),(w*.13,h*.86)],'#805e42')
            for i in range(7):self.bg+=poly([(w*(.27+i*.015),h*(.62+i*.025)),(w*(.67+i*.02),h*(.57+i*.025)),(w*(.68+i*.02),h*(.585+i*.025)),(w*(.26+i*.015),h*(.637+i*.025))],'#b89563')
            self.bg+=path(f'M{w*.08} {h*.57}L{w*.22} {h*.35}L{w*.45} {h*.55}M{w*.22} {h*.35}V{h*.58}',stroke='#6e5741',sw=13)+poly([(w*.07,h*.41),(w*.22,h*.34),(w*.49,h*.43),(w*.42,h*.5)],'#eee0b8')
            self.fg=poly([(0,h*.9),(w*.27,h*.82),(w*.48,h*.92),(w,h*.85),(w,h),(0,h)],'#ac7e4c')+ellipse(w*.88,h*.87,w*.08,h*.04,'#805d3f')
        elif space=='chamber':
            self.bg=rect(0,0,w,h,'#1c2326')+poly([(0,0),(w*.25,h*.2),(w*.25,floor),(0,h)],'#51422f')+poly([(w,0),(w*.72,h*.2),(w*.72,floor),(w,h)],'#3a322b')+rect(w*.25,h*.2,w*.47,floor-h*.2,'#6c5539')
            for i in range(7):
                yy=h*.2+i*(floor-h*.2)/7;self.bg+=path(f'M{w*.25} {yy}H{w*.72}',stroke='#4b3f30',sw=6)
                for k in range(3):self.bg+=path(f'M{w*(.25+k*.16)+(i%2)*w*.06} {yy}v{(floor-h*.2)/7}',stroke='#4b3f30',sw=5)
            self.bg+=poly([(0,h),(w*.25,floor),(w*.72,floor),(w,h)],'#8a6d44')+lines('#725a3d')
            self.fg=rect(0,0,w*.075,h,'#28272a')+rect(w*.925,0,w*.075,h,'#27282a')+poly([(0,h),(w*.1,h*.89),(w*.9,h*.89),(w,h)],'#443c30')
        elif space=='press':
            self.bg=rect(0,0,w,h,'#334a51')+rect(0,floor,w,h-floor,'#62716a')+lines('#495e60')
            for k in range(4):self.bg+=rect(w*(.08+k*.24),h*.12,w*.16,h*.35,'#89a8a5',6)+path(f'M{w*(.16+k*.24)} {h*.12}v{h*.35}',stroke='#263c44',sw=14)
            self.bg+=rect(w*.07,h*.54,w*.86,h*.20,'#1e323b',20)+rect(w*.14,h*.51,w*.72,35,'#b18f55',4)
            self.fg=rect(w*.1,h*.86,w*.18,h*.11,'#c7b99a',3)+rect(w*.75,h*.83,w*.2,h*.14,'#b4a889',3)
            for k in range(5):self.fg+=path(f'M{w*.11} {h*.87+k*14}H{w*.28}',stroke='#817965',sw=3)
        elif space=='clinic':
            self.bg=rect(0,0,w,h,'#9ba89c')+rect(0,floor,w,h-floor,'#c9c3a3')+lines('#a8aa93')+rect(w*.65,h*.12,w*.25,h*.34,'#ced5bb',5)
            for k in range(7):self.bg+=path(f'M{w*.65} {h*.14+k*h*.043}H{w*.9}',stroke='#80988d',sw=7)
            self.bg+=rect(w*.07,h*.40,w*.14,h*.32,'#5d776f',12)+rect(w*.09,h*.43,w*.1,h*.12,'#c5d1b3',6)
            self.fg=poly([(0,h),(0,h*.84),(w*.16,h*.77),(w*.25,h)],'#5c705f')+rect(w*.79,h*.80,w*.15,h*.15,'#6b5542',5)
        elif space=='archive':
            self.bg=rect(0,0,w,h,'#715c49')+rect(0,floor,w,h-floor,'#b09670')+lines('#8b7457')
            for k in range(3):
                xx=w*(.04+k*.34);self.bg+=rect(xx,h*.12,w*.25,h*.49,'#3f443d',7)
                for row in range(3):
                    yy=h*(.15+row*.15)
                    for j in range(5):self.bg+=rect(xx+w*(.015+j*.044),yy,w*.035,h*.11,['#978267','#9a6e52','#87917d'][j%3],3)
                    self.bg+=rect(xx,yy+h*.12,w*.25,12,'#b29b70')
            self.fg=poly([(0,h*.86),(w*.17,h*.76),(w*.94,h*.76),(w,h*.87),(w,h),(0,h)],'#473f33')+path(f'M0 {h*.87}H{w}',stroke='#c09d6a',sw=12)
        elif space=='registry':
            self.bg=rect(0,0,w,h,'#2c4d53')+poly([(0,h*.16),(w,h*.07),(w,h*.87),(0,h*.94)],'#47686a')
            for k in range(6):self.bg+=path(f'M0 {h*(.20+k*.12)}L{w} {h*(.11+k*.12)}',stroke='#587775',sw=3)
            self.fg=rect(0,h*.86,w,h*.14,'#233a40')+path(f'M0 {h*.87}H{w}',stroke='#b5a078',sw=12)+rect(w*.07,h*.10,w*.04,h*.68,'#bfa977',5)
            for k in range(20):self.fg+=path(f'M{w*.07} {h*.12+k*h*.031}h{20 if k%5 else 35}',stroke='#4f594d',sw=3)
        elif space=='street':
            self.bg=rect(0,0,w,h,'#9aabad')+poly([(0,0),(w*.30,h*.18),(w*.30,h*.73),(0,h*.83)],'#be996e')+poly([(w,0),(w*.68,h*.19),(w*.68,h*.73),(w,h*.85)],'#9c8462')+poly([(0,h),(w*.30,h*.73),(w*.68,h*.73),(w,h)],'#77736a')
            for j in range(3):
                for k in range(3):self.bg+=rect(w*(.04+k*.08),h*(.15+j*.18),w*.045,h*.09,'#51636a',4)+rect(w*(.74+k*.08),h*(.15+j*.18),w*.045,h*.09,'#394f58',4)
            self.bg+=rect(w*.37,h*.30,w*.24,h*.32,'#735b40',6)+poly([(w*.33,h*.30),(w*.65,h*.30),(w*.61,h*.24),(w*.37,h*.24)],'#403e36')
            self.fg=rect(0,h*.9,w,h*.1,'#535a55')+path(f'M0 {h*.91}H{w}',stroke='#c0ab80',sw=8)
        elif space=='home':
            self.bg=rect(0,0,w,h,'#e1d7bd')+rect(0,floor,w,h-floor,'#a28868')+lines('#896f56')+rect(w*.10,h*.12,w*.42,h*.42,'#7cacae',5)
            self.bg+=poly([(w*.10,h*.54),(w*.52,h*.54),(w*.9,floor),(w*.22,floor)],'#f2dfa8')+path(f'M{w*.31} {h*.12}v{h*.42}M{w*.1} {h*.32}h{w*.42}',stroke='#f8efd1',sw=18)
            self.bg+=rect(w*.69,h*.47,w*.14,h*.26,'#ad8264',10)
            for k in range(5):self.bg+=ellipse(w*(.71+k*.025),h*(.40-(k%2)*.08),35,80,'#557f66')
            self.fg=poly([(0,h*.87),(w*.18,h*.76),(w*.78,h*.76),(w,h*.9),(w,h),(0,h)],'#8b6a4f')+path(f'M0 {h*.87}H{w}',stroke='#e1c398',sw=11)
        elif space=='airway':
            self.bg=rect(0,0,w,h,'#183845')+path(f'M{-w*.1} {h*.2}Q{w*.5} {h*.10} {w*.94} {h*.52}L{w*.8} {h*.80}Q{w*.32} {h*.38} {-w*.1} {h*.53}Z','#527d83','#88aaa3',9)
            self.fg=path(f'M0 {h*.88}Q{w*.6} {h*.73} {w} {h*.91}V{h}H0Z','#375960','#527a7c',4)
            for k in range(17):
                xx=w*k/16;yy=h*.86-h*.055*math.sin(k/16*math.pi);self.fg+=path(f'M{xx} {yy}q18 -40 8 -62',stroke='#8daea8',sw=7)
        elif space=='lab':
            self.bg=rect(0,0,w,h,'#bad2d1')+rect(0,floor,w,h-floor,'#7e9c9c')+lines('#657f80')+rect(w*.10,h*.12,w*.52,h*.27,'#e7eece',4)+path(f'M{w*.36} {h*.12}v{h*.27}',stroke='#78928b',sw=13)
            self.bg+=rect(w*.73,h*.14,w*.2,h*.4,'#547b7c',5)
            for k in range(4):self.bg+=rect(w*.75,h*(.18+k*.08),w*.16,25,'#d9e3c9',4)
            self.fg=poly([(0,h*.84),(w*.11,h*.74),(w*.9,h*.74),(w,h*.84),(w,h),(0,h)],'#2d555f')+path(f'M0 {h*.84}H{w}',stroke='#e0ddd0',sw=18)
        elif space=='museum':
            self.bg=rect(0,0,w,h,'#252b3b')+poly([(0,h),(w*.25,h*.73),(w*.8,h*.73),(w,h)],'#65635b')+lines('#818073')
            for k in range(4):self.bg+=rect(w*(.06+k*.26),0,w*.06,h*.77,'#716c5e',5)+rect(w*(.04+k*.26),h*.74,w*.10,35,'#99907c',4)
            self.bg+=rect(w*.40,h*.18,w*.27,h*.45,'#4a4850',12)
            self.fg=rect(w*.12,h*.84,w*.72,30,'#a69e8c',4)+path(f'M{w*.14} {h*.85}v{h*.15}M{w*.82} {h*.85}v{h*.15}',stroke='#555d60',sw=14)
        else:raise ValueError('Author a new scenic location rather than substituting a stock room: '+space)
    def floor_at(self,y,color='#84715a'):
        """Author the visible floor behind a standing actor; caller supplies its contact height."""
        self.bg+=rect(0,y,self.w,self.h-y,color)+path(f'M0 {y}H{self.w}',stroke='#b6a481',sw=6)
    def surface_at(self,y,left=.12,right=.88,color='#796044'):
        """A physical supporting shelf/table edge at the authored object base, in native pixels."""
        w=self.w
        self.fg=group(rect(w*left,y,w*(right-left),28,color,5),'support-surface')+path(f'M{w*(left+.03)} {y+28}V{self.h*.92}M{w*(right-.03)} {y+28}V{self.h*.92}',stroke=color,sw=18)
    def rest_on(self,target,at=.995,reason='The object rests on the visible authored surface.'):
        self.contacts.append({'target':'.'+target,'support':'.support-surface','at':at,'reason':reason})
    def write(self,project,sid,before,after,narration_link):
        d=Path(project)/'resources'/sid;d.mkdir(parents=True,exist_ok=True);layers=[]
        tx=self.w*(.43 if self.p else .5);ty=335 if self.p else 105
        tw=self.w*(.57 if self.p else .84);size=34 if self.p else 40
        title=label(tx,ty,self.title,size,col='#f3ead7',width=tw)
        rows=title.count('<text ')
        title=rect(tx-tw/2-18,ty-size-12,tw+36,rows*size*1.25+25,'#233746',10)+title
        bodies={'background':self.bg,'action':self.action,'foreground':self.fg,'overlay':self.overlay}
        color_plan=getattr(self,'color_direction',None)
        if color_plan is not None:
            from color_direction import apply
            bodies=apply(self,color_plan)
        for name,role,body in [('architecture','background',bodies['background']),('events','action',bodies['action']),('foreground','foreground',bodies['foreground']),('heading','overlay',title+bodies['overlay'])]:
            q=d/(name+'.svg');q.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{body}</svg>')
            layers.append({'id':name,'role':role,'svg_asset':str(q.relative_to(project)),'provenance':'Original native code-drawn geometry; illustrative setting, not a historical reconstruction or clinical measurement.'})
        return {'version':1,'space':self.space,'before':before,'after':after,'narration_link':narration_link,'layers':layers,'contacts':self.contacts,**({'color_direction':color_plan} if color_plan is not None else {})}
