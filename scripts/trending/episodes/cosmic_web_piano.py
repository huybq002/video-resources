"""Original cosmic-web piano cues; shared sampled instrument and mixing only."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
SECTIONS=[
 (0,4,'vast web and primordial question',58,[[36,43,50],[41,48,55],[38,45,52],[43,50,57]],[[74,79,81],[77,81,84],[76,79,83],[74,78,81]],.25),
 (4,10,'gravity amplification and gas becoming tracers',67,[[38,45,53],[43,50,57],[40,47,55],[41,48,55]],[[77,81,86],[79,83,86],[76,79,84],[77,81,84]],.28),
 (10,15,'projection spectral distances and evidence',64,[[45,52,59],[40,47,54],[43,50,57],[38,45,52]],[[81,84,88],[79,83,86],[78,81,85],[76,81,84]],.26),
 (15,20,'inhabited voids and resolved cosmic structure',57,[[41,48,55],[38,45,52],[43,50,57],[36,43,50]],[[77,81,84],[76,79,83],[74,78,81],[74,79,84]],.23)]
# A lower register keeps this arrangement inside the pinned instrument sample bank.
SECTIONS=[(a,b,n,bpm,chords,[[p-12 for p in line] for line in melodies],dynamic) for a,b,n,bpm,chords,melodies,dynamic in SECTIONS]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[36,43,50,55,60])
 meta.update(style='acoustic-piano-cosmic-web',composition='Original vast web, gravitational growth, spectral evidence and inhabited-void piano cues',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  a,b=(0,10) if cut.endswith('01') else (10,20);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert sr==vsr;out=np.zeros((len(voice),2),np.float32);n=min(end-start,len(voice));out[:n]=music[start:start+n];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/cosmic-web'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
