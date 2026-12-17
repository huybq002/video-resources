"""Four full native1816 films with honest checked source and listening pack."""
import json,subprocess,shutil,hashlib,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/year-without-summer';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file();v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==4
for f,name in [(r/'verification.json','verification.json'),(r/'audio-check.json','audio-check.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/provenance.json','music-provenance.json'),(r/'research/villa-license.json','villa-public-domain-evidence.json'),(r/'research/license.txt','nasa-media-usage-evidence.txt'),(r/'research/natural-earth-readme.txt','natural-earth-public-domain-evidence.txt'),(ROOT/'reports/2026-12-09-year-without-summer-director-review.md','director-review.md')]:shutil.copyfile(f,d/name)
rows=[]
for lang in ['vi','en']:
 p=r/lang/'youtube/project';s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[s['title'],'',('Giọng kể AI. Sơ đồ khí quyển, ruộng và phòng viết là minh họa. Ảnh Tambora2009 và Villa Diodati2008 được ghi thời điểm; không phải tư liệu cảnh năm1816.' if not en else 'AI narration. Atmospheric diagrams, fields and writing room are interpretive illustrations. Tambora2009 and Villa Diodati2008 photographs are explicitly modern, not1816 footage.'),'',('Nguồn kiến thức:' if not en else 'Sources:')]+s['sources']+['https://shelleygodwinarchive.org/contents/frankenstein/','','Chapters:']
 for i in range(12):
  sec=int(t['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['','Historical limits: New England June snow was episodic; not a whole planet under constant snow. Heavy ash and stratospheric sulfuric-acid aerosol are different. Volcanic forcing altered regional cold probabilities, with circulation also shaping rain; no exact every-storm attribution. Mary Shelley recalled repeated indoor days, reading, a ghost-story challenge and later inspiration. Manuscript development continued1816–17; first three-volume publication1818. Famous detailed origin account is an1831 retrospective introduction, not a same-night diary. Weather was contextual, not a substitute for authorship.','Image credits: Tambora ISS020-E-006563, NASA/Expedition20 crew/Johnson Space Center,2009; factual/editorial NASA media usage, no endorsement. Bottom identifier margin cropped, original photographic colors retained. Villa Diodati2008 by Robertgrassi, public domain author release in cached Wikimedia imageinfo; contained original colors.1818 Frankenstein Vol.I title page, Project Gutenberg photo-reprint, public-domain historical work. Regional land outlines: Natural Earth110m public-domain data, NACIS contributors, https://github.com/nvkelso/natural-earth-vector; original regional rendering, qualitative circulation overlay, not climate measurements. All remaining diagrams/environment/object graphics originally drawn for this episode, not exact historical reconstructions.','Music: original1816 sparse minor chamber/plucked six-section score, additive synthetic timbres, no external songs or instrument samples. No percussion or horror stingers; quieter scientific/date and crop-loss passages. See music-provenance.json.','Review limits: actual chronological encoded samples opened; full audio/video decode and independent integrity checks passed. No continuous playback/listening, subjective acoustic approval or audience-retention claim. Reading-speed/DOM-motion warnings and estimated within-cue caption timing are recorded in director-review.md.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,ratio in [('youtube','16x9'),('portrait','9x16')]:
  pp=r/lang/cut/'project';row=next(x for x in v['editions'] if x['language']==lang and x['edition']==cut);assert sha(pp/'output.mp4')==row['video_sha256'];dest=d/f'1816-{lang}-{ratio}.mp4';shutil.copyfile(pp/'output.mp4',dest);rows.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'fps':'30/1','sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
 for source,name in [(p/'output.mp4',f'preview-{lang}-mixed-30s.mp3'),(p/'score.wav',f'music-{lang}-full.mp3')]:
  subprocess.run(['ffmpeg','-v','error','-y','-i',str(source)]+(['-t','30'] if name.startswith('preview') else [])+['-vn','-c:a','libmp3lame','-b:a','192k',str(d/name)],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(r/'vi/youtube/project/score.wav'),'-t','40','-af','volume=5','-c:a','libmp3lame','-b:a','192k',str(d/'music-audition-vi-40s-plus14db.mp3')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':rows,'portrait':'Native complete full editions, not parts; exact full narration and timeline per language.'},indent=2)+'\n')
(d/'README.md').write_text('#1816 — Year Without a Summer\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]},30fps\n' for x in rows)+'\nFour complete native videos, no splits. Text-only annotations and bottom captions. New original six-section chamber/plucked music; dry narration, mixed30s previews, full music-only files included. Separately named40s music audition is boosted approximately14dB for isolated listening; video music level is unchanged. Read director-review.md for concrete rejected iterations, actual review coverage, remaining warnings and no-continuous-listening limit. Sources, image rights and music credits are in descriptions and evidence files.\n')
zp=r/'1816_Year_Without_Summer_VI_EN_4_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for f in sorted(d.iterdir()):
  if f.is_file():z.write(f,f.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for f in d.iterdir():
  if f.is_file():assert hashlib.sha256(z.read(f.name)).hexdigest()==sha(f)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{f.name:sha(f) for f in d.iterdir() if f.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
