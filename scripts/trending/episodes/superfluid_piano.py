"""Original four-section superfluid piano cue; reusable Salamander instrument/mix only."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
SECTIONS=[
 (0,3,'escaping film discovery',68,[[50,57,65],[46,53,62],[43,50,58]],[[74,77,81],[72,77,79],[74,79,81]],.28),
 (3,6,'magnified surface path',72,[[43,50,59],[48,55,63],[44,51,60]],[[74,79,77],[75,79,82],[72,75,79]],.25),
 (6,9,'droplet transfer and driving conditions',66,[[41,48,56],[44,51,60],[43,50,59]],[[73,77,80],[72,75,79],[74,77,79]],.30),
 (9,12,'flow limits and film stop',62,[[44,51,60],[43,50,59],[48,55,63]],[[72,75,79],[74,77,79],[75,79,82]],.24)]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[50,57,62,65,69])
 meta.update(style='acoustic-piano-superfluid',composition='Original cold-lab discovery, thin-film route, finite draining and resolved-film piano cues',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  a,b=(0,6) if cut.endswith('01') else (6,12);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert sr==vsr;out=np.zeros((len(voice),2),np.float32);n=min(end-start,len(voice));out[:n]=music[start:start+n];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/superfluid'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
