"""Advisory YouTube Shorts UI overlap check for native 1080x1920 frames.

Zones (from the Hoodie-Guy style guide study, 2026-12-22; approximate, platform UI changes):
top bar y<130, right icon column x>940 & y>980, bottom title/description y>1620.
This reports overlaps; it never blocks. The owner's bottom-caption rule (caption_layout.py, bottom=220px) overlaps the
bottom zone on purpose and stays; use this for faces, key props and in-story text. Not evidence of platform behaviour.
"""
W, H = 1080, 1920
ZONES = {'top-bar': (0, 0, W, 130), 'right-icons': (940, 980, W - 940, H - 980), 'bottom-info': (0, 1620, W, H - 1620)}


def _hit(a, b):
    ax, ay, aw, ah = a; bx, by, bw, bh = b
    return ax < bx + bw and bx < ax + aw and ay < by + bh and by < ay + ah


def check(rects):
    """rects: {name: (x, y, w, h)} in native pixels. Returns [(name, zone)] for every overlap."""
    out = []
    for name, r in rects.items():
        if not (len(r) == 4 and r[2] > 0 and r[3] > 0):
            raise ValueError('bad rect for %s' % name)
        out += [(name, z) for z, zr in ZONES.items() if _hit(r, zr)]
    return out


if __name__ == '__main__':
    import json, sys
    print(json.dumps(check({k: tuple(v) for k, v in json.load(open(sys.argv[1])).items()}), ensure_ascii=False))
