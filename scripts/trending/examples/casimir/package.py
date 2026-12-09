"""Package six verified Casimir editions with measured chapters and scientific limits."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/casimir';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file()
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'ambient-audio-check.json','ambient-audio-check.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/ambient-provenance.json','music-provenance.json'),(ROOT/'reports/2026-12-08-casimir-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Sơ đồ nguyên bản, khe hở được phóng đại. Đây không phải cảnh quay thí nghiệm hoặc dữ liệu đo.' if not en else 'AI narration. Original schematic animation with enlarged gaps, not experimental footage or measured data.'),'',('Nguồn:' if not en else 'Sources:')]+summary['sources']+['','Chapters:']
 for i in range(12):
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Scientific limits: the inverse-fourth pressure law and negative inverse-cube interaction energy are the perfect-conductor zero-temperature parallel-plate model. Modes are one-dimensional illustrative curves, not counted photons or a particle wind. Whole-system comparison includes exterior fields. Real material response, temperature, roughness and geometry matter. Bressi et al. (2002) inferred interaction from chromium-coated silicon cantilever frequency shifts at 0.5–3 micrometer separations, with electrostatic compensation. Qualitative readout/bias diagrams are not measured data. Attraction is not a proof of absolute vacuum energy or a free-energy cycle.','All diagram assets are original code drawings. Bressi apparatus Figure1 and SEM Figure2 were viewed for geometry research only, not reused in the video.','Music revision v2: original slow harmonic ambient synthesis, no piano samples, lead melody, drums or beat grid. Replaces owner-rejected piano v1. See music-provenance.json. Musical suitability requires owner listening.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Casimir effect — ambient music revision v2, six native editions\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration: [VI](narration-vi.wav), [EN](narration-en.wav). Text-only labels and bottom captions. Portrait halves preserve exact master PCM, with native drawings. Preview: preview-vi-ambient-25s.mp3 (mixed) and ambient-music-only-25s.mp3 (isolated). Read director-review.md for rejected versions and actual review limits. Music replaced with restrained beat-free ambient bed. Prior piano rejected by owner. No continuous listening or audience-retention claim.\n')
# Include a short actual mixed excerpt and the isolated bed for owner listening.
for source,name in [(r/'vi/youtube/project/output.mp4','preview-vi-ambient-25s.mp3'),(r/'vi/youtube/project/score.wav','ambient-music-only-25s.mp3')]:
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(source),'-t','25','-vn','-c:a','libmp3lame','-b:a','192k',str(d/name)],check=True)
zp=r/'Casimir_Ambient_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
