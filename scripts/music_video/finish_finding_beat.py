#!/usr/bin/env python3
"""Package and independently check the encoded owner-commissioned music video."""
from pathlib import Path
import subprocess,json,hashlib,re,math
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2]
O=ROOT/'outputs/music-video/finding-my-own-beat';P=O/'render';D=O/'delivery';R=O/'encoded-review';D.mkdir(exist_ok=True);R.mkdir(exist_ok=True)
FF='/tmp/voynich-bin/ffmpeg';FP='/tmp/voynich-bin/ffprobe'
def run(args):
 r=subprocess.run(args,capture_output=True);
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-3000:])
 return r.stdout
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
 return h.hexdigest()
def stream_hash(p,kind):return run([FF,'-v','error','-i',str(p),'-map','0:'+kind,'-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
def probe(p):return json.loads(run([FP,'-v','error','-show_format','-show_streams','-of','json',str(p)]))
plan=json.loads((P/'mv-plan.json').read_text());song=P/'song.mp3';src=P/'output.mp4'
assert sha(song)==plan['audio_sha256']
main=D/'Finding_My_Own_Beat_MV_1080p.mp4';original=D/'Finding_My_Own_Beat_MV_original-audio.mp4'
for target,codec in [(main,['-c:a','aac','-b:a','320k']),(original,['-c:a','copy'])]:
 run([FF,'-v','error','-y','-i',str(src),'-i',str(song),'-map','0:v:0','-map','1:a:0','-c:v','copy',*codec,'-movflags','+faststart','-metadata','title=Finding My Own Beat — Music Video',str(target)])
 print('muxed',target.name,flush=True)
checks={}
for p in [main,original]:
 run([FF,'-v','error','-xerror','-i',str(p),'-f','null','-'])
 info=probe(p);v=next(s for s in info['streams'] if s['codec_type']=='video');a=next(s for s in info['streams'] if s['codec_type']=='audio')
 assert(v['width'],v['height'],v['avg_frame_rate'])==(1920,1080,'30/1')
 assert abs(float(info['format']['duration'])-plan['duration'])<.1
 assert abs(float(a['start_time']))<.05
 checks[p.name]={'sha256':sha(p),'bytes':p.stat().st_size,'width':v['width'],'height':v['height'],'fps':v['avg_frame_rate'],'duration':info['format']['duration'],'audio_codec':a['codec_name'],'audio_start':a['start_time'],'full_decode':'passed'}
 print('decoded',p.name,flush=True)
assert stream_hash(original,'a:0')==stream_hash(song,'a:0')
assert stream_hash(main,'v:0')==stream_hash(src,'v:0')==stream_hash(original,'v:0')
def pcm(p):return np.frombuffer(run([FF,'-v','error','-i',str(p),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype=np.float32)
x=pcm(song);y=pcm(main);n=min(len(x),len(y));correlation=float(np.corrcoef(x[:n],y[:n])[0,1]);assert correlation>.99,correlation
r=subprocess.run([FF,'-hide_banner','-nostats','-i',str(main),'-an','-vf','freezedetect=n=0.001:d=2,blackdetect=d=0.5:pic_th=0.98','-f','null','-'],capture_output=True,text=True);r.check_returncode();(R/'signal-check.log').write_text(r.stderr)
black=[{'start':float(a),'end':float(b)} for a,b in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)',r.stderr)]
freeze=[{'start':float(a),'duration':float(b)} for a,b in zip(re.findall(r'freeze_start: ([\d.]+)',r.stderr),re.findall(r'freeze_duration: ([\d.]+)',r.stderr))]
samples=[]
for i,s in enumerate(plan['shots']):
 phases=[.05,.5,.95]+([.2,.4,.6,.8] if i in [1,6,8,10,12,20,28] else [])
 for f in phases:
  t=s['start']+(s['end']-s['start'])*f;samples.append({'frame':round(t*30),'time':round(t*30)/30,'shot':s['id'],'phase':f})
samples.sort(key=lambda s:s['frame']);assert len({s['frame'] for s in samples})==len(samples)
select='+'.join('eq(n,%d)'%s['frame'] for s in samples)
run([FF,'-v','error','-y','-i',str(main),'-an','-vf',"select='"+select+"'",'-vsync','0','-q:v','2','-start_number','0',str(R/'frame-%03d.jpg')])
for i,s in enumerate(samples):
 p=R/('frame-%03d.jpg'%i);assert p.exists();s['file']=p.name;s['sha256']=sha(p)
for offset in range(0,len(samples),15):
 sheet=Image.new('RGB',(1920,1925),'#172536');draw=ImageDraw.Draw(sheet)
 for j,s in enumerate(samples[offset:offset+15]):
  im=Image.open(R/s['file']);im.thumbnail((640,360));x=(j%3)*640;y=(j//3)*385;sheet.paste(im,(x,y));draw.text((x+8,y+365),f"{s['time']:.2f}s | {s['shot']} | {s['phase']}",fill='white')
 sheet.save(R/f'sheet-{offset//15+1:02d}.jpg',quality=90)
poster=next(s for s in samples if s['shot']=='look-up' and s['phase']==.5)
Image.open(R/poster['file']).save(D/'preview.jpg',quality=95)
receipt={'source_audio_sha256':sha(song),'original_mp3_packet_identity':True,'video_packet_identity_across_editions':True,'aac_source_waveform_correlation_zero_lag':correlation,'files':checks,'black_intervals':black,'frozen_intervals':freeze,'samples':samples,'review_status':'Frames extracted; human/agent visual assessment is recorded separately. No continuous listening claim.'}
(O/'verification.json').write_text(json.dumps(receipt,indent=2))
print(json.dumps({k:v for k,v in receipt.items() if k!='samples'},indent=2));print('Encoded review samples:',len(samples))
