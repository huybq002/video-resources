#!/usr/bin/env python3
"""Independent integrity checks for the commissioned VI editions."""
import sys,json,subprocess,argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path[:0]=[str(ROOT/'scripts/books'),str(ROOT/'scripts/trending')]
from video import verify
from direction import verify_project,digest
from review_direction import verify_review
from delivery import delivery
from batch import check_excerpt
parser=argparse.ArgumentParser();parser.add_argument('--language',choices=['vi','en'],default='vi');args=parser.parse_args();lang=args.language
root=ROOT/'outputs/whale52';records=[];master=root/lang/'youtube/project'
for cut in ('youtube','shorts/part-01','shorts/part-02'):
 p=root/lang/cut/'project';verify(p,expected_genre='explainer');verify_project(p);review=verify_review(p);delivery(p,check_only=True)
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p/'output.mp4'),'-f','null','-'],check=True)
 if cut!='youtube':
  a,b=(0,7) if cut.endswith('01') else (7,14);check_excerpt(master,p,{'start_beat':a,'end_beat':b})
 t=json.loads((p/'timeline.json').read_text());checks=json.loads((p/'review/director_pass.json').read_text());assert not checks['problems']
 assert json.loads((p/'voice.json').read_text())['voice']==('Hải Đăng' if lang=='vi' else 'en-US-EmmaNeural')
 records.append({'edition':cut,'seconds':t['durationMs']/1000,'video_sha256':digest(p/'output.mp4'),'narration_sha256':digest(p/'voiceover.wav'),'direction_samples':len(review['samples']),'full_decode':True,'exact_pcm_excerpt':cut!='youtube','frozen':checks['frozen'],'black':checks['black']})
(root/('verification.json' if lang=='vi' else 'verification-en.json')).write_text(json.dumps({'editions':records,'limits':['No continuous listening claimed.','Caption timings within cues are estimated.','Schematic visuals, not identified whale, measured waveform or anatomy.','No current market-demand or audience-retention claim.']},ensure_ascii=False,indent=2))
