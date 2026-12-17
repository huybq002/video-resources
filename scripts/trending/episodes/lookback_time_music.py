"""Sparse original light-archive cues, with intentional silence under explanation.

No reused piano theme or continuous synthesized organ/drone. Two soft harmonic
gestures per section, gently released; suitability still needs owner listening.
"""
import json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import mix,digest
STYLE='sparse-light-archive-v1'

def compose(master):
 voice,sr=sf.read(master/'voiceover.wav',dtype='float32');cues=json.loads((master/'timeline.json').read_text())['cues'];music=np.zeros((len(voice),2),np.float32);events=[];sections=[]
 designs=[(0,3,'curiosity, then space for finite-speed explanation',[164.8138,246.9417]),(3,6,'message emission and quiet reception',[146.8324,220.0]),(6,9,'spectrum question, no pulse beneath model caveat',[164.8138,246.9417]),(9,12,'observational evidence and understated closing',[146.8324,220.0])]
 for first,last,intent,pitches in designs:
  begin=cues[first]['startMs']/1000;end=cues[last]['startMs']/1000 if last<len(cues) else cues[-1]['endMs']/1000
  sections.append({'first_beat':first,'end_beat':last,'start_s':begin,'end_s':end,'intent':intent,'bpm':None})
  # Second gesture follows the last cue in a section, not a regular musical bar.
  moments=[begin+.25,cues[last-1]['endMs']/1000-2.0]
  for j,start in enumerate(moments):
   for k,freq in enumerate(pitches):
    pos=max(0,start+k*.19);a=round(pos*sr);n=min(round(sr*5.2),len(voice)-a);t=np.arange(n)/sr
    envelope=(1-np.exp(-t/.20))**2*np.exp(-t/1.45)*np.clip((n/sr-t)/.65,0,1)
    # Soft struck-resonator timbre without a bright lead or a rhythmic ostinato.
    tone=np.sin(2*np.pi*freq*t)+.22*np.sin(2*np.pi*2*freq*t)*np.exp(-t/1.1)+.045*np.sin(2*np.pi*3*freq*t)*np.exp(-t/.7)
    tone*=envelope*(.15 if not j else .10)*(1 if not k else .65)
    for ch,gain in enumerate(([1.,.82] if not k else [.82,1.])):music[a:a+n,ch]+=(tone*gain).astype(np.float32)
    events.append({'seconds':pos,'frequency_hz':freq,'duration_s':n/sr,'kind':'soft-resonant-gesture','intent':intent})
 # Reference to narration controls average bed, while a hard per-event ceiling
 # prevents sparse notes becoming loud merely because the average has silence.
 vrms=float(np.sqrt(np.mean(voice**2)));rms=float(np.sqrt(np.mean(music**2)))
 music*=min(vrms*.13/max(rms,1e-8),.045/max(float(np.max(np.abs(music))),1e-8))
 return music,sr,{'style':STYLE,'composition':'Original sparse light-archive cues with deliberate silence; no continuous bed, drums or piano','instrument_attribution':'Original additive resonator synthesis; no external recordings or instrument samples.','sections':sections,'events':events,'listening_limit':'Not continuously auditioned; no subjective or owner approval inferred from technical checks.'}

def apply(root):
 for lang in ('vi','en'):
  master=root/lang/'youtube/project';music,sr,meta=compose(master);mix(master,music,sr,meta)
  cues=json.loads((master/'timeline.json').read_text())['cues']
  for part,(first,last) in enumerate(((0,6),(6,12)),1):
   p=root/lang/f'shorts/part-{part:02d}/project';v,vsr=sf.read(p/'voiceover.wav');assert sr==vsr
   a=round(cues[first]['startMs']*sr/1000);b=round(cues[last-1]['endMs']*sr/1000);out=np.zeros((len(v),2),np.float32);n=min(b-a,len(v));out[:n]=music[a:a+n]
   # Fade to zero before the excerpt boundary; the measured final hold is silent.
   # A global fade at video EOF would start after this boundary and leave a click.
   release=min(n,round(.85*sr));out[n-release:n]*=np.cos(np.linspace(0,np.pi/2,release,dtype=np.float32))[:,None]**2
   mix(p,out,sr,{**meta,'source_score_sha256':digest(master/'score.wav'),'source_beat_range':[first,last],'music_excerpt':'Master authored cue excerpt, 0.85s cosine release ending at narration excerpt boundary, silent final hold.', 'excerpt_release_seconds':.85})
 provenance={'style':STYLE,'creator':'Original commissioned light-archive composition','external_samples':False,'source':'scripts/trending/episodes/lookback_time_music.py','source_sha256':digest(Path(__file__)),'design':'Sixteen soft resonant note layers across four cue-directed sections; silence intentionally retained under dense explanation. No melody copied from past episodes.','limits':'Measured mix and decoded review are not continuous listening or aesthetic approval.'}
 (root/'music').mkdir(exist_ok=True);(root/'music/provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
if __name__=='__main__':apply(Path('outputs/lookback-time').resolve())
