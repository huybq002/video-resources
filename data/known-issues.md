# Known issues and what was done about them

The Auto-fix workflow reads this file **before** it touches anything. If a failure is already
listed here, the earlier fix did not hold, so it must go deeper instead of repeating itself.
It appends a row after every fix. You can add rows by hand too.

Be honest in the "prevented by" column: a retry or a longer timeout is a workaround, not a fix,
and saying so is what stops the same night failing again next week.

| date | workflow | error (one line) | root cause | change | prevented by |
|---|---|---|---|---|---|
| 2026-12-01 | Trending character review | Feet floated, torso rotated around a hand, face did not respond; repeated generic gestures across stories | Legacy staged drawings and bespoke whole-body pivot lacked an articulated supported pose and explicit wrist constraints | Added opt-in profile standing/seated IK rig, authored gaze/face/intent keys, visible supports, pinned contacts and held props; reusable cross-topic silent fixtures and preserved-narration episode revision | Reach/contact/seek tests and actual encoded review catch mechanics; four different fixture intentions test reuse. No automatic artistic approval, walking, view turns, finger articulation or phoneme sync |
| 2026-12-01 | Trending local production | Owner rejects visually repetitive notification explainer despite technical pass | Authoring recycled one room and rest/think/open; review treated technical receipts and unique IDs as visual quality | Rejected baseline documented; authored episode-specific physical/conceptual actions and bounded SVG object motion; non-approving editorial audit and mandatory viewer/director revision loop; object snapshots now cover true before/middle/after/contact | Tests catch invalid targets/timing and stale reviews; encoded image/sequence review must still judge meaning and cross-topic repetition. Counts and metadata cannot guarantee originality or artistic quality |
| 2026-11-27 | Book summary (local review) | Owner hears standalone MP3 but downloaded AAC MP4 is silent in their player | NOT FOUND: AAC track decodes into narration locally; presence of a track alone does not establish playback compatibility | scripts/books/delivery.py now exports standalone MP3, MP4 with that exact MP3 payload, and WebM/Opus; render invokes it and workflow independently checks exports | Full audio decode, volume/duration/codecs and MP3 payload checks catch empty/broken exports; source/output hashes catch stale delivery. Alternative codecs are a workaround, not a proven playback fix; owner playback review remains required |
| 2026-11-06 | Build runner image | `External data path escapes model directory` when loading VieNeu | HuggingFace cache stores model files as symlinks; onnxruntime refuses to follow them out of the model dir | Dockerfile replaces every symlink under the cache with a real file, then loads the model again to prove it works | the second load fails the build if the model is still unusable, so a broken image can never be pushed |
| 2026-11-07 | Night job (local) | `step failed: validate.py` on every `--check` run | `--check` asked hyperframes to lint a project whose `voiceover.wav` is made later, so it always found `audio_src_not_found` | validate.py ignores that one finding while `--no-audio` is set; generate.py passes it until the file exists | the rule comes back automatically as soon as the voice-over exists, so a genuinely silent project still fails |
| 2026-11-10 | generator (local test) | close-up on a seated figure at a back-wall desk renders as a wide: shot data has `cam` zoom 2.2-2.6 but the snapshot shows ~1.3x; forcing `cam` [3,0,0,3,0,0] gives ~1.8x | NOT FOUND. Same on HEAD 0d4a09f (not caused by the 2026-11-10 changes). Close-ups in examples/film-demo-2am (bed) zoom correctly. The scene has the chair-back occluder layer (`OC`), but removing it from `layers` did not help. Next: probe the layer transforms in the hyperframes runtime at a seeked time | none yet | open |
| 2026-11-15 | Night job | `The action has timed out` in Run Claude (17:00 to 22:17 UTC, 1 task, no output after init) | The step runs until the deadline-derived timeout; the log holds nothing after `init`, so what it was doing is unknown. Not a file-fixable error: no stack trace, no failing script | none (no code change can fix it from this log; the deadline cutoff is in .github/, off limits) | nothing new; the prompt already says to stop before DEADLINE_EPOCH and commit progress notes. If it repeats, check whether a render or TTS step hangs without output |
| 2026-11-21 | Night job | `Claude result reported subtype success with is_error:true` in Run Claude, 725 ms after init, 1 turn, $0, empty modelUsage, 0 tasks | The API call was rejected before any model work: the pattern of a usage/rate limit, billing or auth/token problem. The log hides the message (show_full_output is off). Not file-fixable | none (no code change can fix it; check the Claude usage limit / token / billing, then re-run) | nothing in the repo; to diagnose next time, the workflow in .github/ would need show_full_output: true (off limits for autofix) |
| 2026-11-25 | hezb-motion character rendering | near leg paints over tunic, shoulder circles float during gestures, default legs look like long trousers | front leg was drawn after the garment; both arms shared the chest origin while decorative shoulders were offset; leg colour defaulted to a dark shirt colour | draw both legs beneath garments, anchor arms at shoulders and separate hips, remove decorative shoulder circles, draw sleeves to an explicit cuff, add explicit shirt/shorts/skirt colours and skin-coloured exposed legs | reusable wardrobe fixture and before/after snapshots; visual review still required for authored poses |
| 2026-11-25 | hezb-motion scene framing | small actors stay tiny in close shots, seated reactions framed at standing height, zoom override ignored | fixed zoom and standing-height target in director.py; camera had no rendered-pose target | scale-aware medium/close/over, runtime head/hip targeting and lookroom, explicit zoom override, pair fit accounting for both scales; room/furniture primitives and scene study for composition review | framing regression checks plus rendered scene-study stills; authored blocking still needs visual review |
| 2026-11-25 | hezb-motion anatomy | pointing arm appears at the neck, stray shoulder bump, stiff long legs and collapsed seated shins | far-arm pointing crossed behind the torso; skin capsules protruded above flat sleeve roots; independent floor clamps shortened bones; seated knee angles folded shins backward | shared fixed-length skeleton, pelvis support calculation, mirrored local arm angles, revised proportions and seated/kneeling poses, visible near-arm gestures, fitted cuffs with skin drawn only beyond the cuff | bone-length/contact/mirror regression tests and eight-pose snapshot study; still requires visual review in authored costumes |
| 2026-11-25 | hezb-motion hair and settings | long hair covers the neck like a beard; modern scenes look empty | a large long-hair ellipse was drawn over the torso and neck; demo used sparse generic place elements | draw shaped back hair behind the body and a parted fringe above the face; reusable interior/architecture/garden details, wind-driven curtains and foliage, layered sets in the what-if demo | before/after rendered stills and full demo review; composition and hair in other poses still need visual review |
| 2026-11-25 | hezb-motion feet and cross-topic regressions | skin loops protrude under shoes, feet lift during breathing, improvements remain in one demo | rounded shin endpoint extends below an oval shoe; bob shifts the whole skeleton; sparse default worlds and midpoint-only review can hide defects | continuous tapered leg outline, closed footwear and sole-based contact; upper-body-only breathing; enriched shared worlds; pre-render/final-film checks and caption-free full-body review; all-topic visual authoring reference | actual-action/scale/facing/contact and footwear bounds tests, cross-topic rendered study, mandatory story/body snapshots; visual review remains necessary |
| 2026-11-26 | hezb-motion interaction and acting | bag floats in a close-up after its carrier is hidden; exchange teleports/resizes; eyes and expressions stay mechanical | props attach at texture centre to stale cached hands, hidden actors skip evaluation, owner switch has no contact solve, expression labels switch abruptly and sadness auto-flashes tears | pure scene staging, texture grip anchors, hidden-owner prop visibility, fixed-length IK handoff/continuous ownership, authored gaze, eased expression timing, explicit tears and single nod/shake beats | staging/seek/visibility/contact/size/IK/expression regression checks, preflight rejecting unreachable or inconsistent exchanges, body snapshots around contact, encoded what-if and cross-topic visual review |
| 2026-11-26 | hezb-motion gait/furniture | feet slide while the torso travels, sitting lacks a seat anchor, lying floats above a mattress, seated skirt exposes a hanging shirt hem | gait rotated legs independently of world travel; sit/lie knew no furniture geometry; skirt/top shared a long hem | distance/scale step planner with fixed world stance feet and fixed-length leg IK; smoother start/stop and touchdown; shared chair/daybed anchors + Film.rest; seated lap hands and folded skirt; horizontal mattress contact and separated shirt/skirt hems | 22 JS + 15 Python checks, preflight rejecting invalid furniture/travel conflicts, 20 s encoded silent motion fixture and anatomy/cross-topic snapshots; --motion-review adds continuous start/stop/mid-gait/contact windows; stand-to-lie transitions, obstacle routing and airborne running remain outside this verification |
| 2026-11-26 | hezb-motion bed transitions | direct stand-to-lie blend rotates through furniture; release lacks a seated beat; feet hover on mattress | bed support only shifted a blended pose and previous fixture began already lying | deterministic sit-edge/recline/feet-lift sequence and reverse release, anchored pelvis and foot targets, rearward reclining torso, knee-following skirt, stable elbow sides; full phase sampling and 2.4-second timing/travel checks | fixed-bone/contact/continuity/seek/cue regression checks across directions and scales, complete encoded 24 s fixture (bed 15–24 s), extended continuous review windows; clothes and furniture occlusion still need visual review per film |
| 2026-11-27 | Book music (local YouTube edition) | Long score fade amplified the ending and forced excessive master attenuation | float32 descending sample indices lose precision above 2^24 samples | score.py computes fades from float64 sample positions and clamps gains to 0..1; corrected mix was regenerated | Long-duration fade regression plus measured voice/music RMS and peak checks |
| 2026-11-27 | Book render (local Hoàng tử bé) | One HyperFrames render cancelled with `render_cancelled_parent_exited` and FFmpeg code 255 | NOT FOUND: renderer reports lost parent; no confirmed resource or scene fault | Same composition rendered and passed verification on retry with 2 workers; other parts rendered with 4 | Retry is a workaround, not a diagnosed fix; inspect per-project render logs if it recurs |
| 2026-11-28 | Book/story local review | Story felt unfinished and repetitive despite an intact last narration cue | Previous future-self script reopened its loop without a resolved choice; picture used one 10–15 s scene per narration cue and only 0.5 s after the final clip | Added separate authored cut lists, retention structural gates, measured pauses/post-roll and a new resolved future-self family drama; book composer supports multiple scenic shots per cue | Timeline/coverage, long/repeated-shot and ending-hold tests; full cut/ending images reviewed. Structural metadata does not prove semantic closure or audience retention; post-publication analytics and owner listening remain necessary |
| 2026-11-28 | Story local review | Captions and phone text could be covered by TikTok UI | Authored caption y=1400 exceeded HyperFrames social-safe bands; long in-story lines reached the right overlay area | New emotional composer places captions at x=125..775,y=1080 with two-line clearance, moves faces clear of text, and reflows phone text; removed a low-contrast redundant photo label | Actual HyperFrames layout/contrast/craft check and rendered cut-sheet review; safe areas are versioned runtime guidance, not a guarantee for every app UI |
| 2026-11-29 | Story caption review | Owner rejected subtitles in the middle of the frame | Previous layout prioritized the renderer's central social-safe band over the desired subtitle placement | Shared caption_layout.py now bottom-anchors captions across book/story composers; the caption-only safe-band exception records the owner's explicit preference | Actual bottom-position snapshots and render; in-story text remains checked normally. Bottom inset is an editorial default, not a guarantee for every platform UI |

- 2026-12-01 breakup direction: an object motion ending at fraction 1 made encoded
  review seek at EOF / into the next cut. Fixed by sampling v2 with a 40ms pre-cut
  margin (bounded to half a short shot); added regression and reran extraction.
  Historical review receipts without a sampling_version retain v1 verification.
  Simultaneous profile actors now have independent SVG scopes; short fast actions
  bake at least 120 intervals to keep bone error within the existing tolerance.
  Story-specific artistic limits are in the breakup director review, not inferred
  from these technical checks.

- 2026-12-01 voice/style revision: the owner rejected Thiện Minh (SDK alias Anh Khôi).
  tiktok/voices.json blacklist is enforced in recommendation, normalized explicit
  names/aliases and direct TTS before model load and synthesis. Ngọc Linh is a real
  replacement candidate, not an acoustically approved voice. Existing audio is kept.
- 2026-12-01 rapid performance: actual browser bone error 0.19161 exceeded 0.15.
  Increased bake sampling to >=240 intervals /60Hz, then fixed a resulting >16MiB
  HTML rejection by deduplicating unchanged tween attributes and rounding surplus
  decimal precision. Geometry thresholds remain unchanged; rerun browser/seek checks.
- 2026-12-01 breakup encoded review: v4/v5/v6 frames exposed cups replacing an empty
  chair, an unrelated name card instead of a reflection, scarf levitation/restarted
  actions, and a hand touching a scarf while narration said neither touched it.
  Bespoke drawings/actions were revised; v7 uses continuous justified <=11s holds
  instead of identical detail cuts and an explicit receiving state for a longer
  scarf return. This is an editorial correction, not a generic semantic validator.
  Actual chronological MP4 review is still required; lint and motion counts missed it.


- 2026-12-03 Pharaoh rejection: decoded speech could repeat a clause absent from
  the script while duration/hash/audio-presence checks passed. review_audio.py now
  compares actual timestamped ASR repetitions against authored occurrences, binds
  WAV/summary/transcript, and blocks marked scene_contract=1 render/verify when
  missing/stale/flagged. ASR can miss or misrecognize words; it is not listening.
- 2026-12-03 layered camera trial: GSAP CSS/SVG svgOrigin changed from 0 to a
  negative scene bounding-box coordinate on reverse seek, displacing an entire
  airway scene by ~40px. scene_graph.compile_camera now interpolates the SVG
  transform attribute directly. Browser checks exercise every authored shot for
  reverse-seek PNG identity and rotating brush wrist contacts. Check actual
  encoded output again after any camera/source change; mechanical tests are not
  artistic approval.

- 2026-12-04 MV owner rejection: v6 removed awkward actions but retained identical
  notebook, lantern, pot and standing pictures across multiple shot IDs. Technical
  decode and frame sampling had been mistaken for sufficient repetition review.
  Added reusable musicvideo drawing/characters/scene_camera and source+encoded
  shot_audit gates; masked title/lyrics cannot hide identical pictures. Actual v6
  preflight reports 61 near-duplicate pairs. New v7 authors new subjects/states;
  exact regression commands and semantic limits are in scripts/musicvideo/README.md.
  Similarity thresholds do not certify visual novelty or artistic approval.

- 2026-12-04 Blood Falls visual rejection: a triangular scarlet apron beside pointed
  mountains read as a volcano/lava instead of a glacier seep. Passing decode/layout
  checks did not catch the wrong visual interpretation. Added mandatory script →
  scene/object inventory → viewed visual references → supported geometry/action →
  snapshot/encoded comparison to the commissioned prompt and trending criteria.
  Blood Falls now has a per-scene research ledger using actual field Fig 1 and TEM
  Fig 9 from Sklute et al. (2022); revised broad grooved cliff, low earthy irregular
  deposit and freezing-state symbols preserve narration. This is an editorial
  correction, not automatic visual approval. Final results belong in the episode
  director report; no general claim that a research ledger prevents all drawing errors.
