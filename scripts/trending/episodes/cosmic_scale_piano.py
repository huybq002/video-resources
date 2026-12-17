"""New expanding-register scale journey, reusing licensed piano instrument/mix."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
SECTIONS=[
 (0,3,'question and multiplying ruler',68,[[38,45,54],[43,50,59],[47,54,62],[45,52,61]],[[74,78,81],[79,83,86],[83,86,90],[81,85,88]],.26),
 (3,6,'microscopic distributions to human length',73,[[40,47,55],[45,52,60],[43,50,59],[38,45,54]],[[76,79,83],[81,84,88],[79,83,86],[78,81,86]],.28),
 (6,9,'equator and chosen orbital boundary',77,[[36,43,52],[40,47,55],[45,52,60],[43,50,59]],[[76,79,84],[79,83,88],[81,84,88],[79,83,86]],.30),
 (9,12,'galactic flow to a common ruler',65,[[41,48,57],[43,50,59],[36,43,52],[38,45,54]],[[81,84,89],[79,83,86],[76,79,84],[74,78,81]],.25)]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[38,45,50,54,57])
 meta.update(style='acoustic-piano-cosmic-scale',composition='Original equal-step, microscopic, orbital-boundary and cosmic-atlas piano cues',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  a,b=(0,6) if cut.endswith('01') else (6,12);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert sr==vsr;out=np.zeros((len(voice),2),np.float32);n=min(end-start,len(voice));out[:n]=music[start:start+n];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/cosmic-scale'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
