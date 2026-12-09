"""Package six independently verified cosmic-web videos, checking every ZIP entry."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/cosmic-web';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file(),'Actual encoded picture review required before packaging'
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'QUALITY-REVIEWED.md','QUALITY-REVIEWED.md'),(r/'verification.json','verification.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/sample-license.json','piano-sample-license.json'),(ROOT/'reports/2026-12-08-cosmic-web-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
(d/'scientific-limits.txt').write_text('All imagery is original qualitative diagram artwork, NOT survey data, photographs or a solved cosmological simulation. Galaxy marker sizes, matter contrast and time are exaggerated. Dark matter and density are not visible glowing cables. Voids are underdense rather than absolutely empty. Most matter mass is dark matter, not most total cosmic mass-energy. Expansion and local clustering coexist. Redshift-derived distances depend on cosmological model and peculiar velocity. Not every named superstructure is gravitationally bound. Illustris reference image was studied only, not embedded, copied or included in this delivery.\n')
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Các hình là sơ đồ cơ chế nguyên bản, định tính và không đúng tỷ lệ; không phải ảnh chụp, dữ liệu DESI hay mô phỏng số chính xác.' if not en else 'AI narration. Original qualitative, unscaled diagrams; not photographs, DESI data or precise numerical simulations.'),'',('Nguồn khoa học:' if not en else 'Scientific sources:')]+summary['sources']+['',('Mốc nội dung:' if not en else 'Chapters:')]
 for i in [0,2,3,4,5,7,9,10,11,12,13,15,16,18,19]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['',('Giới hạn: sợi là vùng mật độ cao, không phải dây rắn. Khoảng trống vẫn có vật chất. Thiên hà chỉ đánh dấu một phần mạng. Dịch đỏ và mô hình giúp ước tính khoảng cách; các sơ đồ không phải phép đo.' if not en else 'Limits: filaments are denser regions, not solid cables. Voids still contain matter. Galaxies trace only part of the web. Redshifts and models estimate distances; diagrams are not measurements.'),'','Piano: original cosmic-web composition using Salamander Grand Piano by Alexander Holm, CC BY 3.0, https://creativecommons.org/licenses/by/3.0/ . Instrument sample source, hashes and modifications in piano-sample-license.json. All visual artwork newly authored for this episode; no third-party scientific image is embedded.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','2','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
assert len(records)==6 and len({a['file'] for a in records})==6
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Cosmic web — six native editions\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration auditions: [VI](narration-vi.wav), [EN](narration-en.wav).\n\nTwo exact-PCM portrait halves per language cover all master narration, with measured ending holds. See director-review.md for actual encoded review scope, corrections and remaining warnings. No continuous listening, acoustic/artistic guarantee or audience-result claim. Scientific and piano sources and AI disclosure are in descriptions and manifests.\n')
zp=r/'Cosmic_Web_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 assert len([n for n in z.namelist() if n.endswith('.mp4')])==6
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
