# Motion/contact review — 2026-11-26

Actual encoded artifact: `motion-review.mp4`, silent H.264, 1280×720, 24 fps, 480 frames / 20.000 s (ffprobe).

- 0–5 s: mirrored walking, scales 1 / .9, start, swing/stance, final landing and idle.
- 5–10 s: mirrored stylised grounded running, arm counter-swing and stopping.
- 10–15 s: chair entry/hold/exit, soles on the floor, hips on the cushion, default lap hands; female skirt folds and shirt hem does not hang below it.
- 15–20 s: already-lying pose on a registered mattress, head/body alignment and skirt/mattress contact. This does not establish a stand-to-lie transition.

Decoded the encoded video at 4 fps; inspected the 24 labelled samples in `motion-sheet.png`, including entry/exit phases. Inspected full-resolution rendered seat/mattress snapshots while correcting cloth/contact. Rendered and inspected all eight anatomy poses and the five cross-topic snapshots in `../visual-regression-v3/` (including handoff contact and hidden-carrier close-up).

Validation: 22 JavaScript tests and 15 Python tests passed. New checks sample stance-foot anchoring and exact bone lengths across facing/scale/depth travel, final landing continuity, supported seat entry/exit, mattress contact, bad support dimensions and travel conflicts. Preflight passed for this fixture and both existing studies.

Pipeline integration: actually ran `make_film.py --stills-only --motion-review --seconds 3 --workers 2` in `../motion-contact-pipeline-check/`. It generated story/body sheets, a scene/time manifest and `stills/bodies/motion-000.mp4` (960×540, 24 fps, 62 frames / 2.584 s), covering source 0.2–2.8 s after frame quantisation. Used existing word-timing files; generated no new narration. Diagnostic clips are silent.

Limitations: stylised 2D foot contact, no airborne run/obstacle avoidance; physical blocking, furniture occlusion, costumes and stand-to-lie transitions still need authored visual review. Existing published/encoded videos are not rewritten by shared engine changes. No commit or publication.
