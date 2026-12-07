# Time compression: narration rhythm and character replacement

Status: six replacement editions rendered, independently verified and packaged.
This is sampled visual review and technical verification, not continuous listening,
owner artistic approval or a retention result. Rejected exports remain separate.

The owner approved the scientific content and speaker identities, then requested a
more engaging opening, deliberate vocal rhythm and better characters. Mechanical
changes to the old profile rig were insufficient: the owner explicitly rejected its
appearance and asked for upright standing figures and attractive Internet artwork in
stationary scenes. The replacement uses Open Peeps by Pablo Stanley (CC0), with
separate standing/seated drawings and consistent heads. It does not claim animated
character acting. Narrated physical actions use authored hand/object inserts.

## Real resources and narration

- V1 remains under `outputs/time-compression/`; no accepted files were overwritten.
- V2 root: `outputs/time-compression-v2/`.
- VI remains Thanh Bình, VieNeu local v3turbo. EN remains Emma, Edge TTS.
- New narration was actually synthesized phrase by phrase. Master narration lengths
  including the measured ending hold are 220.570 s VI and 244.530 s EN. Portrait
  halves including the measured 2.2 s ending hold are 108.220/114.100 s VI and
  118.270/128.010 s EN.
- Master WAV SHA256: VI `2d85d43d242ea4cf3f6d7a5ac9ff61cacbc60fc965f8fb4c7934042f78ab0016`;
  EN `d10d7cb9fa4550d81fcd6fef458d57d502701cdc71a573e96a6e241a890810e8`.
- The content remains the 30-beat sourced distinction between lived passage and
  retrospective duration, including correlational evidence limits. Only the opening
  wording was revised. Delivery phrases preserve the narration tokens in order.
- `directed_narration.py` applies actual PCM pauses, preserves internal breathing,
  requires the same speaker and bounds native Edge prosody. VieNeu emotional tags
  are not supported or promised. No post speed/pitch alteration was used.
- Actual 60-second no-music auditions are in `auditions/`. WAV ASR checks exist for
  all six projects, plus a second VI master pass. They are not listening approval.
- Primary audience-research limits: `tiktok/references/viewer-rhythm-2026-12-04.md`.
  No analytics, current-trend or retention-uplift claim is made.

## Character assets and reusable tool changes

Official collection/license: https://www.openpeeps.com/ and
https://creativecommons.org/publicdomain/zero/1.0/ . The public asset mirror is pinned
at `3bad422845c470ae11531b765fe88451cdb2b66f`; only CC0 SVG illustration files are
reused, not the mirror application's code. Source URLs/hashes, combined head/face/body
variants and modification notes are recorded in
`scripts/trending/assets/people/open-peeps/manifest.json`.

The selected source board was viewed. Standing shirt-1/2 variants include a
prosthesis; they were not silently used as the authored ordinary two-leg stance.
Upright crossed-arms and shirt-3 variants were chosen. Separate seated variants
retain heads, with visible authored stools. Different clothing between standing and
seated examples is not a continuous-action wardrobe claim.

`licensed_people.py` validates source/derivative hashes, safe local SVG, uniform
scale, placement and actual embedded path structure. `video.py render/verify` requires
its receipt when licensed people are present. `review_licensed_people.cjs` measures
actual browser drawing bounds and scale and deliberately lifts a figure 20 px to
prove that the floor check catches a fault. It does not test or approve seated hip
contact, expressive acting or aesthetics.

All six current projects have real browser anchor checks. Across their 88 person
instances, maximum floor error is below 0.001 px; every negative floating control
was detected. Both full drawing-DOM and screenshot reverse-seek identity are checked
strictly; the Chrome partial-raster/LCD-text flags fix raster nondeterminism rather
than relaxing a pixel threshold. These checks must be refreshed after source changes.

Picture revisions also removed an unsupported floating phone, a duplicate clay bowl
and a model accidentally reused in a classroom. The dinner close-up now carries the
phone with an explicit foreground hand and places it against a visible tabletop.
The class has its own writing action. Original day/rain/dusk/night contexts are kept.

## Rejections, not hidden passes

1. `rejected/round-01/`: original rig export, 16 detected frozen intervals. The
   character style was subsequently rejected by the owner as well. Object actions,
   clock hands and transitions were revised. This export is not a deliverable.
2. `rejected/round-02-static-people/`: first full encoded VI master with Open Peeps.
   Four frozen intervals remained, all in the opening/closing clock-vs-journal
   comparison (beats 2 and 28). The new figure scenes were outside these detected
   intervals. The render command exited nonzero. This export is not a deliverable.
3. The clock/journal comparisons were revised to direct attention first toward lived
   time and then reconstructed recollection, recovering the comparison at the end.
   The freeze checker and its thresholds were retained. Final result pending below.

The uncompleted renderer was stopped when the owner rejected the old character look.
Browser preview images are labelled as previews and are not represented as MP4 review.

## Tests already run

`outputs/time-compression-v2/test-command-exits.json` records nine independently
executed unittest discovery commands: 82 tests, all exit code 0. The six new licensed
people tests include stale source bytes, invalid geometry/unknown assets, aspect and
anchor mapping, missing render receipt, and changed visible paths even after the
scene's hash is rewritten. Seven additional research tests cover changed cached sources/script identity, missing license evidence, missing/changed preview images, unrelated cast, and normal compose/render entry-point gates. Existing narration, video, performance, ensemble,
scene-graph, direction and composition regressions passed. Tests do not certify
visual appeal or actual emotional delivery.

## Owner follow-up: research before any new character video

The shared collection is installed, with neutral aliases (adult-woman, adult-man,
older-adult; standing/seated) so future stories assign their own names. The new rule
applies to book, fiction and explainer videos, still and animated people. It is
written into AGENTS, the copyable creation prompt, daily plan/render, the TikTok
router and both direct genre prompts. `character-research.md` documents actual work.
`character_research.py` verifies cached Internet source/license hashes, concrete
cast/reference decisions, script identity and actual preview-image bytes. Compose
checks opted plans and licensed scenes; normal render/verify checks opted summaries,
existing research receipts and licensed scenes. The code cannot prove a human read a
source or detect arbitrary unmarked legacy drawings; the broader authoring rule
remains mandatory. Historical approved audio is not resynthesized for the marker.
Current projects explicitly record that this research corrects a rejected draft.

Two portrait preflights were blocked for text near the action rail/bottom band.
The actual warning-bearing JSON reports remain in `preflight-warning-history.json`.
Labels, study controls and annotations were restaged within the reading area; narration
captions retain the owner's bottom placement. A subsequent VI portrait export was
blocked at beat 14 for a 2.4 s frozen interval; it is saved in
`rejected/round-03-portrait-filmstrip/`. That comparison now directs attention between
the physical clock and discontinuous remembered strip. No detector threshold was
changed. Current replacement encoding continues.

An encoded VI part-01 subsequently passed technical checks, but viewing its first
three chronological boards exposed the calendar overlapping the coffee-cup rim.
That export was rejected in `rejected/round-04-portrait-coffee-overlap/`. The portrait
calendar is shorter and the tabletop now meets the actual cup base. Both language
previews passed a real browser cup/table contact check (0 px gap), including the
deliberately floating negative control. A fresh encoded review is still required.

Two rendering attempts ended with HyperFrames' `render_cancelled_parent_exited`,
one while queued and one during EN master capture. Their producer logs are retained
under `rejected/parent-cancellation-*.log`. The runtime monitors every ancestor, not
only the direct render supervisor. The retry uses one persistent, independently
started supervisor and sequential renders. The watchdog, renderer package and
validation thresholds were not disabled or patched. This is an execution workaround,
not a proven general fix for every parent-cancellation failure.

The next VI part-02 retry correctly stopped before rendering: HyperFrames reused a
cached successful check but omitted its structured `Report:` path. The strict gate
refused that output. Scenic `video.py render` now explicitly requests `check
--no-cache`, retaining the actual report and all warning gates. The 16 existing
video regression tests passed again after this change; the failed cached output is
retained under `rejected/cached-preflight-*.log`.

`rejected/round-05-portrait-routine/` retains the next VI part-02 export: the actual
freeze detector found 2.3 s at 52.9 s. Viewing the encoded frame showed a bag and
bowl without a visible support, with the old floating cover moving too little in
the portrait crop. Both portrait part-02 plans now stage the bag and a flat-base
bowl on a visible table, with rising steam and a motivated bag-to-meal approach.
Landscape sources and approved narration were preserved. Current encoding/review
must determine whether this fixes the failure; source changes alone do not.

All 12 chronological boards (141 samples) of that technically passed part-02 were
then viewed. The supported meal scene was improved, but a white study footnote
crossed the older adult's shirt. That export is retained as
`rejected/round-06-portrait-note/`, including its viewed boards and rejection note.
Portrait beat 19 now places the note above the figure with its own contrasting
background. Both language part-02 plans were recompiled and their browser checks
refreshed. This is a visual rejection after technical success, not another reported
freeze-detector failure.

The first completed EN master was rejected at 131.167 s for 2.133 s of frozen
picture (`rejected/round-07-en-recalled-place/`). The actual encoded frame was
extracted and viewed: two recalled experience cards had finished appearing and
held still. EN master/part-02 now approach the unfamiliar-place card after the
bicycle, instead of leaving the two cards fixed. The initial camera position was
correctly refused for crossing the scene viewport; its bounded replacement compiled.
The new full EN master render subsequently passed with no frozen/black intervals.

## Final encoded review and delivery

An EN portrait title initially crossed the right control-safe boundary. Preflight
refused it; the title position was corrected before the accepted render. During the
subsequent wide encoded review, the routine scene's bag/bowl appeared unsupported.
Both completed wide exports were rejected and archived under
`rejected/round-08-landscape-routine/`. Both masters now show a visible supporting
table, flat-base bowl, rising steam and a bag-to-meal camera approach. They were
rendered again with unchanged locked narration; all current wide boards were then
viewed again. Portrait editions already contained the supported composition.

All 97 current viewing boards were actually viewed, covering 1,146 planned encoded
direction samples (1,139 distinct JPEG hashes within their respective editions):

| Edition | Seconds | Shots | Encoded samples | Reading-speed warnings |
|---|---:|---:|---:|---:|
| VI 16:9 | 220.570 | 59 | 284 | 73 |
| VI 9:16 part 1 | 108.220 | 29 | 144 | 51 |
| VI 9:16 part 2 | 114.100 | 30 | 141 | 56 |
| EN 16:9 | 244.530 | 60 | 288 | 1 |
| EN 9:16 part 1 | 118.270 | 30 | 148 | 3 |
| EN 9:16 part 2 | 128.010 | 30 | 141 | 1 |

The original-ratio standing/seated illustrations retain their heads, visible
foot anchors and separate stools. Current encoded samples show supported cups,
bag/meal and phone placement, plus roof/flower/writing inserts. Rain, daylight,
night and dusk have distinct roles. Intentional hill/journal callbacks support
the distinction between experienced passage and recall; they are not evidence of
novelty or audience retention. Some secondary scientific annotations remain small
or dense at reduced phone size. Narration and bottom captions carry these same
qualifications. Static poses do not provide articulated or emotional acting;
simplified hand/object inserts are still schematic.

The independent `revision/verify.py` returned 0 for all six current files. Actual
full audio/video decoding, delivery codecs/hashes, source/research bindings,
character floor/aspect checks, scene/contact/reverse-seek checks, narration locks,
exact PCM portrait excerpts, preserved picture streams after piano remux and current
direction-frame hashes passed. All six had zero detected frozen/black intervals;
HyperFrames source/layout/contrast warning counts were zero. The retained craft
warnings above are `line_unread`, not hidden or called resolved. Master MP4 ASR was
rerun after the final picture/piano exports. ASR is not listening or a guarantee of
each pronunciation. Maximum measured browser foot-anchor error was 0.000417 px;
the deliberately floating negative control was detected. This is mechanical
placement evidence, not aesthetic approval.

`final-command-exits.json` records independent verification and packaging both at
exit 0. ZIP: `outputs/time-compression-v2/Time_Compression_Rhythm_V2_VI_EN_6_videos.zip`
(147,915,440 bytes). Fourteen entries include six MP4s, two thumbnails, VI/EN
descriptions, credits, README and two 60-second no-music voice auditions. Entry CRC
and SHA256 checks passed; ZIP SHA256:
`f245228db7b8e080f28e1f6838145f6ec69c61fa94e1888e17cd23a6c87f9c7c`.
Detailed machine evidence is in `verification.json`, `zip-manifest.json`, current
per-project `review/editorial-observations.json` and final confirmed command logs.
No continuous playback/listening, acoustic approval, perfect image quality, current
trend, posting, schedule activation or commit is claimed.
