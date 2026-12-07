"""Original accretion/exterior-light piano cues; shared sampled instrument and mixing only."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
SECTIONS=[
 (0,4,'dark interior luminous exterior question',61,[[40,47,55],[43,50,59],[38,45,54],[40,47,56]],[[76,71,67],[74,69,66],[78,73,69],[76,71,68]],.27),
 (4,10,'orbital energy transport and escaping light',73,[[45,52,60],[42,49,57],[40,47,56],[43,50,59]],[[81,76,72],[78,73,69],[80,75,71],[79,74,71]],.30),
 (10,14,'luminous nucleus observed point and feeding',68,[[41,48,57],[45,52,60],[43,50,59],[40,47,55]],[[77,72,69],[81,76,72],[79,74,71],[76,71,67]],.28),
 (14,20,'bent light observations and bounded resolution',63,[[38,45,54],[43,50,59],[41,48,57],[40,47,56]],[[78,73,69],[79,74,71],[77,72,69],[76,71,68]],.24)]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[40,47,56,59,64])
 meta.update(style='acoustic-piano-accretion',composition='Original interior/exterior paradox, dissipative flow, luminous nucleus and observed-light piano cues',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  a,b=(0,10) if cut.endswith('01') else (10,20);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert sr==vsr;out=np.zeros((len(voice),2),np.float32);n=min(end-start,len(voice));out[:n]=music[start:start+n];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/black-hole-accretion'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
