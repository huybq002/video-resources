"""Original paper/ink scene authoring, compatible with the existing shot compiler.

Reference grammar, not reference artwork: tiktok/references/aiducation-study-2026-12-09.md.
Authors choose every metaphor, placement and reveal interval. This is a diagram
workspace, never a recolor operation on a real night sky or historical location.
"""
import html
import base64
import hashlib
import math
import re
from functools import lru_cache
from pathlib import Path
from PIL import ImageFont
from stagecraft import Stage, rect, circle, path, group

PAPER='#faf7ef'
INK='#252423'
CORAL='#ce5146'
YELLOW='#f4dc87'
GREEN='#397655'
BLUE='#447b95'
FONT=Path(__file__).parent/'assets/paper-ink/PatrickHand-Regular.ttf'


@lru_cache(maxsize=1)
def font_css():
    payload=FONT.read_bytes()
    if hashlib.sha256(payload).hexdigest()!='0f173b3e6cb6d1af25babf7f0057c5ac4ee11f9992b0469bb817e967ef4ad0fc':
        raise ValueError('Paper font source changed; review its license and source receipt')
    return "@font-face{font-family:'Paper Hand';font-style:normal;font-weight:400;src:url(data:font/ttf;base64,"+base64.b64encode(payload).decode()+") format('truetype')}"


def label(x,y,text,size=30,col=INK,width=1000):
    font=ImageFont.truetype(str(FONT),size);lines=['']
    for word in text.split():
        candidate=(lines[-1]+' '+word).strip()
        if font.getlength(candidate)>width and lines[-1]:lines.append(word)
        else:lines[-1]=candidate
    return ''.join(f'<text x="{x:.2f}" y="{y+i*size*1.25:.2f}" text-anchor="middle" font-family="Paper Hand,DejaVu Sans,sans-serif" font-size="{size}" fill="{col}">{html.escape(line)}</text>' for i,line in enumerate(lines))


def caption_css(theme):
    """Dark, text-only narration on paper; opt-in, leaving legacy mixes intact."""
    if theme!='paper-ink':
        raise ValueError('Unsupported caption theme; paper scenes use paper-ink')
    return font_css()+'.caption{color:'+INK+';background:none;font-family:"Paper Hand","DejaVu Sans",sans-serif;font-weight:400;text-shadow:0 1px 2px '+PAPER+',0 0 4px '+PAPER+'}'


class WhiteboardStage(Stage):
    def __init__(self,fmt,title,lang='vi'):
        super().__init__(fmt,'paper-diagram',title,lang)
        self._names=set()

    def scenery(self,space):
        self.bg=('<defs><radialGradient id="paper"><stop offset="0" stop-color="#fffdf7"/>'
                 '<stop offset="1" stop-color="#f3eee3"/></radialGradient></defs>'
                 +rect(0,0,self.w,self.h,'url(#paper)'))
        # A quiet foreground registration stroke. No fake room/floor perspective.
        self.fg=path(f'M{self.w*.86} {self.h*.09}h{self.w*.04}',stroke='#ded7ca',sw=2)

    def _name(self,name):
        if not re.fullmatch(r'[A-Za-z_][\w-]*',name) or name in self._names:
            raise ValueError('Use a unique safe ink object name')
        self._names.add(name)

    def stroke(self,name,d,start,end,reason,color=INK,width=6):
        """True path-length reveal, not a wipe over a finished image or text."""
        self._name(name)
        self.action+=(f'<path class="{name}" d="{html.escape(d,quote=True)}" fill="none" '
                      f'stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
                      'stroke-linejoin="round" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000"/>')
        self.move(name,{'strokeDashoffset':1000},{'strokeDashoffset':0},start,end,why=reason)

    def reveal(self,name,body,start,end,reason):
        """Brief reveal of a finished fill/label; hold it fully legible afterwards."""
        self._name(name)
        self.action+=group(body,name)
        self.move(name,{'opacity':0},{'opacity':1},start,end,why=reason,ease='sine.out')

    def person(self,name,x,feet,scale=1,pose='rest',hair='short',shirt=CORAL,start=.05,end=.35,expression='neutral'):
        """Original grounded static adult silhouette; no inferred walk/IK acting.

        Hair is an authored identity choice. Coordinates describe complete shapes,
        not rotating disconnected arms; both feet remain on the same baseline.
        """
        if pose not in ('rest','open','point') or hair not in ('short','bob'):
            raise ValueError('Supported ink person: rest/open/point; short/bob hair')
        if expression not in ('neutral','concerned','warm'):
            raise ValueError('Supported ink expression: neutral/concerned/warm')
        if not all(type(v) in (int,float) and math.isfinite(v) for v in (x,feet,scale)) or not .25<=scale<=3:
            raise ValueError('Finite authored person placement and scale required')
        def coords(points):
            return ' '.join(f'{op}{x+a*scale:.2f} {feet+b*scale:.2f}' for op,a,b in points)
        length=end-start
        self.fg+=path(f'M{x-44*scale} {feet}H{x+44*scale}',stroke='#a39a8b',sw=2)
        why='The narrator introduces this person before their situation is shown.'
        head=f'M{x+27*scale} {feet-220*scale}a{27*scale} {27*scale} 0 1 0 {-54*scale} 0a{27*scale} {27*scale} 0 1 0 {54*scale} 0'
        self.stroke(name+'-head',head,start,start+length*.28,why,width=5*scale)
        torso=coords([('M',-19,-187),('L',19,-187),('L',17,-124),('L',-17,-124)])+'Z'
        self.reveal(name+'-shirt',path(torso,shirt,INK,5*scale),start+length*.20,start+length*.38,why)
        limbs=[('M',-11,-124),('L',-24,-2),('L',-34,0),('M',11,-124),('L',24,-2),('L',34,0)]
        arms={'rest':[('M',-19,-181),('L',-38,-141),('L',-34,-112),('M',19,-181),('L',38,-141),('L',34,-112)],
              'open':[('M',-19,-181),('L',-55,-157),('L',-77,-188),('M',19,-181),('L',55,-157),('L',77,-188)],
              'point':[('M',-19,-181),('L',-38,-141),('L',-34,-112),('M',19,-181),('L',53,-166),('L',91,-188)]}[pose]
        self.stroke(name+'-limbs',coords(limbs+arms),start+length*.30,start+length*.82,why,width=5*scale)
        face=circle(x-9*scale,feet-223*scale,2.5*scale,INK)+circle(x+9*scale,feet-223*scale,2.5*scale,INK)
        mouth=(f'M{x-9*scale} {feet-209*scale}Q{x} {feet-202*scale} {x+9*scale} {feet-209*scale}' if expression=='warm' else
               f'M{x-9*scale} {feet-206*scale}Q{x} {feet-213*scale} {x+9*scale} {feet-206*scale}' if expression=='concerned' else
               f'M{x-8*scale} {feet-208*scale}H{x+8*scale}')
        face+=path(mouth,stroke=INK,sw=3*scale)
        hd=(f'M{x-25*scale} {feet-226*scale}Q{x} {feet-266*scale} {x+27*scale} {feet-225*scale}' if hair=='short' else
            f'M{x-29*scale} {feet-205*scale}Q{x-40*scale} {feet-258*scale} {x} {feet-251*scale}Q{x+37*scale} {feet-252*scale} {x+31*scale} {feet-201*scale}')
        face+=path(hd,stroke=INK,sw=6*scale)
        self.reveal(name+'-face',face,start+length*.75,end,why)

    def write(self,project,sid,before,after,narration_link):
        root=Path(project);dest=root/'resources'/sid;dest.mkdir(parents=True,exist_ok=True)
        # Owner's no-backplate rule applies to titles as well as narration.
        heading=label(self.w*.46 if self.p else self.w*.5,self.h*.19 if self.p else 140,
                      self.title,44 if self.p else 52,col=INK,width=self.w*(.72 if self.p else .82))
        layers=[]
        license_note='<metadata>'+html.escape((FONT.parent/'OFL.txt').read_text())+'</metadata>'
        for name,role,body in [('paper','background',self.bg),('ink','action',self.action),('registration','foreground',self.fg),('type','overlay',license_note+'<style>'+font_css()+'</style>'+heading+self.overlay)]:
            asset=dest/(name+'.svg')
            asset.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}">{body}</svg>')
            layers.append({'id':name,'role':role,'svg_asset':str(asset.relative_to(root)),
                           'provenance':'Original code-drawn ink illustration; no reference-channel artwork, handwriting, footage or audio reused.'})
        return {'version':1,'space':self.space,'before':before,'after':after,'narration_link':narration_link,
                'layers':layers,'contacts':self.contacts}
