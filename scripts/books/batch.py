#!/usr/bin/env python3
"""Stage and independently verify the daily bilingual, dual-aspect video batch."""
import argparse
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import shutil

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
        if data.get('video_format', 'tiktok') != 'tiktok':
            raise ValueError('Shared batch script must use portrait duration/beat limits')
    return plan


def stage(plan_path, root, lane, language):
    plan = load_plan(plan_path)
    edition = next(e for e in plan['editions'] if (e['lane'], e['language']) == (lane, language))
    for fmt in FORMATS:
        data = dict(edition['summary'], video_format=fmt)
        path = root / lane / language / fmt / 'summary.json'
        write_json(path, data)
        load_summary(path, data['genre'])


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
            planned = next(e['summary'] for e in plan['editions'] if (e['lane'], e['language']) == (l, lang))
            hashes = []
            for fmt in FORMATS:
                project = root / l / lang / fmt / 'project'
                actual = load_summary(project / 'summary.json')
                expected = dict(planned, video_format=fmt)
                if actual != expected:
                    raise ValueError(f'{project}: rendered script differs from selected batch plan')
                timeline = json.loads((project / 'timeline.json').read_text())
                if timeline.get('language') != lang or not 30000 <= timeline['durationMs'] <= 180000:
                    raise ValueError('Batch narration must match its language and last 30–180 seconds')
                voice = json.loads((project / 'voice.json').read_text())
                if voice.get('engine') != ('VieNeu' if lang == 'vi' else 'edge-tts'):
                    raise ValueError('Batch voice engine does not match language')
                verify(project, expected['genre'])
                delivery(project, check_only=True)
                digest = hashlib.sha256((project / 'voiceover.wav').read_bytes()).hexdigest()
                hashes.append(digest)
                results.append({'lane': l, 'language': lang, 'format': fmt,
                                'video': str(project / 'output.mp4'), 'narration_sha256': digest})
            if len(set(hashes)) != 1:
                raise ValueError(f'{l}/{lang}: aspect editions must reuse identical narration')
    write_json(root / (f'verified-{lane}-{language}.json' if lane else 'batch-verified.json'),
               {'version': 1, 'videos': results, 'count': len(results)})
    print(f'Batch verified: {len(results)} videos')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('validate-plan', 'stage', 'reuse-narration', 'verify'))
    parser.add_argument('--plan', type=Path, default=Path('outputs/daily/plan.json'))
    parser.add_argument('--root', type=Path, default=Path('outputs/daily'))
    parser.add_argument('--lane', choices=LANES)
    parser.add_argument('--language', choices=LANGUAGES)
    args = parser.parse_args()
    if args.command in ('stage', 'reuse-narration') and (not args.lane or not args.language):
        parser.error('stage/reuse-narration require --lane and --language')
    if args.command == 'verify' and bool(args.lane) != bool(args.language):
        parser.error('verify requires both lane and language, or neither')
    if args.command == 'validate-plan':
        plan = load_plan(args.plan)
        for lane in LANES:
            for language in LANGUAGES:
                stage(args.plan, args.root, lane, language)
        print('Four scripts validated; eight native editions staged')
    elif args.command == 'stage':
        stage(args.plan, args.root, args.lane, args.language)
    elif args.command == 'reuse-narration':
        reuse_narration(args.root, args.lane, args.language)
    else:
        check(args.root, args.plan, args.lane, args.language)


if __name__ == '__main__':
    main()
