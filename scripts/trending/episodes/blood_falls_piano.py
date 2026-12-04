"""Original quiet ice-to-chemistry piano arrangement; reusable sampled instrument only."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
from blood_falls import RANGES
SECTIONS=[(0,4,'white ice and a red question',64,[[50,57,65],[46,53,62],[48,55,64],[45,52,60]],[[74,69,77],[70,74,65],[72,76,67],[69,72,64]],.35),(4,10,'follow the hidden liquid',72,[[48,55,64],[50,57,65],[43,50,59],[48,55,62]],[[72,76,74],[74,77,69],[71,74,67],[72,74,67]],.32),(10,16,'air changes the iron',69,[[53,60,69],[50,57,65],[48,55,64],[46,53,62]],[[77,72,69],[74,77,69],[76,72,67],[74,70,65]],.33),(16,20,'a careful answer in the valley',66,[[46,53,62],[48,55,64],[50,57,65],[50,57,62]],[[74,70,65],[76,72,67],[77,74,69],[74,69,65]],.28)]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';project=root/lang/cut/'project';music,sr,metadata=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[50,57,62,65,69])
 metadata.update(style='acoustic-piano-blood-falls',composition='Original ice, brine and oxidation piano arrangement',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  first,last=RANGES[int(cut[-2:])-1];cues=json.loads((master/'timeline.json').read_text())['cues'];at=round(cues[first]['startMs']*sr/1000);end=round(cues[last-1]['endMs']*sr/1000);voice,vsr=sf.read(project/'voiceover.wav');assert sr==vsr;excerpt=np.zeros((len(voice),2),np.float32);n=min(end-at,len(voice));excerpt[:n]=music[at:at+n];music=excerpt;metadata.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[first,last])
 mix(project,music,sr,metadata)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/blood-falls'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
