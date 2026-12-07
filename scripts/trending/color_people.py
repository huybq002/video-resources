"""Build reviewed color derivatives of the pinned CC0 still illustrations.

Offline authoring utility (Pillow, NumPy, SciPy, Inkscape). Runtime needs only SVG.
Original curves/transforms remain intact. Reviewed connected white regions receive
vector color masks; the 1000-pixel reference is for segmentation, not final output.
"""
import copy,json,hashlib,shutil,subprocess,tempfile
from pathlib import Path
import xml.etree.ElementTree as ET

BASE=Path(__file__).parent/'assets/people/open-peeps'
OUT=BASE.parent/'open-peeps-color'
PALETTES={
 'linh':{'skin':'#E9B58F','hair':'#43302D','shirt':'#327B83','inner':'#F4E4CA','shoes':'#F4E4CA'},
 'friend':{'skin':'#C98C64','hair':'#392D27','shirt':'#BE6949','inner':'#F4E4CA','shoes':'#E5D2AD'},
 'older':{'skin':'#DAAA82','hair':'#BDC5CC','shirt':'#617C9F','inner':'#F4E4CA','shoes':'#DDE4E8'},
}
# Region numbers were selected by actually viewing the labeled source pose sheet.
REGIONS={
 'linh-standing':{'shirt':[4,9],'shoes':[12,13,14,15]},
 'linh-seated':{'shirt':[2,3,4,7,12],'inner':[6,8,9,10,11],'shoes':[22,25,26]},
 'friend-standing':{'shirt':[2,3,4,5,6],'shoes':[11,12,13,15]},
 'friend-seated':{'shirt':[2,3,4,6,12],'inner':[5,7,8,9,10],'shoes':[20,22,23]},
 'older-standing':{'hair':[1],'shirt':[4,5,6,7,8],'shoes':[13,14,15,17]},
 'older-seated':{'hair':[1],'shirt':[4,5,6,8,13],'inner':[7,9,10,11,12],'shoes':[21,23,24]},
}

def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def mask_path(mask):
 """Merge identical pixel runs vertically into vector rectangles."""
 import numpy as np
 active={};rects=[]
 for y,row in enumerate(mask):
  edges=np.flatnonzero(np.diff(np.r_[False,row,False]));runs={tuple(v) for v in edges.reshape(-1,2)}
  for key,start in list(active.items()):
   if key not in runs:rects.append((*key,start,y));del active[key]
  for key in runs:active.setdefault(key,y)
 for key,start in active.items():rects.append((*key,start,len(mask)))
 return ''.join(f'M{x0} {y0}H{x1}V{y1}H{x0}Z' for x0,x1,y0,y1 in rects)

def build():
 import numpy as np
 from PIL import Image
 from scipy import ndimage as ndi
 ET.register_namespace('','http://www.w3.org/2000/svg');OUT.mkdir(parents=True,exist_ok=True)
 base=json.loads((BASE/'manifest.json').read_text());entries=[];sources=[]
 for item in base['assets']:
  name=item['id'];palette=PALETTES[name.split('-')[0]];source=BASE/item['file']
  dest=OUT/'source'/item['file'];dest.parent.mkdir(exist_ok=True);shutil.copyfile(source,dest)
  sources.append({'file':str(dest.relative_to(OUT)),'sha256':digest(dest),'url':base['official_url'],'note':'Composed source pinned by the original local manifest; component URLs remain in source/original-manifest.json.'})
  with tempfile.TemporaryDirectory() as t:
   png=Path(t)/'source.png';subprocess.run(['inkscape',str(source),'--export-height=1000',f'--export-filename={png}'],capture_output=True,check=True)
   a=np.array(Image.open(png).convert('RGBA'));labels,n=ndi.label((a[:,:,:3].min(axis=2)>220)&(a[:,:,3]>200))
  tree=ET.parse(source).getroot()
  # Preserve all original contour data and change only paint attributes.
  for node in tree.iter():
   if node.get('fill')=='#fff':node.set('fill',palette['skin'])
   if node.get('fill')=='#000':node.set('fill','#263447')
  for node in tree.iter():
   if node.get('id','').startswith('head/'):
    for child in node:
     if child.get('fill')=='#263447':child.set('fill',palette['hair'] if name.split('-')[0]!='older' else '#263447')
  x,y,w,h=item['view_box'];group=ET.SubElement(tree,'{http://www.w3.org/2000/svg}g',{'transform':f'translate({x} {y}) scale({w/a.shape[1]} {h/a.shape[0]})','data-color-regions':'reviewed-1000px-white-interiors'})
  for role,ids in REGIONS[name].items():
   mask=np.isin(labels,ids)
   ET.SubElement(group,'{http://www.w3.org/2000/svg}path',{'d':mask_path(mask),'fill':palette[role]})
  target=OUT/(name+'-color.svg');target.write_text(ET.tostring(tree,encoding='unicode'))
  entry=copy.deepcopy(item);entry.update(id=name+'-color',file=target.name,sha256=digest(target),sources=['source/'+item['file']],palette=palette,modifications='Original contour geometry retained; paint changed and reviewed segmented interior vector color masks added. No limb deformation.');entries.append(entry)
 for name in ('manifest.json','license-evidence.html','CREDITS.md'):
  dest=OUT/'source'/('original-manifest.json' if name=='manifest.json' else name);shutil.copyfile(BASE/name,dest)
  sources.append({'file':str(dest.relative_to(OUT)),'sha256':digest(dest),'url':base['license_url'] if name=='license-evidence.html' else base['official_url']})
 manifest={k:copy.deepcopy(v) for k,v in base.items() if k not in ('assets','sources')}
 manifest.update(collection='Open Peeps — reviewed color derivatives',sources=sources,assets=entries,color_method='Original source curves plus reviewed vector interior masks; authoring raster height 1000 px. Original monochrome manifest and files unchanged.')
 (OUT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (OUT/'CREDITS.md').write_text('Open Peeps — Pablo Stanley (CC0-1.0).\nOfficial collection: https://www.openpeeps.com/\nLicense: https://creativecommons.org/publicdomain/zero/1.0/\nColor adaptations: project-authored paint and interior vector masks; no contour deformation.\nOriginal component provenance is pinned in source/original-manifest.json.\n')
 print('Built',len(entries),'color SVG assets in',OUT)

if __name__=='__main__':build()
