"""Package six verified native cosmic size editions with auditable credits."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/cosmic-scale';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file()
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/sample-license.json','piano-sample-license.json'),(ROOT/'reports/2026-12-08-cosmic-scale-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Hình minh họa nguyên bản, phóng riêng để nhận diện; vị trí trên thước lôgarit biểu diễn kích thước. Đây là thang độ dài, không phải thời gian.' if not en else 'AI narration. Original schematic illustrations enlarged separately for recognition; log-ruler position encodes size. These are spatial lengths, not times.'),'',('Nguồn:' if not en else 'Sources:')]+summary['sources']+['https://science.nasa.gov/universe/galaxies/large-scale-structures/','','Chapters:']
 for i in range(12):
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Length definitions: electron has no assigned measured sphere diameter. Typical atom~0.1nm; selected eukaryotic cell20μm; representative adult height1.7m. Earth equatorial diameter12756km. Planet-region diameter2×Neptune mean orbital radius~60AU, not the whole Solar System. Oort shell hypothesized and distances compressed. Milky Way stellar disk~100000ly. Laniakea flow-defined extent160Mpc~4.94e24m, not a solid sphere or binding assertion. Nearly35 powers of ten compares atom to Laniakea. Midpoint depends on endpoints.','All video diagrams are original code drawings; reference images were viewed for research, not included. Galaxy flow illustration is not an observational data map.','Piano: original four-section scale-journey composition using Salamander Grand Piano by Alexander Holm, CC BY3.0 https://creativecommons.org/licenses/by/3.0/ . Samples decoded/resampled; see piano-sample-license.json.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Cosmic Scale — six native editions\n\n[ZIP](../Cosmic_Scale_VI_EN_6_videos.zip)\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration: [VI](narration-vi.wav), [EN](narration-en.wav).\n\nText-only captions/labels. Native portrait halves cover every master beat via exact PCM excerpts. See director-review.md for rejections, actual viewed encoded samples and limits. No continuous listening or audience-retention claim.\n')
zp=r/'Cosmic_Scale_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
