"""Language- and ratio-independent first direction for a story: shots, gaze, acting, cards, sound.

A thin outputs/<id>/direct.py supplies only what is specific to the story (looks, places, who is on stage); this module
turns every line into a shot from its timing, so the same direction fits the English and Vietnamese voice and the 16:9
and 9:16 cuts (the engine frames portrait on whoever speaks). It never uses the words of a line, only its time.

    from auto_direct import direct
    direct(story, voice, out_dir, looks={...}, places=[(name, world), ...], on_stage=[["mara","tavo"], ...])
"""
import pathlib, sys
from director import Film

# emote -> (verb, emotion) : only emotions the story shows get a movement; the rest stay still and breathe
ACT = {"doubt": ("shake", "doubt"), "relief": ("sigh", "relief"), "sad": ("sigh", "sad"), "tired": ("sigh", "tired"),
       "excited": ("cheer", "excited"), "joy": ("cheer", "happy"), "happy": ("cheer", "happy"), "proud": ("nod", "proud"),
       "surprise": ("shout", "surprise"), "shock": ("shout", "shock"), "angry": ("shout", "angry"), "worry": ("look", "worried"),
       "think": ("look", "think"), "confused": ("look", "confused")}
MOOD = {"tense": dict(mood="tense", bpm=62, scale="minor", instruments=["pad", "bell"], energy=0.22),
        "mystery": dict(mood="tense", bpm=58, scale="minor", instruments=["pad", "bell"], energy=0.18),
        "sad": dict(mood="sad", bpm=60, scale="minor", instruments=["pad", "lute"], energy=0.12),
        "hopeful": dict(mood="calm", bpm=76, scale="major", instruments=["lute", "pad"], energy=0.24),
        "warm": dict(mood="calm", bpm=72, scale="major", instruments=["lute", "pad"], energy=0.20),
        "upbeat": dict(mood="calm", bpm=96, scale="major", instruments=["lute", "pad"], energy=0.30)}
MARKS = {1: [(980, 1, 1.0)], 2: [(810, 1, 0.95), (1160, -1, 1.0)], 3: [(700, 1, 0.92), (980, 1, 0.96), (1250, -1, 1.0)]}
MAXSHOT = 4.6


def direct(story, voice, out_dir, looks, places, on_stage, fps=24, hangers=None):
    f = Film(story, voice, fps=fps)
    for who, look in looks.items(): f.look(who, **look)
    for name, world in places: f.place(name, world)
    scenes = f.story["scenes"]
    for si, sc in enumerate(scenes):
        sid = sc["id"]; t0, t1 = f.scene_span(sid)
        names = places[si][0]; present = on_stage[si]
        cast = {}
        for who, (x, face, s) in zip(present, MARKS[len(present)]):
            cast[who] = dict(x=x, y=920, s=s, facing=face)
        S = f.scene(f"s{sid}", names, t0, t1, cast=cast)
        for (h, hs) in (hangers or {}).get(si, []): f.hanger(S, *h, **hs)
        n = len(sc["lines"]); starts = [t0] + [f.line(sid, i)[0] for i in range(1, n)] + [t1]
        last_char = None; ncl = 0
        for i, ln in enumerate(sc["lines"]):
            a, b = f.line(sid, i); who = ln["who"]; emote = ln.get("emote", "")
            ss, ee = starts[i], starts[i + 1]
            others = [p for p in present if p != who]
            if who in present:
                for o in others: f.gaze(S, o, who, a, b)
                if others: f.gaze(S, who, others[0], a, b)
                if (b - a) > 0.9:
                    verb, emo = ACT.get(emote, ("point" if "?" not in ln["t"] else "look", "calm"))
                    f.act(S, who, verb, a + 0.1, min(b, a + 1.6), emotion=emo); f.sfx(a + 0.1, "tick", 0.12)
                last_char = who
            elif present and (b - a) > 1.4:     # narrator line: someone on stage reacts to what is said
                lis = present[i % len(present)]
                verb, emo = ACT.get(emote, ("nod", "think"))
                if verb in ("shout", "cheer") and not who in present: verb, emo = "nod", "think"
                f.act(S, lis, verb, a + (b - a) * 0.45, a + (b - a) * 0.45 + 0.9, emotion=emo); f.sfx(a + (b - a) * 0.45, "tick", 0.10)
            # shot plan for this line (a long line is cut in two so no picture stays over ~4.6 s)
            cuts = [(ss, ee)]
            if ee - ss > MAXSHOT: mid = ss + (ee - ss) / 2; cuts = [(ss, mid), (mid, ee)]
            for ci, (u0, u1) in enumerate(cuts):
                if who in present and len(present) > 1:
                    kind = ("medium", "close", "two")[(ncl + ci) % 3]
                    if kind == "two": f.shot(S, u0, u1, "two", on=tuple(present[:2]), push=0.03)
                    else: f.shot(S, u0, u1, kind, on=who, hide=others, push=0.04)
                elif who in present:
                    f.shot(S, u0, u1, ("medium", "close")[(ncl + ci) % 2], on=who, push=0.04)
                else:   # narrator: show the people the words are about
                    if len(present) > 1: f.shot(S, u0, u1, "two" if (i + ci) % 2 else "wide", **({"on": tuple(present[:2])} if (i + ci) % 2 else {}), push=0.05)
                    else:   # one silent figure: vary the picture so no kind repeats three times
                        k = (i * 2 + ci + si) % 4
                        if k == 0: f.shot(S, u0, u1, "wide", push=0.06)
                        elif k == 1: f.shot(S, u0, u1, "medium", on=present[0], push=0.04)
                        elif k == 2: f.shot(S, u0, u1, "reveal", cx=1180 if (si % 2) else 760, cy=640)
                        else: f.shot(S, u0, u1, "close", on=present[0], push=0.04)
            if who in present: ncl += 1
        for i, ln in enumerate(sc["lines"]):       # an on-screen phrase for a line that carries a key sentence
            if ln.get("card"):
                a, b = f.line(sid, i); f.card(a + 0.1, min(t1, b + 0.4), ln["card"], pos="center", size=64)
        # chapter card, then the score for this scene
        f.card(t0 + 0.1, min(t1, t0 + 2.4), sc.get("title", ""), size=46)
        f.sfx(t0 + 0.05, "whoosh", 0.16)
        last = si == len(scenes) - 1
        mood = MOOD.get(sc.get("mood", "warm"), MOOD["warm"])
        if last:
            la = f.line(sid, n - 1)[0]
            f.section(t0, la - 0.35, **mood); f.section(la - 0.35, la, silence=True); f.section(la, t1, **MOOD["warm"] if sc.get("value") == "+" else mood)
            f.hit(la + 0.1, "sting")
        else:
            f.section(t0, t1, **mood)
            if sc.get("mood") in ("tense", "mystery"): f.hit(t0 + 0.3, "sting")
    f.save(out_dir)
    return f
