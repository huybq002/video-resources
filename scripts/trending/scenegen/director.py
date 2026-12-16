"""Director's plan for a generated video: the analysis and storyboard written BEFORE any scene is built, and the checks that keep the
built scenes faithful to it. Mandatory for all four video types (see data/trending-types.json `plan_required_from`).

spec["scenegen"]["plan"] = {
  "analysis": {"insight":  what is the one thing this idea teaches, and the fact/number behind it,
               "audience": who is watching and what they will do differently,
               "metaphor": the visual idea that carries it (a scale, two roads, a leaking bucket, a race...),
               "twist":    what the viewer does not expect (the hook),
               "difference": how this video looks and plays DIFFERENT from earlier ones (not a reskin)},
  "cast":   [{"name": "Lan", "role": "who she is and what she wants", "ids": ["f0", "f5"]}],        # every figure id appears in one entry
  "props":  [{"id": "cd", "kind": "card", "purpose": "what it shows"}],                                  # each must exist in the beats, same kind
  "scenes": [{"title": "The trap", "beats": [0, 1, 2], "goal": "...", "visual": "...", "motion": "..."}] # beats in order, none missing
}
Checks (problems(spec, others)): every field present and substantive, the storyboard covers every beat exactly once, every prop and figure of
the plan is really drawn, every concrete noun the narration says has a drawn object, and the picture is not a reskin of another spec
(composition signature vs `others`, a list of (name, spec) from earlier videos of the same type).
"""
import math
import re
from collections import Counter

FIELDS = ('insight', 'audience', 'metaphor', 'twist', 'difference')

# noun spoken in `say` -> item kinds that show it. English and Vietnamese.
NOUNS = {
    'en': {'coffee': {'coffee', 'cup'}, 'latte': {'coffee', 'cup'}, 'phone': {'phone', 'shapes'}, 'car': {'car', 'shapes'}, 'house': {'house', 'shapes'},
           'suitcase': {'suitcase'}, 'piggy': {'piggy'}, 'gift': {'gift'}, 'wallet': {'wallet'}, 'bank': {'bank'}, 'cart': {'cart'},
           'bag': {'bag'}, 'clock': {'clock'}, 'calendar': {'calendar'}, 'receipt': {'receipt'}},
    'vi': {'thẻ': {'card', 'cash', 'shapes'}, 'cà phê': {'coffee', 'cup', 'shapes'}, 'điện thoại': {'phone', 'shapes'}, 'xe': {'car', 'shapes'},
           'nhà': {'house', 'shapes'}, 'heo đất': {'piggy', 'shapes'}, 'ví tiền': {'wallet', 'shapes'}, 'chiếc ví': {'wallet', 'shapes'}, 'túi': {'bag', 'shapes'}, 'quà': {'gift', 'shapes'},
           'đồng hồ': {'clock', 'shapes'}, 'sao kê': {'receipt', 'shapes'}, 'hóa đơn': {'receipt', 'shapes'}, 'ngân hàng': {'bank', 'shapes'}},
}


def noun_problems(beats, lang):
    bad = []
    table = NOUNS.get(lang, NOUNS['en'])
    always = {it.get('kind') for b in beats for it in b.get('items', []) if it.get('life') == 'all'}
    for i, b in enumerate(beats):
        say = ' ' + re.sub(r'[^\w\s]', ' ', b.get('say', '').lower()) + ' '
        here = {it.get('kind') for it in b.get('items', [])} | always
        for w, kinds in table.items():
            if f' {w} ' in say and not kinds & here:
                bad.append(f'beat {i}: the narration says "{w}" but no {"/".join(sorted(kinds - {"shapes"}))} (or a custom `shapes` prop) is drawn in that beat')
    return bad


GENERIC = {'text', 'counter', 'tag', 'pill', 'box', 'figure'}


def signature(spec):
    """how the picture is put together: kinds used, figure poses, sets, anim verbs (a reskin keeps these and only changes the text)"""
    c = Counter()
    for b in spec.get('beats', []):
        if b.get('set'):
            c['set:' + b['set']] += 1
        for it in b.get('items', []):
            if it.get('kind') not in GENERIC:      # labels, counters and the figure appear in every video; the drawn props carry the idea
                c['kind:' + it.get('kind', '?')] += 3      # drawn props weigh more than the 11 shared animation verbs
            for a in it.get('anim', []):
                c['do:' + a.get('do', '?')] += 1
        for a in b.get('anims', []):
            c['do:' + a.get('do', '?')] += 1
            if a.get('do') == 'pose':
                c['pose:' + str(a.get('to'))] += 1
    return c


def similarity(a, b):
    ks = set(a) | set(b)
    num = sum(a[k] * b[k] for k in ks)
    den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return num / den if den else 0.0


def problems(spec, others=(), lang='en'):
    bad, beats = [], spec.get('beats') or []
    plan = spec.get('plan')
    if not isinstance(plan, dict):
        return ['plan missing: analyse the idea and write scenegen.plan (analysis, cast, props, scenes) BEFORE the beats; see .github/prompts/trending-specs.md']
    an = plan.get('analysis') or {}
    for k in FIELDS:
        if len(str(an.get(k, '')).strip()) < 25:
            bad.append(f'plan.analysis.{k} missing or too short (write a real sentence, >= 25 characters)')
    ids = {}
    for i, b in enumerate(beats):
        for it in b.get('items', []):
            if it.get('id'):
                ids[it['id']] = it.get('kind')
    # cast
    figs = {i for i, k in ids.items() if k == 'figure'}
    cast = plan.get('cast') or []
    named = set()
    for c in cast:
        if not c.get('name') or len(str(c.get('role', ''))) < 10:
            bad.append(f'plan.cast entry {c.get("name")!r} needs a name and a role (>= 10 characters)')
        for i in c.get('ids', []):
            named.add(i)
            if ids.get(i) != 'figure':
                bad.append(f'plan.cast {c.get("name")}: figure id {i!r} is not drawn in the beats')
    if figs - named:
        bad.append(f'figures {sorted(figs - named)} are drawn but belong to nobody in plan.cast')
    # props
    for p in plan.get('props') or []:
        if p.get('id') not in ids:
            bad.append(f'plan.props {p.get("id")!r} is never drawn in the beats')
        elif p.get('kind') != ids[p['id']]:
            bad.append(f'plan.props {p["id"]!r} says kind {p.get("kind")!r} but the beats draw {ids[p["id"]]!r}')
        if len(str(p.get('purpose', ''))) < 8:
            bad.append(f'plan.props {p.get("id")!r} needs a purpose (what does it show or do?)')
    if not plan.get('props'):
        bad.append('plan.props empty: list the objects of the video and why each is there')
    # storyboard
    scenes = plan.get('scenes') or []
    if not 3 <= len(scenes) <= 8:
        bad.append(f'plan.scenes has {len(scenes)} scenes; a storyboard has 3-8 chapters')
    seen, order = [], []
    for s in scenes:
        for k in ('title', 'goal', 'visual', 'motion'):
            if len(str(s.get(k, '')).strip()) < 8:
                bad.append(f'plan.scenes {s.get("title")!r}: {k} missing or too short')
        seen += s.get('beats', [])
    if seen != list(range(len(beats))):
        bad.append(f'plan.scenes must list every beat 0..{len(beats) - 1} once, in order (got {seen})')
    visuals = [str(s.get('visual', '')).strip().lower() for s in scenes]
    if len(set(visuals)) != len(visuals):
        bad.append('plan.scenes: two scenes have the same `visual`; each scene must look different')
    # narration -> objects
    bad += noun_problems(beats, lang)
    # not a reskin
    mine = signature(spec)
    for name, o in others:
        if o is spec or o.get('beats') == beats:
            continue
        sim = similarity(mine, signature(o))
        if sim > .93:
            bad.append(f'the picture is {sim:.0%} the same composition as {name} (same objects, same animation verbs, same sets): rebuild the scenes around THIS idea, not a reskin')
        if str(((o.get('plan') or {}).get('analysis') or {}).get('metaphor', '')).strip().lower() == str(an.get('metaphor', '')).strip().lower() and an.get('metaphor'):
            bad.append(f'plan.analysis.metaphor is identical to the one in {name}; choose a different visual idea')
    return bad


def storyboard(spec):
    """printable storyboard: one block per scene with its beats' narration and objects"""
    plan, beats, out = spec.get('plan') or {}, spec.get('beats') or [], []
    an = plan.get('analysis') or {}
    out.append(f'INSIGHT   {an.get("insight", "")}\nMETAPHOR  {an.get("metaphor", "")}\nTWIST     {an.get("twist", "")}\nDIFFERENT {an.get("difference", "")}')
    for c in plan.get('cast') or []:
        out.append(f'CAST      {c.get("name")}: {c.get("role")}  {c.get("ids")}')
    for n, s in enumerate(plan.get('scenes') or [], 1):
        out.append(f'\nSCENE {n}  {s.get("title")}  -  {s.get("goal")}\n  look: {s.get("visual")}\n  motion: {s.get("motion")}')
        for i in s.get('beats', []):
            if i < len(beats):
                kinds = ', '.join(sorted({it.get('kind', '?') for it in beats[i].get('items', [])}))
                out.append(f'    beat {i}: "{beats[i].get("say", "")}"  [{kinds}]')
    return '\n'.join(out)
