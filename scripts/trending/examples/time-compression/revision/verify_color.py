"""Verify all six color exports, plus byte-identical approved narration and piano mix."""
import subprocess,json,sys,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[5]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 root=ROOT/'outputs/time-compression-color';old=ROOT/'outputs/time-compression-v2'
 subprocess.run([sys.executable,str(Path(__file__).with_name('verify.py')),'--root',str(root)],check=True)
 r=json.loads((root/'verification.json').read_text())
 for e in r['editions']:
  p=ROOT/e['project'];prior=old/e['language']/e['edition']/'project'
  for f in ('voiceover.wav','mix.wav','score.wav','timeline.json','summary.json'):
   assert sha(p/f)==sha(prior/f),'Color-only revision changed approved '+f
  assert all(item['asset'].endswith('-color') for scene in json.loads((p/'licensed-people.json').read_text())['scenes'] for item in scene['people'])
  e['approved_narration_score_mix_and_script_unchanged']=True
 r['code_sha256']['scripts/trending/episodes/time_compression_color.py']=sha(ROOT/'scripts/trending/episodes/time_compression_color.py')
 r['color_library_manifest_sha256']=sha(ROOT/'scripts/trending/assets/people/open-peeps-color/manifest.json')
 (root/'verification.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 print('Six colored editions verified; approved voice, piano mix, score, scripts and timing are byte-identical.')
if __name__=='__main__':main()
