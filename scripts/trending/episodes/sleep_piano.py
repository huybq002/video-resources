#!/usr/bin/env python3
"""A new restrained piano melody for sleep science; reuse only the instrument/mixer."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION

SECTIONS=[
 (0,4,'recognition without horror',60,[[52,59,66],[48,55,62],[45,52,60],[50,57,66]],
  [[71,74,76],[69,67,71],[72,71,69],[74,71]],.64),
 (4,13,'clear REM explanation',66,[[52,59,67],[55,62,69],[48,55,64],[50,57,66]],
  [[76,71,74],[74,71,67],[72,76,74],[74,69,66]],.68),
 (13,18,'perception and uncertainty',62,[[52,59,66],[47,54,62],[48,55,64],[45,52,60]],
  [[74,71,66],[71,69,66],[72,71],[69,64,67]],.58),
 (18,24,'practical calm',66,[[48,55,64],[55,62,71],[53,60,69],[50,57,66]],
  [[76,74,72],[74,71,67],[77,76,72],[74,72,69]],.62),
 (24,26,'dawn and understanding',60,[[48,55,62],[53,60,69],[55,62,71],[48,55,64]],
  [[76,74,72],[72,69,65],[74,71,67],[72,67,64]],.52),
]

def apply(root,lang,cut):
 master=root/lang/'youtube/project';project=root/lang/cut/'project'
 music,sr,metadata=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),
                           sections=SECTIONS,closing_pitches=[48,55,64,74])
 assert len(metadata['sections'])==len(SECTIONS) and len(metadata['events'])>50,'Piano sections were not composed'
 metadata.update(style='acoustic-piano-sleep-science',composition='Original restrained sleep-science piano melody',
                 instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  first,last=(0,13) if cut.endswith('01') else (13,26)
  cues=json.loads((master/'timeline.json').read_text())['cues']
  at=round(cues[first]['startMs']*sr/1000);end=round(cues[last-1]['endMs']*sr/1000)
  voice,vsr=sf.read(project/'voiceover.wav');assert vsr==sr
  excerpt=np.zeros((len(voice),2),np.float32);n=min(end-at,len(voice));excerpt[:n]=music[at:at+n];music=excerpt
  metadata.update(source_master=str(master.relative_to(root)),source_score_sha256=digest(master/'score.wav'),
                  source_beat_range=[first,last],music_excerpt='Master composition interval re-mixed with part fades and an ending hold; not a byte-identical score excerpt.')
 mix(project,music,sr,metadata)

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=Path('outputs/sleep-paralysis'))
 ap.add_argument('--language',choices=['vi','en'],required=True);ap.add_argument('--edition',choices=['youtube','shorts/part-01','shorts/part-02'],required=True)
 a=ap.parse_args();apply(a.root,a.language,a.edition)
