#!/usr/bin/env python3
"""Per-second analysis of a reference video: pace, motion, holds, fill.

  python3 scripts/refs/analyze_ref.py VIDEO.mp4 --out DIR [--fps 10]

Writes DIR/analysis.json, DIR/report.md and DIR/sheet.jpg (1 frame/second).
Metrics are measured on downscaled gray frames:
  motion   mean abs pixel change per second (0-255 scale)
  cuts     hard cuts (change spike far above that video's own median)
  hold     longest run with almost no change (a static/stretched shot)
  fill     share of 4x4 grid cells that contain content (empty-area check)
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

W, H = 108, 192  # analysis size, portrait; landscape handled by probe


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True).stdout.strip()
    w, h = map(int, out.split(","))
    return w, h


def frames(path, fps, w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf",
        f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
        stdout=subprocess.PIPE)
    n = w * h
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w)
    p.wait()


def runs(mask):
    best = cur = 0
    for m in mask:
        cur = cur + 1 if m else 0
        best = max(best, cur)
    return best


def analyze(path, fps):
    vw, vh = probe(path)
    w, h = (W, H) if vh >= vw else (H, W)
    fr = list(frames(path, fps, w, h))
    if len(fr) < 3:
        sys.exit("video too short")
    d = np.array([np.abs(fr[i].astype(int) - fr[i-1]).mean() for i in range(1, len(fr))])
    d = np.concatenate([[0], d])
    med = float(np.median(d[d > 0])) if (d > 0).any() else 0.0
    cut_thr = max(12.0, med * 6)
    cuts = [i for i in range(1, len(d)) if d[i] > cut_thr]
    static_thr = 0.15
    # visual event = a local peak of frame change clearly above noise (a thing
    # appears, moves, changes state or the shot cuts); pace is events per second
    ev = [i for i in range(1, len(d) - 1) if d[i] >= d[i-1] and d[i] > d[i+1] and d[i] > 0.35]
    gaps = np.diff([0] + ev + [len(d)]) / fps
    secs = []
    for s in range(int(len(fr) / fps)):
        a, b = s * fps, (s + 1) * fps
        seg = d[a:b]
        last = fr[min(b, len(fr)) - 1]
        bg = np.median(last)
        cells = [(last[y*h//4:(y+1)*h//4, x*w//4:(x+1)*w//4]) for y in range(4) for x in range(4)]
        fill = float(np.mean([np.abs(c.astype(int) - bg).mean() > 6 for c in cells]))
        secs.append(dict(t=s, motion=round(float(seg.mean()), 2),
            cuts=sum(1 for c in cuts if a <= c < b),
            events=sum(1 for e in ev if a <= e < b),
            hold=round(runs(seg < static_thr) / fps, 2), fill=round(fill, 2)))
    dur = len(fr) / fps
    shots = np.diff([0] + cuts + [len(fr)]) / fps
    summary = dict(file=Path(path).name, seconds=round(dur, 1), fps=fps,
        cuts=len(cuts), cuts_per_min=round(len(cuts) / dur * 60, 1),
        avg_shot_s=round(float(shots.mean()), 2), longest_shot_s=round(float(shots.max()), 2),
        mean_motion=round(float(d.mean()), 2),
        pct_static=round(float((d < static_thr).mean()) * 100, 1),
        longest_hold_s=round(runs(d < static_thr) / fps, 2),
        mean_fill=round(float(np.mean([s['fill'] for s in secs])), 2),
        events_per_s=round(len(ev) / dur, 2), longest_event_gap_s=round(float(gaps.max()), 2),
        first_3s_motion=round(float(d[:3 * fps].mean()), 2))
    return summary, secs, fr, fps


def sheet(path, out, fps):
    n = int(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", path], capture_output=True, text=True).stdout))
    cols = 10
    rows = (n + cols - 1) // cols
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-vf",
        f"fps=1,scale=160:-2,tile={cols}x{rows}", "-frames:v", "1", "-q:v", "4", str(out)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=int, default=10)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    summary, secs, _, _ = analyze(a.video, a.fps)
    (out / "analysis.json").write_text(json.dumps(dict(summary=summary, seconds=secs), indent=1))
    lines = ["# " + summary["file"], "", json.dumps(summary), "", "| s | motion | cuts | events | hold | fill |", "|--|--|--|--|--|--|"]
    lines += [f"| {s['t']} | {s['motion']} | {s['cuts']} | {s['events']} | {s['hold']} | {s['fill']} |" for s in secs]
    (out / "report.md").write_text("\n".join(lines))
    sheet(a.video, out / "sheet.jpg", a.fps)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
