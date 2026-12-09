"""Independent final file verification; integrity checks do not award artistic approval."""
import argparse,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from direction import verify_project,digest
from review_audio import verify_receipt
from review_direction import verify_review
from delivery import delivery
from batch import check_excerpt
from video import verify as verify_video

def main():
 q=argparse.ArgumentParser();q.add_argument('--root',type=Path,default=ROOT/'outputs/diamond-rain');a=q.parse_args();r=a.root.resolve();records=[]
 ledger=json.loads((r/'research/source-ledger.json').read_text())
 for item in ledger['sources']+ledger['license_sources']:assert digest(r/'research'/item['cached_file'])==item['sha256']
 assets=json.loads((r/'media/manifest.json').read_text())
 for item in assets.values():assert digest(r/'media'/Path(item['file']).name)==item['sha256']
 assert (r/'research/scene-research.md').is_file()
 locked=json.loads((r/'final-source-lock.json').read_text())['projects'];initial=json.loads((r/'production-plan.json').read_text());narration={(x['language'],x['edition']):x['narration_sha256'] for x in initial['editions']}
 textcheck=json.loads((r/'review/text-only-browser.json').read_text());assert textcheck['status']=='passed'
 for lang in ('vi','en'):
  master=r/lang/'youtube/project'
  for cut in ('youtube','shorts/part-01','shorts/part-02'):
   p=r/lang/cut/'project';s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());voice=json.loads((p/'voice.json').read_text());relative=str(p.relative_to(r));edit=json.loads((p/'edit-plan.json').read_text())
   for key,file in [('html','index.html'),('direction','direction-check.json'),('narration','voiceover.wav')]:assert locked[relative][key]==digest(p/file)
   assert s['language']==lang and s['genre']=='explainer' and s['scene_contract']==1 and s['content_id']=='diamond-rain-2026-12-08'
   assert s['visual_style']=='layered-cutout-explainer-v1' and len(s['beats'])==(16 if cut=='youtube' else 8)
   assert voice['voice']==('Hải Đăng' if lang=='vi' else 'en-US-EmmaNeural')
   assert narration[lang,cut]==digest(p/'voiceover.wav')
   verify_receipt(p)
   if cut=='youtube':verify_receipt(p,'output.mp4','review/encoded-speech')
   style=next(x for x in textcheck['records'] if x['language']==lang and x['edition']==cut);assert style['html_sha256']==digest(p/'index.html') and style['annotation_rectangles']==0 and style['caption_count']>0
   assert style['first_computed_style']['background']=='rgba(0, 0, 0, 0)' and style['first_computed_style']['border']=='0px'
   for shot in edit['shots']:
    assert shot.get('scene_layers')
    for layer in shot['scene_layers']:
     for asset in layer.get('raster_assets',[]):
      assert asset['file'] in (assets['neptune']['file'],assets['uranus']['file']),'Unlicensed reference figure embedded'
      assert digest(p/asset['file'])==asset['sha256']
      assert any(all(asset[k]==v[k] for k in ('file','sha256','source','creator','license','adaptation')) for v in assets.values())
   browser=json.loads((p/'review/scene-graph-browser/checks.json').read_text());assert browser['reverse_seek_pixel_identity'] and browser['html_sha256']==digest(p/'index.html') and browser['direction_sha256']==digest(p/'direction-check.json')
   assert len(browser['samples'])==len(edit['shots'])
   for sample in browser['samples']:assert digest(p/'review/scene-graph-browser'/sample['file'])==sample['sha256']
   m=json.loads((p/'mix.json').read_text());assert m['style']=='deep-interior-crystalline-ambient-diamond-v1' and len(m['events'])==6
   assert m['generator_sha256']==digest(ROOT/'scripts/trending/episodes/diamond_rain_ambient.py')
   for key,file in [('voice_sha256','voiceover.wav'),('score_sha256','score.wav'),('mix_sha256','mix.wav'),('video_sha256','output.mp4')]:assert m[key]==digest(p/file)
   assert m['picture_stream_unchanged'] and m['voice_file_unchanged'] and m['video_payload_before']==m['video_payload_after']
   payload=subprocess.run(['ffmpeg','-v','error','-i',str(p/'output.mp4'),'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True).stdout.strip();assert payload==m['video_payload_after']
   assert m['peak_dbfs']<=-.25 and m['music_below_voice_db']>=16
   verify_video(p,expected_genre='explainer');verify_project(p);review=verify_review(p);checks=json.loads((p/'review/director_pass.json').read_text());assert not checks['problems']
   delivery(p,check_only=True);subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(p/'output.mp4'),'-f','null','-'],check=True)
   excerpt=None
   if cut!='youtube':
    bounds=(0,8) if cut.endswith('01') else (8,16);check_excerpt(master,p,{'start_beat':bounds[0],'end_beat':bounds[1]});assert m['source_score_sha256']==digest(master/'score.wav');excerpt={'range':bounds,'exact_pcm':True}
   paths=re.findall(r'Report: (.+\.json)',(p/'render.log').read_text());hfpath=Path(paths[-1]);hf=json.loads(hfpath.read_text());assert hf['ok']
   for key in ('lint','layout','contrast'):assert not hf.get(key,{}).get('warningCount',0),'Unresolved '+key+' warning'
   assert all(f['code']=='line_unread' for f in hf.get('craft',{}).get('findings',[]) if f.get('severity')=='warning')
   viewed=json.loads((p/'review/editorial-observations.json').read_text());boards=json.loads((p/'review/viewing-boards/index.json').read_text());assert viewed['video_sha256']==boards['video_sha256']==digest(p/'output.mp4')
   assert viewed['viewed_direction_frames']==len(review['samples']) and viewed['unique_frame_hashes_viewed']==len({x['sha256'] for x in review['samples']})
   assert sorted(i for b in boards['boards'] for i in b['sample_indices'])==list(range(len(review['samples'])))
   assert {b['file'] for b in viewed['viewed_boards']}=={b['file'] for b in boards['boards']}
   for b in viewed['viewed_boards']:assert digest(p/'review/viewing-boards'/b['file'])==b['sha256']
   info=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p/'output.mp4')],capture_output=True,text=True,check=True).stdout);v=next(x for x in info['streams'] if x['codec_type']=='video');size=[1920,1080] if cut=='youtube' else [1080,1920];assert [v['width'],v['height']]==size and v['avg_frame_rate']=='30/1'
   records.append({'language':lang,'edition':cut,'video_sha256':digest(p/'output.mp4'),'duration_seconds':float(info['format']['duration']),'dimensions':size,'fps':v['avg_frame_rate'],'voice':voice['voice'],'shots':len(edit['shots']),'direction_frames':len(review['samples']),'full_audio_video_decode':'passed','exact_pcm_excerpt':excerpt,'frozen_intervals':checks['frozen'],'black_intervals':checks['black'],'music':{k:m[k] for k in ('style','music_below_voice_db','peak_dbfs','picture_stream_unchanged','voice_file_unchanged')},'hyperframes_check':str(hfpath),'warning_counts':{k:v.get('warningCount',0) for k,v in hf.items() if isinstance(v,dict) and v.get('warningCount',0)}});print('VERIFIED',lang,cut,flush=True)
 (r/'verification.json').write_text(json.dumps({'status':'technical-integrity-verified-not-artistic-or-listening-approval','editions':records,'source_ledger':ledger,'licensed_assets':assets,'limits':['Encoded sampled frame review is not continuous playback or listening.','ASR repetition checks do not prove pronunciation, complete wording or emotional delivery.','Planetary diamond rain is inference; original diagrams are qualitative, unscaled and not measured data.','Music suitability has editorial direction and technical mix checks; human acoustic audition remains necessary.','Caption timing within each measured cue is estimated; remaining reading-speed warnings are reported.']},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
