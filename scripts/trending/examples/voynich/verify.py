#!/usr/bin/env python3
"""Independently verify the six encoded commissioned editions, without approval scores."""
import argparse,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from direction import verify_project,digest
from review_direction import verify_review
from delivery import delivery
from batch import check_excerpt
from video import verify as verify_video


def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT/'outputs/voynich');a=p.parse_args();root=a.root.resolve();records=[]
 initial=json.loads((root/'production-plan.json').read_text())
 initial_hash={(x['language'],x['edition']):x['narration_sha256'] for x in initial['editions']}
 for lang in ('vi','en'):
  master=root/lang/'youtube/project'
  for cut in ('youtube','shorts/part-01','shorts/part-02'):
   project=root/lang/cut/'project';summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());voice=json.loads((project/'voice.json').read_text())
   assert summary['language']==lang and summary['genre']=='explainer'
   assert summary['content_id']=='voynich-evidence-2026-12-02'
   assert voice['voice']==('Ngọc Linh' if lang=='vi' else 'en-US-EmmaNeural')
   assert initial_hash[lang,cut]==digest(project/'voiceover.wav'),'Picture revision altered narration'
   verify_video(project,expected_genre='explainer')
   verify_project(project);review=verify_review(project)
   checks=json.loads((project/'review/director_pass.json').read_text());assert not checks['problems']
   delivery(project,check_only=True)
   subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(project/'output.mp4'),'-f','null','-'],check=True)
   excerpt=None
   if cut!='youtube':
    bounds=(0,12) if cut.endswith('01') else (12,24);check_excerpt(master,project,{'start_beat':bounds[0],'end_beat':bounds[1]});excerpt={'range':bounds,'exact_pcm':True}
   paths=re.findall(r'Report: (.+\.json)',(project/'render.log').read_text());check_path=Path(paths[-1]);hf=json.loads(check_path.read_text());assert hf['ok']
   assert not hf.get('layout',{}).get('warningCount',0),'Unresolved text layout warnings'
   assert not hf.get('contrast',{}).get('warningCount',0),'Unresolved contrast warnings'
   assert all(f['code']=='line_unread' for f in hf.get('craft',{}).get('findings',[]) if f.get('severity')=='warning'),'Unresolved typography warning'
   viewed=json.loads((project/'review/editorial-observations.json').read_text())
   assert viewed['video_sha256']==digest(project/'output.mp4'),'Editorial notes refer to an older export'
   assert viewed['viewed_direction_frames']==len(review['samples']),'Not all planned direction samples have a recorded viewing'
   info=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(project/'output.mp4')],capture_output=True,text=True,check=True).stdout)
   v=next(x for x in info['streams'] if x['codec_type']=='video');size=[1920,1080] if cut=='youtube' else [1080,1920];assert [v['width'],v['height']]==size
   records.append({'language':lang,'edition':cut,'project':str(project.relative_to(ROOT)),'video_sha256':digest(project/'output.mp4'),'voice_sha256':digest(project/'voiceover.wav'),'duration_seconds':timing['durationMs']/1000,'dimensions':size,'fps':v['avg_frame_rate'],'voice_metadata':voice['voice'],'shots':len(json.loads((project/'edit-plan.json').read_text())['shots']),'direction_frames':len(review['samples']),'direction_sheets':len(review['sheets']),'frozen_intervals':checks['frozen'],'black_intervals':checks['black'],'full_video_audio_decode':'passed','delivery_hashes_and_codecs':'passed','narration_preserved_from_initial':True,'excerpt':excerpt,'hyperframes_check':str(check_path.relative_to(ROOT)),'warning_counts':{k:v.get('warningCount',0) for k,v in hf.items() if isinstance(v,dict) and v.get('warningCount',0)}})
   print('VERIFIED',lang,cut,flush=True)
 report={'status':'technical-integrity-verified-not-artistic-or-listening-approval','editions':records,'source_derivatives':json.loads((root/'research/reproducibility.json').read_text()),'code_sha256':{p:digest(ROOT/p) for p in ('scripts/trending/episodes/voynich.py','scripts/trending/captions.py')},'limits':['Encoded sampled frames were viewed; receipts alone do not approve artistic quality.','No continuous playback/listening or acoustic voice approval is claimed.','No audience-retention or current market-trend result.','Caption timing within measured cues is estimated; Vietnamese whitespace-token reading warnings are retained.']}
 (root/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print('Six encoded editions, exact PCM parts, native dimensions, audio/video decoding and all frame hashes verified.')

if __name__=='__main__':main()
