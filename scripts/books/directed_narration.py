"""Opt-in, measured phrase delivery. Intent is direction, never proof of emotion.

VieNeu v3turbo uses punctuation/reference identity and real pauses, not emotion tags.
Edge requests explicit prosody and the same voice on every retry; no silent fallback.
"""
import argparse
import asyncio
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'scripts/books'), str(ROOT / 'tools/code2video/src')]


def tokens(text):
    return re.findall(r"[^\W_]+", text.casefold(), re.UNICODE)


def validate(data):
    delivery = data.get('delivery', {})
    if delivery.get('version') != 1:
        raise ValueError('Measured delivery.version=1 required')
    for beat in data['beats']:
        if type(beat.get('pause_after_ms',180)) is not int or not 0 <= beat.get('pause_after_ms',180) <= 1500:
            raise ValueError('Beat pauses must be 0–1500 ms')
        direction = beat.get('delivery', {})
        if not isinstance(direction.get('intent'), str) or not direction['intent'].strip():
            raise ValueError('Each beat needs an authored delivery intent')
        segments = direction.get('segments', [])
        if not 1 <= len(segments) <= 8:
            raise ValueError('One to eight natural phrases per beat')
        if tokens(' '.join(s['text'] for s in segments)) != tokens(beat['narration']):
            raise ValueError('Delivery phrases must preserve narration words in order')
        for segment in segments:
            if not segment['text'].strip() or type(segment.get('pause_after_ms', 0)) is not int or not 0 <= segment.get('pause_after_ms', 0) <= 900:
                raise ValueError('Phrase pauses must be 0–900 ms')
            pro = segment.get('edge_prosody', {})
            if set(pro) - {'rate', 'pitch', 'volume'}:
                raise ValueError('Unsupported Edge prosody')
            for key, suffix, bound in [('rate', '%', 12), ('pitch', 'Hz', 8), ('volume', '%', 10)]:
                if key in pro and (not re.fullmatch(r'[+-]\d+' + suffix, pro[key]) or abs(int(pro[key][:-len(suffix)])) > bound):
                    raise ValueError('Prosody outside restrained narration bounds')
    return data


def strict_edge(text, voice, prosody, sample_rate):
    import edge_tts
    import soundfile as sf
    with tempfile.TemporaryDirectory(prefix='directed-edge-') as directory:
        mp3, wav = Path(directory) / 'speech.mp3', Path(directory) / 'speech.wav'
        for attempt in range(3):
            try:
                asyncio.run(edge_tts.Communicate(text, voice, **prosody).save(str(mp3)))
                if mp3.stat().st_size > 0:
                    break
                raise ValueError('Empty Edge speech')
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(1 + attempt)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(mp3), '-ar', str(sample_rate), '-ac', '1', str(wav)], check=True)
        audio, sr = sf.read(wav, dtype='float32')
        assert sr == sample_rate
        return audio


def outer_silence(audio, sr):
    """Trim only outer quiet frames, retaining 80ms context and internal breath pauses."""
    import numpy as np
    step = max(1, round(sr * .01))
    chunks = [audio[i:i+step] for i in range(0, len(audio), step)]
    active = [i for i, c in enumerate(chunks) if len(c) and float(np.sqrt(np.mean(c*c))) > .003]
    if not active:
        raise ValueError('Synthesized phrase contains no measurable speech')
    a = max(0, active[0] * step - round(sr * .08))
    b = min(len(audio), (active[-1] + 1) * step + round(sr * .08))
    return audio[a:b], {'trim_start_samples': a, 'trim_end_samples': len(audio)-b}


def prepare(summary, project, explicit_voice=None):
    import numpy as np
    import soundfile as sf
    from video import load_summary, narration_adapter
    from code2video.models import Cue, Timeline
    from code2video.alignment import fallback_word_timing
    from code2video.srt import group_scenes
    from retention import finish_narration
    data = validate(load_summary(summary))
    project.mkdir(parents=True, exist_ok=True)
    tts, selection = narration_adapter(data,explicit_voice)
    language, sr = data['language'], tts.sample_rate
    cache = project / 'speech-phrases'
    cache.mkdir(exist_ok=True)
    pieces, cues, records, cursor = [], [], [], 0
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    for i, beat in enumerate(data['beats']):
        start, words, fragments = cursor, [], []
        for j, segment in enumerate(beat['delivery']['segments']):
            request = {'text': segment['text'], 'voice': selection['voice'], 'engine': selection['engine'], 'sample_rate': sr,
                       'prosody': segment.get('edge_prosody', {}) if language == 'en' else {}}
            key = hashlib.sha256(json.dumps(request, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
            file = cache / (key + '.wav')
            meta = cache / (key + '.json')
            if file.exists() and meta.exists() and json.loads(meta.read_text())['sha256'] == sha(file):
                clip, got = sf.read(file, dtype='float32');assert got == sr
                trimming = json.loads(meta.read_text())['trimming']
            else:
                raw = strict_edge(segment['text'], selection['voice'], request['prosody'], sr) if language == 'en' else tts.synthesize(segment['text'])
                clip, trimming = outer_silence(np.asarray(raw, dtype='float32'), sr)
                sf.write(file, clip, sr, subtype='PCM_16')
                meta.write_text(json.dumps({'request': request, 'sha256': sha(file), 'trimming': trimming}, ensure_ascii=False, indent=2)+'\n')
                clip, _ = sf.read(file, dtype='float32')
            begin, end = round(cursor*1000/sr), round((cursor+len(clip))*1000/sr)
            cue = Cue(j, segment['text'], begin, end)
            fallback_word_timing([cue]);words.extend(cue.words)
            pieces.append(clip);cursor += len(clip)
            pause = segment.get('pause_after_ms', 0) if j < len(beat['delivery']['segments'])-1 else 0
            fragments.append({'index': j, 'text': segment['text'], 'startMs': begin, 'endMs': end,
                              'pauseAfterMs': pause, 'edge_prosody_requested_and_used': request['prosody'],
                              'actual_voice': selection['voice'], 'cache_file': str(file.relative_to(project)), 'sha256': sha(file), **trimming})
            if pause:
                silence = np.zeros(round(pause*sr/1000), dtype='float32');pieces.append(silence);cursor += len(silence)
        end = round(cursor*1000/sr)
        cues.append(Cue(i, beat['narration'], round(start*1000/sr), end, words=words))
        pause = beat.get('pause_after_ms', 180)
        if i < len(data['beats'])-1:
            silence = np.zeros(round(pause*sr/1000), dtype='float32');pieces.append(silence);cursor += len(silence)
        records.append({'beat': i, 'intent': beat['delivery']['intent'], 'segments': fragments, 'pauseAfterMs': pause})
        print('PHRASES_READY', language, i, round(cursor/sr, 3), flush=True)
    sf.write(project/'voiceover.wav', np.concatenate(pieces), sr, subtype='PCM_16')
    measured = Timeline('voiceover.wav', round(cursor*1000/sr), cues, group_scenes(cues), sr, language).to_dict()
    measured = finish_narration(project, measured, data['retention'].get('tail_ms', 2000))
    measured['metadata'] = {'timing': 'Actual independently synthesized phrase boundaries; within-phrase word positions remain estimated.'}
    for name, value in [('summary.json', data), ('timeline.json', measured)]:
        (project/name).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')
    selection.update(direction=data['retention']['voice_direction'], sample_rate=sr,
                     delivery_controls='Measured phrase PCM pauses/punctuation; Edge explicit native prosody with strict same-voice retries. VieNeu has no per-phrase emotion API; no post-synthesis speed/pitch processing.',
                     fallback_policy='No voice fallback in directed synthesis; error aborts production.')
    (project/'voice.json').write_text(json.dumps(selection, ensure_ascii=False, indent=2)+'\n')
    (project/'script.txt').write_text('\n'.join(b['narration'] for b in data['beats'])+'\n')
    (project/'narration-delivery.json').write_text(json.dumps({'version':1,'summary_sha256':sha(project/'summary.json'),'voice_sha256':sha(project/'voiceover.wav'),'phrases':records,
        'limitations':['Intent labels are not verified emotion. No acoustic/listening approval.','Words inside measured phrases use estimated timing.','VieNeu punctuation/pause changes do not guarantee acting or change its reference timbre.']}, ensure_ascii=False, indent=2)+'\n')
    return measured


def verify_delivery(project, _seen=None):
    """Verify actual phrase PCM/pauses, or exact excerpts of verified directed audio."""
    import numpy as np
    import soundfile as sf
    project=Path(project).resolve();seen=set() if _seen is None else set(_seen)
    if project in seen:raise ValueError('Cyclic directed narration provenance')
    seen.add(project)
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    data=validate(json.loads((project/'summary.json').read_text()))
    audio,sr=sf.read(project/'voiceover.wav',dtype='int16')
    if audio.ndim!=1:raise ValueError('Directed narration must be mono PCM')
    path=project/'narration-delivery.json';cursor=0;count=0
    if path.exists():
        receipt=json.loads(path.read_text());voice=json.loads((project/'voice.json').read_text())
        if receipt['summary_sha256']!=sha(project/'summary.json') or receipt['voice_sha256']!=sha(project/'voiceover.wav'):
            raise ValueError('Stale directed narration receipt')
        if len(receipt['phrases'])!=len(data['beats']):raise ValueError('Missing directed beat')
        for i,(beat,record) in enumerate(zip(data['beats'],receipt['phrases'])):
            segments=beat['delivery']['segments']
            if record['beat']!=i or len(record['segments'])!=len(segments):raise ValueError('Missing phrase')
            for j,(segment,actual) in enumerate(zip(segments,record['segments'])):
                cache=(project/actual['cache_file']).resolve()
                if not cache.is_relative_to(project) or sha(cache)!=actual['sha256']:raise ValueError('Phrase source changed')
                meta=json.loads(cache.with_suffix('.json').read_text());request=meta['request']
                prosody=segment.get('edge_prosody',{}) if data['language']=='en' else {}
                if request['text']!=segment['text'] or request['voice']!=voice['voice'] or request['prosody']!=prosody or actual['actual_voice']!=voice['voice']:
                    raise ValueError('Phrase voice/text/prosody differs from direction')
                clip,rate=sf.read(cache,dtype='int16');end=cursor+len(clip)
                if rate!=sr or not np.array_equal(audio[cursor:end],clip):raise ValueError('Actual phrase PCM changed')
                if actual['startMs']!=round(cursor*1000/sr) or actual['endMs']!=round(end*1000/sr):raise ValueError('Phrase timing changed')
                cursor=end;count+=1
                pause=segment.get('pause_after_ms',0) if j<len(segments)-1 else 0
                if actual['pauseAfterMs']!=pause:raise ValueError('Phrase pause changed')
                end=cursor+round(pause*sr/1000)
                if len(audio[cursor:end])!=end-cursor or np.any(audio[cursor:end]):raise ValueError('Phrase pause is not actual silence')
                cursor=end
            pause=beat.get('pause_after_ms',180) if i<len(data['beats'])-1 else 0
            end=cursor+round(pause*sr/1000)
            if len(audio[cursor:end])!=end-cursor or np.any(audio[cursor:end]):raise ValueError('Beat pause is not actual silence')
            cursor=end
    else:
        origins=json.loads((project/'audio_provenance.json').read_text())
        if len(origins)!=len(data['beats']):raise ValueError('Missing directed excerpt provenance')
        checked={}
        for beat,origin in zip(data['beats'],origins):
            source=Path(origin['source']).resolve()
            if source not in checked:checked[source]=verify_delivery(source,seen)
            if sha(source/'voiceover.wav')!=origin['source_audio_sha256']:raise ValueError('Directed source changed')
            source_summary=json.loads((source/'summary.json').read_text())
            if source_summary['beats'][origin['cue_index']]['narration']!=beat['narration']:raise ValueError('Excerpt words differ')
            clip,rate=sf.read(source/'voiceover.wav',dtype='int16');clip=clip[origin['source_start_sample']:origin['source_end_sample']]
            end=cursor+len(clip)
            if origin['output_start_sample']!=cursor or rate!=sr or not np.array_equal(audio[cursor:end],clip):raise ValueError('Directed excerpt is not exact PCM')
            cursor=end
    if np.any(audio[cursor:]):raise ValueError('Unexpected speech after directed narration')
    return {'status':'exact-PCM-and-pause-integrity-only','phrases':count,'audio_sha256':sha(project/'voiceover.wav')}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--summary', type=Path, required=True)
    parser.add_argument('--project', type=Path, required=True)
    args = parser.parse_args()
    prepare(args.summary, args.project)
