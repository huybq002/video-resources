"""Package verified local editions for manual upload; no external publishing."""
import hashlib,json,shutil,zipfile
from pathlib import Path

root=Path('outputs/time-compression-color')
verification=json.loads((root/'verification.json').read_text())
assert len(verification['editions'])==6
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pack=root/'Time_Compression_Color_VI_EN_6_videos';pack.mkdir(exist_ok=True);files=[]
for edition in verification['editions']:
 source=Path(edition['project'])/'output.mp4'
 assert sha(source)==edition['video_sha256'],'Video changed after verification'
 suffix='16x9_Full.mp4' if edition['edition']=='youtube' else '9x16_'+edition['edition'].split('/')[-1]+'.mp4'
 name=f"Time_Compression_{edition['language'].upper()}_{suffix}"
 shutil.copyfile(source,pack/name);files.append(name)
for source,name in [(root/'thumbnail-vi.png','thumbnail-vi.png'),(root/'thumbnail-en.png','thumbnail-en.png'),(root/'publishing/description-vi.txt','description-vi.txt'),(root/'publishing/description-en.txt','description-en.txt'),(root/'CREDITS.txt','CREDITS.txt')]:
 shutil.copyfile(source,pack/name);files.append(name)
lines=['TIME COMPRESSION / SỰ NÉN THỜI GIAN — COLORED CHARACTER PICTURE REVISION','Six MP4: VI + EN, each a native 16:9 master and two native 9:16 parts. H.264/AAC, 30 fps.','VI Thanh Bình (VieNeu local v3turbo); EN Emma (Edge TTS). One storyteller per language.','Original five-section reflective piano; references and instrument credit in descriptions.','']
for edition in verification['editions']:
 lines.append(f"{edition['language'].upper()} {edition['edition']}: {edition['duration_seconds']:.3f}s; {edition['direction_frames']} encoded direction frames viewed; remaining warnings: {edition['warning_counts']}.")
lines += ['','Checked: current source/audio/video/frame hashes, full A/V decoding, exact PCM narration excerpts, native dimensions, browser exact drawing-DOM and reverse-seek pixel identity, licensed static-character provenance, uniform scale and browser floor anchors, delivery exports, piano picture-stream preservation and ZIP entry CRC/SHA256.','Actual WAV and master MP4 ASR checks found no unexpected eight-token repetition. ASR misrecognitions remain possible; this is not confirmation of every spoken word.','Limits: chronological encoded samples were viewed; no continuous playback/listening or acoustic approval is claimed. Caption timing within measured cues is estimated. Reading-speed warnings are retained, not hidden. No posting analytics or trend claim.','Science: experienced passage and remembered duration are distinct. Event-boundary video experiments do not establish decade-scale aging causation. The 120-person study found no memory-count association with perceived decade passage; new-encoding association is correlational.','Linh and her routine/park/pottery/dinner are illustrative fiction. No proven time-slowing intervention, memory treatment or life extension is promised.','Color revision: licensed Open Peeps color adaptations; original approved voice, piano mix, script and timing preserved byte-for-byte. Static illustrations do not provide articulated acting.','Manual upload/posting only. Unzip and select the language/aspect edition you need.']
for lang,name in [('vi','VI_Thanh_Binh_nhip_ke_moi.mp3'),('en','EN_Emma_directed_rhythm.mp3')]:
 shutil.copyfile(root/'auditions'/name,pack/name);files.append(name)
lines += ['', 'Two 60-second no-music auditions are included for actual human listening.','New narration uses measured phrase/beat pauses; English has bounded native Edge prosody. VieNeu emotion is not guaranteed by intent labels.']
(pack/'README.txt').write_text('\n'.join(lines)+'\n');files.append('README.txt')
target=root/'Time_Compression_Color_VI_EN_6_videos.zip'
with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_STORED) as archive:
 for name in files:archive.write(pack/name,arcname=pack.name+'/'+name)
entries=[]
with zipfile.ZipFile(target) as archive:
 assert archive.testzip() is None
 for item in archive.infolist():
  local=pack/Path(item.filename).name;digest=hashlib.sha256(archive.read(item)).hexdigest()
  assert digest==sha(local)
  entries.append({'name':item.filename,'bytes':item.file_size,'sha256':digest,'crc32':format(item.CRC,'08x')})
assert len(entries)==14
record={'zip':str(target),'bytes':target.stat().st_size,'sha256':sha(target),'entry_crc_and_sha256':'passed','entries':entries}
(root/'zip-manifest.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='entries'},indent=2))
