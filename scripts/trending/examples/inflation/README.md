# How Inflation Works: trial preview (money-mechanics branch)

Silent paper-ink preview of one 13-beat explainer, drawn with `scripts/trending/charts.py`
on `WhiteboardStage`, in both native ratios (1920x1080 and 1080x1920).

```
python3 scripts/trending/examples/inflation/author.py --out outputs/inflation-preview --gsap /path/to/gsap.min.js
```

Vietnamese TikTok edition (1080x1920 only):

```
python3 scripts/trending/examples/inflation/author.py --lang vi --out outputs/inflation-vi --gsap /path/to/gsap.min.js
```

`summary-vi.json` is a translation of the same 13 beats (voice `Ngọc Linh`, money unit "xu"); on-screen words come from
`vi-labels.json`, and a missing label fails the build. Timing uses 3.6 syllables/s (about 2.5 min), also estimated.

Files: `summary-en.json` (script in the explainer schema), `claims.json` (claim -> source, plus the
arithmetic behind every invented number), `author.py` (scene builder).

## Honest status
- Pictures and motion compile and were reviewed as final-frame screenshots in both ratios.
  Seek the paused timeline with `tl.pause(); tl.time(t, false)` (`tl.seek` crashed headless Chromium here).
- Timing is **estimated** (2.4 words/s plus pauses), not measured from TTS. No audio, no captions timing proof.
- Length is about 2.9 min, below the channel's 4-10 min night range. This is a trial.
- `claims.json` was built from search-result summaries; the source pages were not opened. Verify before production.
- No direction plan, compose.py pass, voice or render yet.
- The Vietnamese script is my own translation: have a native reader check wording before TTS.
- Money examples use invented numbers and say so on screen.
