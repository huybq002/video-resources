"""Package only the four independently verified, actually viewed final editions."""
from pathlib import Path
import json,shutil,hashlib,zipfile,subprocess
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/derinkuyu';v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==4
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();d=r/'final';d.mkdir(exist_ok=True);rows=[]
for a in v['editions']:
 p=r/a['language']/a['edition']/'project';name=a['language']+('-master.mp4' if a['edition']=='youtube' else '-portrait.mp4');assert h(p/'output.mp4')==a['sha256'];shutil.copyfile(p/'output.mp4',d/name);rows.append({**a,'file':name})
for name in ['verification.json','BRIEF.md','revision-log.json']:shutil.copyfile(r/name,d/name)
for name in ['source-ledger.json','scene-research.md','photo-credits.md','licensed-photo-review.md','astique-assets.json']:shutil.copyfile(r/'research'/name,d/name)
report=ROOT/'reports/2026-12-09-derinkuyu-director-review.md';assert report.exists();shutil.copyfile(report,d/'director-review.md')
for lang in ['vi','en']:
 p=r/lang/'youtube/project';subprocess.run(['ffmpeg','-v','error','-y','-ss','4','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
 s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());lines=[s['title'],'','AI narration; licensed contemporary field photography and original simplified functional diagrams, not survey plans or1963 footage. The official source describes eight levels. Popular18/20000 and1963 wall anecdote are distinguished from verified measurements; this research did not confirm the anecdote details or inside-only lock.','Source: '+s['sources'][0],'Visuals: field photographs by astique, CC BY-SA2.0, cropped/resized; source links and full attribution in photo-credits.md. Original functional diagrams after Turkish Culture Portal study. Final audiovisual adaptations: CC BY-SA4.0.','Music: original Carved Refuge, synthetic damped chamber plucks and sparse56bpm wood-like pulse, newly composed for this episode; no external samples. No claim of period-authentic instruments.','Captions/annotations: text only, no background panels.','Review: sampled encoded pictures, independent decoding/integrity checks; not continuous playback/listening.','']
 import importlib.util
 spec=importlib.util.spec_from_file_location('author',ROOT/'scripts/trending/examples/derinkuyu/author.py');A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
 for i,c in enumerate(t['cues']):
  sec=int(c['startMs']/1000);lines.append(f'{sec//60:02d}:{sec%60:02d} '+A.HEAD[i][lang=='en'])
 (d/f'description-{lang}.txt').write_text('\n'.join(lines)+'\n')
 # Actual listening alternatives; no claim that this environment heard them.
 for kind,audio in [('voice','voiceover.wav'),('music','score.wav'),('mix','mix.wav')]:subprocess.run(['ffmpeg','-v','error','-y','-i',str(p/audio),'-t','25','-c:a','libmp3lame','-q:a','3',str(d/f'preview-{lang}-{kind}.mp3')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':rows},indent=2)+'\n');(d/'README.md').write_text('# Derinkuyu — four full native editions\n\n'+''.join(f'- [{a["file"]}]({a["file"]}): {a["duration"]:.3f}s\n' for a in rows)+'\nSame full narration PCM/timeline across each language’s two aspects. Licensed contemporary field photography plus original diagrams. Final audiovisual adaptations CC BY-SA4.0; see photo-credits.md for sources. Original topic-specific music; voice/music/mix listening previews included. See director-review.md for actual rejected iterations, review scope and remaining warnings.\n')
zp=r/'Derinkuyu_VI_EN_4_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 assert len([n for n in z.namelist() if n.endswith('.mp4')])==4
 for p in d.iterdir():assert hashlib.sha256(z.read(p.name)).hexdigest()==h(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':h(zp),'CRC':'passed','entry_sha256':{p.name:h(p) for p in d.iterdir()}},indent=2)+'\n');print(zp)
