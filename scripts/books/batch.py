#!/usr/bin/env python3
"""Stage and independently verify the daily bilingual, dual-aspect video batch."""
import argparse
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
import shutil
import sys

from video import load_summary, verify
from delivery import delivery

LANES = ('book', 'trending')
LANGUAGES = ('vi', 'en')
FORMATS = ('tiktok', 'youtube')


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def load_plan(path):
    plan = json.loads(path.read_text(encoding='utf-8'))
    if plan.get('version') != 1:
        raise ValueError('Batch plan requires version=1')
    selected = datetime.fromisoformat(plan['selected_at'])
    if selected.utcoffset() is None:
        raise ValueError('selected_at requires a timezone')
    for lane in LANES:
        if not all(isinstance(plan[lane].get(k), str) and plan[lane][k].strip() for k in ('id', 'reason')):
            raise ValueError(f'{lane} requires id and reason')
    topic = plan['trending'].get('topic')
    if topic not in ('behavioral-psychology', 'phenomena-explained'):
        raise ValueError('Trending topic must be behavioral-psychology or phenomena-explained')
    evidence = plan['trending'].get('evidence', [])
    if len(evidence) < 2:
        raise ValueError('Trending selection requires at least two dated evidence URLs')
    urls = set()
    for item in evidence:
        if not item['url'].startswith('https://') or not item['signal'].strip():
            raise ValueError('Trending evidence requires HTTPS URL and observed signal')
        observed = datetime.fromisoformat(item['observed_at'])
        if observed.utcoffset() is None or not selected - timedelta(days=30) <= observed <= selected:
            raise ValueError('Trending evidence must be observed within 30 days of selection')
        urls.add(item['url'])
    if len(urls) < 2:
        raise ValueError('Trending evidence URLs must be distinct')
    editions = plan['editions']
    keys = [(e['lane'], e['language']) for e in editions]
    if len(keys) != 4 or set(keys) != {(l, lang) for l in LANES for lang in LANGUAGES}:
        raise ValueError('Exactly four book/trending × vi/en scripts are required')
    for edition in editions:
        data = edition['summary']
        genre = ('book-summary' if edition['lane'] == 'book' else
                 'storytelling' if topic == 'behavioral-psychology' else 'explainer')
        if data.get('language') != edition['language'] or data.get('genre') != genre:
            raise ValueError('Script language/genre must match its batch lane')
        if data.get('content_id') != plan[edition['lane']]['id']:
            raise ValueError('Both languages must use the selected content_id')
        if data.get('retention', {}).get('version') != 1:
            raise ValueError('New batch scripts require retention version=1')
        if is_series(edition):
            if edition['lane'] != 'trending' or data.get('video_format') != 'youtube':
                raise ValueError('Longform-with-shorts requires a trending landscape master')
            if data.get('visual_style')!='layered-cutout-explainer-v1':
                raise ValueError('Trending series requires the seven-criterion visual_style marker')
            if not data.get('sources'):
                raise ValueError('Trending series needs factual or behavioral-mechanism sources')
            ranges = edition.get('shorts', [])
            cursor = 0
            if not ranges:
                raise ValueError('Longform master needs authored portrait parts')
            for part in ranges:
                a, b = part.get('start_beat'), part.get('end_beat')
                if type(a) is not int or type(b) is not int or a != cursor or not a < b <= len(data['beats']):
                    raise ValueError('Shorts must cover every master beat once with contiguous exclusive ranges')
                short = part['summary']
                if (short.get('video_format') != 'tiktok' or short.get('language') != edition['language']
                        or short.get('genre') != genre or short.get('content_id') != data['content_id']):
                    raise ValueError('Portrait part metadata must match the master')
                if short.get('visual_style')!=data['visual_style']:
                    raise ValueError('Portrait parts must retain the seven-criterion visual_style marker')
                if [v['narration'] for v in short['beats']] != [v['narration'] for v in data['beats'][a:b]]:
                    raise ValueError('Portrait narration must be an exact master excerpt')
                if short.get('retention', {}).get('version') != 1:
                    raise ValueError('Portrait parts require retention version=1')
                cursor = b
            if cursor != len(data['beats']):
                raise ValueError('Shorts must cover all master beats')
        elif data.get('video_format', 'tiktok') != 'tiktok':
            raise ValueError('Shared batch script must use portrait duration/beat limits')
    return plan


def is_series(edition):
    mode = edition.get('edition_mode', 'dual-aspect')
    if mode not in ('dual-aspect', 'longform-with-shorts'):
        raise ValueError('Unknown edition_mode')
    return mode == 'longform-with-shorts'


def projects(edition):
    if is_series(edition):
        return [('youtube', edition['summary'])] + [
            (f'shorts/part-{i:02d}', part['summary']) for i, part in enumerate(edition['shorts'], 1)]
    return [(fmt, dict(edition['summary'], video_format=fmt)) for fmt in FORMATS]


def stage(plan_path, root, lane, language):
    plan = load_plan(plan_path)
    edition = next(e for e in plan['editions'] if (e['lane'], e['language']) == (lane, language))
    for folder, data in projects(edition):
        path = root / lane / language / folder / 'summary.json'
        write_json(path, data)
        load_summary(path, data['genre'])


def split_narration(plan_path, root, lane, language):
    from assemble_editions import assemble
    from retention import finish_narration
    plan = load_plan(plan_path)
    edition = next(e for e in plan['editions'] if (e['lane'], e['language']) == (lane, language))
    if not is_series(edition):
        raise ValueError('split-narration requires longform-with-shorts')
    base = root / lane / language
    master = base / 'youtube/project'
    if load_summary(master / 'summary.json') != edition['summary']:
        raise ValueError('Master narration differs from the planned script')
    for i, part in enumerate(edition['shorts'], 1):
        project = base / f'shorts/part-{i:02d}/project'
        for stale in ('verified.json', 'delivery.json'):
            (project / stale).unlink(missing_ok=True)
        assemble([(master, j) for j in range(part['start_beat'], part['end_beat'])], part['summary'], project)
        timing = json.loads((project / 'timeline.json').read_text())
        timing = finish_narration(project, timing, part['summary']['retention'].get('tail_ms', 2000))
        if not 30000 <= timing['durationMs'] <= 180000:
            raise ValueError(f'Portrait part {i} exceeds 30–180s; revise authored boundaries, never accelerate')
        write_json(project / 'timeline.json', timing)
        shutil.copyfile(master / 'voice.json', project / 'voice.json')


def check_excerpt(master, project, part):
    import numpy as np
    import soundfile as sf
    source, sr = sf.read(master / 'voiceover.wav', dtype='int16')
    output, rate = sf.read(project / 'voiceover.wav', dtype='int16')
    provenance = json.loads((project / 'audio_provenance.json').read_text())
    timeline = json.loads((master / 'timeline.json').read_text())
    if rate != sr or source.ndim != 1 or output.ndim != 1:
        raise ValueError('Portrait excerpt must retain the master sample rate and mono audio')
    indices = list(range(part['start_beat'], part['end_beat']))
    if len(provenance) != len(indices):
        raise ValueError('Missing excerpt cue provenance')
    cursor = 0
    source_digest = hashlib.sha256((master / 'voiceover.wav').read_bytes()).hexdigest()
    for record, index in zip(provenance, indices):
        a = round(timeline['cues'][index]['startMs'] * sr / 1000)
        b = len(source) if index + 1 == len(timeline['cues']) else round(timeline['cues'][index+1]['startMs'] * sr / 1000)
        if (record['cue_index'] != index or record['source_audio_sha256'] != source_digest
                or record['source_start_sample'] != a or record['source_end_sample'] != b
                or record['output_start_sample'] != cursor):
            raise ValueError('Portrait excerpt provenance differs from master cue ranges')
        clip = source[a:b]
        if not np.array_equal(clip, output[cursor:cursor+len(clip)]):
            raise ValueError('Portrait narration is not an exact PCM excerpt of its master')
        cursor += len(clip)
    if np.any(output[cursor:]):
        raise ValueError('Only silent ending hold may follow the master excerpt')


def reuse_narration(root, lane, language):
    base = root / lane / language
    source = base / 'tiktok/project'
    target = base / 'youtube/project'
    # Never reuse the portrait picture; only measured narration and timings are shared.
    target.mkdir(parents=True, exist_ok=True)
    for name in ('voiceover.wav', 'timeline.json', 'voice.json', 'script.txt'):
        shutil.copyfile(source / name, target / name)
    shutil.copyfile(base / 'youtube/summary.json', target / 'summary.json')
    for stale in ('verified.json', 'delivery.json'):
        (target / stale).unlink(missing_ok=True)


def check(root, plan_path, lane=None, language=None):
    plan = load_plan(plan_path)
    results = []
    for l in ((lane,) if lane else LANES):
        for lang in ((language,) if language else LANGUAGES):
            edition = next(e for e in plan['editions'] if (e['lane'], e['language']) == (l, lang))
            hashes = []
            for folder, expected in projects(edition):
                fmt = expected['video_format']
                project = root / l / lang / folder / 'project'
                actual = load_summary(project / 'summary.json')
                if actual != expected:
                    raise ValueError(f'{project}: rendered script differs from selected batch plan')
                timeline = json.loads((project / 'timeline.json').read_text())
                content_length_master = is_series(edition) and fmt == 'youtube'
                duration = timeline['durationMs']
                if (timeline.get('language') != lang or not isinstance(duration, (int, float))
                        or isinstance(duration, bool) or not math.isfinite(duration)
                        or duration < 30000 or (not content_length_master and duration > 180000)):
                    bounds = 'at least 30 seconds (content-led master)' if content_length_master else '30–180 seconds'
                    raise ValueError(f'Batch narration must match language and last {bounds}')
                voice = json.loads((project / 'voice.json').read_text())
                if voice.get('engine') != ('VieNeu' if lang == 'vi' else 'edge-tts'):
                    raise ValueError('Batch voice engine does not match language')
                verify(project, expected['genre'])
                if actual.get('visual_style')=='layered-cutout-explainer-v1' or (project/'direction-check.json').exists():
                    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'trending'))
                    from review_direction import verify_review
                    verify_review(project)
                delivery(project, check_only=True)
                digest = hashlib.sha256((project / 'voiceover.wav').read_bytes()).hexdigest()
                hashes.append(digest)
                results.append({'lane': l, 'language': lang, 'format': fmt, 'edition': folder,
                                'video': str(project / 'output.mp4'), 'narration_sha256': digest})
            if is_series(edition):
                for i, part in enumerate(edition['shorts'], 1):
                    check_excerpt(root / l / lang / 'youtube/project',
                                  root / l / lang / f'shorts/part-{i:02d}/project', part)
            elif len(set(hashes)) != 1:
                raise ValueError(f'{l}/{lang}: aspect editions must reuse identical narration')
    write_json(root / (f'verified-{lane}-{language}.json' if lane else 'batch-verified.json'),
               {'version': 1, 'videos': results, 'count': len(results)})
    print(f'Batch verified: {len(results)} videos')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('validate-plan', 'stage', 'reuse-narration', 'split-narration', 'verify'))
    parser.add_argument('--plan', type=Path, default=Path('outputs/daily/plan.json'))
    parser.add_argument('--root', type=Path, default=Path('outputs/daily'))
    parser.add_argument('--lane', choices=LANES)
    parser.add_argument('--language', choices=LANGUAGES)
    args = parser.parse_args()
    if args.command in ('stage', 'reuse-narration', 'split-narration') and (not args.lane or not args.language):
        parser.error('stage/reuse-narration require --lane and --language')
    if args.command == 'verify' and bool(args.lane) != bool(args.language):
        parser.error('verify requires both lane and language, or neither')
    if args.command == 'validate-plan':
        plan = load_plan(args.plan)
        for lane in LANES:
            for language in LANGUAGES:
                stage(args.plan, args.root, lane, language)
        print('Four master scripts validated; authored native editions staged')
    elif args.command == 'stage':
        stage(args.plan, args.root, args.lane, args.language)
    elif args.command == 'split-narration':
        split_narration(args.plan, args.root, args.lane, args.language)
    elif args.command == 'reuse-narration':
        reuse_narration(args.root, args.lane, args.language)
    else:
        check(args.root, args.plan, args.lane, args.language)


if __name__ == '__main__':
    main()
