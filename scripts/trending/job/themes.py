"""Topic memory for the trending job: no theme is made again inside `cooldown_days`, whichever video type asks.

classify(title) -> theme id or None (unknown titles are new by definition)
blocked(date)   -> {theme: last_date} still cooling down
record(theme, date, type)
"""
import datetime as dt, json
from pathlib import Path

F = Path(__file__).resolve().parents[3] / 'data' / 'trending' / 'themes.json'


def load():
    return json.loads(F.read_text(encoding='utf-8'))


def classify(title, cfg=None):
    t = title.lower()
    cfg = cfg or load()
    best, n = None, 0
    for theme, kws in cfg['themes'].items():
        k = sum(1 for w in kws if w in t)
        if k > n:
            best, n = theme, k
    return best


def blocked(date, cfg=None):
    cfg = cfg or load()
    day = dt.date.fromisoformat(date)
    out = {}
    for h in cfg['history']:
        age = (day - dt.date.fromisoformat(h['date'])).days
        if 0 < age < cfg['cooldown_days'] or (age == 0 and h.get('locked')):
            out[h['theme']] = h['date']
    return out


def record(theme, date, typ):
    cfg = load()
    cfg['history'] = [h for h in cfg['history'] if not (h['date'] == date and h['type'] == typ)]
    cfg['history'].append({'theme': theme, 'date': date, 'type': typ})
    F.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding='utf-8')
