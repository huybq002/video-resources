"""Package four independently checked full native Methuselah editions."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/methuselah';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file()
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==4
for src,dst in [(r/'verification.json','verification.json'),(r/'audio-check.json','audio-check.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/provenance.json','music-provenance.json'),(ROOT/'reports/2026-12-09-methuselah-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[s['title'],'',('Giọng đọc AI. Hình và sơ đồ nguyên bản mang tính minh họa; không phải ảnh bề mặt sao hay dữ liệu phổ/dao động đo được.' if not en else 'AI narration. Original qualitative illustrations; not resolved stellar imagery or reproduced measured spectra/oscillations.'),'',('Nguồn:' if not en else 'Sources:')]+s['sources']+['','Chapters:']
 for i in range(12):
  sec=int(t['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Scientific limits: NASA2013 and Bond2013 report a rounded14.5±0.8 Gyr total uncertainty;14.46±0.31 Gyr is parallax-only. The total interval13.7–15.3 overlaps the approximate13.8 Gyr cosmological age, but uncertainties are not hard boundaries. Lundkvist et al.2025 use TESS asteroseismology:14.2±0.4 Gyr is internal model uncertainty only, not an exhaustive total error budget or unique final accepted age. No pre-Big-Bang star is established. Parallax angles, orbit and background separations are exaggerated. HR tracks, chemical/interior models, spectral strips, oscillations and cosmological symbols are qualitative illustrations, not measured datasets.','Visuals: original SVG geometry; NASA/DSS references and paper figures informed direction only, no external visual pixels reused.','Music: original Methuselah chamber-harmonic cues, no external recordings or instrument samples. Subdued under numerical explanation; no percussion, horror risers or previous episode music. See music-provenance.json.','Review limits: actual chronological encoded samples were viewed and full streams decoded. No continuous playback/listening, perfect voice or aesthetic approval is claimed. ASR is a screening tool and can miss errors. Remaining reading/DOM-motion warnings are documented in director-review.md.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','16x9'),('portrait','9x16')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'methuselah-{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
 for source,name in [(p/'output.mp4',f'preview-{lang}-mixed-25s.mp3'),(p/'score.wav',f'music-{lang}-full.mp3')]:
  cmd=['ffmpeg','-v','error','-y','-i',str(source)]+(['-t','25'] if 'preview' in name else [])+['-vn','-c:a','libmp3lame','-b:a','192k',str(d/name)];subprocess.run(cmd,check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(r/'vi/youtube/project/score.wav'),'-t','35','-af','volume=10','-c:a','libmp3lame','-b:a','192k',str(d/'music-audition-vi-35s-plus20db.mp3')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records,'portrait':'Native full editions, not split parts; identical measured narration and full score for each language.'},indent=2)+'\n')
(d/'README.md').write_text('# Methuselah / HD140283\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]},30fps\n' for x in records)+'\nFour complete videos, no splits. Text-only annotations and bottom captions. Original cue-directed synthetic chamber music. Dry VI/EN narration, mixed previews and full music-only MP3s are included. The separately named35s VI audition is boosted20dB for hearing the arrangement alone; the video bed retains its measured quiet level. Read director-review.md for rejected iterations, actual review scope and retained warnings. No continuous listening or acoustic/artistic approval claimed.\n')
zp=r/'Methuselah_VI_EN_4_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
