#!/usr/bin/env python3
"""Original reflective piano: routine, attention, memory, evidence and a quiet resolution."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
from time_compression import RANGES
SECTIONS=[
 (0,6,'the calendar paradox and attention',72,[[48,55,64],[45,52,60],[41,48,57],[43,50,59]],[[72,76,79],[76,72,69],[69,72,65],[71,74,67]],.39),
 (6,15,'distinct chapters in remembered experience',78,[[53,60,69],[48,55,64],[50,57,65],[43,50,59]],[[77,76,72],[76,79,72],[74,77,69],[74,71,67]],.38),
 (15,22,'evidence with space for uncertainty',68,[[45,52,60],[41,48,57],[48,55,64],[43,50,59]],[[72,69,76],[69,65,72],[72,76,67],[71,67,74]],.33),
 (22,27,'a small change without a promise',76,[[53,60,69],[48,55,64],[45,52,60],[43,50,59]],[[77,79,76],[76,72,79],[72,76,69],[74,71,67]],.39),
 (27,30,'room for a detail worth remembering',69,[[53,60,69],[43,50,59],[48,55,64],[48,55,60]],[[77,76,72],[74,71,67],[76,72,67],[72,67,64]],.35),
]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';project=root/lang/cut/'project'
 music,sr,metadata=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[48,55,60,64,72])
 metadata.update(style='acoustic-piano-time-compression',composition='Original restrained calendar-memory piano in five narrative sections',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  first,last=RANGES[int(cut[-2:])-1];cues=json.loads((master/'timeline.json').read_text())['cues'];at=round(cues[first]['startMs']*sr/1000);end=round(cues[last-1]['endMs']*sr/1000)
  voice,vsr=sf.read(project/'voiceover.wav');assert vsr==sr
  excerpt=np.zeros((len(voice),2),np.float32);n=min(end-at,len(voice));excerpt[:n]=music[at:at+n];music=excerpt
  metadata.update(source_master=str(master.relative_to(root)),source_score_sha256=digest(master/'score.wav'),source_beat_range=[first,last],music_excerpt='Master composition interval with part fades; not byte-identical score PCM.')
 mix(project,music,sr,metadata)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/time-compression'));p.add_argument('--language',choices=['vi','en'],required=True);p.add_argument('--edition',choices=['youtube','shorts/part-01','shorts/part-02'],required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
