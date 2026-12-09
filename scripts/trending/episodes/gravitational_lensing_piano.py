"""Original gravitational-lensing piano cues; shared sampled instrument and mixing only."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
SECTIONS=[
 (0,5,'one source and bent arrival paths',61,[[38,45,52],[45,52,59],[41,48,55],[40,47,54]],[[76,81,83],[79,83,86],[77,81,88],[76,79,83]],.23),
 (5,10,'image directions and ring alignment',65,[[43,50,57],[38,45,53],[41,48,55],[45,52,59]],[[79,84,86],[77,81,86],[81,84,88],[79,83,86]],.26),
 (10,15,'magnified detail and delayed evidence',63,[[40,47,55],[43,50,57],[45,52,60],[41,48,56]],[[76,79,88],[79,83,86],[81,84,88],[77,80,84]],.24),
 (15,20,'inference limits and resolved question',56,[[41,48,55],[43,50,58],[45,52,59],[38,45,52]],[[77,81,88],[79,82,86],[79,83,88],[76,81,86]],.21)]
# A lower register keeps this arrangement inside the pinned instrument sample bank.
SECTIONS=[(a,b,n,bpm,chords,[[p-12 for p in line] for line in melodies],dynamic) for a,b,n,bpm,chords,melodies,dynamic in SECTIONS]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[38,45,52,57,62])
 meta.update(style='acoustic-piano-gravitational-lensing',composition='Original bent paths, ring alignment, delayed evidence and inference-limits piano cues',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  a,b=(0,10) if cut.endswith('01') else (10,20);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert sr==vsr;out=np.zeros((len(voice),2),np.float32);n=min(end-start,len(voice));out[:n]=music[start:start+n];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/gravitational-lensing'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
