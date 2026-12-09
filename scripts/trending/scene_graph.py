"""Native layered locations and stateful object staging, shared across episode authors.

Assets are authored, not inferred from nouns. This compiler binds actual background
geometry and all layer files; it cannot certify that an action explains narration.
"""
import hashlib
import base64
import io
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROLES={'background','action','foreground'}

def validate(graph):
    if not isinstance(graph,dict) or graph.get('version')!=1:
        raise ValueError('scene_graph.version=1 required')
    if 'embedded_ensemble' in graph and graph['embedded_ensemble'] is not True:
        raise ValueError('embedded_ensemble must explicitly be true; actor rig bindings are checked by the ensemble compiler')
    for key in ('space','before','after','narration_link'):
        if not isinstance(graph.get(key),str) or not graph[key].strip():
            raise ValueError('Scene graph requires '+key)
    if graph['before'].strip()==graph['after'].strip():
        raise ValueError('Scene needs an actual before/after state change')
    layers=graph.get('layers')
    if not isinstance(layers,list) or not 3<=len(layers)<=12:
        raise ValueError('Scene needs 3–12 actual depth layers')
    if not ROLES<={x.get('role') for x in layers} or any(x.get('role') not in ROLES|{'overlay'} for x in layers):
        raise ValueError('Scene needs background, action and foreground geometry')
    names=set()
    for layer in layers:
        if not re.fullmatch(r'[a-z][a-z0-9-]*',layer.get('id','')) or layer['id'] in names:
            raise ValueError('Layer IDs must be unique safe identifiers')
        names.add(layer['id'])
        for k in ('svg_asset','provenance'):
            if not isinstance(layer.get(k),str) or not layer[k].strip():raise ValueError('Layer requires '+k)
    contacts=graph.get('contacts',[])
    if not isinstance(contacts,list) or len(contacts)>12:raise ValueError('Scene contacts must be a bounded authored list')
    for c in contacts:
        if not isinstance(c,dict) or any(not re.fullmatch(r'\.[A-Za-z_][\w-]*',c.get(k,'')) for k in ('target','support')):
            raise ValueError('Scene contact requires two actual class selectors')
        if type(c.get('at')) not in (int,float) or not 0<=c['at']<=1 or not isinstance(c.get('reason'),str) or not c['reason'].strip():
            raise ValueError('Scene contact needs a measured fraction and reason')
    if graph.get('camera_path'):
        import math
        lens=graph['camera_path']
        if not isinstance(lens.get('reason'),str) or not lens['reason'].strip():raise ValueError('A camera path needs a narrated focus/reveal reason')
        for key in ('from','to'):
            view=lens.get(key,{})
            if any(type(view.get(k)) not in (int,float) or not math.isfinite(view[k]) for k in ('cx','cy','zoom')):raise ValueError('Finite native camera viewport required')
            if not 1<=view['zoom']<=2:raise ValueError('Scene camera zoom must be 1–2')
            edge=.5/view['zoom']
            if not edge<=view['cx']<=1-edge or not edge<=view['cy']<=1-edge:raise ValueError('Camera viewport escapes native scene')
        if lens['from']==lens['to']:raise ValueError('Camera path must reveal a different viewpoint')
    return graph


def geometry_hash(svg, *, geometry_only=False):
    """Ignore labels, IDs and whitespace: changing prose cannot disguise a reused set."""
    node=ET.fromstring(svg)
    def shape(el):
        tag=el.tag.rsplit('}',1)[-1]
        if tag in ('text','title','desc','metadata'):return None
        attrs={k:v for k,v in el.attrib.items() if k not in ('id','class','aria-label')}
        if geometry_only:
            attrs={k:v for k,v in attrs.items() if k not in ('fill','stroke','opacity','stop-color','stop-opacity')}
        # Scope names differ per asset; preserve geometry without treating those names as novelty.
        attrs={k:re.sub(r'url\(#[^)]+\)','url(#resource)',v) for k,v in attrs.items()}
        return [tag,sorted(attrs.items()),[v for c in el if (v:=shape(c)) is not None]]
    import json
    return hashlib.sha256(json.dumps(shape(node),sort_keys=True,separators=(',',':')).encode()).hexdigest()


def materialize(graph,root,w,h,scope):
    validate(graph);root=Path(root).resolve();bodies=[];overlays=[];records=[];backdrops=[]
    for layer in graph['layers']:
        path=(root/layer['svg_asset']).resolve()
        if not path.is_relative_to(root) or path.suffix!='.svg' or not path.is_file():
            raise ValueError('Scene layer must be an existing local SVG inside the project')
        svg=path.read_text();doc=ET.fromstring(svg)
        if doc.attrib.get('viewBox')!=f'0 0 {w} {h}':raise ValueError('Scene layer needs native aspect dimensions')
        if any(el.tag.rsplit('}',1)[-1] in ('script','foreignObject','audio','video') for el in doc.iter()):
            raise ValueError('Scene layers must contain self-contained SVG geometry')
        raster_records=[]
        declared={a['file']:a for a in layer.get('raster_assets',[])}
        for el in doc.iter():
            if el.tag.rsplit('}',1)[-1]!='image':continue
            href=el.get('href','')
            asset=declared.get(href)
            if not asset or any(not isinstance(asset.get(k),str) or not asset[k].strip() for k in ('source','creator','license','adaptation','sha256')):
                raise ValueError('Raster image needs explicit local source, creator, license, adaptation and hash')
            raster=(root/href).resolve()
            if not raster.is_relative_to(root) or raster.suffix.lower() not in ('.png','.jpg','.jpeg','.webp') or not raster.is_file():
                raise ValueError('Raster image must remain inside the project')
            payload=raster.read_bytes()
            if hashlib.sha256(payload).hexdigest()!=asset['sha256']:raise ValueError('Raster source hash changed')
            from PIL import Image
            with Image.open(io.BytesIO(payload)) as bitmap:
                bitmap.verify();mime=Image.MIME[bitmap.format]
            # A valid JPEG can still be a failed all-black extracted video frame.
            # Keep genuinely dark astronomy images: reject only opaque images
            # with no channel brighter than 2/255 anywhere, not dark averages.
            with Image.open(io.BytesIO(payload)) as bitmap:
                alpha=bitmap.getchannel('A').getextrema() if 'A' in bitmap.getbands() else (255,255)
                if alpha==(255,255) and max(hi for _,hi in bitmap.convert('RGB').getextrema())<=2:
                    raise ValueError('Raster is an empty near-black frame; decode another source frame and inspect it')
            # Embed only validated local raster bytes. No remote requests or active SVG.
            encoded='data:'+mime+';base64,'+base64.b64encode(payload).decode()
            svg,count=re.subn(r'\bhref\s*=\s*([\"\x27])'+re.escape(href)+r'\1',lambda _: 'href="'+encoded+'"',svg)
            if not count:raise ValueError('Validated raster reference could not be embedded')
            raster_records.append({**asset,'provenance':asset['creator']+'; '+asset['license']+'; '+asset['source']+'; '+asset['adaptation']})
        if layer['role']!='overlay' and not any(el.tag.rsplit('}',1)[-1] in ('path','rect','circle','ellipse','polygon','line','polyline','image') for el in doc.iter()):
            raise ValueError('A layer label is not scene geometry')
        # Explicit scope avoids SVG gradient/clip collisions across all simultaneous shots.
        for ident in re.findall(r'\bid=[\"\']([^\"\']+)[\"\']',svg):
            scoped=f'{scope}-{layer["id"]}-{ident}'
            svg=svg.replace(f'id="{ident}"',f'id="{scoped}"').replace(f"id='{ident}'",f"id='{scoped}'").replace(f'url(#{ident})',f'url(#{scoped})').replace(f'href="#{ident}"',f'href="#{scoped}"')
        start=svg.index('>')+1;end=svg.rfind('</svg>')
        target=overlays if layer['role']=='overlay' else bodies
        body=f'<g class="layer-{layer["id"]}">{svg[start:end]}</g>'
        target.append(body)
        if layer['role']=='background':backdrops.append(body)
        records.append({'file':str(path.relative_to(root)),'role':layer['role'],'id':layer['id'],
            'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'geometry_sha256':geometry_hash(path.read_text(),geometry_only=True),
            'drawing_sha256':geometry_hash(path.read_text()),'provenance':layer['provenance'],'raster_assets':raster_records})
    for contact in graph.get('contacts',[]):
        for key in ('target','support'):
            if not any(contact[key][1:] in c.split() for c in re.findall(r'class=[\"\']([^\"\']*)[\"\']',''.join(bodies))):
                raise ValueError('Scene contact target missing from actual physical layers')
    world='<g class="stage-world">'+''.join(bodies)+'</g>'
    if 'picture_viewport' in graph:
        import math
        bounds=graph['picture_viewport']
        if not isinstance(bounds,list) or len(bounds)!=4 or any(type(v) not in (int,float) or not math.isfinite(v) for v in bounds):
            raise ValueError('Picture viewport requires four finite native coordinates')
        x,y,vw,vh=bounds
        if x<0 or y<0 or vw<=0 or vh<=0 or x+vw>w or y+vh>h:
            raise ValueError('Picture viewport must remain inside the native scene')
        # Clip outside the animated world so camera movement cannot move the
        # viewport or place enlarged objects over fixed reading annotations.
        # A clip adds no fill, caption background, border or visible rectangle.
        ident=scope+'-picture-viewport'
        world='<g class="stage-world">'+''.join(b for b in bodies if b not in backdrops)+'</g>'
        world=f'<defs><clipPath id="{ident}"><rect x="{x}" y="{y}" width="{vw}" height="{vh}"/></clipPath></defs>'+''.join(backdrops)+f'<g clip-path="url(#{ident})">'+world+'</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'+world+''.join(overlays)+'</svg>',records


def compile_camera(graph,sid,start,duration,w,h):
    lens=graph.get('camera_path')
    if not lens:return []
    import json
    def state(view):
        x=w/2-w*view['cx']*view['zoom'];y=h/2-h*view['cy']*view['zoom']
        return {'attr':{'transform':f'translate({x} {y}) scale({view["zoom"]})'}}
    # Attribute matrices avoid GSAP re-deriving an SVG origin from a changing/negative bbox on reverse seek.
    before=state(lens['from']);after={**state(lens['to']),'duration':duration,'ease':'none','immediateRender':False}
    return [f'tl.fromTo({json.dumps("#"+sid+" .stage-world")},{json.dumps(before)},{json.dumps(after)},{start});']
