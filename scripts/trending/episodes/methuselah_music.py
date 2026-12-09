"""Original slow chamber-harmonic score for the Methuselah measurement argument.
No external samples, songs, previous episode motifs or continuous bass drone.
"""
from pathlib import Path
import sys,json
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import mix,digest
STYLE='methuselah-chamber-harmonics-v1'
# Authored changes follow meaning, rather than a repeating genre bed.
SECTIONS=[(0,2,'A curious apparent contradiction',[50,57,61],[(0,74),(.44,75),(.74,69)]),
 (2,7,'Calm measurement and stellar modelling',[50,53,57],[(.05,69),(.37,65),(.71,72)]),
 (7,9,'Leave numerical uncertainty unobstructed',[52,57,59],[(.06,71)]),
 (9,11,'New observations, independent checks',[55,59,62],[(.08,74),(.56,71)]),
 (11,12,'Open, restrained resolution',[50,57,62],[(.05,69),(.43,74)])]
def compose(project):
 voice,sr=sf.read(project/'voiceover.wav',dtype='float32');cues=json.loads((project/'timeline.json').read_text())['cues'];out=np.zeros((len(voice),2),np.float32);events=[];sections=[]
 def note(midi,start,seconds,gain,kind,pan):
  a=round(start*sr);n=min(round(seconds*sr),len(voice)-a)
  if n<=0:return
  t=np.arange(n)/sr;u=t/(n/sr);freq=440*2**((midi-69)/12)
  # Smooth pressure rise/release with restrained upper partials: synthetic chamber
  # timbre, not a recording of a real string player or an asserted instrument sample.
  env=np.sin(np.pi*np.clip(u,0,1))**1.5
  vibrato=.0025*np.sin(2*np.pi*4.3*t)*np.minimum(t/1.8,1)
  phase=2*np.pi*freq*t+.035*np.sin(2*np.pi*4.3*t)
  tone=np.sin(phase)+.19*np.sin(2*phase)+.055*np.sin(3*phase)
  tone*=env*gain*(1+.018*np.sin(2*np.pi*.65*t))
  out[a:a+n,0]+=(tone*(1-pan*.2)).astype(np.float32);out[a:a+n,1]+=(tone*(1+pan*.2)).astype(np.float32)
  events.append({'midi':midi,'seconds':start,'duration_s':n/sr,'kind':kind,'gain':gain})
 for first,last,intent,chord,melody in SECTIONS:
  begin=cues[first]['startMs']/1000;end=cues[last]['startMs']/1000 if last<len(cues) else cues[-1]['endMs']/1000;span=end-begin
  sections.append({'first_beat':first,'end_beat':last,'start_s':begin,'end_s':end,'intent':intent,'bpm':None})
  # One opening chord and (only in the long measurement section) one answering
  # voicing; their release leaves space, especially under the uncertainty numbers.
  for turn,pos in enumerate([begin+.3]+([begin+span*.60] if first==2 else [])):
   for j,midi in enumerate(chord):note(midi+(12 if turn and j==0 else 0),pos+j*.42,min(7.5,span*.56),.11 if first!=7 else .055,'bowed-harmonic',j-1)
  for frac,midi in melody:
   pos=begin+frac*span+.45;note(midi,pos,min(4.1,max(1.8,end-pos-.3)),.055 if first!=7 else .03,'soft-upper-answer',.4)
 vrms=float(np.sqrt(np.mean(voice**2)));rms=float(np.sqrt(np.mean(out**2)))
 out*=min(vrms*.11/max(rms,1e-8),.035/max(float(np.max(np.abs(out))),1e-8))
 return out,sr,{'style':STYLE,'composition':'Original slow chamber-harmonic cue arrangement, with a questioning semitone at the opening and an open fifth at resolution. Subdued numerical section, no drums, horror rises or repeated ostinato.','instrument_attribution':'Original additive synthetic chamber timbres; no external recordings or instrument samples.','sections':sections,'events':events,'listening_limit':'Technical level checks and review previews are supplied; no continuous listening or acoustic approval claimed.'}
def apply(root):
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';score,sr,meta=compose(master)
  for cut in ('youtube','portrait'):
   p=root/lang/cut/'project';assert digest(p/'voiceover.wav')==digest(master/'voiceover.wav');mix(p,score,sr,{**meta,'full_master_music':True,'same_full_narration_sha256':digest(master/'voiceover.wav')})
 (root/'music').mkdir(exist_ok=True)
 (root/'music/provenance.json').write_text(json.dumps({'style':STYLE,'creator':'Original Methuselah measurement-and-uncertainty chamber cue arrangement','external_samples':False,'source':'scripts/trending/episodes/methuselah_music.py','source_sha256':digest(Path(__file__)),'limits':'No continuous listening or artistic approval; preview files allow owner audition.'},indent=2)+'\n')
if __name__=='__main__':apply(Path('outputs/methuselah').resolve())
