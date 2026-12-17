from pathlib import Path
import json,shutil,hashlib,zipfile,subprocess
ROOT=Path(__file__).resolve().parents[4];R=ROOT/'outputs/tulip-mania-reviewed';D=R/'final';D.mkdir(exist_ok=True);sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
v=json.loads((R/'verification.json').read_text());assert len(v['editions'])==4
for file in ['BRIEF.md','QUALITY-REVIEWED.md','verification.json','director-review.md']:shutil.copyfile(R/file,D/file)
for file in ['source-ledger.json','scene-research.md']:shutil.copyfile(R/'research'/file,D/file)
records=[]
for row in v['editions']:
 l,c=row['language'],row['edition'];p=R/l/c/'project';name=f'tulip-mania-{l}-{c}.mp4';assert sha(p/'output.mp4')==row['video_sha256'];shutil.copyfile(p/'output.mp4',D/name);records.append({**row,'file':name})
for l in ['vi','en']:
 p=R/l/'youtube/project';s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());shutil.copyfile(p/'voiceover.wav',D/f'narration-{l}.wav');shutil.copyfile(p/'mix.json',D/f'music-mix-{l}.json')
 subprocess.run(['ffmpeg','-y','-v','error','-i',str(p/'score.wav'),'-c:a','libmp3lame','-q:a','2',str(D/f'music-audition-{l}.mp3')],check=True)
 subprocess.run(['ffmpeg','-y','-v','error','-i',str(p/'output.mp4'),'-t','30','-vn','-c:a','libmp3lame','-q:a','2',str(D/f'mix-audition-{l}.mp3')],check=True)
 desc=[s['title'],'','Minh họa nguyên bản; giọng đọc AI. Không phải tái dựng giao dịch lịch sử. Nhạc gảy nguyên bản riêng cho tập.' if l=='vi' else 'Original illustrations and AI narration; not a reconstruction of a documented transaction. Original plucked chamber score written for this episode.','','Sources / Nguồn:',*s['sources'],'','Public source access: Goldgar introduction pages1–7 and publisher synopsis; complete book not read. Full landscape/portrait narration is identical per language.']
 (D/f'description-{l}.txt').write_text('\n'.join(desc)+'\n')
lines=['# Tulip Mania — four complete native editions','','No split parts. All four are 30 fps; landscape1920×1080, portrait1080×1920.','', '| Language / aspect | Video | Seconds |','|---|---|---|']
for row in records:lines.append(f"| {row['language']} / {row['edition']} | [{row['file']}]({row['file']}) | {row['duration_seconds']:.3f} |")
lines+=['','[Complete ZIP](../tulip-mania-reviewed.zip) · [Review](director-review.md)','','Text-only captions and annotations. Original historical-market chamber plucks with sparse reversal/closing. [VI music audition](music-audition-vi.mp3), [EN music audition](music-audition-en.mp3). Dry narrations included.','','Encoded samples viewed; not continuous playback/listening or acoustic approval. See report for actual rejected iterations, warnings and evidence limits. No posting, commits or schedule changes.']
(D/'README.md').write_text('\n'.join(lines)+'\n');(D/'manifest.json').write_text(json.dumps({'videos':records},ensure_ascii=False,indent=2))
files=[p for p in D.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt'];(D/'SHA256SUMS.txt').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in sorted(files)))
z=R/'tulip-mania-reviewed.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=4) as out:
 for p in sorted(D.iterdir()):
  if p.is_file():out.write(p,p.name)
with zipfile.ZipFile(z) as out:
 assert out.testzip() is None and len([n for n in out.namelist() if n.endswith('.mp4')])==4
 for n in out.namelist():assert hashlib.sha256(out.read(n)).hexdigest()==sha(D/n)
(R/'zip-verification.json').write_text(json.dumps({'zip':z.name,'sha256':sha(z),'bytes':z.stat().st_size,'crc':'passed','all_entry_sha256':'passed','mp4_count':4},indent=2));print(z)
