"""Original four-section magnetar piano cue; reusable Salamander instrument/mix only."""
import argparse,json,sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bermuda_piano import compose,instrument,mix,digest,ATTRIBUTION
SECTIONS=[
 (0,4,'card and compact remnant question',63,[[38,45,53],[41,48,57],[36,43,52],[38,45,53]],[[76,71,67],[79,74,71],[76,72,67],[78,74,67]],.27),
 (4,10,'recording and quantum confinement',71,[[45,52,60],[40,47,55],[38,45,54],[43,50,59]],[[81,76,72],[79,76,71],[78,74,69],[79,74,71]],.29),
 (10,15,'stress release and distant evidence',76,[[42,49,57],[45,52,60],[40,47,55],[38,45,54]],[[78,73,69],[81,76,72],[79,76,71],[78,74,69]],.32),
 (15,20,'radio evidence and bounded thought experiment',65,[[36,43,52],[43,50,59],[45,52,60],[40,47,56]],[[79,76,72],[78,74,71],[81,76,72],[80,76,71]],.25)]
def apply(root,lang,cut):
 master=root/lang/'youtube/project';p=root/lang/cut/'project';music,sr,meta=compose(master,instrument(root/'music/samples',sf.info(master/'voiceover.wav').samplerate),sections=SECTIONS,closing_pitches=[40,47,52,56,59])
 meta.update(style='acoustic-piano-magnetar',composition='Original card-question, electron-confinement and cosmic-evidence piano cues',instrument_attribution=ATTRIBUTION)
 if cut!='youtube':
  a,b=(0,10) if cut.endswith('01') else (10,20);cues=json.loads((master/'timeline.json').read_text())['cues'];start=round(cues[a]['startMs']*sr/1000);end=round(cues[b-1]['endMs']*sr/1000);voice,vsr=sf.read(p/'voiceover.wav');assert sr==vsr;out=np.zeros((len(voice),2),np.float32);n=min(end-start,len(voice));out[:n]=music[start:start+n];music=out;meta.update(source_score_sha256=digest(master/'score.wav'),source_beat_range=[a,b])
 mix(p,music,sr,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('outputs/magnetar-atoms'));p.add_argument('--language',required=True);p.add_argument('--edition',required=True);a=p.parse_args();apply(a.root,a.language,a.edition)
