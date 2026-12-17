#!/usr/bin/env python3
"""Independently verify the four encoded commissioned editions, without approval scores."""
import argparse,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from direction import verify_project,digest
from color_direction import validate as validate_color
from review_audio import verify_receipt
from review_direction import verify_review
from delivery import delivery
from video import verify as verify_video


def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT/'outputs/methuselah');a=p.parse_args();root=a.root.resolve();records=[]
 if (root/'final-source-lock.json').exists():
  for relative,locked in json.loads((root/'final-source-lock.json').read_text())['projects'].items():
   project=root/relative
   for key,name in [('html','index.html'),('direction','direction-check.json'),('narration','voiceover.wav')]:
    assert digest(project/name)==locked[key],'Final locked picture/narration source changed: '+relative+'/'+name
 for name,sha in json.loads((root/'final-source-lock.json').read_text())['art_and_music_source'].items():assert digest(ROOT/name)==sha,'Final art/music author source changed'
 ledger=json.loads((root/'research/source-ledger.json').read_text())
 for item in ledger['sources']:assert digest(root/'research'/item['file'])==item['sha256'],'Scientific source cache changed'
 for item in ledger.get('visual_references',[]):assert digest(root/'research'/item['file'])==item['sha256'],'Visual reference cache changed'
 assert (root/'research/scene-research.md').is_file(),'Scene/object research required before drawing'
 provenance=json.loads((root/'music/provenance.json').read_text())
 assert provenance['source_sha256']==digest(ROOT/'scripts/trending/episodes/methuselah_music.py'),'Original chamber score source changed'
 audio=json.loads((root/'audio-check.json').read_text());assert len(audio['editions'])==4
 for row in audio['editions']:
  assert row['aac_peak']<1 and .15<row['quiet_score_blocks_fraction']<.93
  project=root/row['language']/row['edition']/'project';assert digest(project/'output.mp4')==row['video_sha256'] and digest(project/'score.wav')==row['score_sha256']
 initial=json.loads((root/'initial-input-lock.json').read_text())
 for name,sha in initial.items():assert digest(root/name)==sha,'Initial narration/timing changed'
 for lang in ('vi','en'):
  master=root/lang/'youtube/project'
  for cut in ('youtube','portrait'):
   project=root/lang/cut/'project';summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());voice=json.loads((project/'voice.json').read_text())
   html=(project/'index.html').read_text();assert 'background:none' in html,'Text-only caption style missing'
   assert summary['language']==lang and summary['genre']=='explainer' and summary['scene_contract']==1 and summary['visual_style']=='layered-cutout-explainer-v1'
   verify_receipt(project)
   if cut=='youtube':verify_receipt(project,'output.mp4','review/encoded-speech')
   geometry=json.loads((project/'review/parallax-geometry.json').read_text())
   assert geometry['html_sha256']==digest(project/'index.html') and geometry['direction_sha256']==digest(project/'direction-check.json')
   assert len(geometry['samples'])==19 and all(x['projection_error_px']<=4 and x['sun_separation_px']>=60 and abs(x['ellipse_equation']-1)<=.025 for x in geometry['samples'])
   spacing=json.loads((project/'review/closing-spacing.json').read_text())
   assert spacing['html_sha256']==digest(project/'index.html') and spacing['direction_sha256']==digest(project/'direction-check.json')
   assert len(spacing['samples'])==13 and all(x['label_to_round_cap_gap_px']>=12 and x['round_cap_to_axis_digit_gap_px']>=12 and x['negative_control_collision_detected'] for x in spacing['samples'])
   edit=json.loads((project/'edit-plan.json').read_text());assert all(s.get('scene_layers') for s in edit['shots'])
   plan=json.loads((project/'input-plan.json').read_text())
   for cuts in plan['editions'].values():
    for beat in cuts:
     for shot in beat:validate_color(shot['scene_graph']['color_direction'])
   for shot in edit['shots']:
    for layer in shot['scene_layers']:
     for asset in layer.get('raster_assets',[]):
      assert asset.get('creator') and asset.get('license') and asset.get('source')
      assert digest(project/asset['file'])==asset['sha256']
   mechanics=json.loads((project/'review/scene-graph-browser/checks.json').read_text());assert mechanics['reverse_seek_pixel_identity'] and len(mechanics['samples'])==len(edit['shots'])
   assert mechanics['html_sha256']==digest(project/'index.html') and mechanics['direction_sha256']==digest(project/'direction-check.json')
   assert len(mechanics['contacts'])==sum(len(s.get('scene_graph',{}).get('contacts',[])) for s in edit['shots'])
   if mechanics['contacts']:assert mechanics['negative_control_float_detected']
   for sample in mechanics['samples']:assert digest(project/'review/scene-graph-browser'/sample['file'])==sample['sha256']
   assert summary['content_id']=='methuselah-2026-12-09'
   assert voice['voice']==('Hải Đăng' if lang=='vi' else 'en-US-EmmaNeural')
   assert digest(master/'voiceover.wav')==digest(project/'voiceover.wav'),'Portrait must preserve the full master PCM'
   assert digest(master/'timeline.json')==digest(project/'timeline.json'),'Portrait timeline differs from full master'
   mix_meta=json.loads((project/'mix.json').read_text())
   assert mix_meta['style']=='methuselah-chamber-harmonics-v1'
   assert len(mix_meta['sections'])==5 and len(mix_meta['events'])==29
   assert all(e['kind'] in ('bowed-harmonic','soft-upper-answer') for e in mix_meta['events'])
   assert all(s['bpm'] is None for s in mix_meta['sections'])
   assert mix_meta['voice_sha256']==digest(project/'voiceover.wav')
   assert mix_meta['score_sha256']==digest(project/'score.wav') and mix_meta['mix_sha256']==digest(project/'mix.wav')
   assert mix_meta['video_sha256']==digest(project/'output.mp4')
   assert mix_meta['picture_stream_unchanged'] and mix_meta['video_payload_before']==mix_meta['video_payload_after']
   payload=subprocess.run(['ffmpeg','-v','error','-i',str(project/'output.mp4'),'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True).stdout.strip()
   assert payload==mix_meta['video_payload_after'],'Encoded picture differs from the music remux receipt'
   patch=json.loads((project/'scoped-picture-patch.json').read_text())
   assert patch['html_sha256']==digest(project/'index.html') and patch['direction_sha256']==digest(project/'direction-check.json')
   assert digest(root/patch['original_source'])==patch['original_video_sha256'] and patch['codec_extradata_identical']
   assert payload==patch['patched_picture_payload']
   prefix=subprocess.run(['ffmpeg','-v','error','-i',str(project/'output.mp4'),'-map','0:v:0','-frames:v',str(patch['cut_frame']),'-c:v','copy','-bsf:v','filter_units=pass_types=1|5','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True).stdout.strip()
   assert prefix==patch['prefix_payload_before']==patch['prefix_payload_after']
   frame_md5=subprocess.run(['ffmpeg','-v','error','-i',str(project/'output.mp4'),'-map','0:v:0','-frames:v',str(patch['cut_frame']),'-f','framemd5','-'],capture_output=True,check=True).stdout
   import hashlib
   assert hashlib.sha256(frame_md5).hexdigest()==patch['decoded_prefix_framemd5_sha256'],'Earlier decoded frames changed'

   assert mix_meta['peak_dbfs']<=-.25 and mix_meta['music_below_voice_db']>=23,'Music masking/clipping check failed'
   verify_video(project,expected_genre='explainer')
   verify_project(project);review=verify_review(project)
   checks=json.loads((project/'review/director_pass.json').read_text());assert not checks['problems']
   delivery(project,check_only=True)
   subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(project/'output.mp4'),'-f','null','-'],check=True)
   excerpt={'full_native_edition':True,'exact_full_pcm':True}
   preflight=next(x for x in json.loads((root/'preflight-summary.json').read_text()) if x['language']==lang and x['edition']==cut)
   assert preflight['html_sha256']==digest(project/'index.html'),'Preflight belongs to an earlier picture'
   check_path=Path(preflight['report']);hf=json.loads(check_path.read_text());assert hf['ok']
   assert not hf.get('lint',{}).get('warningCount',0),'Unresolved source lint warnings'
   assert not hf.get('layout',{}).get('warningCount',0),'Unresolved text layout warnings'
   assert not hf.get('contrast',{}).get('warningCount',0),'Unresolved contrast warnings'
   assert all(f['code'] in ('line_unread','dead_stretch') for f in hf.get('craft',{}).get('findings',[]) if f.get('severity')=='warning'),'Unreviewed craft warning'
   # DOM-only signatures can miss internal SVG marker movement. Preserve the
   # warning itself, require unchanged pixel freeze checks and actual frame review.
   assert not checks['frozen'] and not checks['black']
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
   records[-1]['music']={k:mix_meta[k] for k in ('style','music_below_voice_db','peak_dbfs','score_sha256','mix_sha256','picture_stream_unchanged','voice_file_unchanged')}
   print('VERIFIED',lang,cut,flush=True)
 report={'status':'technical-integrity-verified-not-artistic-or-listening-approval','editions':records,'music_provenance':provenance,'source_ledger':json.loads((root/'research/source-ledger.json').read_text()),'code_sha256':{p:digest(ROOT/p) for p in ('scripts/trending/examples/methuselah/author.py','scripts/trending/examples/methuselah/verify.py','scripts/trending/episodes/bermuda_piano.py','scripts/trending/episodes/methuselah.py','scripts/trending/episodes/methuselah_music.py','scripts/trending/stagecraft.py','scripts/trending/scene_graph.py','scripts/trending/motion.py','scripts/trending/review_direction.py','scripts/books/video.py','scripts/trending/review_audio.py','scripts/trending/compose.py','scripts/trending/direction.py')},'limits':['Encoded sampled frames were viewed; receipts alone do not approve artistic quality.','No continuous playback/listening or acoustic voice approval is claimed.','No audience-retention or current market-trend result.','Speech ASR detected no unexpected eight-token repetitions; it can miss errors and is not acoustic approval.','Caption timing within measured cues is estimated; Vietnamese whitespace-token reading warnings are retained.']}
 if (root/'media/manifest.json').exists():
  report['licensed_visual_assets']=json.loads((root/'media/manifest.json').read_text())
 (root/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print('Four encoded editions, identical full PCM portraits, native dimensions, audio/video decoding and all frame hashes verified.')

if __name__=='__main__':main()
