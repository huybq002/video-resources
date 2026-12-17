#!/usr/bin/env python3
"""A new restrained piano melody for supercooling physics; reuse only the instrument/mixer."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION

SECTIONS=[
 (0,6,'a liquid below equilibrium',70,[[48,55,64],[53,60,67],[50,57,65],[55,62,69]],
  [[76,79,74],[77,76,72],[74,77,76],[79,74,71]],.64),
 (6,16,'a nucleus and a growing crystal',74,[[48,55,64],[50,57,65],[53,60,69],[55,62,71]],
  [[79,76,74],[77,74,72],[81,77,76],[79,76,74]],.64),
 (16,21,'freezing releases warmth',70,[[53,60,69],[48,55,64],[55,62,71],[50,57,65]],
  [[77,81,79],[76,79,77],[79,74,76],[77,74,72]],.56),
 (21,28,'the energy budget',72,[[48,55,64],[53,60,67],[55,62,69],[48,55,64]],
  [[76,74,79],[77,76,74],[79,77,74],[76,74,72]],.58),
 (28,32,'one complete causal answer',68,[[53,60,69],[55,62,71],[48,55,64],[48,55,62]],
  [[81,79,77],[79,76,74],[76,74,72],[74,72,67]],.52),
]

def apply(root,lang,cut):
 master=root/lang/'youtube/project';project=root/lang/cut/'project'
 music,sr,metadata=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),
                           sections=SECTIONS,closing_pitches=[48,55,64,72])
 assert len(metadata['sections'])==len(SECTIONS) and len(metadata['events'])>50,'Piano sections were not composed'
 metadata.update(style='acoustic-piano-supercooling-science',composition='Original curious supercooling-science piano melody',
                 instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  first,last=(0,16) if cut.endswith('01') else (16,32)
  cues=json.loads((master/'timeline.json').read_text())['cues']
  at=round(cues[first]['startMs']*sr/1000);end=round(cues[last-1]['endMs']*sr/1000)
  voice,vsr=sf.read(project/'voiceover.wav');assert vsr==sr
  excerpt=np.zeros((len(voice),2),np.float32);n=min(end-at,len(voice));excerpt[:n]=music[at:at+n];music=excerpt
  metadata.update(source_master=str(master.relative_to(root)),source_score_sha256=digest(master/'score.wav'),
                  source_beat_range=[first,last],music_excerpt='Master composition interval re-mixed with part fades and an ending hold; not a byte-identical score excerpt.')
 mix(project,music,sr,metadata)

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=Path('outputs/supercooling'))
 ap.add_argument('--language',choices=['vi','en'],required=True);ap.add_argument('--edition',choices=['youtube','shorts/part-01','shorts/part-02'],required=True)
 a=ap.parse_args();apply(a.root,a.language,a.edition)
