"""Author the owner's requested picture/rhythm revision without overwriting v1."""
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('accepted_time_author', HERE/'author.py')
base = importlib.util.module_from_spec(spec);spec.loader.exec_module(base)

INTENTS = [
 'Invite curiosity through a quiet contradiction, then let the question land.',
 'Recognizable daily detail, then a small surprise at December.',
 'Guide the viewer through two distinct questions without lecturing.',
 'Let the uncomfortable wait feel patient rather than dramatic horror.',
 'Lift the energy with absorption, then a surprised realization.',
 'Lower the pace for an inward search through memory.',
 'Warm recollection; separate the station, hill and dinner as distinct moments.',
 'A clear discovery; stress changes of place, activity and goal.',
 'Plain, precise evidence; no triumphant science-announcer voice.',
 'Recognizable repetition, then make the loss of distinct days noticeable.',
 'Reassure before landing the familiar ordinary-week phrase.',
 'Separate equal clock time from a remembered interval; mark the illustration limit.',
 'Gently challenge an appealing shortcut; articulate the qualifying factors.',
 'A delighted holiday recollection, then the apparent paradox resolves.',
 'A calm local payoff; the clock did not speed up.',
 'Reopen the personal age question with a small pause before the question.',
 'Warm first experiences; familiarity is an observation, not a diagnosis.',
 'Careful turn: plausible does not mean every cause is proven.',
 'Measured research narration; give the sample and age range room to be heard.',
 'Stress the counterevidence without scolding the viewer.',
 'Clear association versus causation contrast; pause before the limit.',
 'A gentle correction and relief from a deterministic age story.',
 'Warm respect for everyday care and routine.',
 'A small, concrete invitation; let the discovery of flowers breathe.',
 'A light human mishap; a smile in intention, never fake inserted laughter.',
 'Intimate attention to the friend, with a quiet pause around the phone.',
 'Quiet night reflection; distinguish marking experience from a medical promise.',
 'An earned return to earlier details: flowers, bowl, dinner.',
 'Confident but bounded answer to the opening question.',
 'A restrained, warm ending with silence after the final thought.'
]


def write(out):
 out.mkdir(parents=True, exist_ok=True)
 for lang,col in [('vi',0),('en',1)]:
  data=json.loads((HERE/f'summary-{lang}.json').read_text())
  data['content_id']='time-compression-revision-2026-12-04'
  data['delivery']={'version':1,'basis':'Owner explicitly requested rhythmic, emotionally directed narration. Same selected voice identities; measured pauses, not asserted emotion.'}
  data['retention']['voice_direction']='One curious storyteller; patient discomfort, absorbed surprise, clear evidence, warmth in small lived details and a quiet resolved ending. No shouting, fake laughter or guaranteed per-line emotion.'
  data['retention']['tail_ms']=2200
  for i,beat in enumerate(data['beats']):
   # Approved scientific meaning is retained. The opening now sets an immediate concrete contrast.
   if i==0:
    beat['narration']=(('Một buổi chờ xe có thể dài lê thê. Vậy mà cả một năm, vừa ngoảnh lại... đã hết. Vì sao?' if lang=='vi' else 'A wait for the bus can feel endless. Yet a whole year can seem gone... in a glance. Why?'))
   parts=re.split(r'(?<=[.!?])\s+',beat['narration'])
   if i==0:parts=([('Một buổi chờ xe có thể dài lê thê.'),('Vậy mà cả một năm, vừa ngoảnh lại... đã hết.'),('Vì sao?')] if lang=='vi' else ['A wait for the bus can feel endless.','Yet a whole year can seem gone... in a glance.','Why?'])
   # Split long evidence clauses at a natural rhetorical contrast, not every few words.
   if len(parts)==1 and len(parts[0].split())>35:
    match=re.search(r'(?:, nhưng |; |, and |, but )',parts[0])
    if match:parts=[parts[0][:match.start()+1],parts[0][match.start()+1:].lstrip()]
   mood=('reflect' if i in (5,10,14,26,29) else 'bright' if i in (4,6,13,16,23,24,27) else 'question' if i in (0,15) else 'evidence' if i in (8,17,18,19,20,21) else 'warm')
   pro={'reflect':{'rate':'-6%','pitch':'-2Hz'},'bright':{'rate':'+2%','pitch':'+2Hz'},'question':{'rate':'-2%','pitch':'+2Hz'},'evidence':{'rate':'-3%','pitch':'+0Hz'},'warm':{'rate':'-1%','pitch':'+0Hz'}}[mood]
   pauses=[220,310,360] if i not in (0,15,19,20,29) else [380,520,650]
   beat['delivery']={'intent':INTENTS[i],'segments':[{'text':part,'pause_after_ms':pauses[min(j,2)] if j<len(parts)-1 else 0,'edge_prosody':pro} for j,part in enumerate(parts)]}
   beat['pause_after_ms']=450 if i in (0,2,8,14,15,19,21,28) else 260 if i in (3,4,23,24,25,27) else 180
  (out/f'summary-{lang}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
  for part,(a,b) in enumerate(base.RANGES,1):
   short={**data,'video_format':'tiktok','title':base.HEAD[a][col],'beats':data['beats'][a:b]}
   (out/f'short-{part}-{lang}.json').write_text(json.dumps(short,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
 write(HERE/'revision')
