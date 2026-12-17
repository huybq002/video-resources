"""Publish review: automatic part of the owner's publish criteria (see AGENTS.md "Publish criteria").

    python3 scripts/trending/scenegen/review.py SPEC.json [VIDEO.mp4]

Prints a checklist. FAIL = must fix before the owner sees the video; MANUAL = look at the frames
and tick it by hand.  Exit code 1 when any automatic check fails.
"""
import json, re, subprocess, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import director

DISCLAIM = re.compile(r'financial advice|lời khuyên tài chính|not a promise|không phải lời khuyên', re.I)
ASSUME = re.compile(r'assum|guess|example|for example|giả định|ví dụ|ước đoán|minh hoạ', re.I)
CTA_VI = 'Bấm theo dõi để học thêm nhiều điều hay.'
HOOK = re.compile(r'\d|\?|how|why|what|stop|never|nobody|same|vì sao|tại sao|bao nhiêu|đừng|một sự thật', re.I)


def texts(beat):
    out = [beat.get('say', ''), beat.get('caption', ''), beat.get('sub', '')]
    for it in beat.get('items', []):
        out += [str(it.get(k, '')) for k in ('text', 'name', 'sub', 'left', 'right', 'fmt')]
        out += [str(x) for x in it.get('items', []) if isinstance(x, str)]
    return ' '.join(out)


# objects that only make sense in some places: kind -> allowed sets (beats without `set` use the palette's own background)
PLACE = {'cart': {'supermarket', 'street'}, 'bank': {'bank'}, 'car': {'street'}, 'house': {'street', 'living', 'apartment'}}


def place_problems(beats):
    bad = []
    for i, b in enumerate(beats):
        st = b.get('set')
        if not st:
            continue
        for it in b.get('items', []):
            ok = PLACE.get(it.get('kind'))
            if ok and st not in ok:
                bad.append(f"beat {i}: a {it['kind']} in the '{st}' set (expected {'/'.join(sorted(ok))})")
    return bad


def facts_problems(d):
    """Kurzgesagt-style verification gate: every number the video states is a `facts` entry {claim, expr, value, tol} whose expression is recomputed here"""
    import math
    facts = d.get('facts') or []
    if len(facts) < 3:
        return [f"needs at least 3 `facts` entries, has {len(facts)}"]
    bad = []
    env = {'__builtins__': {}, 'sum': sum, 'range': range, 'abs': abs, 'round': round, 'min': min, 'max': max, 'math': math}
    for f in facts:
        try:
            got = eval(f['expr'], env)
        except Exception as e:
            bad.append(f"{f.get('claim')}: {e}"); continue
        want, tol = f['value'], f.get('tol', .005)
        if abs(got - want) > abs(want) * tol:
            bad.append(f"{f.get('claim')}: expr gives {got:.4g}, video says {want}")
    return bad


def probe(video):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate',
                        '-show_entries', 'format=duration', '-of', 'json', video], capture_output=True, text=True)
    j = json.loads(r.stdout)
    s, d = j['streams'][0], float(j['format']['duration'])
    n, m = s['r_frame_rate'].split('/')
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', video, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
    lufs = re.findall(r'I:\s+(-?\d+\.?\d*) LUFS', e.stderr)
    return s['width'], s['height'], float(n) / float(m), d, float(lufs[-1]) if lufs else None


def review(d, video=None, others=()):
    sg, lang = d['scenegen'], d.get('language', 'en')
    beats, rows = sg['beats'], []
    silent = bool(sg.get('silent'))

    def add(code, ok, what, detail='', manual=False):
        rows.append((code, 'MANUAL' if manual else ('PASS' if ok else 'FAIL'), what, detail))

    probs = director.problems(sg, list(others), lang)
    add('S1', not probs, 'plan + illustrated nouns + not a reskin', '; '.join(probs)[:200])
    pp = place_problems(beats)
    if silent:      # moneyinmono (dio): each topic needs its own place, never the same toy room twice
        bd = sg.get('backdrop')
        same = [str(n) for n, o in others if o.get('backdrop') == bd and o.get('palette') == sg.get('palette')]
        add('S10', bool(bd) and not same, 'diorama has its own topic place (backdrop) different from earlier diorama videos', f"backdrop={bd}" + (f"; same as {same[0]}" if same else ''))
    if silent:
        lay = sg.get('layout')
        samel = [str(n) for n, o in others if o.get('layout') == lay and o.get('palette') == sg.get('palette')]
        add('S11', bool(lay) and not samel, 'diorama arrangement (layout: split, lanes, solo...) differs from earlier diorama videos', f"layout={lay}" + (f"; same as {samel[0]}" if samel else ''))
    fp = facts_problems(d)
    add('S12', not fp, 'every stated number is recomputed from a `facts` formula (fact-check gate)', '; '.join(fp)[:200])
    add('S9', not pp, 'objects stand where they belong (shopping cart in a supermarket or street, bank in a bank, car on a street)', '; '.join(pp)[:200])
    first = texts(beats[0])
    add('S2', bool(HOOK.search(first)), 'hook in the first beat (number, question or contrast)', first[:90])
    alltxt = ' '.join(texts(b) for b in beats) + ' ' + sg.get('note', '')
    last3 = ' '.join(texts(b) for b in beats[-3:])
    add('S3', bool(DISCLAIM.search(last3)), 'disclaimer said or shown inside the last 3 beats (the footer alone is hidden by the app UI)')
    add('S4', bool(ASSUME.search(alltxt)), 'assumptions / "example" stated in the video')
    if lang == 'vi':
        add('S5', beats[-1].get('say', '').strip() == CTA_VI, 'Vietnamese video ends with the fixed follow line')
    else:
        add('S5', bool(re.search(r'\?|follow|subscribe', texts(beats[-1]), re.I)), 'ends with a question or follow prompt')
    pub = d.get('publish') or {}
    t, desc, tags = pub.get('title', ''), pub.get('description', ''), pub.get('hashtags', [])
    add('S6', 0 < len(t) <= 70 and len(desc) >= 200 and len(tags) >= 3 and bool(DISCLAIM.search(desc)),
        'publish package: title <= 70 chars, description >= 200 chars with the disclaimer, >= 3 hashtags', f'title={len(t)} desc={len(desc)} tags={len(tags)}')
    small = [(i, it.get('id')) for i, b in enumerate(beats) for it in b.get('items', []) if it.get('kind') in ('text', 'counter', 'tag', 'pill') and it.get('size', 36) < 30]
    add('S7', not small, 'on-screen text size >= 30 (readable on a phone)', str(small[:4]))
    figs = {i for i, b in enumerate(beats) for it in b.get('items', []) if it.get('kind') == 'figure'}
    add('S8', len(beats) >= 8, 'at least 8 beats (picture changes every 1-3 s)', str(len(beats)))
    if video:
        w, h, fps, dur, lufs = probe(video)
        add('V1', (w, h) == (1080, 1920) and 29 <= fps <= 31, '1080x1920 at 30 fps', f'{w}x{h} {fps:.0f}fps')
        add('V2', 20 <= dur <= 58, 'length 20-58 s (Shorts/TikTok limit 60 s)', f'{dur:.1f}s')
        add('V3', lufs is not None and -16 <= lufs <= -12, 'loudness -16..-12 LUFS', f'{lufs} LUFS')
    for code, what in (
        ('M1', 'first frame (t=0) already shows the hook, no empty or loading frame'),
        ('M2', 'nothing overlaps, nothing cut off, key text inside the safe zone (5% sides, 6%-80% height)'),
        ('M3', 'every number on screen ends on the exact value in the narration (check the frame at the end of the beat)'),
        ('M4', 'each spoken noun is a visible object; the picture explains the idea without the audio'),
        ('M5', 'objects big enough: main prop >= 20% of the stage width, no tiny jar/phone in an empty room'),
        ('M6', 'numbers re-computed by the model script, rounding stated, no real brands/people/news'),
        ('M8', 'LOGIC REVIEW: for every beat ask "would this happen here?" (setting, props, who is present, scale, time); fix before sending'),
        ('M7', 'listen once: voice not clipped or robotic, music does not cover the voice (the agent cannot hear: owner checks)')):
        add(code, True, what, manual=True)
    return rows


if __name__ == '__main__':
    d = json.load(open(sys.argv[1]))
    video = sys.argv[2] if len(sys.argv) > 2 else None
    others = []
    for p in sorted(pathlib.Path('specs/trending').glob('*/%s.json' % d['type'])):
        if str(p) != sys.argv[1] and p.parent.name < pathlib.Path(sys.argv[1]).parent.name:
            o = json.load(open(p))
            if 'scenegen' in o:
                others.append((str(p), o['scenegen']))
    rows = review(d, video, others)
    for code, st, what, detail in rows:
        print(f'{st:6} {code}  {what}' + (f'  [{detail}]' if detail and st != 'PASS' else ''))
    bad = [r for r in rows if r[1] == 'FAIL']
    print(f'\n{len(bad)} automatic FAIL, {sum(r[1] == "MANUAL" for r in rows)} manual checks')
    sys.exit(1 if bad else 0)
