#!/usr/bin/env python3
"""Generate Vietnamese/English narration and verify native HyperFrames videos."""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / 'tools/code2video/src'))
from formats import output_format, FORMATS
GENRES = json.loads((ROOT / 'tiktok/genres.json').read_text(encoding='utf-8'))


def load_summary(path, expected_genre=None):
    data = json.loads(path.read_text(encoding='utf-8'))
    genre = data.get('genre', 'book-summary')
    if genre not in GENRES:
        raise ValueError(f'Unknown genre: {genre}')
    if expected_genre and genre != expected_genre:
        raise ValueError(f'Expected genre {expected_genre}, got {genre}')
    for key in (('title', 'author', 'caption') if genre == 'book-summary' else ('title', 'caption')):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f'Missing {key}')
    sources = data.get('sources', [])
    if not isinstance(sources, list) or (genre in ('book-summary', 'explainer') and not sources):
        raise ValueError('Source URLs required')
    if any(not isinstance(s, str) or not s.startswith('https://') for s in sources):
        raise ValueError('Sources must be HTTPS URLs')
    if data.get('language', 'vi') not in ('vi', 'en'):
        raise ValueError('language must be vi or en')
    beats = data.get('beats', [])
    retention=data.get('retention')
    if retention is not None:
        if not isinstance(retention,dict) or retention.get('version')!=1:
            raise ValueError('retention requires version=1')
        tail=retention.get('tail_ms',2000)
        if type(tail) is not int or not 1200<=tail<=4000:
            raise ValueError('Ending hold must be 1200–4000 ms')
    fmt = output_format(data)
    max_beats = fmt['max_beats'] if data.get('video_format') == 'youtube' else GENRES[genre]['max_beats']
    if not isinstance(beats, list) or not 4 <= len(beats) <= max_beats:
        raise ValueError(f'Expected 4–{max_beats} beats')
    for beat in beats:
        if not isinstance(beat, dict) or not isinstance(beat.get('narration'), str) or not beat['narration'].strip():
            raise ValueError('Every beat needs narration')
        pause=beat.get('pause_after_ms',0)
        if type(pause) is not int or not 0<=pause<=1500:
            raise ValueError('pause_after_ms must be 0–1500')
    if genre == 'storytelling':
        if data.get('fiction') is not True or data.get('category') not in ('situational-comedy', 'speculative-drama'):
            raise ValueError('Storytelling requires fiction=true and a supported category')
        stages = [b.get('stage') for b in beats]
        if stages[0] != 'hook' or 'escalation' not in stages or 'twist' not in stages or stages[-1] not in ('twist', 'closing'):
            raise ValueError('Storytelling needs hook, escalation and a final twist/closing')
        for beat in beats:
            if beat.get('stage') not in ('hook', 'setup', 'escalation', 'twist', 'closing'):
                raise ValueError('Unknown story stage')
            shot = beat.get('shot', {})
            if not isinstance(shot, dict) or any(not isinstance(shot.get(k), str) or not shot[k].strip() for k in ('place', 'action', 'emotion')):
                raise ValueError('Each story beat needs shot place/action/emotion')
            if shot.get('framing') not in ('wide', 'medium', 'close-up', 'pov', 'insert', 'title'):
                raise ValueError('Unknown shot framing')
            if not isinstance(shot.get('props'), list) or any(not isinstance(p, str) or not p.strip() for p in shot['props']):
                raise ValueError('Shot props must be a list of names')
    series = data.get('series')
    if series is not None:
        if not isinstance(series, dict):
            raise ValueError('series must be an object')
        part, total = series.get('part'), series.get('total')
        if type(part) is not int or type(total) is not int or not 1 <= part <= total:
            raise ValueError('series requires 1 <= part <= total')
        if not series.get('id') or not series.get('title'):
            raise ValueError('series requires id and title')
    return data


class Composition(HTMLParser):
    def __init__(self):
        super().__init__()
        self.roots = []
        self.audio = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'data-composition-id' in attrs and 'data-width' in attrs:
            self.roots.append(attrs)
        if tag == 'audio':
            self.audio.append(attrs)


def check_composition(project, duration, video_format='tiktok'):
    parser = Composition()
    parser.feed((project / 'index.html').read_text(encoding='utf-8'))
    if not parser.roots:
        raise ValueError('No HyperFrames composition root')
    root = parser.roots[0]
    width, height = FORMATS[video_format]['size']
    if (root.get('data-width'), root.get('data-height')) != (str(width), str(height)):
        raise ValueError(f'Author native {width}x{height}; no padding/cropping from another ratio')
    if abs(float(root.get('data-duration', 0)) - duration) > 0.1:
        raise ValueError('Composition duration must match VieNeu timeline')
    if not any(a.get('src') == 'voiceover.wav' and a.get('id') for a in parser.audio):
        raise ValueError('Include VieNeu voiceover.wav audio with an id')


def narration_adapter(data, explicit_voice=None):
    """Keep Vietnamese local; English uses the existing online Edge adapter."""
    from code2video.tts import VieNeuAdapter, EdgeTTSAdapter, default_edge_voice
    language = data.get('language', 'vi')
    if language == 'vi':
        from voices import recommend
        selection = recommend(data, explicit_voice)
        tts = VieNeuAdapter(voice=selection['voice'], mode='v3turbo')
        tts.engine.get_preset_voice(selection['voice'])
    elif language == 'en':
        voice = explicit_voice or data.get('voice') or default_edge_voice('en')
        if not voice.startswith('en-'):
            raise ValueError('English narration requires an en-* Edge voice')
        tts = EdgeTTSAdapter(voice=voice, language='en')
        selection = {'engine': 'edge-tts', 'voice': voice, 'language': 'en',
                     'selection': 'explicit' if explicit_voice or data.get('voice') else 'language-default',
                     'reason': 'English narration uses the existing Edge TTS adapter.',
                     'fallback_policy': 'Existing adapter may retry a classic English voice; voice records the requested voice.'}
    else:
        raise ValueError('language must be vi or en')
    selection['language'] = language
    return tts, selection


def prepare(args):
    from code2video.srt import cues_from_lines
    from code2video.timeline import synthesize_cues
    data = load_summary(args.summary, args.genre)
    args.project.mkdir(parents=True, exist_ok=True)
    for stale in ('verified.json','delivery.json'):
        (args.project / stale).unlink(missing_ok=True)
    if data.get('delivery',{}).get('version') == 1:
        from directed_narration import prepare as prepare_directed
        return prepare_directed(args.summary,args.project,args.voice)
    language = data.get('language', 'vi')
    tts, selection = narration_adapter(data, args.voice)
    if data.get('retention'):
        selection['direction'] = data['retention'].get('voice_direction', '')
        selection['delivery_controls'] = 'Authored wording/punctuation and measured PCM pauses; no promised per-line emotional acting.'
    selection['sample_rate'] = tts.sample_rate
    (args.project / 'voice.json').write_text(json.dumps(selection,ensure_ascii=False,indent=2),encoding='utf-8')
    text = '\n'.join(b['narration'].strip().replace('\n', ' ') for b in data['beats'])
    (args.project / 'script.txt').write_text(text, encoding='utf-8')
    timeline = synthesize_cues(cues_from_lines(text), tts, args.project / 'voiceover.wav', language=language)
    measured = timeline.to_dict()
    if data.get('narration_tempo'):
        from narration_tempo import apply_tempo
        measured = apply_tempo(args.project, measured, data['narration_tempo'])
        selection['narration_tempo'] = data['narration_tempo']
        (args.project / 'voice.json').write_text(json.dumps(selection,ensure_ascii=False,indent=2),encoding='utf-8')
    if data.get('retention'):
        from retention import finish_narration
        measured = finish_narration(args.project, measured, data['retention'].get('tail_ms', 2000),
                                    [b.get('pause_after_ms',0) for b in data['beats']])
    (args.project / 'timeline.json').write_text(json.dumps(measured, ensure_ascii=False, indent=2), encoding='utf-8')
    (args.project / 'summary.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'{selection["engine"]} ready: {measured["durationMs"] / 1000:.2f}s. Author index.html against timeline.json next.')


def verify(project, expected_genre=None):
    (project / 'verified.json').unlink(missing_ok=True)
    duration = json.loads((project / 'timeline.json').read_text())['durationMs'] / 1000
    data = load_summary(project / 'summary.json', expected_genre)
    check_trending_direction(project, data)
    from retention import check_project
    check_project(project)
    fmt = output_format(data)
    if not 30 <= duration <= fmt['max_seconds']:
        raise ValueError(f'Narration must be 30–{fmt["max_seconds"]} seconds')
    check_composition(project, duration, data.get('video_format', 'tiktok'))
    genre = data.get('genre', 'book-summary')
    video = project / 'output.mp4'
    result = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(video)], check=True, capture_output=True, text=True)
    info = json.loads(result.stdout)
    streams = info['streams']
    v = next(s for s in streams if s['codec_type'] == 'video')
    if (v['width'], v['height']) != fmt['size'] or v['codec_name'] != 'h264':
        raise ValueError(f'Expected native {fmt["size"]} H.264')
    if not any(s['codec_type'] == 'audio' for s in streams):
        raise ValueError('Missing VieNeu audio')
    if abs(float(info['format']['duration']) - duration) > 1:
        raise ValueError('Video does not cover full narration')
    volume = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(video),
                             '-af', 'volumedetect', '-vn', '-f', 'null', '-'],
                            check=True, capture_output=True, text=True)
    mean = re.search(r'mean_volume:\s*(-?[\d.]+|-inf) dB', volume.stderr)
    if not mean or float(mean.group(1)) < -60:
        raise ValueError('Narration is silent or too quiet')
    review = subprocess.run([sys.executable, str(ROOT / 'scripts/media/director_pass.py'),
                             str(video), '--out', str(project / 'review')],
                            check=True, capture_output=True, text=True)
    print(review.stdout)
    # Legacy director_pass prints failures but exits zero; inspect its report too.
    report_path = project / 'review/director_pass.json'
    if 'PROBLEM:' in review.stdout or 'skipped' in review.stdout or 'failed (' in review.stdout:
        raise ValueError('Director review failed; inspect review output')
    if not report_path.is_file():
        raise ValueError('Director review report missing')
    report = json.loads(report_path.read_text())
    if report.get('problems') or not report.get('sheets'):
        raise ValueError('Director review requires clean checks and snapshots')
    (project / 'verified.json').write_text(json.dumps({'engine': 'hyperframes', 'tts': 'VieNeu' if data.get('language', 'vi') == 'vi' else 'edge-tts', 'language': data.get('language', 'vi'), 'genre': genre, 'width': fmt['size'][0], 'height': fmt['size'][1], 'duration': duration}, indent=2))


def check_trending_direction(project, data):
    if data.get('character_research_version') == 1 or (project / 'character-research.json').exists():
        sys.path.insert(0, str(ROOT / 'scripts/trending'))
        from character_research import verify as verify_character_research
        verify_character_research(project, require_preview=True)
    if data.get('delivery',{}).get('version') == 1:
        from directed_narration import verify_delivery
        verify_delivery(project)
    if data.get('visual_style') == 'layered-cutout-explainer-v1' or (project / 'direction-check.json').exists():
        sys.path.insert(0, str(ROOT / 'scripts/trending'))
        from direction import verify_project
        verify_project(project)
        # Licensed still figures must retain the same pinned source and placement
        # receipt as the actual SVGs, including during picture-only revisions.
        if 'data-person=' in (project / 'index.html').read_text():
            from character_research import verify as verify_character_research
            verify_character_research(project, require_preview=True)
            from licensed_people import verify_project as verify_people
            verify_people(project)
        if data.get('scene_contract') == 1:
            from review_audio import verify_receipt
            verify_receipt(project)


def check_scene_preflight(output, project):
    """HF can exit zero while reporting layout/contrast warnings; inspect its data."""
    paths=re.findall(r'Report: (.+\.json)',output)
    if not paths:raise ValueError('Marked scenic production requires a structured HyperFrames check report')
    path=Path(paths[-1]);path=path if path.is_absolute() else Path(project)/path
    report=json.loads(path.read_text())
    if not report.get('ok'):raise ValueError('HyperFrames preflight failed')
    for category in ('lint','layout','contrast'):
        if report.get(category,{}).get('warningCount',0):
            raise ValueError('Resolve HyperFrames '+category+' warnings before rendering a scenic production')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['prepare', 'render', 'verify'])
    parser.add_argument('--summary', type=Path)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--voice', help='Voice ID for the selected language; omitted = choose a default')
    parser.add_argument('--genre', choices=list(GENRES), help='Require this content genre during prepare/render/verify')
    args = parser.parse_args()
    if args.stage == 'prepare':
        if not args.summary:
            parser.error('prepare requires --summary')
        prepare(args)
    else:
        data = load_summary(args.project / 'summary.json', args.genre)
        duration = json.loads((args.project / 'timeline.json').read_text())['durationMs'] / 1000
        check_composition(args.project, duration, data.get('video_format', 'tiktok'))
        if args.stage == 'render':
            check_trending_direction(args.project, data)
            from retention import check_project
            check_project(args.project)
            from code2video.pipeline import render_hyperframes
            if data.get('scene_contract') == 1:
                # Cached CLI output omits the structured Report path. A scenic
                # production needs a fresh report for its strict preflight gate.
                check=subprocess.run(['npx','--yes','hyperframes','check','--no-cache'],cwd=args.project,check=True,capture_output=True,text=True)
                print(check.stdout,flush=True)
                if check.stderr:print(check.stderr,file=sys.stderr,flush=True)
                check_scene_preflight(check.stdout,args.project)
            else:
                subprocess.run(['npx', '--yes', 'hyperframes', 'check'], cwd=args.project, check=True)
            render_hyperframes(args.project, args.project / 'output.mp4', hyperframes_command='npx --yes hyperframes', fps=30)
            from score import score
            score(args.project)
        verify(args.project, args.genre)
        if args.stage == 'render':
            from delivery import delivery
            delivery(args.project)


if __name__ == '__main__':
    main()
