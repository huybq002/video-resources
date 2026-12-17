"""Spec format for the trending job: one file per video type, written from a researched idea.

specs/trending/DATE/<type>.json
  {"type": "nolledge", "idea": {"title", "why", "evidence": [{"url", "views"}]},
   "language": "en" | "vi",
   timeline packs (diorama, nolledge):  "params": {pack spec: amounts, currency, text overrides}, "cues": [{"at": s, "text": "..."}]
   script packs  (bee, taichinh):       "script": {the pack's script.json: id, brand, beats[...]}}
`validate` returns a list of problems (empty = ready to render).
"""
import datetime as dt, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TIMELINE = {'diorama': 60.5, 'nolledge': 47.0}   # fixed picture length in seconds
SCRIPT_SCENES = {
    'bee': {'phone_tag', 'slots', 'equation', 'discount', 'scale', 'checklist', 'outro'},
    'taichinh': {'broll_number', 'broll_pho', 'broll_coins', 'donut', 'formula', 'debate', 'tips', 'outro'},
}
NEED = {'phone_tag': ['title', 'sub', 'price', 'stamp'], 'slots': ['title', 'sub', 'months'], 'equation': ['title', 'sub', 'left', 'right'],
        'discount': ['title', 'sub', 'badge', 'old', 'new'], 'scale': ['title', 'sub', 'left', 'right', 'stamp'], 'checklist': ['title', 'sub', 'items'],
        'outro': ['cta'], 'broll_number': ['kicker', 'big', 'banner', 'tag'], 'broll_pho': ['kicker', 'big', 'banner', 'tag'],
        'broll_coins': ['kicker', 'big', 'banner', 'tag'], 'donut': ['title', 'center', 'parts'], 'formula': ['title', 'before', 'after', 'formula', 'result'],
        'debate': ['title', 'left', 'right'], 'tips': ['title', 'items']}


def earlier_specs(tid, date, spec=None):
    """[(name, scenegen)] of the other scenegen specs of this type (what a new video must not be a reskin of)"""
    out = []
    for f in sorted((ROOT / 'specs' / 'trending').glob(f'*/{tid}.json')):
        try:
            o = json.loads(f.read_text(encoding='utf-8'))
        except Exception:
            continue
        if o.get('engine') == 'scenegen' and f.parent.name != date:
            out.append((f'{f.parent.name}/{tid}', o['scenegen']))
    return out


def validate(tid, tcfg, spec, date=None, cfg=None):
    pack, bad = tcfg['pack'], []
    if spec.get('type') != tid:
        bad.append(f'type must be {tid!r}')
    if spec.get('language') != tcfg['language']:
        bad.append(f'language must be {tcfg["language"]!r} for {tid}')
    idea = spec.get('idea') or {}
    if not idea.get('theme'):
        bad.append('idea.theme missing (a theme id from data/trending/themes.json, or a new short id)')
    if not idea.get('title') or not idea.get('evidence'):
        bad.append('idea needs a title and the researched evidence it came from')
    if spec.get('engine') == 'scenegen':
        sg = spec.get('scenegen') or {}
        if tcfg.get('palette') and sg.get('palette') not in [tcfg['palette']] + tcfg.get('legacy_palettes', []):
            bad.append(f'scenegen.palette must be {tcfg["palette"]!r} for {tid} (each video type has its own look)')
        if sg.get('lang') != tcfg['language']:
            bad.append(f'scenegen.lang must be {tcfg["language"]!r}')
        if tcfg['language'] == 'vi' and 'Bấm theo dõi để học thêm nhiều điều hay' not in (sg.get('beats') or [{}])[-1].get('say', ''):
            bad.append('Vietnamese videos end with: Bấm theo dõi để học thêm nhiều điều hay.')
        if date and date >= (cfg or {}).get('plan_required_from', '9999'):
            sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
            import director as plan
            bad += plan.problems(sg, earlier_specs(tid, date), tcfg['language'])
        return bad            # beats, captions, objects and pacing are checked by scenegen/qa.py (the CLI runs it)
    if pack in TIMELINE:
        cues = spec.get('cues') or []
        if len(cues) < 6:
            bad.append('timeline packs need at least 6 narration cues')
        last = -1
        for c in cues:
            if not c.get('text') or c.get('at', -1) <= last:
                bad.append(f'cue at {c.get("at")} is empty or out of order'); break
            last = c['at']
        if cues and cues[-1]['at'] > TIMELINE[pack] - 2:
            bad.append(f'last cue starts at {cues[-1]["at"]} s, the picture ends at {TIMELINE[pack]} s')
        if not isinstance(spec.get('params'), dict):
            bad.append('params object missing')
        if pack == 'nolledge':
            T = (spec.get('params') or {}).get('text', {})
            if 'intro' in T and len(T['intro']) != 5 or 'years' in T and len(T['years']) != 10 or 'outro' in T and len(T['outro']) != 7:
                bad.append('nolledge text needs intro=5, years=10, outro=7 entries')
        if pack == 'diorama':
            T = (spec.get('params') or {}).get('text', {})
            if 'car_values' in T and len(T['car_values']) != 8 or 'caps' in T and len(T['caps']) != 7:
                bad.append('diorama text needs car_values=8 and caps=7 entries')
    else:
        sc = spec.get('script') or {}
        beats = sc.get('beats') or []
        if not 5 <= len(beats) <= 9:
            bad.append('script needs 5-9 beats')
        for i, b in enumerate(beats):
            if b.get('scene') not in SCRIPT_SCENES[pack]:
                bad.append(f'beat {i}: scene {b.get("scene")!r} is not a {pack} scene'); continue
            for k in NEED[b['scene']] + ['narration']:
                if not b.get(k):
                    bad.append(f'beat {i} ({b["scene"]}) missing {k!r}')
        if beats and beats[-1].get('scene') != 'outro':
            bad.append('last beat must be the outro')
    return bad


def touch():
    """Record 'the task queue was updated now'; the render job starts delay_minutes after this."""
    p = ROOT / 'data' / 'trending' / 'last_update.json'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({'at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}))


def load_config():
    return json.loads((ROOT / 'data' / 'trending-types.json').read_text(encoding='utf-8'))


if __name__ == '__main__':
    import sys
    if len(sys.argv) >= 3 and sys.argv[1] == 'storyboard':
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import director as plan
        print(plan.storyboard(json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))['scenegen'])); sys.exit(0)
    if len(sys.argv) < 3 or sys.argv[1] != 'check':
        sys.exit('usage: specs.py check specs/trending/DATE/TYPE.json [gsap.min.js]   |   specs.py storyboard specs/trending/DATE/TYPE.json')
    f = Path(sys.argv[2]); spec = json.loads(f.read_text(encoding='utf-8'))
    tcfg = load_config()['types'].get(spec.get('type'))
    if not tcfg:
        sys.exit('unknown type')
    bad = validate(spec['type'], tcfg, spec, f.parent.name, load_config())
    import themes
    th = (spec.get('idea') or {}).get('theme')
    if th in themes.blocked(f.parent.name):
        bad.append(f'theme {th!r} was made on {themes.blocked(f.parent.name)[th]}; pick a different one')
    if not bad and spec.get('engine') == 'scenegen':
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import qa, tempfile
        gs = Path(sys.argv[3]) if len(sys.argv) > 3 else None
        if gs is None:
            sys.path.insert(0, str(Path(__file__).parent)); import render; gs = render.fetch_gsap(Path(tempfile.mkdtemp()))
        rep = qa.run(spec['scenegen'], gs, Path(tempfile.mkdtemp()))
        bad += rep['problems']
    task = ROOT / 'tasks' / 'trending' / f'{f.parent.name}-{spec["type"]}.md'
    if not bad and task.exists():
        task.write_text(task.read_text(encoding='utf-8').replace('status: needs-spec', 'status: ready', 1), encoding='utf-8')
        touch()
        import themes
        themes.record(spec['idea']['theme'], f.parent.name, spec['type'])
    print('\n'.join(bad) if bad else 'ok: ready to render')
    sys.exit(1 if bad else 0)
