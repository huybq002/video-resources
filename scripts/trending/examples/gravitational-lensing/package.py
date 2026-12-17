"""Package six independently verified gravitational-lensing videos, checking every ZIP entry."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/gravitational-lensing';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file(),'Actual encoded picture review required before packaging'
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'QUALITY-REVIEWED.md','QUALITY-REVIEWED.md'),(r/'BRIEF.md','BRIEF.md'),(r/'verification.json','verification.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/sample-license.json','piano-sample-license.json'),(ROOT/'reports/2026-12-08-gravitational-lensing-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
shutil.copyfile(r/'music/samples/README',d/'Salamander-license.txt')
for src,dst in [('source-4.txt','Hubble-reuse-policy.txt'),('webb-license.txt','Webb-reuse-policy.txt')]:shutil.copyfile(r/'research'/src,d/dst)
records=[]
licensed=json.loads((r/'media/manifest.json').read_text())
(d/'licensed-observations.json').write_text(json.dumps(licensed,ensure_ascii=False,indent=2)+'\n')
(d/'scientific-limits.txt').write_text('Webb SMACS0723 and Hubble GAL-CLUS-022058s are real credited color-composite observations under CC BY4.0. Editorial crops/downsampling preserve published colors; no lens warping applied to their pixels. Original ray/image-plane diagrams are qualitative, unscaled thin-lens schematics, not fitted cluster models or measured light paths. SIS extended-source illustrations use arbitrary parameters and do not reproduce either actual observation. Dotted backprojections show apparent image directions, not additional physical light routes. Ring alignment also requires appropriate mass symmetry. Total flux/apparent area magnification does not create source energy. Spectra/time-delay/weak-shear diagrams have no measured numerical values; mass maps are inference, not direct dark-matter photographs.\n')
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Ảnh Webb/Hubble là quan sát thật có ghi công; các sơ đồ riêng là mô hình định tính, không đúng tỷ lệ và không phải mô hình khớp số liệu cụm thiên hà.' if not en else 'AI narration. Real credited Webb/Hubble observations alongside original qualitative, unscaled lensing diagrams, not fitted cluster models.'),'',('Nguồn khoa học:' if not en else 'Scientific sources:')]+summary['sources']+['',('Mốc nội dung:' if not en else 'Chapters:')]
 for i in [0,2,3,4,5,7,9,10,11,12,13,15,16,18,19]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['',('Giới hạn: một nguồn thật có thể tạo nhiều ảnh biểu kiến. Vòng gần tròn cần thẳng hàng và phân bố khối lượng phù hợp. Nét đứt là hướng suy ngược, không phải đường ánh sáng thật bổ sung. Khối lượng và vật chất tối được suy ra qua mô hình.' if not en else 'Limits: one physical source can form multiple apparent images. A near-circular ring needs alignment and appropriate mass distribution. Dotted extensions are inferred sight lines, not extra physical rays. Mass and dark matter are model inferences.'),'','Piano: original gravitational-lensing composition using Salamander Grand Piano by Alexander Holm, CC BY 3.0, https://creativecommons.org/licenses/by/3.0/ . Instrument sample source, hashes and modifications in piano-sample-license.json. Original diagrams: project artwork. Webb SMACS0723: NASA, ESA, CSA, and STScI, https://esawebb.org/images/weic2209a/ . Hubble GAL-CLUS-022058s: ESA/Hubble & NASA, S. Jha; Acknowledgement: L. Shatz, https://esahubble.org/images/potw2050a/ . Both CC BY4.0 https://creativecommons.org/licenses/by/4.0/ ; cropped/downsampled for native layouts, published colors preserved. Full per-asset hashes and adaptation notes in licensed-observations.json.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','2','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
for lang in ['vi','en']:
 p=r/lang/'youtube/project'
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(p/'score.wav'),'-c:a','libmp3lame','-b:a','192k',str(d/f'piano-{lang}.mp3')],check=True)
assert len(records)==6 and len({a['file'] for a in records})==6
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Gravitational lensing — six native editions\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration auditions: [VI](narration-vi.wav), [EN](narration-en.wav).\n\nTwo exact-PCM portrait halves per language cover all master narration, with measured ending holds. See director-review.md for actual encoded review scope, corrections and remaining warnings. No continuous listening, acoustic/artistic guarantee or audience-result claim. The piano-only MP3s are provided for soundtrack review. Scientific and piano sources and AI disclosure are in descriptions and manifests.\n')
zp=r/'Gravitational_Lensing_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 assert len([n for n in z.namelist() if n.endswith('.mp4')])==6
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
