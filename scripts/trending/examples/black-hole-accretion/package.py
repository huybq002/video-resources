"""Package the six current independently verified native videos; check every ZIP entry."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/black-hole-accretion';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file(),'Actual encoded picture review required before packaging'
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'media/manifest.json','media-manifest.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/sample-license.json','piano-sample-license.json'),(ROOT/'reports/2026-12-07-black-hole-accretion-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
(d/'scientific-limits.txt').write_text('Only sufficiently active systems/quasars can dominate host-galaxy light, not every black hole. Thermal gas outside the event horizon emits; no escaping ray originates inside. Angular momentum is transported outward while some gas drifts inward. Millions-degree example is stellar-mass gas; spectra/temperatures vary. All original gas/host/transport/light diagrams are qualitative and unscaled. NASA frames are a simulation, Hubble3C273 is an unresolved optical observation, EHTM87 is reconstructed1.3mm intensity, not visible fire. No measured luminosity ratio is invented.\n')
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Minh họa cơ chế nguyên bản, định tính và không đúng tỷ lệ; phân biệt mô phỏng NASA với ảnh quan sát Hubble và ảnh tái tạo vô tuyến EHT.' if not en else 'AI narration. Original qualitative, unscaled mechanisms; NASA simulation is distinguished from Hubble observation and EHT radio reconstruction.'),'',('Nguồn khoa học:' if not en else 'Scientific sources:')]+summary['sources']+['',('Mốc nội dung:' if not en else 'Chapters:')]
 for i in [0,1,3,5,6,8,10,12,14,16,18,19]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['',('Giới hạn: không phải mọi hố đen sáng hơn thiên hà; đĩa khí phát bức xạ bên ngoài chân trời sự kiện. Ma sát là cách nói tắt cho các quá trình tiêu tán trong dòng khí, với vai trò của từ trường và nhiễu loạn. Màu cam M87 biểu diễn cường độ vô tuyến, không phải lửa.' if not en else 'Limits: not every black hole outshines its galaxy. Radiation originates outside the event horizon. Friction is shorthand for dissipative flow processes, with magnetic stresses and turbulence important to transport. M87orange maps radio intensity, not fire.'),'','NASA’s Goddard Space Flight Center/Jeremy Schnittman: accretion-disk simulation, https://svs.gsfc.nasa.gov/13326/ . Chronological GIF frames, JPEG conversion, illustrative playback timing, native placement/resizing; source colors retained. NASA informational media conditions, no endorsement.','ESA/Hubble & NASA: 3C273 optical observation, https://esahubble.org/images/potw1346a/ , CC BY4.0. Resized/native placement; original colors, jet and unresolved appearance retained.','EHT Collaboration: M87*1.3mm radio reconstruction, https://www.eso.org/public/images/eso1907a/ , CC BY4.0. Resized/native placement, original colors/blur retained; no invented resolution.','Image license: https://creativecommons.org/licenses/by/4.0/ . No endorsement implied.','Piano: original accretion/exterior-light composition using Salamander Grand Piano by Alexander Holm, CC BY3.0. https://creativecommons.org/licenses/by/3.0/ . Instrument sample source, hashes and modifications in piano-sample-license.json.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','1.5','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
assert len(records)==6 and len({a['file'] for a in records})==6
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Black holes — six native editions\n\n[Six-video ZIP](../Black_Hole_Accretion_VI_EN_6_videos.zip)\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration auditions: [VI](narration-vi.wav), [EN](narration-en.wav).\n\nTwo exact-PCM portrait halves per language cover all master narration, with measured ending holds. See director-review.md for actual encoded review scope, corrections and remaining warnings. No continuous listening, acoustic/artistic guarantee or audience-result claim. Scientific/visual/piano credits and AI disclosure are in descriptions and manifests.\n')
zp=r/'Black_Hole_Accretion_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 assert len([n for n in z.namelist() if n.endswith('.mp4')])==6
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
