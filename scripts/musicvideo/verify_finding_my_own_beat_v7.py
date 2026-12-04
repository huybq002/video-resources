"""Independent final decode, audio identity, chronological sampled review and hashes."""
from pathlib import Path
import av,json,hashlib,subprocess,math,sys
import numpy as np
from PIL import Image,ImageDraw
import imageio_ffmpeg
P=Path('outputs/finding-my-own-beat-v7');F=imageio_ffmpeg.get_ffmpeg_exe();SRC=Path('/home/huybq1/Music/Finding_My_Own_Beat.mp3')
def sha(p):return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def pcm(p):
 return subprocess.check_output([F,'-v','error','-i',str(p),'-map','0:a:0','-f','f32le','-acodec','pcm_f32le','-'])
source_pcm=pcm(SRC); edits=json.loads((P/'analysis/edit-plan.json').read_text());shots=edits['shots']
assert shots[0]['start']==0 and all(a['end']==b['start'] for a,b in zip(shots,shots[1:]));assert abs(shots[-1]['end']-edits['duration'])<1e-8
report={'render_source_sha256':sha(Path('scripts/musicvideo/finding_my_own_beat_v7.py')),'lyrics_sha256':sha(P/'analysis/lyrics-timed.json'),'source_sha256':sha(SRC),'source_decoded_pcm_sha256':hashlib.sha256(source_pcm).hexdigest(),'editions':[]}
for file in sorted((P/'final').glob('*.mp4')):
 portrait='9x16' in file.name; out=P/'review'/('encoded-'+(sys.argv[1] if len(sys.argv)>1 else 'latest')+'-'+file.stem);out.mkdir(exist_ok=True)
 audio=pcm(file); equal=audio==source_pcm
 assert equal, f'PCM changed {len(audio)} != {len(source_pcm)}'
 c=av.open(str(file));vs=c.streams.video[0];expected=(1080,1920) if portrait else (1920,1080);assert (vs.width,vs.height)==expected
 targets=[]
 for i,s in enumerate(shots):
  for label,t in [('start',s['start']+.06),('mid',(s['start']+s['end'])/2),('end',s['end']-.06)]:targets.append((t,f'{i:02d}-{label}'))
 for i,l in enumerate(json.loads((P/'analysis/lyrics-timed.json').read_text())['phrases']):
  targets.append(((l['start']+l['end'])/2,f'lyric-{i:02d}'))
 for lo,hi in [(43.5,50),(65,73),(77,82),(103,112),(116,129),(83,85),(161,163)]:
  for n,t in enumerate(np.arange(lo,hi,.5)):targets.append((float(t),f'action-{lo}-{n:02d}'))
 targets.sort();idx=0;frames=0;last=0;records=[]
 for fr in c.decode(vs):
  frames+=1;t=float(fr.time or 0);last=t
  while idx<len(targets) and t>=targets[idx][0]:
   wanted,label=targets[idx];fp=out/f'{label}.jpg';im=fr.to_image();im.save(fp,quality=90)
   records.append({'requested':wanted,'actual':t,'file':str(fp),'sha256':sha(fp)});idx+=1
 assert idx==len(targets);assert frames==int(edits['duration']*24);assert 0 <= edits['duration']-(last+1/24) < 1/24
 subprocess.run([F,'-v','error','-i',str(file),'-f','null','-'],check=True,stderr=open(out/'decode.log','w'))
 subprocess.run([F,'-hide_banner','-i',str(file),'-vf','blackdetect=d=0.1:pix_th=0.10,freezedetect=n=-60dB:d=2','-an','-f','null','-'],check=True,stdout=subprocess.DEVNULL,stderr=open(out/'black-freeze.log','w'))
 log=(out/'black-freeze.log').read_text();anomalies=[x for x in log.splitlines() if 'black_start:' in x or 'freeze_start:' in x or 'freeze_duration:' in x]
 tw,th=(160,284) if portrait else (280,158);cols=6;rows=5;pages=[]
 for offset in range(0,len(records),cols*rows):
  page=Image.new('RGB',(cols*tw,rows*(th+24)),'#102635');draw=ImageDraw.Draw(page)
  for j,r in enumerate(records[offset:offset+cols*rows]):
   x=j%cols*tw;y=j//cols*(th+24);im=Image.open(r['file']);im.thumbnail((tw,th));page.paste(im,(x,y));draw.text((x+3,y+th+3),f"{r['actual']:.2f}s {Path(r['file']).stem}",fill='white')
  dest=out/f'sheet-{offset//(cols*rows):02d}.jpg';page.save(dest,quality=90);pages.append(str(dest))
 (out/'frames.json').write_text(json.dumps(records,indent=2))
 report['editions'].append({'file':str(file),'sha256':sha(file),'size':expected,'fps':str(vs.average_rate),'frames':frames,'duration':last+1/24,'audio_pcm_identical':equal,'audio_codec':'mp3','decoded_all_streams':True,'detector_findings':anomalies,'review_samples':len(records),'sheets':pages})
 print(file,len(records),anomalies,flush=True)
(P/'verification.json').write_text(json.dumps(report,indent=2))

# A source hash/decode pass cannot bypass the picture repetition gate.
import finding_my_own_beat_v7 as episode
from studio import encoded
result=encoded(episode,P/'verification.json',P/'analysis/encoded-shot-audit.json')
assert result['passed'], 'repeated encoded pictures; inspect encoded-shot-audit.json'
