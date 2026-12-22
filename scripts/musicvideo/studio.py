"""Run reusable picture repetition gates for an authored Cairo MV module."""
import argparse,importlib.util,json
from pathlib import Path
from PIL import Image
from shot_audit import audit,write_receipt
import hashlib

def load_episode(path):
 spec=importlib.util.spec_from_file_location('authored_mv',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def preflight(m,portrait,out):
 images=[]
 for shot in m.SHOTS:
  surface=m.draw((shot['start']+shot['end'])/2,portrait)
  images.append(Image.frombuffer('RGB',(surface.get_width(),surface.get_height()),bytes(surface.get_data()),'raw','BGRX',surface.get_stride(),1))
 result=audit(m.SHOTS,images)
 return write_receipt(out,result,sources=m.SOURCES if hasattr(m,'SOURCES') else [m.__file__])

def verify_bindings(receipt):
 for entry in receipt['sources']+receipt.get('videos',[]):
  with Path(entry['file']).open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
  if digest!=entry['sha256']:raise ValueError(f"stale picture audit: {entry['file']}")

def encoded(m,receipt,out):
 for suffix in ['16x9','9x16']:
  gate=json.loads((m.P/'analysis'/f'preflight-{suffix}.json').read_text())
  verify_bindings(gate)
  if not gate['passed']:raise ValueError('preflight repetition gate did not pass')
 receipt=json.loads(Path(receipt).read_text());results=[];videos=[]
 for edition in receipt['editions']:
  with Path(edition['file']).open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
  if digest!=edition['sha256']:raise ValueError('video changed since verification')
  folder=Path(edition['sheets'][0]).parent
  images=[Image.open(folder/f'{i:02d}-mid.jpg') for i in range(len(m.SHOTS))]
  result=audit(m.SHOTS,images);result['video']=edition['file'];results.append(result);videos.append(edition['file'])
 result={'passed':all(r['passed'] for r in results),'editions':results,'scope':'encoded picture comparison, not editorial approval'}
 return write_receipt(out,result,sources=m.SOURCES,videos=videos)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['preflight','encoded']);p.add_argument('--episode',required=True);p.add_argument('--out',required=True);p.add_argument('--portrait',action='store_true');p.add_argument('--verification');a=p.parse_args();m=load_episode(a.episode)
 if a.command=='preflight':r=preflight(m,a.portrait,a.out)
 else:
  if not a.verification:p.error('encoded requires --verification')
  r=encoded(m,a.verification,a.out)
 print(json.dumps(r,indent=2));raise SystemExit(0 if r['passed'] else 2)
