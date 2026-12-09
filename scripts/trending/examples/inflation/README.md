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

Narrate and render the Vietnamese edition (VieNeu v3turbo, voice `Ngọc Linh`; ffmpeg and Playwright needed):

```
python3 scripts/trending/examples/inflation/voice.py --out outputs/inflation-vi/voice
python3 scripts/trending/examples/inflation/author.py --lang vi --timing outputs/inflation-vi/voice/timing.json --out outputs/inflation-vi --gsap /path/to/gsap.min.js
python3 scripts/trending/examples/inflation/render.py --site outputs/inflation-vi/tiktok --audio outputs/inflation-vi/voice/narration.wav --out outputs/inflation-vi/inflation-vi.mp4
```

VieNeu's ONNX loader rejects the Hugging Face cache's symlinks here; replace the symlinks under
`~/.cache/huggingface/hub/models--*/snapshots/*` with real copies (`cp --remove-destination -L`) after the first download.

## Fill and motion
The chart is drawn in a smaller design space and enlarged (`charts.fit`, 1.3x portrait, 1.2x landscape) so it fills the
frame below the heading and above the caption. Nothing sits still: objects bob or pulse after they appear
(`charts.ambient`), the picture slides in and keeps a slow push-in until the cut. A 5 fps check of the render found no
static stretch.

## Honest status
- Pictures and motion compile and were reviewed as final-frame screenshots in both ratios.
  Seek the paused timeline with `tl.pause(); tl.time(t, false)` (`tl.seek` crashed headless Chromium here).
- Without `--timing`, timing is **estimated** (2.4 words/s; 3.6 syllables/s for vi) and the preview is silent. With it, scene lengths follow the measured VieNeu narration (131.85 s).
- Length is about 2.9 min, below the channel's 4-10 min night range. This is a trial.
- `claims.json` was built from search-result summaries; the source pages were not opened. Verify before production.
- Rendered by `render.py` (frame-by-frame capture), not by the repo's compose/direction pipeline: no direction plan, no music, captions are whole-beat text blocks, not timed phrases.
- Nobody has listened to the narration or watched the video end to end yet.
- The Vietnamese script is my own translation: have a native reader check wording before TTS.
- Money examples use invented numbers and say so on screen.
