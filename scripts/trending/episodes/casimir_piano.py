"""New boundary-interaction Casimir score, reusing licensed piano instrument/mix."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
SECTIONS=[
 (0,3,'unconnected conducting faces',64,[[41,48,56],[44,51,60],[39,46,55],[46,53,61]],[[77,80,84],[75,79,82],[72,75,79],[77,82,85]],.24),
 (3,6,'boundary nodes and falling energy',69,[[43,50,57],[46,53,60],[41,48,55],[39,46,53]],[[79,82,86],[77,81,84],[75,79,82],[74,77,81]],.25),
 (6,9,'ideal scaling and cantilever inference',72,[[38,45,53],[42,49,57],[45,52,59],[40,47,55]],[[74,77,81],[78,81,85],[76,79,83],[73,77,80]],.26),
 (9,12,'counterbias and supplied work',62,[[45,52,60],[42,49,56],[41,48,55],[41,48,56]],[[76,81,84],[74,78,82],[72,77,80],[77,80,84]],.22)]

def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[41,48,53,57,60])
 meta.update(style='acoustic-piano-casimir',composition='Original boundary, mode, energy-gradient and metrology piano cues',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  a,b=(0,6) if cut.endswith('01') else (6,12);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert sr==vsr;out=np.zeros((len(voice),2),np.float32);n=min(end-start,len(voice));out[:n]=music[start:start+n];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/casimir'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
