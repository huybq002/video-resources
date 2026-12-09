"""Package independently verified Superfluid delivery and check all archived bytes."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/superfluid';d=r/'final-ambient-v2';d.mkdir(exist_ok=True)
(d/'piano-sample-license.json').unlink(missing_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file(),'Actual encoded picture review required before packaging'
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/ambient-provenance.json','soundtrack-provenance.json'),(ROOT/'reports/2026-12-08-superfluid-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'','Giọng AI; minh họa gốc có giản lược, độ dày và màu màng được phóng đại, không phải cảnh thí nghiệm thật.' if not en else 'AI narration; original qualitative illustrations with exaggerated film thickness/color, not recorded experiments.','']+list(dict.fromkeys(summary['sources']+[a['url'] for a in v['source_ledger']['sources']]))+['','Chapters:']
 for i in [0,2,3,5,6,7,9,10,11]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Giới hạn: điều kiện áp suất hơi bão hòa, thành phần thường ở nhiệt độ hữu hạn, tốc độ tới hạn; không phải chuyển động vĩnh cửu.' if not en else 'Limits: saturated-vapor-pressure transition, finite-temperature normal component, critical flow and cryogenic driving conditions; no perpetual motion.','','Original researched cryostat, glass and magnified film illustrations; no external image pixels reused.','Soundtrack: original restrained cold-lab ambient synthesis; no external samples or recordings.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Superfluid Helium — ambient music revision, six native editions\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nTwo exact-PCM portrait halves per language cover the master narration, with measured silent ending holds. See director-review.md for actual encoded sample scope, reading-speed warnings and limits. No continuous listening or audience approval is claimed. Scientific/visual/soundtrack provenance and AI disclosure are in descriptions and manifests.\n')
zp=r/'Superfluid_ambient_v2_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
