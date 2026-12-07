"""Package only independently verified Blood Falls editions with CRC and entry hashes."""
import hashlib,json,shutil,subprocess,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];root=ROOT/'outputs/blood-falls-remake';final=root/'final';final.mkdir(exist_ok=True)
assert not (root/'QUALITY-REJECTED.md').exists(), 'Owner rejected visual quality; revise and review encoded pictures before packaging'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
v=json.loads((root/'verification.json').read_text());assert len(v['editions'])==6
shutil.copyfile(root/'research/scene-research.md',final/'scene-research.md')
shutil.copyfile(root/'media/manifest.json',final/'media-manifest.json')
shutil.copyfile(root/'analysis.md',final/'rejected-version-analysis.md')
shutil.copyfile(root/'before-after.jpg',final/'before-after.jpg')
shutil.copyfile(root/'music/sample-license.json',final/'sample-license.json')
shutil.copyfile(root/'verification.json',final/'verification.json')
shutil.copyfile(ROOT/'reports/2026-12-04-blood-falls-remake.md',final/'director-review.md')
records=[]
for lang in ('vi','en'):
 master=root/lang/'youtube/project';summary=json.loads((master/'summary.json').read_text());t=json.loads((master/'timeline.json').read_text())
 desc=[summary['title'],'',('Ảnh thực địa và ảnh hiển vi điện tử: Sklute và cộng sự (2022), CC BY 4.0; giữ màu ảnh và thước tỷ lệ gốc. Kết hợp mặt cắt và cơ chế minh họa nguyên bản, không phải dữ liệu radar hay bản đồ kho nước. Giọng đọc AI, một người kể xuyên suốt.' if lang=='vi' else 'Field photographs and electron micrographs: Sklute et al. (2022), CC BY 4.0; original image colors and scale bars retained. Combined with original qualitative scientific diagrams, not measured radar traces or reservoir geometry. AI narration. One narrator per language.'),('Nguồn:' if lang=='vi' else 'Sources:')]+summary['sources']+['',('Giới hạn: Lịch sử muối cổ không xác định tuổi từng giọt nước. Hình dạng kho nước vẫn được suy luận. Nghiên cứu mẫu năm 2022 phát hiện các hạt nano vô định hình giàu sắt, không thấy bằng chứng mạnh về pha oxit sắt kết tinh trong các mẫu đó.' if lang=='vi' else 'Important limits: Ancient salt history does not date each water drop. Reservoir shape is inferred. The 2022 sample study found amorphous iron-bearing nanospheres without strong evidence of crystalline iron oxide phases in those samples.'),'',('Các phần:' if lang=='vi' else 'Chapters:')]
 import importlib.util
 sp=importlib.util.spec_from_file_location('author',Path(__file__).parent/'author.py');a=importlib.util.module_from_spec(sp);sp.loader.exec_module(a)
 for i in (0,4,7,10,13,16,19):
  sec=int(t['cues'][i]['startMs']/1000);desc.append(f'{sec//60:02d}:{sec%60:02d} {a.HEAD[i][lang=="en"]}')
 (final/f'description-{lang}.txt').write_text('\n'.join(desc)+'\n')
 for cut,name in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  p=root/lang/cut/'project';row=next(x for x in v['editions'] if x['language']==lang and x['edition']==cut);assert sha(p/'output.mp4')==row['video_sha256'];dest=final/f'{lang}-{name}.mp4';shutil.copyfile(p/'output.mp4',dest)
  records.append({'edition':f'{lang}-{name}','file':dest.name,'duration_seconds':row['duration_seconds'],'language':lang,'dimensions':row['dimensions'],'sha256':sha(dest),'verification':'Passed independent verification; sampled encoded review, not listening approval'})
 subprocess.run(['ffmpeg','-v','error','-y','-ss','2','-i',str(master/'output.mp4'),'-frames:v','1',str(final/f'thumbnail-{lang}.jpg')],check=True)
(final/'credits.txt').write_text('Blood Falls — original script, diagrams and piano arrangement (2026-12-04).\nLicensed scientific photographs and original qualitative models; no competitor footage.\nPiano instrument: Salamander Grand Piano by Alexander Holm, CC BY 3.0 https://creativecommons.org/licenses/by/3.0/ ; samples hosted by Tonejs/audio, decoded/resampled, newly arranged. Instrument hashes and source links in sample-license.json.\nKnowledge: Badgeley et al. 2017, DOI 10.1017/jog.2017.16; Sklute et al. 2022, DOI 10.3389/fspas.2022.843174. Figures 1A/1E and 10C/10D reproduced as credited crops from Sklute, Mikucki, Dyar, Lee, Livi and Mitchell (2022), Frontiers in Astronomy and Space Sciences, https://doi.org/10.3389/fspas.2022.843174 , CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ . Adaptations: crops/native framing and evidence overlays, no recoloring, original scale bars retained. See media-manifest.json for original figure hashes and crop rectangles.\nVI: Hải Đăng / local VieNeu v3turbo; EN: Emma / Edge TTS. AI disclosure belongs in publishing description. No posting or market-demand claim.\n')
(final/'manifest.json').write_text(json.dumps({'editions':records},ensure_ascii=False,indent=2)+'\n')
readme=['# Blood Falls — six native editions','']+[f'- [{x["edition"]}]({x["file"]}): {x["duration_seconds"]:.3f}s, {x["dimensions"][0]}×{x["dimensions"][1]}' for x in records]+['','Two portrait parts cover each master’s complete narration, using exact PCM excerpts plus measured silent ending holds. Captions are bottom placed; within-cue alignment is estimated.','See description-vi/en.txt and credits.txt for publishing details and source/asset attribution.','Independent technical verification and chronological encoded samples do not establish continuous listening, artistic perfection or audience results. Vietnamese reading-speed warnings are reported in the director report.']
(final/'README.md').write_text('\n'.join(readme)+'\n')
zip_path=root/'Blood_Falls_Remake_VI_EN_6_videos.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_STORED) as z:
 for f in sorted(final.iterdir()):
  if f.is_file():z.write(f,f.name)
with zipfile.ZipFile(zip_path) as z:
 assert z.testzip() is None
 for f in sorted(final.iterdir()):
  if f.is_file():assert hashlib.sha256(z.read(f.name)).hexdigest()==sha(f)
(root/'zip-manifest.json').write_text(json.dumps({'zip':zip_path.name,'sha256':sha(zip_path),'crc':'passed','entry_sha256':'all matched','files':{f.name:sha(f) for f in final.iterdir() if f.is_file()}},indent=2)+'\n')
print(zip_path,len(records),zip_path.stat().st_size)
