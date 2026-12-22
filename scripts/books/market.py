#!/usr/bin/env python3
"""Validate pre-task market research and run pinned youtube-agent-skill tools."""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
LOCK = ROOT / '.claude/skills/youtube-agent.lock.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def timestamp(value):
    value = datetime.fromisoformat(value)
    if value.utcoffset() is None:
        raise ValueError('Research timestamps require a timezone')
    return value


def https(value):
    if not isinstance(value, str) or urlparse(value).scheme != 'https' or not urlparse(value).netloc:
        raise ValueError('Research sources require absolute HTTPS URLs')


def pinned_skills():
    lock = json.loads(LOCK.read_text())
    for name, expected in lock['files'].items():
        if digest(ROOT / name) != expected:
            raise ValueError(f'Pinned skill changed: {name}')
    return lock


def validate_report(path):
    report = json.loads(path.read_text(encoding='utf-8'))
    if report.get('version') != 1:
        raise ValueError('Market report requires version=1')
    researched = timestamp(report['researched_at'])
    now = datetime.now(timezone.utc)
    if not now - timedelta(hours=48) <= researched <= now + timedelta(minutes=5):
        raise ValueError('Market report is stale or future-dated; research again')
    rows = report['videos']
    seen = set()
    channels = Counter()
    for row in rows:
        https(row['url'])
        parsed = urlparse(row['url'])
        if parsed.hostname not in ('www.youtube.com', 'youtube.com', 'youtu.be'):
            raise ValueError('Market video must use a public YouTube URL')
        if row['url'] in seen:
            raise ValueError('Duplicate video URL would distort the channel median')
        seen.add(row['url'])
        for field in ('channel', 'title'):
            if not isinstance(row[field], str) or not row[field].strip():
                raise ValueError(f'Video needs {field}')
        if type(row['views']) is not int or row['views'] < 0:
            raise ValueError('Observed views must be nonnegative integers, not invented defaults')
        if type(row['duration']) not in (int, float) or not math.isfinite(row['duration']) or row['duration'] <= 0:
            raise ValueError('Video duration must be a positive number')
        if row['language'] not in ('vi', 'en'):
            raise ValueError('Collect Vietnamese and English market examples')
        observed = timestamp(row['observed_at'])
        published = timestamp(row['published_at'])
        if not researched - timedelta(days=2) <= observed <= researched or published > observed:
            raise ValueError('Invalid publication/observation date')
        channels[row['channel']] += 1
    if len([c for c, n in channels.items() if n >= 4]) < 2:
        raise ValueError('Need at least two channels with four videos each for meaningful medians')
    if {r['language'] for r in rows} != {'vi', 'en'}:
        raise ValueError('Research must cover both Vietnamese and English')
    candidates = report['candidates']
    ids = [c['id'] for c in candidates]
    if len(ids) != len(set(ids)):
        raise ValueError('Candidate IDs must be unique')
    if sum(c['lane'] == 'book' for c in candidates) < 2 or sum(c['lane'] == 'trending' for c in candidates) < 3:
        raise ValueError('Compare at least two books and three trending candidates before task selection')
    for c in candidates:
        if c['lane'] not in ('book', 'trending') or not c['title'].strip() or not c['reason'].strip():
            raise ValueError('Candidate needs lane, title and selection reasoning')
        if c['lane'] == 'trending' and c.get('topic') not in ('behavioral-psychology', 'phenomena-explained'):
            raise ValueError('Trending candidate is outside the two owner-selected pillars')
        for lang in ('vi', 'en'):
            if not c['queries'].get(lang) or not all(isinstance(q, str) and q.strip() for q in c['queries'][lang]):
                raise ValueError('Candidate needs actual search queries in vi and en')
        if not c['source_urls'] or not c['video_urls'] or not set(c['video_urls']) <= seen:
            raise ValueError('Candidate needs fact sources and references to collected videos')
        for url in c['source_urls']:
            https(url)
        brief = c['resource_brief']
        if not brief['visual_ideas'] or not brief['assets'] or not brief['claims']:
            raise ValueError('Resource brief needs visual ideas, original/cleared assets and sourced claims')
        for claim in brief['claims']:
            if not claim['claim'].strip() or claim['source_url'] not in c['source_urls']:
                raise ValueError('Each factual claim must cite a candidate fact source')
        for asset in brief['assets']:
            if not asset['id'].strip() or not asset['description'].strip():
                raise ValueError('Asset brief needs id and description')
            if asset['provenance'] == 'licensed':
                https(asset['source_url'])
                if not asset.get('license', '').strip():
                    raise ValueError('Licensed asset requires an actual license')
            elif asset['provenance'] != 'original':
                raise ValueError('Asset must be original or licensed; never copy competitor footage')
    for lane in ('book', 'trending'):
        chosen = next((c for c in candidates if c['id'] == report['selected'][lane] and c['lane'] == lane), None)
        if chosen is None:
            raise ValueError('Selected subject must be one of the researched candidates in its lane')
        if lane == 'trending':
            referenced = [r for r in rows if r['url'] in chosen['video_urls']]
            recent = [r for r in referenced if researched - timedelta(days=30) <= timestamp(r['published_at']) <= researched]
            if len({r['channel'] for r in recent}) < 2:
                raise ValueError('Selected trend needs two recent videos across at least two channels')
    return report


def rank(report_path):
    lock = pinned_skills()
    report = validate_report(report_path)
    root = report_path.parent
    save(root / 'collected.json', report['videos'])
    result = subprocess.run([sys.executable, str(ROOT / '.claude/skills/yt-viral/swipe.py'),
                             str(root / 'collected.json'), '--min', '2.0', '--json'],
                            check=True, capture_output=True, text=True)
    ranking = json.loads(result.stdout)
    save(root / 'outliers.json', ranking)
    for lane in ('book', 'trending'):
        candidate = next(c for c in report['candidates'] if c['id'] == report['selected'][lane])
        save(root / 'tasks' / f'{lane}.json', candidate)
    save(root / 'verified.json', {'report_sha256': digest(report_path), 'skill_commit': lock['commit'],
                                  'outlier_count': len(ranking['outliers']),
                                  'limitations': 'Public sample median; not age-adjusted, not causal evidence or a guaranteed viral prediction.'})
    print(f'Research validated; {len(ranking["outliers"])} sampled outliers; two task briefs prepared')


def verify_plan(report_path, plan_path):
    pinned_skills()
    report = validate_report(report_path)
    receipt = json.loads((report_path.parent / 'verified.json').read_text())
    plan = json.loads(plan_path.read_text())
    if receipt['report_sha256'] != digest(report_path) or plan.get('research_sha256') != digest(report_path):
        raise ValueError('Plan must bind to the verified market report hash')
    for lane in ('book', 'trending'):
        if plan[lane]['id'] != report['selected'][lane]:
            raise ValueError('Plan subject must match the researched task brief')
    selected = next(c for c in report['candidates'] if c['id'] == report['selected']['trending'])
    if plan['trending']['topic'] != selected['topic']:
        raise ValueError('Plan pillar differs from research selection')
    print('Plan matches verified research and selected task briefs')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('rank', 'verify-plan', 'check-skills'))
    parser.add_argument('--report', type=Path, default=Path('outputs/daily/research/market.json'))
    parser.add_argument('--plan', type=Path, default=Path('outputs/daily/plan.json'))
    args = parser.parse_args()
    if args.command == 'check-skills':
        print(pinned_skills()['commit'])
    elif args.command == 'rank':
        rank(args.report)
    else:
        verify_plan(args.report, args.plan)


if __name__ == '__main__':
    main()
