"""Independent final integrity verification; image observations never equal art scores."""
import json,sys,subprocess,re,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from direction import digest,verify_project
from video import verify as verify_video
from delivery import delivery
from review_audio import verify_receipt
from review_direction import verify_review
from color_direction import validate as validate_color
R=ROOT/'outputs/year-without-summer'
def main():
 rows=[];ledger=json.loads((R/'research/source-ledger.json').read_text());lock=json.loads((R/'final-source-lock.json').read_text())
 for name,h in json.loads((R/'initial-input-lock.json').read_text()).items():assert digest(R/name)==h,'Measured narration changed'
 for key in ['sources','visual_references']:
  for s in ledger[key]:assert digest(R/'research'/s['file'])==s['sha256'],'Research cache changed'
 for name,h in lock['art_and_music_source'].items():assert digest(ROOT/name)==h,'Author source changed'
 provenance=json.loads((R/'music/provenance.json').read_text());assert provenance['source_sha256']==digest(ROOT/provenance['source']) and not provenance['external_samples']
 pre=json.loads((R/'preflight-summary.json').read_text());assert len(pre)==4
 audio=json.loads((R/'audio-check.json').read_text());assert len(audio['editions'])==4
 caps=json.loads((R/'caption-line-check.json').read_text());assert len(caps['editions'])==4
 seen={x['sha256'] for x in json.loads((R/'actual-viewed-boards.json').read_text())['viewings']}
 for lang in ['vi','en']:
  master=R/lang/'youtube/project'
  for cut in ['youtube','portrait']:
   p=R/lang/cut/'project';s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());v=json.loads((p/'voice.json').read_text());edit=json.loads((p/'edit-plan.json').read_text());html=(p/'index.html').read_text()
   assert s['content_id']=='year-without-summer-2026-12-09' and s['language']==lang and len(s['beats'])==12
   assert s['scene_contract']==1 and s['visual_style']=='layered-cutout-explainer-v1' and s['genre']=='explainer'
   assert v['voice']==('Hải Đăng' if lang=='vi' else 'en-US-EmmaNeural')
   assert 'background:none' in html and 'data-caption-placement="bottom"' in html
   for name in ['voiceover.wav','timeline.json']:assert digest(p/name)==digest(master/name),'Native full edition differs'
   locked=lock['projects'][f'{lang}/{cut}/project']
   for k,n in [('html','index.html'),('direction','direction-check.json'),('narration','voiceover.wav')]:assert digest(p/n)==locked[k]
   c=next(x for x in caps['editions'] if x['language']==lang and x['edition']==cut);assert c['html_sha256']==digest(p/'index.html') and c['max_rendered_lines']<=2.05 and not c['violations']
   verify_receipt(p)
   if cut=='youtube':verify_receipt(p,'output.mp4','review/encoded-speech')
   for shot in json.loads((p/'input-plan.json').read_text())['editions'][s['video_format']]:
    for a in shot:validate_color(a['scene_graph']['color_direction'])
   import xml.etree.ElementTree as ET
   for shot in edit['shots']:
    assert len(shot['scene_layers'])>=3
    for l in shot['scene_layers']:
     for a in l.get('raster_assets',[]):assert a['creator'] and a['license'] and a['source'] and digest(p/a['file'])==a['sha256']
     if l['role']=='overlay':
      svg=ET.parse(p/l['file']);assert not any(e.tag.rsplit('}',1)[-1] in ['rect','path','image','polygon','ellipse','circle'] for e in svg.iter()),'Annotation background geometry found'
   b=json.loads((p/'review/scene-graph-browser/checks.json').read_text());assert b['reverse_seek_pixel_identity'] and b['reverse_seek_dom_identity'] and len(b['samples'])==len(edit['shots'])
   assert b['html_sha256']==digest(p/'index.html') and b['direction_sha256']==digest(p/'direction-check.json')
   for x in b['samples']:assert digest(p/'review/scene-graph-browser'/x['file'])==x['sha256']
   mix=json.loads((p/'mix.json').read_text());assert mix['style']=='1816-sparse-chamber-plucked-v1' and len(mix['sections'])==6 and len(mix['events'])>25
   assert mix['voice_sha256']==digest(p/'voiceover.wav') and mix['score_sha256']==digest(p/'score.wav') and mix['mix_sha256']==digest(p/'mix.wav') and mix['video_sha256']==digest(p/'output.mp4')
   assert mix['picture_stream_unchanged'] and mix['voice_file_unchanged'] and mix['video_payload_before']==mix['video_payload_after']
   payload=subprocess.run(['ffmpeg','-v','error','-i',str(p/'output.mp4'),'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True).stdout.strip();assert payload==mix['video_payload_after']
   assert mix['music_below_voice_db']>=23 and mix['peak_dbfs']<=-.25
   a=next(a for a in audio['editions'] if a['language']==lang and a['edition']==cut);assert a['video_sha256']==digest(p/'output.mp4') and a['aac_peak']<1 and a['aac_rms']>.005
   pf=next(a for a in pre if a['language']==lang and a['edition']==cut);assert pf['html_sha256']==digest(p/'index.html');hf=json.loads(Path(pf['report']).read_text());assert hf['ok']
   for k in ['lint','runtime','layout','contrast']:assert not hf.get(k,{}).get('errorCount',0) and not hf.get(k,{}).get('warningCount',0)
   assert all(x['code'] in ['line_unread','dead_stretch'] for x in hf['craft']['findings'] if x['severity']=='warning')
   verify_video(p,expected_genre='explainer');verify_project(p);review=verify_review(p);assert review.get('frame_resolution')=='native';delivery(p,check_only=True)
   checks=json.loads((p/'review/director_pass.json').read_text());assert not checks['problems'] and not checks['frozen'] and not checks['black']
   subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(p/'output.mp4'),'-f','null','-'],check=True)
   notes=json.loads((p/'review/editorial-observations.json').read_text());idx=json.loads((p/'review/viewing-boards/index.json').read_text())
   assert notes['video_sha256']==idx['video_sha256']==digest(p/'output.mp4')
   assert notes['viewed_direction_frames']==len(review['samples'])
   assert sorted(i for b in idx['boards'] for i in b['sample_indices'])==list(range(len(review['samples'])))
   assert {b['file'] for b in notes['viewed_boards']}=={b['file'] for b in idx['boards']}
   for b in notes['viewed_boards']:assert digest(p/'review/viewing-boards'/b['file'])==b['sha256'] and b['sha256'] in seen
   info=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p/'output.mp4')],capture_output=True,text=True,check=True).stdout);vs=next(x for x in info['streams'] if x['codec_type']=='video');dims=[1920,1080] if cut=='youtube' else [1080,1920]
   assert [vs['width'],vs['height']]==dims and vs['avg_frame_rate']=='30/1'
   rows.append({'language':lang,'edition':cut,'project':str(p.relative_to(ROOT)),'video_sha256':digest(p/'output.mp4'),'voice_sha256':digest(p/'voiceover.wav'),'duration_seconds':float(info['format']['duration']),'dimensions':dims,'fps':'30/1','exact_full_pcm':True,'shots':len(edit['shots']),'direction_frames':len(review['samples']),'warning_counts':{code:sum(f['code']==code for f in hf['craft']['findings']) for code in ['line_unread','dead_stretch']},'music':{k:mix[k] for k in ['style','music_below_voice_db','peak_dbfs']},'aac_peak':a['aac_peak'],'full_decode':'passed','delivery':'passed','frozen':[],'black':[]})
   print('VERIFIED',lang,cut,flush=True)
 (R/'verification.json').write_text(json.dumps({'status':'independent-technical-integrity-not-acoustic-or-artistic-approval','editions':rows,'source_ledger':ledger,'music_provenance':provenance,'verifier_sha256':digest(Path(__file__)),'limits':['All planned encoded samples viewed, not continuous playback/listening.','ASR repetition screening can miss pronunciation/content errors.','Original qualitative diagrams and interpretive room/field scenes; modern photographs explicitly dated.','Retained caption reading and DOM-motion warnings do not equal zero editorial limitations.']},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
