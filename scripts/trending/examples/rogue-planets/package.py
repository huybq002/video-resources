"""Package independently verified Rogue Planets editions, checking every ZIP entry."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/rogue-planets';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file(),'Actual encoded picture review required before packaging'
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/ambient-provenance.json','soundtrack-provenance.json'),(ROOT/'reports/2026-12-08-rogue-planets-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'','Giọng AI; tranh minh họa và sơ đồ gốc, không phải cảnh quay hành tinh thật. Độ sáng tranh được tăng để thấy vật thể. Mặt cắt, khí quyển và nước lỏng là mô hình giả định.' if not en else 'AI narration; original artist views and schematic models, not real planetary footage. Artist-view brightness enhanced. Interiors, hydrogen and water layers are hypothetical models.','']+list(dict.fromkeys(summary['sources']+[a['url'] for a in v['source_ledger']['sources']]))+['','Chapters:']
 for i in [0,1,3,4,5,6,7,8,9,10,11]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Giới hạn: khí quyển dày không phổ biến chắc chắn; lõi ấm không bảo đảm bề mặt ấm. Nước lỏng có điều kiện theo mô hình, chưa quan sát đại dương/sự sống. Thiếu tín hiệu sao chủ chưa luôn loại trừ quỹ đạo rộng.' if not en else 'Limits: thick atmospheres are not universal; interior warmth does not guarantee a warm surface. Liquid water is conditional model potential, not an observed rogue ocean or life. An undetected host does not always rule out a wide orbit.','','Visuals: original cloud-globe, rocky sections, hydrogen radiative transport, line-of-sight, synthetic light curve and unresolved infrared fields. Reference study only: ESO/M. Kornmesser/S. Guisard artwork and ESO survey, NASA Earth Interior Graphic and lunar terrain analog PIA00405, Mroz et al. 2020 figure; no external image pixels reused.','Music: original Interstellar Thermal Reserve, deterministic additive synthesis with four narration-cue sections. No external samples, recordings or existing song. Ambient is non-diegetic, not real sound in space.','Review: chronological encoded samples and independent technical verification; no continuous listening or subjective music approval claimed.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'content_id':'rogue-planets-2026-12-08','editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Rogue Planets — six native editions\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nEach language has a full master and two native portrait exact-PCM excerpts covering all narration. See director-review.md for rejected iterations, encoded sample scope, remaining reading-speed warnings and listening limits. Text-only annotations and bottom captions; original cue-directed spacious ambient score. Scientific/visual/music provenance and AI disclosure in descriptions and source ledger.\n')
expected={'vi-master.mp4','vi-part-01.mp4','vi-part-02.mp4','en-master.mp4','en-part-01.mp4','en-part-02.mp4'};assert {x['file'] for x in records}==expected
zp=r/'Rogue_Planets_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 assert {n for n in z.namelist() if n.endswith('.mp4')}==expected
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
