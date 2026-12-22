"""Package six independently verified, actually reviewed tidal-gravity exports."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/spaghettification';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file()
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/sample-license.json','piano-sample-license.json'),(ROOT/'reports/2026-12-07-spaghettification-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Mô hình lực thủy triều nguyên bản, biến dạng phóng đại; không phải mô phỏng số hay chuyến bay an toàn. Tranh ESO được phân biệt với quan sát ánh sáng.' if not en else 'AI narration. Original qualitative tidal-force diagrams, exaggerated deformation; not a numerical simulation or safe voyage. ESO artist impression is distinguished from observed light.'),'',('Nguồn:' if not en else 'Sources:')]+summary['sources']+['','https://openstax.org/books/astronomy-2e/pages/24-5-black-holes','','Chapters:']
 for i in [0,1,2,3,5,6,7,8,9,10,11]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','The inverse-cube gradient is a Newtonian approximation for a small test body; the horizon comparison assumes a nonrotating black hole and equal object length. Gravity still points inward in the absolute-frame schematic.','ESO/M. Kornmesser, eso2018a, artist impression. CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ ; scaled/reframed without recoloring; https://www.eso.org/public/news/eso2018/ . No endorsement.','Piano: original four-section tidal-gravity cue using Salamander Grand Piano by Alexander Holm, CC BY 3.0. Instrument samples decoded/resampled; see piano-sample-license.json.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Spaghettification — six native editions\n\n[ZIP](../Spaghettification_VI_EN_6_videos.zip)\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration: [VI](narration-vi.wav), [EN](narration-en.wav).\n\nNative portrait halves cover all master narration with exact PCM excerpts. See director-review.md for rejected iterations, actual reviewed sample scope and reading warnings. No continuous listening, owner approval or audience-retention claim.\n')
zp=r/'Spaghettification_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
