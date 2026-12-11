#!/usr/bin/env python3
"""Pace/quality gate for a rendered video (owner targets, data/ref-findings-v1.md).

  python3 scripts/refs/gate.py VIDEO.mp4 [--out DIR]

Fails (exit 1) when the video is slow or has stretches that sit still:
  events/s >= 1.0, longest gap between events <= 1.5 s, static <= 5 %,
  longest static hold <= 1.0 s, fill >= 0.5.
"""
import argparse, json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_ref

LIMITS = [('events_per_s', '>=', 1.0), ('longest_event_gap_s', '<=', 1.5), ('pct_static', '<=', 5.0),
          ('longest_hold_s', '<=', 1.0), ('mean_fill', '>=', 0.5)]


def check(summary):
    rows = []
    for k, op, lim in LIMITS:
        v = summary[k]
        rows.append((k, v, op, lim, v >= lim if op == '>=' else v <= lim))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('video'); ap.add_argument('--out')
    a = ap.parse_args()
    summary, secs, _, _ = analyze_ref.analyze(a.video, 10)
    rows = check(summary)
    for k, v, op, lim, ok in rows:
        print(f"{'PASS' if ok else 'FAIL'}  {k} = {v} (need {op} {lim})")
    if a.out:
        Path(a.out).mkdir(parents=True, exist_ok=True)
        (Path(a.out) / 'gate.json').write_text(json.dumps({'summary': summary, 'ok': all(r[4] for r in rows)}, indent=1))
    sys.exit(0 if all(r[4] for r in rows) else 1)


if __name__ == '__main__':
    main()
