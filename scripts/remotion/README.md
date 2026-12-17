# Remotion picture renderer (owner request 2026-12-14)

React/TypeScript renderer for authored explainers whose motion and transitions need spring/continuous animation.
First user: `scripts/trending/episodes/frame_dragging_remotion.py` (+ `frame_dragging_music.py`).

Pipeline for an episode on this path
1. `video.py prepare` (voice + `timeline.json`), `review_audio.py` ASR check as for any episode.
2. `python3 scripts/trending/episodes/<episode>_remotion.py <project>` writes `remotion-props.json`, renders
   `picture-remotion.mp4` (silent) and muxes the approved `voiceover.wav` into `output.mp4`.
   `python3 ... still <project> <frame> <abs-out.png>` renders one frame for review.
3. Episode music script (AFTER render) via `bermuda_piano.mix`; then `scripts/media/director_pass.py`,
   ffprobe checks and viewing real frames from the MP4.

Facts
- Remotion 4.0.250 (`npm install` in this folder). Browser: the pre-installed chrome-headless-shell is passed with
  `--browser-executable`. Run with `NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt` in the cloud proxy.
- Captions: bottom, text only with outline/shadow, built from `timeline.json` word times (estimated within each cue).
- Transitions come from `@remotion/transitions`; every transition carries a written reason in the props.
- LICENSE: Remotion is free for individuals and companies of up to 3 people; larger companies need a company license.
  Check before commercial use. Earlier AGENTS notes (2026-11-10) that Remotion was "not adopted" described the old
  stick-figure pipeline; this folder is the owner-requested adoption for explainers.
- This path does NOT run `video.py render/verify` (those parse a HyperFrames `index.html`), so the project-level
  gates (lint, direction receipt) do not apply automatically; run director_pass and view frames yourself.
