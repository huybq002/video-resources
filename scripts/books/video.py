#!/usr/bin/env python3
"""Generate VieNeu narration and verify native portrait HyperFrames book videos."""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/code2video/src'))


def load_summary(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    for key in ('title', 'author', 'caption'):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f'Missing {key}')
    if not isinstance(data.get('sources'), list) or not data['sources']:
        raise ValueError('Source URLs required')
    if any(not isinstance(s, str) or not s.startswith('https://') for s in data['sources']):
        raise ValueError('Sources must be HTTPS URLs')
    beats = data.get('beats', [])
    if not isinstance(beats, list) or not 4 <= len(beats) <= 16:
        raise ValueError('Expected 4–16 beats')
    for beat in beats:
        if not isinstance(beat, dict) or not isinstance(beat.get('narration'), str) or not beat['narration'].strip():
            raise ValueError('Every beat needs narration')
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


def check_composition(project, duration):
    parser = Composition()
    parser.feed((project / 'index.html').read_text(encoding='utf-8'))
    if not parser.roots:
        raise ValueError('No HyperFrames composition root')
    root = parser.roots[0]
    if (root.get('data-width'), root.get('data-height')) != ('1080', '1920'):
        raise ValueError('Author native 1080x1920; no landscape padding/cropping')
    if abs(float(root.get('data-duration', 0)) - duration) > 0.1:
        raise ValueError('Composition duration must match VieNeu timeline')
    if not any(a.get('src') == 'voiceover.wav' and a.get('id') for a in parser.audio):
        raise ValueError('Include VieNeu voiceover.wav audio with an id')


def prepare(args):
    from code2video.srt import cues_from_lines
    from code2video.timeline import synthesize_cues
    from code2video.tts import VieNeuAdapter
    data = load_summary(args.summary)
    args.project.mkdir(parents=True, exist_ok=True)
    # No dry-run/fallback: unavailable VieNeu must fail the job.
    tts = VieNeuAdapter(voice=args.voice, mode='v3turbo')
    text = '\n'.join(b['narration'].strip().replace('\n', ' ') for b in data['beats'])
    (args.project / 'script.txt').write_text(text, encoding='utf-8')
    timeline = synthesize_cues(cues_from_lines(text), tts, args.project / 'voiceover.wav', language='vi')
    (args.project / 'timeline.json').write_text(json.dumps(timeline.to_dict(), ensure_ascii=False, indent=2), encoding='utf-8')
    (args.project / 'summary.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'VieNeu ready: {timeline.duration_ms / 1000:.2f}s. Author index.html against timeline.json next.')


def verify(project):
    (project / 'verified.json').unlink(missing_ok=True)
    duration = json.loads((project / 'timeline.json').read_text())['durationMs'] / 1000
    if not 30 <= duration <= 180:
        raise ValueError('Narration must be 30–180 seconds')
    check_composition(project, duration)
    load_summary(project / 'summary.json')
    video = project / 'output.mp4'
    result = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(video)], check=True, capture_output=True, text=True)
    info = json.loads(result.stdout)
    streams = info['streams']
    v = next(s for s in streams if s['codec_type'] == 'video')
    if (v['width'], v['height']) != (1080, 1920) or v['codec_name'] != 'h264':
        raise ValueError('Expected portrait 1080x1920 H.264')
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
    (project / 'verified.json').write_text(json.dumps({'engine': 'hyperframes', 'tts': 'VieNeu', 'width': 1080, 'height': 1920, 'duration': duration}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['prepare', 'render', 'verify'])
    parser.add_argument('--summary', type=Path)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--voice', help='VieNeu voice ID; omitted = model default')
    args = parser.parse_args()
    if args.stage == 'prepare':
        if not args.summary:
            parser.error('prepare requires --summary')
        prepare(args)
    else:
        duration = json.loads((args.project / 'timeline.json').read_text())['durationMs'] / 1000
        check_composition(args.project, duration)
        if args.stage == 'render':
            from code2video.pipeline import render_hyperframes
            subprocess.run(['npx', '--yes', 'hyperframes', 'check'], cwd=args.project, check=True)
            render_hyperframes(args.project, args.project / 'output.mp4', hyperframes_command='npx --yes hyperframes', fps=30)
        verify(args.project)


if __name__ == '__main__':
    main()
