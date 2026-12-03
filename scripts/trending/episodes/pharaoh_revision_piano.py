#!/usr/bin/env python3
"""A new restrained piano melody for the tomb-and-evidence documentary; reuse only the instrument/mixer."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION

SECTIONS=[
 (0,7,'a doorway and a headline',64,[[45,52,60],[48,55,62],[41,48,57],[43,50,59]],[[72,71,67],[74,72,69],[69,72,64],[71,69,67]],.62),
 (7,16,'counting the whole cohort',72,[[48,55,64],[43,50,59],[45,52,60],[41,48,57]],[[76,72,71],[74,71,67],[72,69,64],[69,67,65]],.55),
 (16,21,'the ordinary airborne hazard',68,[[45,52,60],[41,48,57],[48,55,64],[43,50,59]],[[69,72,74],[69,65,67],[76,74,72],[71,67,69]],.52),
 (21,24,'evidence between the links',70,[[41,48,57],[43,50,59],[48,55,64],[45,52,60]],[[69,65,72],[71,74,67],[76,72,71],[72,69,67]],.55),
 (24,26,'the illuminated record',64,[[41,48,57],[43,50,59],[48,55,64],[48,55,60]],[[72,69,65],[74,71,67],[76,72,67],[72,67,64]],.48),
]

def apply(root,lang,cut):
 master=root/lang/'youtube/project';project=root/lang/cut/'project'
 music,sr,metadata=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),
                           sections=SECTIONS,closing_pitches=[48,55,64,72])
 assert len(metadata['sections'])==len(SECTIONS) and len(metadata['events'])>50,'Piano sections were not composed'
 metadata.update(style='acoustic-piano-pharaoh-revision',composition='Original restrained archaeology and evidence piano melody',
                 instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  first,last=(0,16) if cut.endswith('01') else (16,26)
  cues=json.loads((master/'timeline.json').read_text())['cues']
  at=round(cues[first]['startMs']*sr/1000);end=round(cues[last-1]['endMs']*sr/1000)
  voice,vsr=sf.read(project/'voiceover.wav');assert vsr==sr
  excerpt=np.zeros((len(voice),2),np.float32);n=min(end-at,len(voice));excerpt[:n]=music[at:at+n];music=excerpt
  metadata.update(source_master=str(master.relative_to(root)),source_score_sha256=digest(master/'score.wav'),
                  source_beat_range=[first,last],music_excerpt='Master composition interval re-mixed with part fades and an ending hold; not a byte-identical score excerpt.')
 mix(project,music,sr,metadata)

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=Path('outputs/pharaoh-v2'))
 ap.add_argument('--language',choices=['vi','en'],required=True);ap.add_argument('--edition',choices=['youtube','shorts/part-01','shorts/part-02'],required=True)
 a=ap.parse_args();apply(a.root,a.language,a.edition)
