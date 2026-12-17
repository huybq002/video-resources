#!/usr/bin/env python3
"""Step 1 of the trending job: find what is getting big views for each of the four video types.

    python3 scripts/trending/job/research.py [--out outputs/trending/DATE] [--offline]

Sources (no API key, only yt-dlp): the reference TikTok channel's recent videos and YouTube search
results for the type's keywords. Per candidate it records views, age when known, and an outlier ratio
against the median of its own batch, then ranks them. It makes no creative decision and writes no task:
plan.py turns the ranked candidates into one idea per type.

Writes OUT/research.json (all data) and OUT/research.md (digest). data/trending/latest.json keeps the last
good run so --offline (or a blocked network) still has something to plan from, marked stale.
"""
import argparse, datetime as dt, json, math, statistics, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def ytdlp(url, n):
    r = subprocess.run(['yt-dlp', '--flat-playlist', '--dump-single-json', '--playlist-end', str(n), '--no-warnings', url],
                       capture_output=True, text=True, timeout=150)
    if r.returncode != 0 or not r.stdout.strip():
        raise RuntimeError((r.stderr or 'no output').strip().splitlines()[-1][:200])
    return json.loads(r.stdout).get('entries') or []


def entry(e, source, now):
    ts = e.get('timestamp')
    age = round((now - ts) / 86400, 1) if ts else None
    url = e.get('webpage_url') or e.get('url') or ''
    return {'id': str(e.get('id')), 'title': (e.get('title') or e.get('description') or '').strip().replace('\n', ' ')[:140],
            'views': int(e.get('view_count') or 0), 'duration': e.get('duration'), 'age_days': age,
            'channel': e.get('channel') or e.get('uploader'), 'source': source, 'url': url}


STOP = set('the a an of to in on is are how what why do does and or for with vs your you me my it this that cho và của là có không khi thì một những các được'.split())


def relevant(c, kw):
    """a search result must share at least 2 content words with the keyword that found it (1 for 2-word keywords)"""
    words = {w for w in kw.lower().replace('%', ' ').split() if w not in STOP and len(w) > 1}
    title = c['title'].lower()
    hit = sum(w in title for w in words)
    return hit >= min(2, max(1, len(words) - 1))


def rank(cands):
    """score = log views x (1 + capped outlier ratio) x recency; ratio is views / median views of the same batch"""
    groups = {}
    for c in cands:
        groups.setdefault(c['source'], []).append(c['views'])
    med = {s: max(statistics.median(v), 1) for s, v in groups.items()}
    for c in cands:
        c['outlier'] = round(c['views'] / med[c['source']], 2)
        rec = 1.0 if c['age_days'] is None or c['age_days'] <= 30 else .85 if c['age_days'] <= 90 else .7
        c['score'] = round(math.log10(c['views'] + 10) * (1 + min(c['outlier'], 10) / 10) * rec, 3)
    return sorted(cands, key=lambda c: -c['score'])


def research(cfg, per=15):
    now, out, errors = time.time(), {}, []
    for tid, t in cfg['types'].items():
        cands = []
        for h in t['tiktok_refs']:
            try:
                cands += [entry(e, f'tiktok:@{h}', now) for e in ytdlp(f'https://www.tiktok.com/@{h}', 30)]
            except Exception as x:
                errors.append(f'{tid} tiktok @{h}: {x}')
        for kw in t['keywords']:
            try:
                found = [entry(e, f'youtube:{kw}', now) for e in ytdlp(f'ytsearch{per}:{kw}', per)]
                cands += [c for c in found if relevant(c, kw) and (c['duration'] or 0) <= 1200]
            except Exception as x:
                errors.append(f'{tid} youtube "{kw}": {x}')
        seen, uniq = set(), []
        for c in rank(cands):
            if c['id'] in seen or not c['title']:
                continue
            seen.add(c['id']); uniq.append(c)
        out[tid] = {'pack': t['pack'], 'language': t['language'], 'candidates': uniq[:12], 'sampled': len(cands)}
    return out, errors


def digest(date, data, errors, stale):
    L = [f'# Trending research {date}' + (' (STALE: reused from an earlier run)' if stale else ''), '']
    for tid, d in data.items():
        L += [f'## {tid} ({d["pack"]}, {d["language"]}) - {d["sampled"]} sampled', '']
        for i, c in enumerate(d['candidates'][:6], 1):
            age = f'{c["age_days"]}d' if c['age_days'] is not None else '?d'
            L.append(f'{i}. [{c["views"]:,} views, x{c["outlier"]} of batch median, {age}] {c["title"]} - {c["source"]} - {c["url"]}')
        L.append('')
    if errors:
        L += ['## Source errors', ''] + [f'- {e}' for e in errors]
    return '\n'.join(L) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path); ap.add_argument('--config', type=Path, default=ROOT / 'data' / 'trending-types.json')
    ap.add_argument('--offline', action='store_true')
    a = ap.parse_args()
    date = dt.date.today().isoformat()
    out = a.out or ROOT / 'outputs' / 'trending' / date
    out.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(a.config.read_text(encoding='utf-8'))
    cache = ROOT / 'data' / 'trending' / 'latest.json'
    stale, errors = False, []
    data = {}
    if not a.offline:
        data, errors = research(cfg)
    if not any(d['candidates'] for d in data.values()):
        if not cache.exists():
            sys.exit('research failed and there is no earlier run to reuse:\n' + '\n'.join(errors))
        data, stale = json.loads(cache.read_text(encoding='utf-8'))['types'], True
    else:
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps({'date': date, 'types': data}, ensure_ascii=False, indent=1), encoding='utf-8')
    (out / 'research.json').write_text(json.dumps({'date': date, 'stale': stale, 'errors': errors, 'types': data}, ensure_ascii=False, indent=1), encoding='utf-8')
    (out / 'research.md').write_text(digest(date, data, errors, stale), encoding='utf-8')
    print(json.dumps({'out': str(out), 'stale': stale, 'candidates': {k: len(v['candidates']) for k, v in data.items()}, 'errors': len(errors)}))


if __name__ == '__main__':
    main()
