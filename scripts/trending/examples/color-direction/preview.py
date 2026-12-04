"""Silent still comparison only: no production audio, video or artistic approval."""
import importlib.util,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path.insert(0,str(ROOT/'scripts/trending'))
from color_direction import paper_evidence,validate
spec=importlib.util.spec_from_file_location('sky',ROOT/'scripts/trending/episodes/skyquakes.py');sky=importlib.util.module_from_spec(spec);spec.loader.exec_module(sky)
out=ROOT/'outputs/research/color-2026-12-04/proof';out.mkdir(exist_ok=True)
records=[]
for fmt in ('youtube','tiktok'):
 for beat in (0,5,15,19,22,31):
  s=sky.drawing(beat,fmt,'vi')
  plan=paper_evidence('A bright analytical workspace separates evidence from the preceding outdoor observation.')
  if beat==0:
   plan.update(name='indigo-night',reason='Night remains dark, with violet distance and warm windows.')
   plan['roles']={'background':{'#102735':'#201d38','#1c4352':'#383257','#294d59':'#4b4164','#203943':'#2b2744'},'foreground':{'#132d3a':'#211e32','#263e48':'#343043'}}
  elif beat==19:
   plan.update(name='open-ocean',reason='Daytime sea has clear azure depth; pressure accents retain their meaning.')
   plan['roles']={'background':{'#527e96':'#18445d','#245d77':'#226d94','#438697':'#65b0c4','#abc6be':'#eff8f6'},'foreground':{'#153e55':'#164e72'}}
  elif beat==22:
   plan.update(name='warm-earth-section',reason='Earth layers use material ochres against a light neutral sky, separate from sea/air.')
   plan['roles']={'background':{'#527e96':'#f0e7da','#c2ae87':'#d1ab77','#b2aa8d':'#bd8e64','#8f9a80':'#997457'},'foreground':{}}
  elif beat==31:
   plan.update(name='peach-dawn',reason='Warm dawn resolves the cold opening without changing evidence marker colors.')
   plan['roles']={'background':{'#93b5b2':'#f1d5b9','#467b83':'#b4b6a2','#687d75':'#b49b83','#475a54':'#766d66','#6a8c87':'#b9a698'},'foreground':{'#375b60':'#8b8175'}}
  if beat in (0,19,22,31):
   plan['context']={'mode':'physical','time':'night' if beat==0 else 'dawn' if beat==31 else 'day','light_source':'Moon and lit windows' if beat==0 else 'Rising sun after the explicit dawn transition' if beat==31 else 'Daylight; schematic overlays are not time changes','sky_colors':['#201d38'] if beat==0 else ['#18445d'] if beat==19 else ['#f0e7da'] if beat==22 else ['#f1d5b9']}
  validate(plan)
  for version in ('before','after'):
   if version=='after':
    s.color_direction=plan
    if beat==15:
     # The brighter gap between the two evidence panes needs its own label backing.
     s.action=sky.rect(s.x-330,s.y-335,660,85,'#252b31',8)+s.action
   graph=s.write(out,f'{fmt}-{beat}-{version}','Original state','Illustrative next state','Silent color comparison')
   layers=''.join((out/l['svg_asset']).read_text().split('>',1)[1].rsplit('</svg>',1)[0] for l in graph['layers'])
   name=f'{fmt}-{beat}-{version}.html';(out/name).write_text(f'<html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}">{layers}</svg></body></html>')
   records.append({'file':name,'width':s.w,'height':s.h,'beat':beat,'version':version,'look':plan['name'],'reason':plan['reason']})
(out/'index.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
