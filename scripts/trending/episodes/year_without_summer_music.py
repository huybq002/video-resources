"""Original sparse minor chamber/plucked cue for1816, without external samples."""
import sys,json
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import mix,digest
STYLE='1816-sparse-chamber-plucked-v1'
SECTIONS=[(0,2,'Unseasonal cold, then distant catastrophe',54,[45,52,57],[64,62,57]),(2,5,'Make the sulfur mechanism intelligible',None,[48,55,60],[62,67]),(5,6,'Crop loss: restrained, no romantic crescendo',None,[41,48,56],[]),(6,9,'A sheltered literary circle and slow invention',62,[50,57,60],[65,64,69,62]),(9,11,'Separate dates and evidence',None,[48,55,62],[64]),(11,12,'Reflective authorship, open resolution',54,[50,57,62],[65,62])]
def compose(p):
 voice,sr=sf.read(p/'voiceover.wav',dtype='float32');cues=json.loads((p/'timeline.json').read_text())['cues'];out=np.zeros((len(voice),2),np.float32);events=[];sections=[]
 def note(midi,at,dur,gain,kind,pan=0):
  a=round(at*sr);n=min(round(dur*sr),len(voice)-a)
  if n<=0:return
  t=np.arange(n)/sr;u=t/(n/sr);f=440*2**((midi-69)/12)
  if kind=='soft-plucked-string':
   env=(1-np.exp(-t/.009))*np.exp(-t/1.1)*np.clip((dur-t)/.35,0,1)
   tone=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(k-1)*.65)/k**1.8 for k in range(1,6))*env
  else:
   env=np.sin(np.pi*np.clip(u,0,1))**1.7;tone=(np.sin(2*np.pi*f*t+.02*np.sin(t*25))+.13*np.sin(4*np.pi*f*t))*env
  tone*=gain;out[a:a+n,0]+=(tone*(1-pan*.2)).astype(np.float32);out[a:a+n,1]+=(tone*(1+pan*.2)).astype(np.float32);events.append({'midi':midi,'seconds':at,'duration_s':n/sr,'gain':gain,'kind':kind})
 for first,last,intent,bpm,chord,melody in SECTIONS:
  start=cues[first]['startMs']/1000;end=cues[last]['startMs']/1000 if last<len(cues) else cues[-1]['endMs']/1000;span=end-start
  sections.append({'first_beat':first,'end_beat':last,'intent':intent,'start_s':start,'end_s':end,'bpm':bpm})
  for j,m in enumerate(chord):note(m,start+.3+j*.23,min(6,span*.6),.065 if first!=5 else .045,'muted-chamber-harmonic',j-1)
  # One original phrase per section, no looped suspense ostinato. Extra chamber
  # reply only in the literary section, leaving the scientific/date passages space.
  for j,m in enumerate(melody):note(m,start+span*(.15+j*.16),3.6,.075 if first==6 else .045,'soft-plucked-string',.3)
  if first==6:
   for j,m in enumerate([60,57,62]):note(m,start+span*.73+j*.7,3.4,.045,'soft-plucked-string',-.3)
 rms=float(np.sqrt(np.mean(out**2)));vr=float(np.sqrt(np.mean(voice**2)));out*=min(vr*.15/max(rms,1e-8),.045/max(float(np.max(np.abs(out))),1e-8))
 return out,sr,{'style':STYLE,'composition':'Original1816 sparse minor chamber/plucked arrangement. No external song, real instrument samples, percussion or horror stingers. Scientific numbers/crop losses deliberately sparse; gentle literary phrase, then reflective resolution.','instrument_attribution':'Original additive synthetic muted chamber harmonics and soft plucked-string timbre; no claim of recorded period instruments.','sections':sections,'events':events,'listening_limit':'No continuous listening or subjective acoustic approval; actual mixed/dry/music auditions supplied.'}
def apply(root):
 for lang in ['vi','en']:
  m=root/lang/'youtube/project';score,sr,meta=compose(m)
  for cut in ['youtube','portrait']:
   p=root/lang/cut/'project';assert digest(p/'voiceover.wav')==digest(m/'voiceover.wav');mix(p,score,sr,{**meta,'full_master_music':True,'same_full_narration_sha256':digest(m/'voiceover.wav')})
 (root/'music').mkdir(exist_ok=True);(root/'music/provenance.json').write_text(json.dumps({'style':STYLE,'creator':'Original1816 documentary six-section chamber/plucked score','external_samples':False,'source':'scripts/trending/episodes/year_without_summer_music.py','source_sha256':digest(Path(__file__)),'limits':'No continuous listening/acoustic approval; supplied listening previews.'},indent=2)+'\n')
if __name__=='__main__':apply(Path('outputs/year-without-summer').resolve())
