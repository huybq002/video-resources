"""Preproduction character-reference gate, without pretending hashes prove taste.

References must be real cached Internet sources. Authors record what they observed,
why the design fits this story and its reuse rights; native previews follow before
render. Historical productions without this opt-in are not retroactively rewritten.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def local(project,value):
    p=(project/value).resolve()
    if not p.is_relative_to(project.resolve()) or not p.is_file():raise ValueError('Character research needs a real cached file inside the project')
    return p

def text(value,label):
    if not isinstance(value,str) or len(value.strip())<12:raise ValueError('Character research needs concrete '+label)

def verify(project,require_preview=False):
    project=Path(project);record=json.loads((project/'character-research.json').read_text());summary=json.loads((project/'summary.json').read_text())
    if record.get('version')!=1 or record.get('summary_sha256')!=sha(project/'summary.json'):
        raise ValueError('Character research is absent, unsupported or belongs to another script')
    if record.get('content_id')!=summary.get('content_id') or record.get('language')!=summary.get('language','vi'):
        raise ValueError('Character research belongs to another production')
    text(record.get('story_fit'),'story-specific design rationale')
    refs=record.get('references');cast=record.get('cast')
    if not isinstance(refs,list) or not refs or not isinstance(cast,list) or not cast:raise ValueError('Research Internet references and the actual cast before drawing')
    seen=set()
    for ref in refs:
        if not isinstance(ref.get('id'),str) or ref['id'] in seen:raise ValueError('Character reference ids must be unique')
        seen.add(ref['id']);url=urlparse(ref.get('url',''))
        if url.scheme not in ('http','https') or not url.netloc:raise ValueError('Character reference needs its original Internet URL')
        if sha(local(project,ref['cached_file']))!=ref.get('sha256'):raise ValueError('Cached character reference changed')
        if ref.get('use') not in ('reference-only','reused-illustration'):raise ValueError('Declare reference-only versus reused illustration')
        if not isinstance(ref.get('observations'),list) or len(ref['observations'])<2:raise ValueError('Observe the appearance, not just a reference URL')
        for observation in ref['observations']:text(observation,'visible source observation')
        text(ref.get('creator'),'creator/source attribution')
        if ref['use']=='reused-illustration':
            if not ref.get('license') or not ref.get('license_url'):raise ValueError('Reused character art needs verified reuse rights')
            if sha(local(project,ref['license_file']))!=ref.get('license_sha256'):raise ValueError('Character license evidence changed')
    ids=set()
    for actor in cast:
        if not actor.get('id') or actor['id'] in ids:raise ValueError('Research each actual cast identity once')
        ids.add(actor['id'])
        if not actor.get('reference_ids') or not set(actor['reference_ids'])<=seen:raise ValueError('Bind cast decisions to reviewed Internet sources')
        for field in ('identity','silhouette','clothing','pose_support','scene_fit'):text(actor.get(field),field)
    if (project/'licensed-people.json').exists():
        people=json.loads((project/'licensed-people.json').read_text())
        needed={item.get('cast_id',item['instance'].removeprefix('person-')) for scene in people['scenes'] for item in scene['people']}
        if not needed<=ids:raise ValueError('Research is missing a character actually used in the video')
    if require_preview:
        previews=record.get('native_preview_review',[])
        if not previews:raise ValueError('Review native character placement before rendering')
        for item in previews:
            preview=local(project,item['file'])
            if sha(preview)!=item.get('sha256'):raise ValueError('Reviewed character preview changed')
            try:
                with Image.open(preview) as image:
                    if min(image.size)<200:raise ValueError('Character preview is too small for placement review')
                    image.verify()
            except (OSError,SyntaxError) as exc:
                raise ValueError('Character preview must be a real decodable image') from exc
            if not item.get('observations'):raise ValueError('Record what the character preview showed')
            for observation in item['observations']:text(observation,'native preview observation')
    return {'references':len(refs),'cast':len(cast),'preview_records':len(record.get('native_preview_review',[])),'sha256':sha(project/'character-research.json'),'limits':'Cached sources, author observations and preview hashes do not prove that research was read, visual appeal or acting quality.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('project',type=Path);p.add_argument('--require-preview',action='store_true');a=p.parse_args();print(json.dumps(verify(a.project,a.require_preview),ensure_ascii=False,indent=2))
