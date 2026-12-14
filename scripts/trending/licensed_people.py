"""Pinned CC0 static people, with uniform scale and explicit floor/seat placement.

A still illustration never claims articulated acting. Author the explanatory action
in a separate shot rather than deforming these limbs or implying lip synchronization.
"""
import hashlib
import html
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ET.register_namespace('', 'http://www.w3.org/2000/svg')

LIBRARY=Path(__file__).parent/'assets/people/open-peeps'
COLOR_LIBRARY=LIBRARY.parent/'open-peeps-color'
# Neutral names let a new story assign its own identities, rather than inheriting
# the example episode's names. Existing IDs remain stable for approved receipts.
ALIASES={f'{name}-{stance}':f'{original}-{stance}'
         for name,original in [('adult-woman','linh'),('adult-man','friend'),('older-adult','older')]
         for stance in ('standing','seated')}

ALIASES.update({name+'-color':asset+'-color' for name,asset in list(ALIASES.items())})

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def catalogue(root=LIBRARY):
    root=Path(root);data=json.loads((root/'manifest.json').read_text())
    if data.get('license')!='CC0-1.0':raise ValueError('Character library requires its reviewed license')
    for item in data['sources']+data['assets']:
        p=(root/item['file']).resolve()
        if not p.is_relative_to(root.resolve()) or digest(p)!=item['sha256']:
            raise ValueError('Character source or derivative changed without provenance review')
    return data

def illustration(asset_id,x,floor,height,*,facing='right',root=LIBRARY,instance='person'):
    """Return native SVG plus a placement receipt. All coordinates are native pixels."""
    if not all(math.isfinite(v) for v in (x,floor,height)) or height<=0:
        raise ValueError('Finite position and positive illustration height required')
    if facing not in ('left','right') or not re.fullmatch(r'[a-zA-Z][\w-]*',instance):
        raise ValueError('Invalid facing or instance identifier')
    asset_id=ALIASES.get(asset_id,asset_id)
    if Path(root)==LIBRARY and asset_id.endswith('-color'):root=COLOR_LIBRARY
    data=catalogue(root);item=next((v for v in data['assets'] if v['id']==asset_id),None)
    if item is None:raise ValueError('Unknown pinned illustration')
    tree=ET.parse(Path(root)/item['file']).getroot()
    for node in tree.iter():
        if node.tag.split('}')[-1] not in {'svg','g','path','title'}:
            raise ValueError('Illustration contains an unsupported SVG element')
        for key,value in node.attrib.items():
            if key.startswith('on') or 'href' in key or 'url(' in value.lower():raise ValueError('External or active SVG content is forbidden')
        node.attrib.pop('id',None)
    bx,by,bw,bh=item['view_box'];scale=height/bh;flip=-1 if facing=='left' else 1
    body=''.join(ET.tostring(n,encoding='unicode') for n in tree if not n.tag.endswith('title'))
    transform=f'translate({x:.6f} {floor:.6f}) scale({flip*scale:.9f} {scale:.9f}) translate({-(bx+bw/2):.6f} {-(by+bh):.6f})'
    svg=f'<g class="licensed-person {instance}" data-person="{html.escape(asset_id)}" data-static="true" transform="{transform}">{body}</g>'
    return svg,{'asset':asset_id,'sha256':item['sha256'],'manifest_sha256':digest(Path(root)/'manifest.json'),'floor_anchor':[x,floor],'native_height':height,'uniform_scale':scale,'facing':facing,'instance':instance,'stance':item['stance'],'motion':'static illustration; no skeletal or hand-contact claim','license':data['license'],'creator':data['creator'],'official_url':data['official_url']}

def verify_project(project):
    """Bind every credited visible person to the source asset and actual action SVG."""
    project=Path(project);receipt=json.loads((project/'licensed-people.json').read_text());catalogue()
    valid_manifests={digest(LIBRARY/'manifest.json')}
    if any(item['asset'].endswith('-color') for scene in receipt['scenes'] for item in scene['people']):
        catalogue(COLOR_LIBRARY);valid_manifests.add(digest(COLOR_LIBRARY/'manifest.json'))
    if receipt['manifest_sha256'] not in valid_manifests:raise ValueError('Stale character provenance')
    for scene in receipt['scenes']:
        p=project/scene['file']
        if digest(p)!=scene['sha256']:raise ValueError('Character scene changed after review')
        r=ET.parse(p).getroot()
        for item in scene['people']:
            nodes=[n for n in r.iter() if item['instance'] in n.get('class','').split()]
            if len(nodes)!=1 or nodes[0].get('data-person')!=item['asset']:raise ValueError('Missing or substituted character')
            if nodes[0].get('transform')!=item['transform']:raise ValueError('Character placement no longer matches floor anchor')
            expected,source=illustration(item['asset'],*item['floor_anchor'],item['native_height'],facing=item['facing'],instance=item['instance'])
            if source['manifest_sha256']!=item.get('manifest_sha256',receipt['manifest_sha256']):raise ValueError('Character palette/source manifest changed')
            if source['sha256']!=item['sha256']:raise ValueError('Character provenance differs from the pinned asset')
            def structure(node):
                return (node.tag.split('}')[-1],dict(node.attrib),tuple(structure(child) for child in node))
            if structure(nodes[0])!=structure(ET.fromstring(expected)):
                raise ValueError('Visible character differs from its licensed illustration or uniform placement')
    return {'scenes':len(receipt['scenes']),'people':sum(len(x['people']) for x in receipt['scenes']),'license':'CC0-1.0','manifest_sha256':receipt['manifest_sha256']}

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['list'])
    parser.parse_args();data=catalogue()
    print(json.dumps({'collection':data['collection'],'creator':data['creator'],
                      'license':data['license'],'available':ALIASES},ensure_ascii=False,indent=2))
