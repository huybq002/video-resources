# Per-second analysis of 11 reference videos (scripts/refs/analyze_ref.py, 10 fps)

| video | s | cuts/min | longest shot s | static % | longest hold s | fill |
|---|---|---|---|---|---|---|
| moneyinmono x2 | 62-64 | 0 | whole video | 4-12 | 0.5-5.5 | 1.0 |
| nolledge x3 | 36-64 | 0-16 | 10 / whole | 1-17 | 0.2-1.3 | 0.25-0.6 |
| bee.bo176 x3 | 97-120 | 2-4 | 42-91 | 19-22 | 0.6-0.9 | 0.5 |
| 88taichinh x3 | 88-102 | 9-44 | 20 | 50-55 | 3.3-4.6 | 0.6 |
| ours (inflation-vi) | 132 | 5 | 27.7 | 36 | 10.4 | 0.58 |

Finding: moneyinmono is ONE continuous diorama shot (contact sheet checked): two
people, buckets, lamps, coins thrown every second, a year counter. Pace comes
from constant events inside one frame, not from cuts. Hard-cut rate is therefore
not the right pace metric; use "visual events per second" and "longest hold".
Targets set by owner (stricter than the references): 60 cuts/min or events/min,
avg shot 1 s, longest 5 s, no static stretch.
