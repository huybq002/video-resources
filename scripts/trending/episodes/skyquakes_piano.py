#!/usr/bin/env python3
"""Original investigative piano and a quiet audible illustrative boom; not field audio."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
from skyquakes import RANGES
SECTIONS=[
 (0,6,'an unseen disturbance',65,[[45,52,60],[41,48,57],[43,50,59],[41,47,55]],[[69,76,72],[65,72,69],[67,74,71],[64,71,67]],.48),
 (6,12,'the atmosphere bends the route',74,[[48,55,64],[50,57,65],[43,50,59],[45,52,60]],[[72,76,74],[74,77,76],[71,74,67],[72,69,76]],.44),
 (12,18,'shocks and evidence',71,[[50,57,65],[45,52,60],[41,48,57],[43,50,59]],[[77,74,69],[76,72,69],[72,69,65],[74,71,67]],.46),
 (18,25,'the ocean and the ground',68,[[41,47,55],[45,52,60],[48,55,64],[43,50,59]],[[71,67,64],[72,76,69],[76,72,67],[74,71,67]],.40),
 (25,32,'follow the evidence into dawn',73,[[41,48,57],[43,50,59],[48,55,64],[48,55,60]],[[72,77,69],[74,71,67],[76,72,67],[72,67,64]],.43),
]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';project=root/lang/cut/'project'
 music,sr,metadata=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[48,55,60,67,72])
 # Audible harmonics provide a modest illustrated rumble. This is neither actual
 # microbarom infrasound nor an authenticated recording of a reported skyquake.
 n=min(len(music),int(sr*1.6));t=np.arange(n,dtype=np.float64)/sr
 envelope=(1-np.exp(-t/.09))*np.exp(-t/0.48)*np.minimum((1.6-t)/.2,1)
 sound=(np.sin(2*np.pi*82*t+.18*np.sin(2*np.pi*3*t))+.38*np.sin(2*np.pi*164*t)+.16*np.sin(2*np.pi*246*t))*envelope*.08
 music[:n]+=sound[:,None].astype(np.float32)
 metadata.update(style='acoustic-piano-skyquakes',composition='Original restrained sound-investigation piano melody',instrument_attribution=ATTRIBUTION,illustrative_sound={'time_s':[0,1.6],'fundamental_hz':82,'harmonics_hz':[164,246],'source':'Original synthesized audible example, not field audio or actual infrasonic playback','sha256_after_synthesis':__import__('hashlib').sha256(music.tobytes()).hexdigest()})
 if cut!='youtube':
  first,last=RANGES[int(cut[-2:])-1];cues=json.loads((master/'timeline.json').read_text())['cues'];at=round(cues[first]['startMs']*sr/1000);end=round(cues[last-1]['endMs']*sr/1000)
  voice,vsr=sf.read(project/'voiceover.wav');assert vsr==sr
  excerpt=np.zeros((len(voice),2),np.float32);n=min(end-at,len(voice));excerpt[:n]=music[at:at+n];music=excerpt
  metadata.update(source_master=str(master.relative_to(root)),source_score_sha256=digest(master/'score.wav'),source_beat_range=[first,last],music_excerpt='Master composition interval with new part fades; not byte-identical score PCM.')
  if first:metadata['illustrative_sound']['present_in_this_edition']=False
 mix(project,music,sr,metadata)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/skyquakes'));p.add_argument('--language',choices=['vi','en'],required=True);p.add_argument('--edition',choices=['youtube','shorts/part-01','shorts/part-02'],required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
