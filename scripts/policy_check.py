#!/usr/bin/env python3
"""Guardrail between the idea and the render: refuse anything the platforms would act on.

    python scripts/policy_check.py task  tasks/pending/007-x.md
    python scripts/policy_check.py spec  specs/007-x.json
    python scripts/policy_check.py publish outputs/007-x/publish/publish.json

Nobody reads these videos before they go out, so the rules in data/platform-policy.md have to be
machine-checked. This looks for the four things that actually get a channel struck or sued:

  1. a claim that an invented story is true ("based on a true story", "vụ án có thật")
  2. a real, recognizable person, company, police force or case named in the script
  3. graphic injury or death detail
  4. advice where the channel promised a story (buy this, guaranteed returns, diagnose, cure)

plus the AI disclosure that both YouTube and TikTok expect on synthetic voice-overs, and (spec mode) the
"generic, repetitive or template-based" test of YouTube's inauthentic-content policy (updated 16 July 2026):
a new spec is compared with the last specs in its folder and fails when it is the same film with new nouns.

Exit 1 and one line per problem. It cannot read intent, so it is a floor, not a guarantee:
a passing check still means the story must be invented, as channel.json requires.
"""
import argparse
import json
import pathlib
import re
import sys

TRUTH_CLAIM = re.compile(
    r"\b(based on (a )?(true|real)|true story|real case|really happened|actual case|"
    r"this happened|real[- ]life case|documented case)\b|"
    r"(chuyện|câu chuyện|vụ án|sự việc)\s+(có thật|thật)|dựa trên (sự thật|chuyện có thật)", re.I)

GRAPHIC = re.compile(
    r"\b(dismember\w*|decapitat\w*|mutilat\w*|disembowel\w*|blood[- ]?soaked|gush\w* blood|"
    r"strangl\w+ (her|him|them) (slowly|to death)|torture[ds]?\b|slit (his|her|their) throat|"
    r"bled out|corpse was (found )?(rotting|decomposing))\b|"
    r"(phân xác|chặt xác|moi ruột|cắt cổ|tra tấn)", re.I)

ADVICE = re.compile(
    r"\b(you should (buy|sell|invest)|invest in [A-Z]|guaranteed (returns?|profit)|"
    r"risk[- ]free (return|profit)|will (double|triple) your money|financial advice|"
    r"you (have|need) (a|an) (anxiety|depression|adhd|bipolar)\b|cures? (your )?(anxiety|depression)|"
    r"stop taking (your )?(medication|meds))\b|"
    r"(nên mua|nên đầu tư|lợi nhuận (đảm bảo|cam kết)|chắc chắn (lãi|sinh lời)|tự chữa)", re.I)

# Real-world entities that must never appear in an invented story.
REAL_ENTITY = re.compile(
    r"\b(FBI|CIA|NYPD|Scotland Yard|Interpol|Europol|MI5|MI6|KGB|Mossad|"
    r"Apple|Google|Amazon|Microsoft|Meta|Facebook|Tesla|Netflix|Nvidia|OpenAI|Bitcoin|Ethereum|"
    r"Enron|Theranos|FTX|Lehman Brothers|Wirecard|Madoff|Ponzi scheme of|"
    r"Harvard|Stanford|Oxford|Cambridge University|NASA|WHO|CDC)\b")

# Another franchise's name, characters or catch-phrases (owner asked for Conan-STYLE mysteries, 2026-11-15): the genre is free,
# a specific story is not. Nothing here may carry these words: story, title, description, tags, thumbnail text.
FRANCHISE = re.compile(
    r"\b(detective conan|case closed|meitantei|conan edogawa|edogawa|shinichi|kudo shinichi|ran mouri|kogoro|mouri|"
    r"haibara|ai haibara|professor agasa|black organi[sz]ation|sherlock holmes|hercule poirot|"
    r"the truth is always one|there is only one truth)\b", re.I)

PLACEHOLDER = re.compile(r"\b(TODO|TBD|xxx|lorem ipsum|<[a-z_]+>)\b", re.I)

# Institutions a channel may NAME WHEN CITING A SOURCE (explainer channels: "a study at Harvard found ...").
# Off by default: the list comes from channel.json `policy.cite_institutions`, so a fiction channel keeps the strict rule.
# Only entries that are also in REAL_ENTITY matter; a company, scandal, law-enforcement body or coin can never be
# allowed this way, and a listed name outside a citation phrase is still a problem.
CITE_ORGS = set()
_ATTR_BEFORE = re.compile(
    r"(according to|a (?:\w+ )?(?:study|survey|paper|report|analysis)\s+(?:by|from|at|of)|"
    r"(?:researchers|scientists|economists|psychologists|authors)\s+(?:at|from)|"
    r"(?:research|data|figures|statistics|numbers|findings|guidance)\s+(?:by|from|at|of)|"
    r"published by|sources?:|cited by|"
    r"theo|nghiên cứu (?:của|tại|từ)|số liệu (?:của|từ)|báo cáo (?:của|từ)|(?:các )?nhà (?:nghiên cứu|khoa học|kinh tế) (?:ở|tại|của))"
    r"\s+(?:the |a |an )?$", re.I)
_ATTR_AFTER = re.compile(
    r"^\s+(?:university\s+)?(?:study|studies|researchers?|team|paper|report|survey|data|economists|psychologists|scientists|"
    r"guidance|nghiên cứu|các nhà|báo cáo)\b", re.I)


def cited_as_source(text, m):
    """True when the matched institution is only being credited as a source (and the channel allows that name)."""
    if m.group(0) not in CITE_ORGS:
        return False
    before = text[max(0, m.start() - 60):m.start()]
    return bool(_ATTR_BEFORE.search(before) or _ATTR_AFTER.search(text[m.end():m.end() + 40]))


problems, notes = [], []


def scan(text, where, news=False):
    """news=True (lane news, data/news-lane.md): real organisations may be named as sources state them, so REAL_ENTITY is not applied;
    every other rule still is. A name in CITE_ORGS is also allowed when cited as a source (see cited_as_source)."""
    for rx, msg in (
        (TRUTH_CLAIM, "claims the story is true. Crime stories here are FICTION: remove the claim "
                      "(channel.json mystery.hard_rules, data/platform-policy.md)"),
        (GRAPHIC, "graphic injury or death detail: cut it. It costs the ads and can cost the channel"),
        (ADVICE, "gives advice (money, medical or legal) where the channel promised a story"),
        (REAL_ENTITY, "names a real organisation, company or case. Invent one instead"),
        (FRANCHISE, "uses another franchise's name, character or catch-phrase. Take the genre's structure, never a story: invent the name"),
        (PLACEHOLDER, "left a placeholder in text that ships"),
    ):
        for m in ([] if (news and rx is REAL_ENTITY) else rx.finditer(text)):
            if rx is REAL_ENTITY and cited_as_source(text, m):
                continue
            frag = text[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")
            problems.append(f"{where}: {msg} -> ...{frag.strip()}...")


def _words(t):
    t = re.sub(r"\d+", "#", str(t or "").lower())
    return [w for w in re.findall(r"[a-z#']+|[^\W\d_]+", t) if len(w) > 2]


def _sim(a, b):
    a, b = set(_words(a)), set(_words(b))
    return len(a & b) / max(1, len(a | b))


def _first_line(spec):
    for sc in spec.get("scenes", []):
        for item in sc.get("shots", []):
            seq = item.get("sequence") or {}
            for c in list(seq.get("cues", [])) + list(seq.get("lines", [])) + list(item.get("cues") or []):
                t = c if isinstance(c, str) else str(c.get("t", ""))
                if t.strip():
                    return t
        for c in sc.get("lines", []):                 # stories/<id>.json (2026-11-15)
            if str(c.get("t", "")).strip():
                return str(c["t"])
    return ""


def sameness(spec, path, keep=8):
    """YouTube 2026-07-16: 'generic, repetitive or template-based' videos lose monetization, AI or not. One automated
    film a night is only safe while each is a different film: different opening, different want, different shape."""
    folder = path.parent
    prev = sorted((q for q in folder.glob("*.json") if q.resolve() != path.resolve()), key=lambda q: q.stat().st_mtime)[-keep:]
    olds = []
    for q in prev:
        try:
            olds.append((q.name, json.load(open(q, encoding="utf-8"))))
        except (OSError, ValueError):
            continue
    if not olds:
        return
    first, want = _first_line(spec), (spec.get("spine") or {}).get("want", "")
    shape = (spec.get("format"), len(spec.get("scenes", [])), tuple(sc.get("target_s") for sc in spec.get("scenes", [])))
    for name, o in olds:
        if first and _sim(first, _first_line(o)) >= 0.5:
            problems.append(f"{path.name}: opening line is almost the one of {name} ({_first_line(o)[:60]!r}): "
                            f"a repeated template is 'inauthentic content'. Open on a different image")
        ow = (o.get("spine") or {}).get("want", "")
        if want and ow and _sim(want, ow) >= 0.6:
            problems.append(f"{path.name}: spine.want repeats {name} ({ow[:60]!r}): tell a different story")
        if _sim(spec.get("title", ""), o.get("title", "")) >= 0.6:
            problems.append(f"{path.name}: title is a copy of {name}'s title pattern ({o.get('title', '')[:60]!r})")
    same_shape = [n for n, o in olds[-5:] if (o.get("format"), len(o.get("scenes", [])),
                                               tuple(sc.get("target_s") for sc in o.get("scenes", []))) == shape]
    if len(same_shape) >= 2:
        problems.append(f"{path.name}: same format, scene count and scene lengths as {', '.join(same_shape)}: "
                        f"change the shape (format, number of scenes, where the turn lands)")
    fmts = [o.get("format") for _, o in olds[-3:]]
    if spec.get("format") and len(fmts) == 3 and all(f == spec.get("format") for f in fmts):
        problems.append(f"{path.name}: fourth '{spec.get('format')}' film in a row: rotate formats "
                        f"(story-formats.md) so the channel is not one template")


def spec_text(spec):
    out = [str(spec.get("idea", "")), str(spec.get("title", ""))]
    for sc in spec.get("scenes", []):
        out += [str(sc.get("title", "")), str(sc.get("goal", "")), str(sc.get("place", ""))]
        out += [str(c.get("t", "")) for c in sc.get("lines", [])]      # stories/<id>.json (2026-11-15)
        for item in sc.get("shots", []):
            seq = item.get("sequence") or {}
            for c in list(seq.get("cues", [])) + list(seq.get("lines", [])) + list(item.get("cues") or []):
                out.append(c if isinstance(c, str) else str(c.get("t", "")))
    return "\n".join(out)


def news_checks(fields, where):
    """a news-lane task/story needs sources (2+ with URLs), the story's date, and an allowed subject (data/news-lane.md)"""
    src = fields.get("sources") or []
    urls = [x for x in src if isinstance(x, str) and re.search(r"https?://", x)]
    if len(urls) < 2:
        problems.append(f"{where}: news lane needs `sources:` with 2+ independent source URLs (and the date read); found {len(urls)}")
    if not str(fields.get("news_date") or "").strip():
        problems.append(f"{where}: news lane needs `news_date:` (the date of the story)")
    banned = re.compile(r"\b(murder(ed)?|killed|dead body|shooting|massacre|terror(ist|ism)?|war crime|election result|vote count|"
                        r"indicted|lawsuit against|arrested|rape|suicide|child victim|missing child)\b", re.I)
    m = banned.search(" ".join(str(fields.get(k, "")) for k in ("idea", "script_prompt")))
    if m:
        problems.append(f"{where}: the news lane never covers this kind of story ({m.group(0)!r}); see data/news-lane.md")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    out = {}
    if not m: return out
    key = None
    for line in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if kv:
            key = kv.group(1); v = kv.group(2).strip()
            out[key] = [] if v in ("[]", "") else (v.strip('"') if not v.startswith("[") else re.findall(r'"([^"]+)"', v))
        elif key and line.strip().startswith("- "):
            out.setdefault(key, [])
            if isinstance(out[key], list): out[key].append(line.strip()[2:].strip().strip('"'))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["task", "spec", "publish"])
    ap.add_argument("path")
    ap.add_argument("--channel", default="channel.json")
    a = ap.parse_args()
    p = pathlib.Path(a.path)
    if not p.is_file():
        print(f"not found: {p}", file=sys.stderr)
        return 1
    cfg = json.load(open(a.channel, encoding="utf-8")) if pathlib.Path(a.channel).is_file() else {}
    CITE_ORGS.update(str(x) for x in (cfg.get("policy") or {}).get("cite_institutions", []))

    if a.kind == "task":
        text = p.read_text(encoding="utf-8"); fm = frontmatter(text)
        is_news = str(fm.get("lane", "")).strip() == "news"
        scan(text, p.name, news=is_news)
        if is_news: news_checks(fm, p.name)
    elif a.kind == "spec":
        spec = json.load(open(p, encoding="utf-8"))
        is_news = spec.get("lane") == "news"
        scan(spec_text(spec), p.name, news=is_news)
        if is_news: news_checks(spec, p.name)
        sameness(spec, p)
        for c in spec.get("cast", []):
            if c.get("real") or c.get("real_person"):
                problems.append(f"{p.name}: cast '{c.get('id')}' is marked as a real person")
    else:
        pub = json.load(open(p, encoding="utf-8"))
        flat = json.dumps(pub, ensure_ascii=False)
        scan(flat, p.name, news=bool(pub.get("lane") == "news"))
        if pub.get("lane") == "news" and "source" not in flat.lower():
            problems.append(f"{p.name}: a news pack must list its Sources (in the description and the pinned comment)")
        disc = str(cfg.get("publish", {}).get("ai_disclosure", "")).strip()
        if cfg.get("publish", {}).get("require_ai_label", True):
            low = flat.lower()
            said = ("ai-generated" in low or "ai generated" in low or
                    (disc and disc.lower()[:28] in low))
            if not said:
                problems.append(f"{p.name}: no AI disclosure in any description or caption. Both YouTube and "
                                f"TikTok expect synthetic voice-overs to be labelled; add channel.json "
                                f"publish.ai_disclosure to each description, and switch the label on at upload")
            notes.append("remember the platform toggles too: YouTube Studio 'altered or synthetic content', "
                         "TikTok 'AI-generated' label")

    for n in notes:
        print("note:", n)
    if problems:
        print("POLICY PROBLEMS:")
        for x in problems:
            print(" -", x)
        return 1
    print("policy OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
