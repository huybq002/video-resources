# What If Every Lie Erased One Memory?

Local review demo, 2026-11-25. Fictional speculative premise; not a claim about memory or psychology.

- Final: landscape/output.mp4, 23.8 s, 1920x1080 delivery; picture rendered at 1280x720, 24 fps and upscaled in mix.py.
- Three scenes, 15 shots, English Edge TTS narration and two character voices, faster-whisper word timing, burned captions, original Tone.js score, room tone and six sound cues.
- Story lint: zero warnings. Policy: OK. Director checks: OK, no frozen shots, no black sections, zero dead-air share.
- Visual review: 0.7 s establishes the study; 2 s bag insert; 3.5 s denial pose; 5.5 s first memory loss; 8-12.5 s street conversation and loss of home; 15.1 s bag handover; 20.7 s friend's question; 22.5 s returned bag with memory still missing. Screenshots inspected before render and encoded contact sheet inspected after verification.
- No upload, Release, commit or approval record change.

Reproduce using direct.py, scripts/stickman/narrate.py, motion/align.py, motion/tools/score.mjs, motion/tools/render.mjs and motion/mix.py. The local temporary venv is /tmp/hezb-demo-venv; PyAV 16.1.0 was used because the installed PyAV 19 rejected faster-whisper's metadata_errors argument. Local FFmpeg/FFprobe wrappers in /tmp/hezb-ffmpeg-bin avoid the Snap filesystem restriction; project dependencies were not changed.

## Hair and scenery revision (v2, 2026-11-25)

- Updated final: `landscape-v2/output.mp4`, 23.8 seconds, audio + video, 1920x1080 delivery from a 1280x720/24 fps render. Original `landscape/output.mp4` retained for comparison.
- Long hair now has a shaped layer behind the body and a separate parted fringe; face, chin and neck remain visible. Removed the dark oval that resembled a beard.
- Study: bookcase, desk stationery/lamp, clock, sunlight and moving curtains. Street: detailed facades, windows, flower boxes, paving, passing silhouettes, leaves and cloth. Courtyard: dusk light, masonry, planting, moving tree canopies and fireflies. New set elements and ambient types are reusable by other films.
- Existing story, voices, word alignment, shot timeline and score retained; reused the original score.wav because its specification and duration are unchanged.
- Rendered full v2, mixed audio, passed verify_bundle video: no frozen or black sections. All 10 geometry/framing checks pass; git diff --check clean.
- Inspected encoded frames at 0.7, 8.0, 20.7 and 22.5 seconds and the final director contact sheet. Before/after sheet: `comparison-v2.png`. Automated audio checks passed; no claim of a separate listening review.

## Feet and shared production checks (v3, 2026-11-25)

- Final: `landscape-v3/output.mp4`, rendered completely and remixed from the existing aligned voices and unchanged score. Verified 23.8 s, 1920x1080, audio + video, zero frozen/black sections; visual preflight passed.
- Corrected rounded shin caps protruding below shoes, replaced split knee artwork with a continuous tapered leg outline, and drew closed footwear with a flat sole. Shared outline geometry determines floor support. Breathing now affects the upper body instead of lifting planted feet.
- Moved enriched places into `worlds.room`, `street(modern=True)` and `courtyard`; the demo now calls these shared functions instead of defining the sets privately.
- Production render and video verification check actual pose samples, bone/contact validity, supported clothing/hair, deliberate appearance changes and minimum scenic structure. Direct render calls rebuild stale engine bundles. The skill now requires the common visual-quality reference for every topic.
- Ran make_film --stills-only with the new diagnostic full-body review: 15 story stills and 14 caption-free body stills. Inspected the full-body courtyard view at 18.21 s, anatomy study, four cross-topic views, encoded before/after at 8 s and final encoded director sheet. See `feet-comparison-v3.png` and `landscape-v3/stills/body-sheet.png`.
- 20 regression checks pass (11 JS, 9 Python). Separate 12 s silent cross-topic diagnostic and review are in `../visual-regression/`; this does not mean four new narrated stories were produced.
- One initial render was deliberately interrupted to remove a visible knee seam. A later concurrent three-worker render closed Chromium unexpectedly; cause not established. The final two-worker render completed successfully (74 s). Lower concurrency was a local workaround, not a claimed renderer stability fix.
- Changes remain local and uncommitted. No upload, Release, deployment or approval record changed. Passing structural checks cannot replace visual review of newly authored blocking and sets.

## Interaction and acting revision (v4, 2026-11-26)

- Final: `landscape-v4/output.mp4`, 23.8 s, 1920x1080, 24 fps, audio + video. Full make_film pipeline ran (14 story shots, 19 full-body samples, score, picture and final mix), followed by verify_bundle video: visual preflight OK, zero frozen/black sections.
- Shared runtime now evaluates all actors freshly before drawing. Held/following props hide with their owner and never reuse cached hands from another cut. Texture grip anchors attach bags by the new open handle; a small grip overlay keeps the hand readable over the handle. Held objects preserve world size across owners.
- Added Film.handoff and two-bone arm IK: Eli/Mira are blocked within reach, both hands meet at [965,710] at 15.26 s, ownership changes exactly there, then arms release/retract. The exchange remains in a two-shot through 16.54 s. The later Eli close-up hides Mira and her bag together.
- Added Film.gaze for authored attention toward cast, props or world coordinates. Expressions ease in/out with optional reaction_delay and hold. Sadness no longer automatically flashes tears; tears require an explicit cue. Nod/shake actions are single beats.
- Reviewed rendered contact frame 15.26 s, Eli close-up 17.50 s, encoded comparisons at 14.40/15.26/15.90/17.50 s, and encoded director sheet. `interaction-comparison-v4.png` compares against v3. Audio checks passed; no separate listening review claimed.
- 30 regression checks pass (18 JS + 12 Python): fixed bones, contact, visibility, ownership continuity/size, backwards seeks, gaze timing, expression delay/release, preflight failures and authoring/review helpers. Preflight blocks unreachable handoffs, overlapping/gapped ownership and owner swaps without contact. Body review samples contact ±0.02 s; stale stills are cleared before assembling the review sheet.
- Regenerated the eight-pose anatomy study with the current runtime, and inspected a second cross-topic study with a different-scale pair, sandals, handoff at 7.5 s and hidden-carrier close-up at 8.2 s (`../visual-regression-v2/`). That second fixture has stills only; no extra narrated stories were generated.
- Shared engine/toolkit and all-topic authoring guidance updated; no commit, upload, Release or approval record change. Current handoff helper supports one exchange per prop per scene; more complex exchanges should be split into scenes. Numeric checks still require rendered visual review.
