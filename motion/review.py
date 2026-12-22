"""Build a diagnostic full-body cut from the actual film, without captions covering feet."""
import copy


def body_review(film, seconds=0):
    review = copy.deepcopy(film)
    review.update(captions=[], cards=[], shots=[])
    times = set()
    for scene in review["scenes"]:
        if seconds and scene["t0"] >= seconds:
            continue
        cast = scene.get("cast", {})
        if not cast:
            continue
        bounds = []
        for who, c in cast.items():
            scale = c.get("s", 1)
            positions = [(c["x"], c.get("y", 900))]
            positions += [a["to"] for a in scene.get("actions", [])
                          if a["who"] == who and a["verb"] in ("walk", "run") and "to" in a]
            bounds += [(x-215*scale, y-390*scale, x+215*scale, y+45*scale) for x, y in positions]
        left, top = min(b[0] for b in bounds), min(b[1] for b in bounds)
        right, bottom = max(b[2] for b in bounds), max(b[3] for b in bounds)
        z = min(2.8, 1920*.9/(right-left), 1080*.9/(bottom-top))
        review["shots"].append(dict(scene=scene["id"], t0=scene["t0"], t1=scene["t1"],
                                    kind="wide", cam=dict(z=[z,z], c=[[(left+right)/2,(top+bottom)/2]])))
        end = min(scene["t1"], seconds or film["duration"])
        times.add(round(min(scene["t0"]+.25, (scene["t0"]+end)/2), 3))
        times.add(round(max(scene["t0"], end-.15), 3))
        for transfer in scene.get("transfers", []):
            for t in (transfer["t0"], transfer["contact"]-.02, transfer["contact"], transfer["contact"]+.02, transfer["t1"]):
                if scene["t0"] <= t < end:
                    times.add(round(t, 3))
        # Bed actions have a 2.4-second sit/recline entry and reverse release.
        for a in scene.get("actions", []):
            if a.get("support", {}).get("kind") == "bed" and a["verb"] == "lie":
                for offset in (0, .4, .85, 1.3, 1.8, 2.4):
                    for t in (a["t0"]+offset, a["t1"]+offset):
                        if scene["t0"] <= t < end:
                            times.add(round(t, 3))
        # Sample every distinct character/pose, including several phases of a gait.
        seen = set()
        for a in scene.get("actions", []):
            key = (a["who"], a["verb"])
            if key in seen:
                continue
            seen.add(key)
            for u in ([.2,.5,.8] if a["verb"] in ("walk", "run") else [.5]):
                t = a["t0"]+(a["t1"]-a["t0"])*u
                if scene["t0"] <= t < end:
                    times.add(round(t, 3))
    return review, sorted(times)


def motion_windows(film, seconds=0):
    """Continuous full-body review around contact/start/stop, merged only within a scene."""
    windows = []
    limit = min(seconds or film["duration"], film["duration"])
    for scene in film["scenes"]:
        intervals = []
        for action in scene.get("actions", []):
            if action["verb"] in ("walk", "run", "sit", "lie", "kneel"):
                start, end = max(action["t0"],scene["t0"]), min(action["t1"],scene["t1"])
                bed = action["verb"] == "lie" and action.get("support", {}).get("kind") == "bed"
                intervals += [(start-.3, start+(2.7 if bed else 1.1)),
                              (end-.6, end+(2.7 if bed else 1.2))]
                if action["verb"] in ("walk", "run"):
                    mid = (start+end)/2
                    intervals.append((mid-.75,mid+.75))
        for transfer in scene.get("transfers", []):
            intervals.append((transfer["contact"]-.8, transfer["contact"]+.8))
        merged = []
        for start, end in sorted(intervals):
            start, end = max(start, scene["t0"]), min(end, scene["t1"], limit)
            if end <= start:
                continue
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(end, merged[-1][1])
            else:
                merged.append([start, end])
        windows += [dict(scene=scene["id"], t0=round(start,3), t1=round(end,3)) for start,end in merged]
    return windows
