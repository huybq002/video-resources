from pathlib import Path
import os,json,subprocess,hashlib,math
r=Path.cwd();root=r/'outputs/methuselah';py='/tmp/pharaoh-venv/bin/python';e=os.environ.copy();e.update(PATH=str(r/'.cache/pharaoh-tools')+':'+e['PATH'],HYPERFRAMES_FFMPEG_PATH=str(r/'.cache/pharaoh-tools/ffmpeg'),HYPERFRAMES_FFPROBE_PATH=str(r/'.cache/pharaoh-tools/ffprobe'),PUPPETEER_EXECUTABLE_PATH='/opt/google/chrome/chrome',HYPERFRAMES_RENDER_DETACHED='1',PRODUCER_FORCE_SCREENSHOT='true')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def run(cmd,**kw):return subprocess.run(cmd,env=e,check=True,**kw)
def info(p):return next(x for x in json.loads(run(['ffprobe','-v','error','-show_streams','-show_data_hash','sha256','-of','json',str(p)],capture_output=True,text=True).stdout)['streams'] if x['codec_type']=='video')
def payload(p,frames=None,vcl=False):
 cmd=['ffmpeg','-v','error','-i',str(p),'-map','0:v:0','-c:v','copy']+(['-frames:v',str(frames)] if frames else [])+(['-bsf:v','filter_units=pass_types=1|5'] if vcl else [])+['-f','hash','-hash','sha256','-'];return run(cmd,capture_output=True,text=True).stdout.strip()
checks=json.loads((root/'preflight-summary.json').read_text());assert len(checks)==4
for c in checks:assert c['html_sha256']==sha(root/c['language']/c['edition']/'project/index.html')
for l in ['en','vi']:
 for cut in ['youtube','portrait']:
  p=root/l/cut/'project';old=root/'rejected/encoded-v6'/l/cut/'output.mp4';tim=json.loads((p/'timeline.json').read_text());a=math.ceil(tim['cues'][11]['startMs']*30/1000);before=info(old);n=int(before['nb_frames']);out=p/'closing-v7.mp4'
  print('CLOSING',l,cut,'cut frame',a,'tail frames',n-a,flush=True)
  with (p/'closing-render.log').open('w') as f:run(['npx','--yes','hyperframes','render','--start',str(a/30),'--end',str(tim['durationMs']/1000),'--fps','30','--workers','4','--quality','standard','--output',str(out)],cwd=p,stdout=f,stderr=subprocess.STDOUT)
  tail=info(out);assert int(tail['nb_frames'])==n-a,(tail['nb_frames'],n-a)
  assert tail['extradata_hash']==before['extradata_hash'],'H264 SPS/PPS differs; cannot stream-copy splice'
  prefix=p/'prefix-v6.mp4';run(['ffmpeg','-v','error','-y','-i',str(old),'-map','0:v:0','-frames:v',str(a),'-an','-c:v','copy',str(prefix)])
  assert int(info(prefix)['nb_frames'])==a
  listing=p/'closing-concat.txt';listing.write_text("file '"+str(prefix)+"'\nfile '"+str(out)+"'\n")
  patched=p/'output-patched.mp4';run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(listing),'-map','0:v:0','-an','-c:v','copy','-movflags','+faststart',str(patched)])
  after=info(patched);assert int(after['nb_frames'])==n and after['avg_frame_rate']=='30/1'
  old_prefix=payload(old,a,True);assert payload(patched,a,True)==old_prefix,'Unchanged VCL picture prefix differs'
  decoded=[]
  for f in [old,patched]:decoded.append(run(['ffmpeg','-v','error','-i',str(f),'-map','0:v:0','-frames:v',str(a),'-f','framemd5','-'],capture_output=True,text=True).stdout)
  assert decoded[0]==decoded[1],'Earlier decoded frames changed'
  decoded_sha=hashlib.sha256(decoded[0].encode()).hexdigest()
  record={'original_video_sha256':sha(old),'original_source':str(old.relative_to(root)),'cut_frame':a,'cut_seconds':a/30,'original_frames':n,'tail_frames':n-a,'fps':'30/1','codec_extradata_identical':True,'prefix_payload_kind':'H264 VCL NAL types1/5; codec and supplemental headers excluded','decoded_prefix_framemd5_sha256':decoded_sha,'prefix_payload_before':old_prefix,'prefix_payload_after':old_prefix,'patched_picture_payload':payload(patched),'tail_sha256':sha(out),'html_sha256':sha(p/'index.html'),'direction_sha256':sha(p/'direction-check.json'),'method':'Render only closing from first native closing I-frame, then stream-copy prefix and new tail. Earlier VCL picture data and every decoded prefix frame remain identical; concat may insert non-picture headers; all frames are rechecked after remux.'}
  patched.replace(p/'output.mp4');(p/'scoped-picture-patch.json').write_text(json.dumps(record,indent=2)+'\n');print('PATCHED',l,cut,flush=True)
run([py,'scripts/trending/episodes/methuselah_music.py'],stdout=(root/'music-apply-v7.log').open('w'),stderr=subprocess.STDOUT)
run([py,'.cache/methuselah-audio-check.py'],stdout=(root/'audio-check-v7.log').open('w'),stderr=subprocess.STDOUT)
run(['python3','-u','.cache/methuselah-encoded-speech.py'],stdout=(root/'encoded-speech-v7.log').open('w'),stderr=subprocess.STDOUT)
for l in ['en','vi']:
 for c in ['youtube','portrait']:
  p=root/l/c/'project'
  with (p/'post-music-v7.log').open('w') as f:
   for cmd in [[py,'scripts/books/video.py','verify','--project',str(p)],[py,'scripts/books/delivery.py','--project',str(p)],[py,'scripts/books/review_edits.py','--project',str(p)]]:run(cmd,stdout=f,stderr=subprocess.STDOUT)
  print('READY_FOR_CURRENT_VIEW',l,c,flush=True)
