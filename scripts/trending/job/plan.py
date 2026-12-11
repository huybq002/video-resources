#!/usr/bin/env python3
"""Step 2: pick ONE idea per video type from the research and put it on the task queue.

    python3 scripts/trending/job/plan.py --research outputs/trending/DATE/research.json [--date DATE]

For each of the four types it takes the best-ranked candidate that has not been used before
(data/trending/history.json), writes tasks/trending/DATE-<type>.md with the idea and its evidence, and
leaves `status: needs-spec`. Claude (the spec step in .github/workflows/trending-research.yml) then writes
specs/trending/DATE/<type>.json from each task, and `specs.py validate` flips it to `status: ready`.
The render job starts 10 minutes after the last task file changes (see trending-render.yml).
"""
import argparse, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import themes

ROOT = Path(__file__).resolve().parents[3]
BAD = re.compile(r'\b(shark|ceo|cổ phiếu|nvidia|bitcoin|crypto|lừa đảo|tòa|án|bị bắt)\b', re.I)   # real people/cases/markets: not for an explainer


def pick(cands, used, cooling=None, taken=None):
    """best candidate by how far it beat its own batch (outlier), not by raw size: raw views always crown the same giant topics.
    Skips used videos, real cases, themes still cooling down and themes another type took in this run."""
    cooling, taken = cooling or {}, taken if taken is not None else set()
    pool = sorted((c for c in cands if c['views'] >= 30000) or cands, key=lambda c: -(c.get('outlier', 1) * (1 + c['views'] / 1e6)))
    for c in pool:
        th = themes.classify(c['title'])
        if c['id'] in used or BAD.search(c['title']) or (th and (th in cooling or th in taken)):
            continue
        c['theme'] = th
        return c
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--research', type=Path, required=True); ap.add_argument('--date', default=dt.date.today().isoformat())
    a = ap.parse_args()
    res = json.loads(a.research.read_text(encoding='utf-8'))
    cfg = json.loads((ROOT / 'data' / 'trending-types.json').read_text(encoding='utf-8'))
    hp = ROOT / 'data' / 'trending' / 'history.json'
    hist = json.loads(hp.read_text()) if hp.exists() else {'used': []}
    used = set(hist['used'])
    (ROOT / 'tasks' / 'trending').mkdir(parents=True, exist_ok=True)
    made = {}
    cooling, taken = themes.blocked(a.date), set()
    for i, (tid, t) in enumerate(cfg['types'].items(), 1):
        c = pick(res['types'][tid]['candidates'], used, cooling, taken)
        if not c:
            made[tid] = None; continue
        used.add(c['id'])
        if c['theme']:
            taken.add(c['theme'])
        top = [x for x in res['types'][tid]['candidates'][:4]]
        ev = '\n'.join(f'  - {x["views"]:,} views (x{x["outlier"]} of batch median): {x["title"]} - {x["url"]}' for x in top)
        path = ROOT / 'tasks' / 'trending' / f'{a.date}-{tid}.md'
        path.write_text(f"""---
type: trending-video
trending_type: {tid}
pack: {t['pack']}
language: {t['language']}
date: {a.date}
theme: {c['theme'] or 'new'}
status: needs-spec
spec: specs/trending/{a.date}/{tid}.json
formats: [9x16, 16x9]
---
# {tid}: {c['title']}

Style: {t['style']}

## Researched idea
Best-ranked source ({c['views']:,} views, {c['source']}): **{c['title']}** - {c['url']}
Other strong sources in the same batch:
{ev}

## What to write
Themes made in the last {themes.load()['cooldown_days']} days (do NOT repeat, in any form): {', '.join(sorted(cooling | {k: 1 for k in taken})) or 'none'}.
Pick a fresh angle and a fresh visual metaphor, not a reskin of an earlier video. Put `idea.theme` in the spec (this task's theme: {c['theme'] or 'new'}).
An ORIGINAL {t['language'].upper()} video on the theme above (never copy the source's script or footage; no real person, company or case; invented round numbers,
labelled as examples; education, not advice). Write `specs/trending/{a.date}/{tid}.json` in the format of `scripts/trending/job/specs.py`,
then run `python3 scripts/trending/job/specs.py check specs/trending/{a.date}/{tid}.json`.
""", encoding='utf-8')
        made[tid] = {'task': str(path.relative_to(ROOT)), 'idea': c['title'], 'views': c['views']}
    hp.parent.mkdir(parents=True, exist_ok=True)
    hp.write_text(json.dumps({'used': sorted(used)}, indent=1))
    sys.path.insert(0, str(Path(__file__).parent)); import specs; specs.touch()
    print(json.dumps(made, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
