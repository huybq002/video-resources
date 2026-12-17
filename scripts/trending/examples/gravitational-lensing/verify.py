#!/usr/bin/env python3
"""Independently verify the six encoded commissioned editions, without approval scores."""
import argparse,json,re,subprocess,sys,html
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from direction import verify_project,digest
from review_audio import verify_receipt
from review_direction import verify_review
from delivery import delivery
from batch import check_excerpt
from video import verify as verify_video


def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT/'outputs/gravitational-lensing');a=p.parse_args();root=a.root.resolve();records=[]
 if (root/'final-source-lock.json').exists():
  for relative,locked in json.loads((root/'final-source-lock.json').read_text())['projects'].items():
   project=root/relative
   for key,name in [('html','index.html'),('direction','direction-check.json'),('narration','voiceover.wav')]:
    assert digest(project/name)==locked[key],'Final locked picture/narration source changed: '+relative+'/'+name
 ledger=json.loads((root/'research/source-ledger.json').read_text())
 for item in ledger['sources']:assert digest(root/'research'/item['cached_file'])==item['sha256'],'Scientific source cache changed'
 for item in ledger.get('license_sources',[]):assert digest(root/'research'/item['cached_file'])==item['sha256']
 for name,asset in json.loads((root/'media/manifest.json').read_text()).items():
  assert digest(root/'media'/Path(asset['file']).name)==asset['sha256']
  assert digest(root/'media'/f'{name}-original.jpg')==asset['original_sha256']
 for item in ledger.get('visual_references',[]):assert digest(root/'research'/item['file'])==item['sha256'],'Visual reference cache changed'
 assert (root/'research/scene-research.md').is_file(),'Scene/object research required before drawing'
 for item in json.loads((root/'music/sample-license.json').read_text())['files']:
  assert digest(root/'music/samples'/item['file'])==item['sha256'],'Piano source/license cache changed'
 initial=json.loads((root/'production-plan.json').read_text())
 initial_hash={(x['language'],x['edition']):x['narration_sha256'] for x in initial['editions']}
 for lang in ('vi','en'):
  master=root/lang/'youtube/project'
  for cut in ('youtube','shorts/part-01','shorts/part-02'):
   project=root/lang/cut/'project';summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());voice=json.loads((project/'voice.json').read_text())
   text_only=json.loads((root/'review/text-only-browser.json').read_text())
   style=next(x for x in text_only['records'] if x['language']==lang and x['edition']==cut)
   assert text_only['status']=='passed' and style['html_sha256']==digest(project/'index.html')
   assert style['annotation_rectangles']==0 and style['caption_count']>0
   assert style['first_computed_style']['background']=='rgba(0, 0, 0, 0)' and style['first_computed_style']['border']=='0px'
   assert summary['language']==lang and summary['genre']=='explainer' and summary['scene_contract']==1
   verify_receipt(project)
   if cut=='youtube':verify_receipt(project,'output.mp4','review/encoded-speech')
   edit=json.loads((project/'edit-plan.json').read_text());assert all(s.get('scene_layers') for s in edit['shots'])
   # Each bitmap must be this episode's authored model or a hash-bound licensed observation.
   licensed=json.loads((root/'media/manifest.json').read_text());used=[]
   for shot in edit['shots']:
    for layer in shot['scene_layers']:
     for asset in layer.get('raster_assets',[]):
      assert digest(project/asset['file'])==asset['sha256']
      if asset['file'].startswith('assets/original/'):
       assert asset['creator']=='Original commissioned gravitational-lensing artwork'
       assert asset['license']=='Original project artwork, owner use permitted'
       assert 'gravitational_lensing.py' in asset['source'] and 'no external image pixels' in asset['adaptation']
      else:
       assert asset['license'].startswith('CC BY 4.0') and asset['source'] in {s['url'] for s in ledger['sources']}
       assert any(all(asset[k]==entry[k] for k in ('file','sha256','source','creator','license','adaptation')) for entry in licensed.values()),'Uncredited or changed observation'
       visible_text=' '.join(' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', t)).split()) for t in re.findall(r'<text\b[^>]*>(.*?)</text>', (project/'index.html').read_text(), re.S))
       assert asset['creator'] in visible_text,'Visible full observation credit required'
       used.append(asset['file'])
   assert used and 'Observation' in (project/'index.html').read_text()
   mechanics=json.loads((project/'review/scene-graph-browser/checks.json').read_text());assert mechanics['reverse_seek_pixel_identity'] and len(mechanics['samples'])==len(edit['shots'])
   assert mechanics['html_sha256']==digest(project/'index.html') and mechanics['direction_sha256']==digest(project/'direction-check.json')
   assert len(mechanics['contacts'])==sum(len(s.get('scene_graph',{}).get('contacts',[])) for s in edit['shots'])
   if mechanics['contacts']:assert mechanics['negative_control_float_detected']
   for sample in mechanics['samples']:assert digest(project/'review/scene-graph-browser'/sample['file'])==sample['sha256']
   assert summary['content_id']=='gravitational-lensing-2026-12-08'
   assert voice['voice']==('Hải Đăng' if lang=='vi' else 'en-US-EmmaNeural')
   assert initial_hash[lang,cut]==digest(project/'voiceover.wav'),'Picture revision altered narration'
   piano=json.loads((project/'mix.json').read_text())
   assert piano['style']=='acoustic-piano-gravitational-lensing','Commissioned prompt defaults to original acoustic piano'
   assert len(piano['sections'])==4 and len(piano['events'])>50,'Piano must cover the full authored composition'
   assert piano['voice_sha256']==digest(project/'voiceover.wav')
   assert piano['score_sha256']==digest(project/'score.wav') and piano['mix_sha256']==digest(project/'mix.wav')
   assert piano['video_sha256']==digest(project/'output.mp4')
   assert piano['picture_stream_unchanged'] and piano['video_payload_before']==piano['video_payload_after']
   payload=subprocess.run(['ffmpeg','-v','error','-i',str(project/'output.mp4'),'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True).stdout.strip()
   assert payload==piano['video_payload_after'],'Encoded picture differs from the piano remux receipt'
   assert piano['peak_dbfs']<=-.25 and piano['music_below_voice_db']>=16,'Piano masking/clipping check failed'
   verify_video(project,expected_genre='explainer')
   verify_project(project);review=verify_review(project)
   checks=json.loads((project/'review/director_pass.json').read_text());assert not checks['problems']
   delivery(project,check_only=True)
   subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(project/'output.mp4'),'-f','null','-'],check=True)
   excerpt=None
   if cut!='youtube':
    assert piano['source_score_sha256']==digest(master/'score.wav'),'Portrait piano is bound to another master score'
    bounds=(0,10) if cut.endswith('01') else (10,20);check_excerpt(master,project,{'start_beat':bounds[0],'end_beat':bounds[1]});excerpt={'range':bounds,'exact_pcm':True}
   paths=re.findall(r'Report: (.+\.json)',(project/'render.log').read_text());check_path=Path(paths[-1]);hf=json.loads(check_path.read_text());assert hf['ok']
   assert not hf.get('lint',{}).get('warningCount',0),'Unresolved source lint warnings'
   assert not hf.get('layout',{}).get('warningCount',0),'Unresolved text layout warnings'
   assert not hf.get('contrast',{}).get('warningCount',0),'Unresolved contrast warnings'
   assert all(f['code']=='line_unread' for f in hf.get('craft',{}).get('findings',[]) if f.get('severity')=='warning'),'Unresolved typography warning'
   viewed=json.loads((project/'review/editorial-observations.json').read_text())
   assert viewed['video_sha256']==digest(project/'output.mp4'),'Editorial notes refer to an older export'
   assert viewed['viewed_direction_frames']==len(review['samples']),'Not all planned direction samples have a recorded viewing'
   board_index=json.loads((project/'review/viewing-boards/index.json').read_text())
   assert board_index['video_sha256']==digest(project/'output.mp4')
   assert viewed['unique_frame_hashes_viewed']==len({s['sha256'] for s in review['samples']})
   assert sorted(i for b in board_index['boards'] for i in b['sample_indices'])==list(range(len(review['samples'])))
   assert {b['file'] for b in viewed['viewed_boards']}=={b['file'] for b in board_index['boards']}
   for b in viewed['viewed_boards']:assert digest(project/'review/viewing-boards'/b['file'])==b['sha256'],'A viewed board changed'
   info=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(project/'output.mp4')],capture_output=True,text=True,check=True).stdout)
   v=next(x for x in info['streams'] if x['codec_type']=='video');size=[1920,1080] if cut=='youtube' else [1080,1920];assert [v['width'],v['height']]==size
   assert v['avg_frame_rate']=='30/1','Expected native 30 fps production'
   records.append({'language':lang,'edition':cut,'project':str(project.relative_to(ROOT)),'video_sha256':digest(project/'output.mp4'),'voice_sha256':digest(project/'voiceover.wav'),'duration_seconds':float(info['format']['duration']),'timeline_duration_seconds':timing['durationMs']/1000,'dimensions':size,'fps':v['avg_frame_rate'],'voice_metadata':voice['voice'],'shots':len(json.loads((project/'edit-plan.json').read_text())['shots']),'direction_frames':len(review['samples']),'direction_sheets':len(review['sheets']),'frozen_intervals':checks['frozen'],'black_intervals':checks['black'],'full_video_audio_decode':'passed','delivery_hashes_and_codecs':'passed','narration_preserved_from_initial':True,'excerpt':excerpt,'hyperframes_check':str(check_path.relative_to(ROOT)),'warning_counts':{k:v.get('warningCount',0) for k,v in hf.items() if isinstance(v,dict) and v.get('warningCount',0)}})
   records[-1]['piano']={k:piano[k] for k in ('style','music_below_voice_db','peak_dbfs','score_sha256','mix_sha256','picture_stream_unchanged','voice_file_unchanged')}
   print('VERIFIED',lang,cut,flush=True)
 report={'status':'technical-integrity-verified-not-artistic-or-listening-approval','editions':records,'piano_instrument':json.loads((root/'music/sample-license.json').read_text()),'source_ledger':json.loads((root/'research/source-ledger.json').read_text()),'code_sha256':{p:digest(ROOT/p) for p in ('scripts/trending/episodes/gravitational_lensing.py','scripts/trending/episodes/gravitational_lensing_piano.py','scripts/trending/stagecraft.py','scripts/trending/scene_graph.py','scripts/trending/motion.py','scripts/trending/review_direction.py','scripts/books/video.py','scripts/trending/review_audio.py','scripts/trending/compose.py','scripts/trending/direction.py')},'limits':['Encoded sampled frames were viewed; receipts alone do not approve artistic quality.','No continuous playback/listening or acoustic voice approval is claimed.','No audience-retention or current market-trend result.','Speech ASR detected no unexpected eight-token repetitions; it can miss errors and is not acoustic approval.','Caption timing within measured cues is estimated; Vietnamese whitespace-token reading warnings are retained.']}
 if (root/'media/manifest.json').exists():
  report['licensed_visual_assets']=json.loads((root/'media/manifest.json').read_text())
 (root/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print('Six encoded editions, exact PCM parts, native dimensions, audio/video decoding and all frame hashes verified.')

if __name__=='__main__':main()
