"""Picture-only colored-character revision of the reviewed time-compression edits."""
import sys,json,shutil,copy
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from licensed_people import illustration,LIBRARY,COLOR_LIBRARY,digest,verify_project
from compose import compose

def build(source,target):
 target.mkdir(parents=True,exist_ok=True)
 for name in ('research','music','auditions','publishing'):
  shutil.copytree(source/name,target/name,dirs_exist_ok=True)
 for name in ('production-plan.json','CREDITS.txt','thumbnail-en.png','thumbnail-vi.png'):
  shutil.copyfile(source/name,target/name)
 for lang in ('vi','en'):
  for cut in ('youtube','shorts/part-01','shorts/part-02'):
   old=source/lang/cut/'project';p=target/lang/cut/'project'
   def ignore(folder,names):
    return [n for n in names if n in ('delivery','viewing-boards','direction','scene-graph-browser','licensed-people','encoded-speech') or n in ('RENDER-COMPLETE','delivery.json','verified.json','editorial-observations.json') or n.startswith('output') or n.endswith('.log')]
   shutil.copytree(old,p,dirs_exist_ok=True,ignore=ignore)
   plan=json.loads((p/'input-plan.json').read_text());receipt=json.loads((p/'licensed-people.json').read_text());byshot={x['shot']:x for x in receipt['scenes']}
   research=json.loads((p/'character-research.json').read_text());res=p/'resources/color-characters';res.mkdir(parents=True,exist_ok=True)
   for name in ('manifest.json','CREDITS.md'):
    shutil.copyfile(COLOR_LIBRARY/name,res/name)
   research['references'].append({'id':'reviewed-color-adaptation','url':'https://www.openpeeps.com/','cached_file':str((res/'manifest.json').relative_to(p)),'sha256':digest(res/'manifest.json'),'creator':'Pablo Stanley; project-authored color adaptation','use':'reused-illustration','license':'CC0-1.0','license_url':'https://creativecommons.org/publicdomain/zero/1.0/','license_file':str((res/'CREDITS.md').relative_to(p)),'license_sha256':digest(res/'CREDITS.md'),'observations':['Reviewed teal woman, terracotta man and muted blue older adult color variants; skin and hands are separate from clothes.','Original pose geometry retained; same skin/hair/costume palette in each standing/seated pair.']})
   for actor in research['cast']:
    actor['reference_ids'].append('reviewed-color-adaptation');actor['clothing']+=' Color revision: teal Linh, terracotta friend, muted blue older adult; pair palettes remain stable.'
   research['story_fit']+=' Picture-only owner color revision: studied the actual color asset previews before replacing the licensed people.'
   # Already-viewed source native previews establish the selected palette; actual scene
   # browser previews are added and viewed separately before production rendering.
   prev=[]
   for ratio in ('landscape','portrait'):
    f=res/(ratio+'.png');shutil.copyfile(ROOT/f'outputs/character-color-preview/{ratio}.png',f)
    prev.append({'file':str(f.relative_to(p)),'sha256':digest(f),'observations':['Viewed the actual colored source asset sheet; standing/seated identities retain palette and original-ratio anatomy.','This is the source asset sheet, not scene contact/lighting approval; actual scene browser review follows.']})
   research['native_preview_review']=prev;(p/'character-research.json').write_text(json.dumps(research,ensure_ascii=False,indent=2)+'\n')
   for beats in plan['editions'].values():
    for shots in beats:
     for shot in shots:
      if shot['id'] not in byshot:continue
      scene=byshot[shot['id']];file=p/scene['file'];tree=ET.parse(file);r=tree.getroot();updated=[]
      for item in scene['people']:
       svg,new=illustration(item['asset']+'-color',*item['floor_anchor'],item['native_height'],facing=item['facing'],instance=item['instance'])
       node=next(n for n in r.iter() if item['instance'] in n.get('class','').split());parent=next(n for n in r.iter() if node in list(n));at=list(parent).index(node);parent.remove(node);replacement=ET.fromstring(svg);parent.insert(at,replacement)
       for k in ('cast_id',):
        if k in item:new[k]=item[k]
       new['transform']=replacement.get('transform');updated.append(new)
      tree.write(file,encoding='unicode');scene['people']=updated;scene['sha256']=digest(file);shot['licensed_people']=copy.deepcopy(updated)
   # The analytical field is not a night scene. Increase its background light to
   # separate dark trousers; keep physical daylight/dusk/night sets as authored.
   for f in (p/'resources').rglob('*.svg'):
    s=f.read_text()
    if '#213b4b' in s and f.parent.name in byshot:
     for oldcol,newcol in [('#213b4b','#526879'),('#2b4958','#607a89'),('#18303e','#344854'),('#3b5c69','#79909a')]:s=s.replace(oldcol,newcol)
     f.write_text(s)
     fg=f.parent/'foreground.svg'
     if fg.exists():fg.write_text(fg.read_text().replace('#18303e','#344854'))
   for scene in receipt['scenes']:scene['sha256']=digest(p/scene['file'])
   receipt['manifest_sha256']=digest(COLOR_LIBRARY/'manifest.json')
   (p/'licensed-people.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
   (p/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
   compose(p/'summary.json',p,p/'input-plan.json',old/'assets/gsap.min.js' if (old/'assets/gsap.min.js').exists() else None)
   verify_project(p)
   assert digest(p/'voiceover.wav')==digest(old/'voiceover.wav')
   print('COLOR_COMPOSED',lang,cut,flush=True)
if __name__=='__main__':build(ROOT/'outputs/time-compression-v2',ROOT/'outputs/time-compression-color')
