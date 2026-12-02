"""Measured narration tail and authored edit-plan gates, independent of cue lengths.

These are editorial safeguards, not a prediction of audience retention. Timing of
within-cue cuts is estimated unless a plan explicitly records verified alignment.
"""
import json
import math
import copy
from pathlib import Path


def finish_narration(project, timeline, tail_ms=2000, pauses=None):
    import numpy as np
    import soundfile as sf
    if type(tail_ms) is not int or not 1200 <= tail_ms <= 4000:
        raise ValueError('Ending hold must be 1200–4000 ms')
    path = project / 'voiceover.wav'
    info = sf.info(path)
    audio, sr = sf.read(path, dtype='float32')
    result = copy.deepcopy(timeline)
    if pauses is not None:
        if len(pauses)!=len(result['cues']) or any(type(v) is not int or not 0<=v<=1500 for v in pauses):
            raise ValueError('One pause of 0–1500 ms per beat is required')
        pieces=[];cursor=0;shift=0
        for cue,pause in zip(result['cues'],pauses):
            stop=round(cue['endMs']*sr/1000)
            pieces.append(audio[cursor:stop]);cursor=stop
            cue['startMs']+=shift;cue['endMs']+=shift
            for word in cue.get('words',[]):
                word['startMs']+=shift;word['endMs']+=shift
            cue['pauseAfterMs']=pause
            pieces.append(np.zeros((round(pause*sr/1000),)+audio.shape[1:],dtype='float32'))
            shift+=pause
        pieces.append(audio[cursor:]);audio=np.concatenate(pieces)
        for scene in result.get('scenes',[]):
            # cueRange in the shared timeline is inclusive, using cue indices.
            members=[c for c in result['cues'] if scene['cueRange'][0]<=c['index']<=scene['cueRange'][1]]
            if members:
                scene['startMs']=members[0]['startMs'];scene['endMs']=members[-1]['endMs']
                scene['sceneDurationMs']=scene['endMs']-scene['startMs']
    speech_end = max(c['endMs'] for c in result['cues'])
    desired = math.ceil((speech_end + tail_ms) * sr / 1000)
    if desired > len(audio):
        shape = (desired-len(audio),) + audio.shape[1:]
        audio=np.concatenate([audio, np.zeros(shape, dtype='float32')])
    sf.write(path,audio,sr,subtype=info.subtype)
    result['durationMs'] = round(len(audio)*1000/sr)
    result['narrationEndMs'] = speech_end
    result['endingHoldMs'] = result['durationMs'] - speech_end
    return result


def validate_plan(plan, timeline, summary):
    shots = plan.get('shots', [])
    if not shots:
        raise ValueError('Authored edit plan requires shots')
    cursor = 0
    previous = None
    fingerprints = []
    for shot in shots:
        start, end = shot.get('startMs'), shot.get('endMs')
        if type(start) is not int or type(end) is not int or abs(start-cursor)>2 or end<=start:
            raise ValueError('Shots must cover the timeline without gaps or overlaps')
        if shot.get('role') not in ('hook','action','reaction','b-roll','payoff','ending'):
            raise ValueError('Unknown edit role')
        if any(not isinstance(shot.get(k),str) or not shot[k].strip() for k in ('asset','subject','action')):
            raise ValueError('Shot needs an asset, subject and concrete action')
        hold = shot.get('hold_reason')
        if end-start > (11000 if hold else 7000):
            raise ValueError('Shot too long; add a meaningful cut/action or justified emotional hold')
        fingerprint=(shot['asset'],shot['subject'],shot['action'])
        if fingerprint==previous:
            raise ValueError('Repeated adjacent shot; a crop/zoom alone is not a new action')
        fingerprints.append(fingerprint)
        previous=fingerprint;cursor=end
    if abs(cursor-timeline['durationMs'])>2:
        raise ValueError('Edit must cover full audio and ending hold')
    if shots[0]['role']!='hook' or shots[0]['endMs']>3000:
        raise ValueError('Opening requires an authored visual hook in first 3 seconds')
    if len(set(fingerprints))/len(shots)<.7:
        raise ValueError('Too many repeated shots')
    if not any(s['role']=='b-roll' for s in shots):
        raise ValueError('Missing purposeful B-roll')
    if summary.get('genre')=='storytelling':
        if summary['beats'][-1].get('stage')!='closing' or not summary['retention'].get('resolution'):
            raise ValueError('Story needs an explicit resolved closing')
        if not summary['retention'].get('hook_payoff'):
            raise ValueError('Opening promise needs a documented payoff')
        last_end=timeline['cues'][-1]['endMs']
        if timeline['durationMs']-last_end<1200:
            raise ValueError('Missing hold after final narration')
        if shots[-1]['role']!='ending' or shots[-1]['startMs']>last_end:
            raise ValueError('Closing image must begin before final words and hold afterwards')
    return {'shots':len(shots),'b_roll':sum(s['role']=='b-roll' for s in shots),
            'longest_shot_seconds':max(s['endMs']-s['startMs'] for s in shots)/1000,
            'ending_hold_ms':timeline['durationMs']-timeline['cues'][-1]['endMs'],
            'timing':plan.get('timing','Estimated within measured VieNeu cues'),
            'limitations':'Structural checks; visual review and post-publication audience analytics still required.'}


def check_project(project):
    project=Path(project)
    summary=json.loads((project/'summary.json').read_text())
    if not summary.get('retention'):
        return None  # Preserve approved legacy editions; opt in when re-authoring.
    (project/'retention-review.json').unlink(missing_ok=True)
    result=validate_plan(json.loads((project/'edit-plan.json').read_text()),
                         json.loads((project/'timeline.json').read_text()),summary)
    (project/'retention-review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    return result
