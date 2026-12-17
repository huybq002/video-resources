"""Package exactly six independently verified editions, then check ZIP CRC and each SHA256."""
from pathlib import Path
import json,shutil,zipfile,hashlib,subprocess
import author
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/diamond-rain';d=r/'final';d.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'QUALITY-REVIEWED.md').is_file()
v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==6
for src,dst in [(r/'BRIEF.md','BRIEF.md'),(r/'QUALITY-REVIEWED.md','QUALITY-REVIEWED.md'),(r/'verification.json','verification.json'),(r/'research/source-ledger.json','source-ledger.json'),(r/'research/scene-research.md','scene-research.md'),(r/'media/manifest.json','visual-provenance.json'),(ROOT/'reports/2026-12-08-diamond-rain-director-review.md','director-review.md')]:shutil.copyfile(src,d/dst)
records=[]
for lang in ('vi','en'):
 master=r/lang/'youtube/project';summary=json.loads((master/'summary.json').read_text());timing=json.loads((master/'timeline.json').read_text());en=lang=='en'
 text=[summary['title'],'',('Giọng kể AI. Ảnh lớp ngoài Voyager: NASA/JPL-Caltech; màu ảnh đã xử lý. Sơ đồ tầng sâu và thí nghiệm được vẽ riêng, chỉ minh họa định tính. Mưa kim cương bên trong hành tinh vẫn là suy luận, chưa được quan sát trực tiếp.' if not en else 'AI narration. NASA/JPL-Caltech Voyager exterior images; original qualitative interior and laboratory diagrams. Planetary diamond rain is inferred, not directly observed. Published planet image colour is processed.'),('Nhạc ambient nguyên bản, tổng hợp âm trầm và điểm âm tinh thể; không dùng bản thu hay bài nhạc có sẵn.' if not en else 'Original deep-interior crystalline ambient score: project additive synthesis, no external recordings or samples.'),'',*summary['sources'],'',('Mốc nội dung:' if not en else 'Chapters:')]
 for i in [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]:
  sec=int(timing['cues'][i]['startMs']/1000);text.append(f'{sec//60:02d}:{sec%60:02d} {author.HEAD[i][en]}')
 (d/f'description-{lang}.txt').write_text('\n'.join(text)+'\n')
 for cut,slug in [('youtube','master'),('shorts/part-01','part-01'),('shorts/part-02','part-02')]:
  p=r/lang/cut/'project';row=next(x for x in v['editions'] if x['language']==lang and x['edition']==cut);assert sha(p/'output.mp4')==row['video_sha256'];name=f'diamond-rain-{lang}-{slug}.mp4';shutil.copyfile(p/'output.mp4',d/name);records.append({'file':name,'sha256':sha(d/name),'duration_seconds':row['duration_seconds'],'dimensions':row['dimensions']})
 shutil.copyfile(master/'voiceover.wav',d/f'dry-narration-{lang}.wav');shutil.copyfile(master/'mix.json',d/f'mix-{lang}.json');shutil.copyfile(r/f'music/{lang}-composition.json',d/f'ambient-composition-{lang}.json')
 subprocess.run(['ffmpeg','-y','-v','error','-i',str(master/'score.wav'),'-c:a','libmp3lame','-q:a','2',str(d/f'ambient-audition-{lang}.mp3')],check=True)
(d/'delivery-manifest.json').write_text(json.dumps({'videos':records,'limits':'Encoded samples viewed; no continuous playback/listening or acoustic approval. Diagrams qualitative; actual planetary diamond rain unobserved. See director-review.md for remaining warnings.'},ensure_ascii=False,indent=2)+'\n')
readme=['# Mưa kim cương / Diamond rain','','Six native 30 fps editions. Masters: 1920×1080; parts: 1080×1920. Each language has one narrator and two contiguous exact-PCM narration excerpts.','','| Edition | Video | Seconds |','|---|---|---|']
for row in records:
 readme.append(f"| {row['file'].removeprefix('diamond-rain-').removesuffix('.mp4')} | [{row['file']}]({row['file']}) | {row['duration_seconds']:.3f} |")
readme.extend(['','[Complete ZIP](../diamond-rain-reviewed.zip) · [Director review](director-review.md) · [Verification](verification.json)','','Text-only bottom captions and annotations. New original deep-interior crystalline ambient music; [VI music audition](ambient-audition-vi.mp3), [EN music audition](ambient-audition-en.mp3). Dry narration WAVs are included.','','All required encoded samples were viewed. This is not continuous playback/listening or acoustic approval. See the director report for rejected iterations and remaining reading-speed warnings. Planetary rain remains an inference; diagrams are qualitative and unscaled.','','NASA/JPL-Caltech Voyager exterior photographs have processed colour; see visual-provenance.json. Original diagrams and additive-synthesis music were created for this episode. The paper figure used for research is not embedded. Thumbnails use the same credited exterior photographs plus an original symbolic crystal.',''])
(d/'README.md').write_text('\n'.join(readme))
files=sorted(p for p in d.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt');hashes={p.name:sha(p) for p in files};(d/'SHA256SUMS.txt').write_text(''.join(f'{h}  {n}\n' for n,h in hashes.items()))
z=r/'diamond-rain-reviewed.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=4) as f:
 for p in sorted(d.iterdir()):
  if p.is_file():f.write(p,p.name)
with zipfile.ZipFile(z) as f:
 assert f.testzip() is None
 for name in f.namelist():assert hashlib.sha256(f.read(name)).hexdigest()==sha(d/name)
 assert len([n for n in f.namelist() if n.endswith('.mp4')])==6
(r/'zip-verification.json').write_text(json.dumps({'zip':z.name,'sha256':sha(z),'bytes':z.stat().st_size,'crc':'passed','all_entry_sha256':'passed','entries':len(files)+1,'mp4_count':6},indent=2)+'\n')
print(z,sha(z))
