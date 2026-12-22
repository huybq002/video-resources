"""Owner-requested slight tempo change of finished narration (pitch preserved).

Opt-in with summary `narration_tempo` 1.00-1.15 (owner 2026-12-14: a slow local voice may be sped up slightly).
Not a prosody control: the WAV is time-stretched with ffmpeg atempo and every timeline millisecond is divided by the
same factor, so cues, words and scene bounds stay aligned. Never use it to hide a wrong script."""
import copy,subprocess,tempfile
from pathlib import Path
LIMITS=(1.0,1.15)
def _scale(value,tempo):return round(value/tempo)
def scale_timeline(timeline,tempo):
    out=copy.deepcopy(timeline)
    for key in ('durationMs','narrationEndMs','endingHoldMs'):
        if key in out:out[key]=_scale(out[key],tempo)
    for cue in out['cues']:
        for key in ('startMs','endMs','durMs','requestedStartMs','pauseAfterMs'):
            if key in cue:cue[key]=_scale(cue[key],tempo)
        for word in cue.get('words',[]):
            word['startMs']=_scale(word['startMs'],tempo);word['endMs']=_scale(word['endMs'],tempo)
    for scene in out.get('scenes',[]):
        for key in ('startMs','endMs','sceneDurationMs'):
            if key in scene:scene[key]=_scale(scene[key],tempo)
    return out
def apply_tempo(project,timeline,tempo):
    if not isinstance(tempo,(int,float)) or isinstance(tempo,bool) or not LIMITS[0]<=tempo<=LIMITS[1]:
        raise ValueError(f'narration_tempo must be {LIMITS[0]}-{LIMITS[1]}')
    if tempo==1:return timeline
    wav=Path(project)/'voiceover.wav'
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)/'tempo.wav'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(wav),'-filter:a',f'atempo={tempo}',str(out)],check=True)
        wav.write_bytes(out.read_bytes())
    return scale_timeline(timeline,tempo)
