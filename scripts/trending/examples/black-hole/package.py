"""Package independently verified BlackHole delivery and check all archived bytes."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/black-hole';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file(),'Actual encoded picture review required before packaging'
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'media/manifest.json','media-manifest.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/sample-license.json','piano-sample-license.json'),(ROOT/'reports/2026-12-07-black-hole-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'','Giọng AI; mô phỏng NASA có ghi nguồn, không phải ảnh quan sát. Sơ đồ nón cục bộ dùng tọa độ qua chân trời; không phải đường ánh sáng toàn cục.' if not en else 'AI narration; credited NASA simulation, not telescope imagery. Local cones use horizon-regular coordinates and are not global light trajectories.','']+summary['sources']+['','Chapters:']
 for i in [0,2,3,5,6,7,9,10,11]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Giới hạn: hướng tương lai tới r=0 chỉ được giải thích cho mô hình Schwarzschild cổ điển không quay, không điện; không tuyên bố hiểu trạng thái vật chất tại kỳ dị.' if not en else 'Limit: the inward-to-r=0 explanation is restricted to the classical nonrotating uncharged Schwarzschild model; no claim about the actual state of matter at the singularity.','','NASA Goddard Space Flight Center/Jeremy Schnittman: 2019 black-hole visualization, first-frame extraction and native crops, original colors retained. NASA informational media use; no endorsement.','Piano: original arrangement with Salamander Grand Piano by Alexander Holm, CC BY 3.0.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# BlackHoles — six native editions\n\n'+''.join(f'- {x["file"]}: {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nTwo exact-PCM portrait halves per language cover the master narration, with measured silent ending holds. See director-review.md for actual encoded sample scope, reading-speed warnings and limits. No continuous listening or audience approval is claimed. Scientific/visual/piano attribution and AI disclosure are in descriptions and manifests.\n')
zp=r/'BlackHole_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
