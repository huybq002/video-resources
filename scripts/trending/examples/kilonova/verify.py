"""Independent final media/integrity checks; never an artistic approval score."""
import sys,json,subprocess,re
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[4];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from direction import digest,verify_project
from review_direction import verify_review
from review_audio import verify_receipt
from video import verify
from captions import layout
from delivery import delivery
r=ROOT/'outputs/kilonova';records=[]
ledger=json.loads((r/'research/source-ledger.json').read_text())
for a in ledger['sources']:assert digest(r/'research'/a['cached_file'])==a['sha256']
for a in ledger['visual_references']:assert digest(r/'research'/a['file'])==a['sha256']
for lang in ['vi','en']:
 master=r/lang/'youtube/project'
 for cut in ['youtube','portrait']:
  p=r/lang/cut/'project';s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());assert s['content_id']=='kilonova-2026-12-09' and len(s['beats'])==9
  assert digest(p/'voiceover.wav')==digest(master/'voiceover.wav') and digest(p/'timeline.json')==digest(master/'timeline.json')
  caption_words=' '.join(' '.join(c['lines']) for c in layout(s,t,1324 if cut=='youtube' else 724)).split();assert caption_words==' '.join(b['narration'] for b in s['beats']).split()
  txt=json.loads((p/'review/text-only-check.json').read_text());assert txt['html_sha256']==digest(p/'index.html') and txt['background']=='transparent' and txt['border_width']==0
  verify_receipt(p);verify_project(p);verify(p,'explainer');review=verify_review(p);delivery(p,check_only=True)
  browser=json.loads((p/'review/scene-graph-browser/checks.json').read_text());assert browser['reverse_seek_pixel_identity'] and browser['html_sha256']==digest(p/'index.html') and browser['direction_sha256']==digest(p/'direction-check.json')
  for sample in browser['samples']:assert digest(p/'review/scene-graph-browser'/sample['file'])==sample['sha256']
  m=json.loads((p/'mix.json').read_text());assert m['style']=='kilonova-seeds-of-heavy-light-v1' and m['generator_sha256']==digest(ROOT/'scripts/trending/episodes/kilonova_music.py')
  assert m['voice_sha256']==digest(p/'voiceover.wav') and m['video_sha256']==digest(p/'output.mp4') and m['picture_stream_unchanged']
  for k,n in [('mix_sha256','mix.wav'),('score_sha256','score.wav')]:assert m[k]==digest(p/n)
  assert m['music_below_voice_db']>=22 and m['peak_dbfs']<-.25
  subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p/'output.mp4'),'-f','null','-'],check=True)
  a=subprocess.run(['ffmpeg','-v','error','-i',str(p/'output.mp4'),'-map','0:a:0','-f','f32le','-'],capture_output=True,check=True);peak=float(np.abs(np.frombuffer(a.stdout,dtype='<f4')).max());assert peak<1
  info=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-of','json',str(p/'output.mp4')],capture_output=True,text=True,check=True).stdout);v=next(x for x in info['streams'] if x['codec_type']=='video');size=[1920,1080] if cut=='youtube' else [1080,1920];assert [v['width'],v['height']]==size and v['avg_frame_rate']=='30/1'
  f=re.findall(r'Report: (.+\.json)',(p/'render.log').read_text())[-1];check=json.load(open(f));assert check['ok']
  for k in ['lint','layout','contrast']:assert not check[k]['warningCount']
  assert all(a['code']=='line_unread' for a in check['craft'].get('findings',[]) if a['severity']=='warning')
  obs=json.loads((p/'review/editorial-observations.json').read_text());idx=json.loads((p/'review/viewing-boards/index.json').read_text());assert obs['video_sha256']==digest(p/'output.mp4')==idx['video_sha256']
  assert obs['viewed_direction_frames']==len(review['samples']);assert sorted(i for b in idx['boards'] for i in b['sample_indices'])==list(range(len(review['samples'])))
  for b in obs['viewed_boards']:assert digest(p/'review/viewing-boards'/b['file'])==b['sha256']
  dp=json.loads((p/'review/director_pass.json').read_text());assert not dp['frozen'] and not dp['black'] and not dp['problems'],dp
  records.append({'language':lang,'edition':cut,'duration':float(v['duration']),'narration_duration':t['durationMs']/1000,'dimensions':size,'fps':30,'sha256':digest(p/'output.mp4'),'voice_sha256':digest(p/'voiceover.wav'),'direction_samples':len(review['samples']),'boards':len(obs['viewed_boards']),'reading_warnings':check['craft']['warningCount'],'music_below_voice_db':m['music_below_voice_db'],'decoded_audio_peak':peak,'decode':'passed','full_narration_pcm_identity':True,'black_freeze':[]})
  print('VERIFIED',lang,cut,flush=True)
(r/'verification.json').write_text(json.dumps({'editions':records,'status':'technical-integrity-and-recorded-sampled-viewing-not-acoustic-or-artistic-approval','limits':['No continuous listening or playback claimed.','Caption timings are estimated within narration cues; actual warning counts are recorded per edition.','NASA artist visualisations, actual ESO spectral montage and original conceptual diagrams; not resolved merger footage, a literal Au197 path or unique provenance of every gold atom.']},indent=2)+'\n')
