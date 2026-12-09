"""Package the six independently checked light-travel-time editions."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/lookback-time';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file()
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'audio-check.json','audio-check.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/provenance.json','music-provenance.json'),(ROOT/'reports/2026-12-08-lookback-time-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Ảnh Webb quan sát thật kết hợp sơ đồ nguyên bản. Màu ảnh được gán từ các bộ lọc hồng ngoại.' if not en else 'AI narration. Actual Webb imagery with original explanatory animation. Image colors are assigned from infrared filters.'),'',('Nguồn:' if not en else 'Sources:')]+summary['sources']+['','Chapters:']
 for i in range(12):
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Scientific limits: the Sun example uses approximate mean Earth distance and the vacuum speed of light. Four-light-year stationary-star and ten-billion-year travel examples are hypothetical. A light-year is distance; cosmological lookback time and present distance differ and depend on expansion history. Spectral lines and expansion grids are qualitative schematics, not measured spectra. The 4.6-billion-year lookback applies to the SMACS0723 cluster in the 2022 Webb first deep field, not every source in that image. Population comparisons are not time-lapse views of one galaxy.','Image: NASA, ESA, CSA, and STScI. https://esawebb.org/images/weic2209a/ — CC BY4.0 https://creativecommons.org/licenses/by/4.0/ . Adaptation: downsampled and cropped for native aspect layouts; assigned filter colors preserved. Visible credits accompany the image.','Music: original sparse soft resonant gestures, cue-directed with long quiet intervals; no external recordings, piano samples, continuous organ or beat grid. See music-provenance.json. Technical checks do not establish musical suitability; actual previews are included for listening.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Looking deep into space is looking into the past\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration: [VI](narration-vi.wav), [EN](narration-en.wav). Text-only annotations and bottom captions. Portrait halves retain exact master PCM; each has native drawings. Mixed and music-only 25s previews are included. Read director-review.md for rejected iterations, actual review scope and remaining limits. No continuous listening or audience-retention claim.\n')
for source,name in [(r/'vi/youtube/project/output.mp4','preview-vi-mixed-25s.mp3'),(r/'vi/youtube/project/score.wav','music-only-25s.mp3')]:
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(source),'-t','25','-vn','-c:a','libmp3lame','-b:a','192k',str(d/name)],check=True)
zp=r/'Lookback_Time_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
