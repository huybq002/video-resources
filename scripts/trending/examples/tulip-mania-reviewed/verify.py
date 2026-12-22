"""Independent final media integrity verification; never artistic or acoustic approval."""
from pathlib import Path
import sys,json,subprocess,re
ROOT=Path(__file__).resolve().parents[4];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from direction import digest,verify_project
from video import verify
from review_direction import verify_review
from review_audio import verify_receipt
from delivery import delivery
R=ROOT/'outputs/tulip-mania-reviewed';rows=[]
locks=json.loads((R/'production-plan.json').read_text())['editions'];styles=json.loads((R/'review/text-only-browser.json').read_text());assert styles['status']=='passed'
for source in json.loads((R/'research/source-ledger.json').read_text())['sources']:assert digest(R/'research'/source['file'])==source['sha256']
for l in ['vi','en']:
 master=R/l/'youtube/project'
 for c in ['youtube','portrait']:
  p=R/l/c/'project';s=json.loads((p/'summary.json').read_text());assert s['content_id']=='tulip-mania-2026-12-09' and len(s['beats'])==12
  assert digest(p/'voiceover.wav')==next(a['narration_sha256'] for a in locks if a['language']==l and a['edition']==c)
  assert digest(p/'voiceover.wav')==digest(master/'voiceover.wav') and digest(p/'timeline.json')==digest(master/'timeline.json')
  verify_receipt(p);verify(p,expected_genre='explainer');verify_project(p);review=verify_review(p);delivery(p,check_only=True)
  checks=json.loads((p/'review/director_pass.json').read_text());assert not checks['problems'] and not checks['frozen'] and not checks['black']
  for key in ['index.html','direction-check.json','voiceover.wav']:assert (p/key).is_file()
  m=json.loads((p/'mix.json').read_text());assert m['style']=='tulip-mania-original-plucked-chamber-v1' and m['generator_sha256']==digest(ROOT/'scripts/trending/episodes/tulip_mania_reviewed_music.py')
  for field,file in [('voice_sha256','voiceover.wav'),('score_sha256','score.wav'),('mix_sha256','mix.wav'),('video_sha256','output.mp4')]:assert m[field]==digest(p/file)
  assert m['music_below_voice_db']>=16 and m['peak_dbfs']<=-.25 and m['picture_stream_unchanged'] and m['voice_file_unchanged']
  payload=subprocess.run(['ffmpeg','-v','error','-i',str(p/'output.mp4'),'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True).stdout.strip();assert payload==m['video_payload_before']==m['video_payload_after']
  b=json.loads((p/'review/scene-graph-browser/checks.json').read_text());assert b['reverse_seek_pixel_identity'] and b['html_sha256']==digest(p/'index.html') and b['direction_sha256']==digest(p/'direction-check.json')
  style=next(a for a in styles['records'] if a['language']==l and a['edition']==c);assert style['html_sha256']==digest(p/'index.html') and style['annotation_rectangles']==0
  hf=Path(re.findall('Report: (.+json)',(p/'render.log').read_text())[-1]);report=json.loads(hf.read_text());assert report['ok']
  for category in ['layout','lint','contrast']:assert report.get(category,{}).get('warningCount',0)==0
  assert all(f['code']=='line_unread' for f in report.get('craft',{}).get('findings',[]) if f.get('severity')=='warning')
  viewed=json.loads((p/'review/editorial-observations.json').read_text());boards=json.loads((p/'review/viewing-boards/index.json').read_text());assert viewed['video_sha256']==boards['video_sha256']==digest(p/'output.mp4')
  assert viewed['viewed_direction_frames']==len(review['samples']) and sorted(i for b in boards['boards'] for i in b['sample_indices'])==list(range(len(review['samples'])))
  for b in viewed['viewed_boards']:assert digest(p/'review/viewing-boards'/b['file'])==b['sha256']
  subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(p/'output.mp4'),'-f','null','-'],check=True)
  probe=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p/'output.mp4')],capture_output=True,text=True,check=True).stdout);v=next(a for a in probe['streams'] if a['codec_type']=='video');size=[1920,1080] if c=='youtube' else [1080,1920];assert [v['width'],v['height']]==size and v['avg_frame_rate']=='30/1'
  rows.append({'language':l,'edition':c,'duration_seconds':float(probe['format']['duration']),'dimensions':size,'fps':'30/1','video_sha256':digest(p/'output.mp4'),'narration_sha256':digest(p/'voiceover.wav'),'direction_samples':len(review['samples']),'warnings':{k:a.get('warningCount',0) for k,a in report.items() if isinstance(a,dict) and a.get('warningCount',0)},'music_below_voice_db':m['music_below_voice_db'],'peak_dbfs':m['peak_dbfs'],'full_decode':'passed','same_full_pcm_timeline':True});print('VERIFIED',l,c,flush=True)
(R/'verification.json').write_text(json.dumps({'status':'technical-integrity-verified-not-artistic-listening-approval','editions':rows,'limits':['All required encoded samples actually viewed, not continuous playback or listening.','Reading-speed warnings and estimated intra-cue caption timing remain.','Source research read public Goldgar introduction and publisher synopsis, not full book.','Music direction and levels verified; acoustic suitability requires listening.']},ensure_ascii=False,indent=2))
