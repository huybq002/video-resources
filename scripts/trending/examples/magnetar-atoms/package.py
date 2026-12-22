"""Package independently verified Magnetar delivery and check all archived bytes."""
import json,hashlib,shutil,subprocess,zipfile
from pathlib import Path
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/magnetar-atoms';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file(),'Actual encoded picture review required before packaging'
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'verification.json','verification.json'),(r/'media/manifest.json','media-manifest.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'music/sample-license.json','piano-sample-license.json'),(ROOT/'reports/2026-12-07-magnetar-atoms-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
# Commission-specific scientific distinctions belong in the publishing pack.
(d/'atomic-limits.txt').write_text('Magnetic stripe recording is different from flash charge storage. The atomic diagram uses bound ground-state hydrogen: transverse compression produces elongation relative to the field axis; not every electron cloud begins spherical. This is not a survivable approach experiment. See Dong Lai, Rev Mod Phys 73 (2001), III.1.\n')
for lang in ['vi','en']:
 p=r/lang/'youtube/project';summary=json.loads((p/'summary.json').read_text());timing=json.loads((p/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng AI. Hình cận sao từ là tranh mô phỏng có ghi nguồn NASA và mô hình nguyên bản; đường sức không phải dây sáng, kích thước/khoảng cách sơ đồ không đúng tỷ lệ.' if not en else 'AI narration. Magnetar close-ups are credited NASA artist concepts and original diagrams. Field lines are symbols; schematic sizes/distances are not to scale.'),'',('Nguồn khoa học:' if not en else 'Scientific sources:')]+summary['sources']+['',('Mốc nội dung:' if not en else 'Chapters:')]
 for i in [0,2,4,6,8,10,12,15,17,19]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 text+=['',('Giới hạn: năng lượng vụ bùng phát năm 2004 là ước tính; sự kiện năm 2020 chứng minh sao từ có thể tạo FRB, không chứng minh mọi FRB cùng nguồn gốc.' if not en else 'Limits: the 2004 flare energy is an estimate; the 2020 event shows magnetars can produce FRBs, not that every FRB shares that origin.'),'','NASA/JPL-Caltech: PIA26274 artist concept. NASA GSFC/S. Wiessinger: magnetar starquake artist concept. NASA / Suomi NPP VIIRS: PIA18033 Blue Marble photographic composite, not the 2004 sky. Crops, native reframing and resize; colors retained. NASA informational media use guidelines; no endorsement implied.','Piano: original arrangement using Salamander Grand Piano by Alexander Holm, CC BY 3.0. Instrument source and modifications in piano-sample-license.json.']
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  project=r/lang/cut/'project';row=next(a for a in v['editions'] if a['language']==lang and a['edition']==cut);assert sha(project/'output.mp4')==row['video_sha256'];dest=d/f'{lang}-{name}.mp4';shutil.copyfile(project/'output.mp4',dest);records.append({'file':dest.name,'language':lang,'edition':cut,'dimensions':row['dimensions'],'duration_seconds':row['duration_seconds'],'sha256':sha(dest)})
 shutil.copyfile(p/'voiceover.wav',d/f'narration-{lang}.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-ss','10','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':records},indent=2)+'\n')
(d/'README.md').write_text('# Magnetars — six native editions\n\n[Six-video ZIP](../Magnetar_VI_EN_6_videos.zip)\n\n'+''.join(f'- [{x["file"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}\n' for x in records)+'\nDry narration auditions: [VI](narration-vi.wav), [EN](narration-en.wav).\n\nTwo exact-PCM portrait halves per language cover the master narration, with measured silent ending holds. See director-review.md for actual encoded sample scope, reading-speed warnings and limits. No continuous listening or audience approval is claimed. Scientific/visual/piano attribution and AI disclosure are in descriptions and manifests.\n')
zp=r/'Magnetar_VI_EN_6_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):
  if p.is_file():z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 for p in d.iterdir():
  if p.is_file():assert hashlib.sha256(z.read(p.name)).hexdigest()==sha(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':sha(zp),'crc':'passed','entry_sha256':'all matched','files':{p.name:sha(p) for p in d.iterdir() if p.is_file()}},indent=2)+'\n');print(zp,zp.stat().st_size)
