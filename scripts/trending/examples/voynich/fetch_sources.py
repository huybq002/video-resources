#!/usr/bin/env python3
"""Retrieve cited primary sources and reproducible public-domain scan derivatives.
Run with the production Python environment plus pymupdf. No generated illustrations.
"""
import argparse,hashlib,json,urllib.request
from pathlib import Path

PAGES={'cover':2,'botanical':21,'plant':11,'roots':71,'astral':126,'bathing':151,'jars':176,'text':191,'edge':211}
PDF_URL='https://archive.org/download/voynich_MS_408/voynich.pdf'
PDF_MD5='215bf62d5d136e1c8f5f5bcb4d316b33'
SOURCES={
 'yale-highlight.html':'https://beinecke.library.yale.edu/collections/highlights/voynich-manuscript',
 'record.html':'https://pre1600ms.beinecke.library.yale.edu/docs/pre1600.ms408.HTM',
 'materials.pdf':'https://library.yale.edu/sites/default/files/2026-06/voynich_analysis.pdf',
 'archive.json':'https://archive.org/metadata/voynich_MS_408',
 'manuscript.pdf':PDF_URL,
}

def main():
 import pymupdf
 import numpy as np
 from PIL import Image
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,default=Path('outputs/voynich/research'));args=p.parse_args();root=args.output;root.mkdir(parents=True,exist_ok=True)
 for name,url in SOURCES.items():
  target=root/name
  if not target.is_file():
   part=target.with_suffix(target.suffix+'.download')
   with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'VoynichDocumentaryResearch/1.0'}),timeout=90) as response,part.open('wb') as out:
    while chunk:=response.read(1024*1024):out.write(chunk)
   part.replace(target)
 pdf=root/'manuscript.pdf'
 if hashlib.md5(pdf.read_bytes()).hexdigest()!=PDF_MD5:raise ValueError('Source PDF differs from the researched Archive copy; inspect before using')
 doc=pymupdf.open(pdf);out=root/'images';out.mkdir(exist_ok=True);items=[]
 for name,n in PAGES.items():
  pix=doc[n-1].get_pixmap(matrix=pymupdf.Matrix(2,2));im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
  im=im.crop((int(im.width*.065),int(im.height*.13),int(im.width*.935),int(im.height*.88)));im.thumbnail((1050,1400))
  # Match the reviewed derivative, including the first JPEG stage.
  import io
  stage=io.BytesIO();im.save(stage,format='JPEG',quality=86);stage.seek(0);im=Image.open(stage).convert('RGB')
  rows=np.where((np.array(im).mean(2)<242).mean(1)>.55)[0]
  if len(rows):im=im.crop((0,int(rows[0]),im.width,int(rows[-1])+1))
  cols=np.where((np.array(im).mean(2)<242).mean(0)>.55)[0]
  if len(cols):im=im.crop((int(cols[0]),0,int(cols[-1])+1,im.height))
  target=out/(name+'.jpg');im.save(target,quality=88)
  items.append({'file':f'images/{name}.jpg','pdf_page':n,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'source':PDF_URL,'rights':'Public Domain Mark 1.0 recorded by Archive.org; original Yale Beinecke scans of a public-domain manuscript.','derivative':'Photo-area crop excludes PDF white margins and printed scan captions; no manuscript ink added or reconstructed.'})
 (root/'asset-provenance.json').write_text(json.dumps({'manuscript_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'assets':items,'report':'McCrone 1 April 2009 first page inspected as scientific source, not decorative footage.'},indent=2)+'\n')
 print('Retrieved sources and extracted',len(items),'authenticated photo crops. View snapshots before production.')

if __name__=='__main__':main()
