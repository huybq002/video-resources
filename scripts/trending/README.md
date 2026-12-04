# Native cutout explainer composer

`compose.py` applies the project's Rover reference study as an **original visual
system**, not a copy of that channel's assets or an assertion about its software.
It is for the trending lane. Read [criteria.md](criteria.md): all seven directing
criteria are now required for new plans, checked before render and bound to the
resulting resources. Existing book composers remain independent.

Prepare measured narration using `scripts/books/video.py prepare`, then author a
shot plan per edition and run:

```bash
python3 scripts/trending/compose.py --summary <edition>/summary.json \
  --project <edition>/project --plan <edition>/shot-plan.json
python3 scripts/books/video.py render --project <edition>/project
python3 scripts/books/review_edits.py --project <edition>/project
```

The compiler requires the prepared project's identical summary and voiceover, never
runs TTS, and does not modify audio/timing. It writes deterministic paused GSAP,
native 1920×1080 or 1080×1920 scenes, verbatim chunked bottom captions, actual
edit-plan.json, individual SVG assets and a visual-bible with asset hashes/provenance.
Caption timing within narration cues is estimated, not forced word alignment.
`direction-check.json` hashes the actual plan, HTML, assets, speech and timing; the
render verifier blocks stale/missing directing resources for marked productions.
GSAP 3.12.5 is downloaded if absent; `--gsap <file>` permits a local distribution.

## Authoring contract

See `examples/shot-plan.json` for a **four-beat schema fixture**, not a completed
video or factual script. Replace content_id/language and every editorial action with
those of the approved summary. Its cast colors must remain distinct.

- `style_id`: `layered-cutout-explainer-v1`; content_id/language match summary.
- `cast`: hero_color and listener_color, six-digit hex colors.
- `editions.youtube` and/or `editions.tiktok`: one array per local narration beat;
  each array contains the actual cuts of that beat. Both ratios require separately
  authored arrays; different part lengths require different local beat lists.
- A cut has unique id, role, subject, action, motivation, weight, set, light, framing,
  emotion, pose. Weight divides the measured beat interval; the final beat includes
  the ending hold. Add meaningful cuts when measured intervals exceed retention limits.
- Roles: hook/action/reaction/b-roll/payoff/ending. First hook <=3s; normal cuts <=7s;
  a justified `hold_reason` allows <=11s. Full audio/end coverage is gated.
- Sets: room/lab/street. Light: day/warm/night. Framings: wide/medium/close-up/reverse/
  insert/diagram. Insert currently depicts a phone; diagram shows **three authored
  causal labels**, each <=14 characters. These are tools, not universal explanations.
- Emotions: neutral/curious/joy/worried/shock/sad/resolved. Poses:
  rest/point/think/phone/open/call. The attached phone follows the same arm transform.
  Three acting phases change pose, expression and gaze; see criteria.md.
- Transitions: cut, dissolve, wipe. Soft transitions last 150–600ms and occupy <=1/3
  of the adjacent shot lengths, without changing narration timing. Their actual blend
  windows are written to edit-plan.json. Every transition requires a narrative reason.
- Camera: front/three-quarter/back, screen axis and reason; optional native x/floor/
  scale and motivated restrained movement. No automatic camera drift.
- Named palette states control actual set colors. Lighting has a source, side, color,
  intensity and reason; a real directional SVG glow is drawn independently of palette.
- Optional `performance.version=1` provides continuous articulated profile acting,
  standing/seated support, fixed-length limbs, authored gaze/face changes and pinned
  hand contacts. Read [character-direction.md](character-direction.md) before authoring.
  It is a separate opt-in rig, not an automatic upgrade of legacy pose drawings.
  Walking, turning between views and phoneme lip-sync remain unavailable.
- `svg_asset`: optional relative path to an original/licensed native full-frame SVG,
  accompanied by `provenance`. It replaces the preset drawing for that cut. It must
  stay inside the plan directory and have the exact native viewBox; supply separate
  assets for each ratio. Optional authored `motion` animates named SVG classes;
  start/end are fractions, from/to support finite x/y/rotation/scale/opacity, with
  narrative reasons and target-presence validation in every phase. There is no
  automatic inferred performance. See motion.py and criteria.md.
  Use these assets for actual experiments, models, objects and new story locations;
  no unrelated stock replacement. Validate claim accuracy against the research ledger.

For longform-with-shorts: prepare the master once, run batch.py split-narration, then
compose master and every staged part using that part's local summary and timeline.
Re-author portrait staging; never crop the completed wide picture. This module does
not create a schedule or publish anything. The deleted daily workflow is not restored.

## Authored locations and object actions (2026-12-03)

For new commissioned/daily trending videos, set `summary.scene_contract=1` in the
master and every part. This opts into actual `scene_graph` resources in **every**
shot and a hash-bound speech repetition review before render/verify. Historical
productions remain on their original contracts; do not strip markers to bypass gates.

`scene_graph.py` accepts 3–12 local native SVG layers: background, action and
foreground geometry, with an optional fixed overlay for readable in-story text.
Each graph declares `space`, an actual `before`/`after` change, and `narration_link`
equal to that local spoken beat. Layers require provenance. A label alone cannot
satisfy a geometry layer. The compiler scopes IDs, binds all original layer hashes,
and applies authored `motion` to actual object classes. `pivot:[x,y]` keeps a rotating
tool at a native wrist/contact point. Targets, finite ranges and pivots are validated.

`stagecraft.py` supplies drawing primitives and eleven distinct starting spaces:
desert, chamber, press, clinic, archive, registry, street, home, airway, lab and
museum. These are optional starting structures, **not automatic topic selection**.
Extend/replace geometry when a story needs another place; never change headings
on a previous episode to simulate a new scene. `floor_at()` / `surface_at()` put
visible supports at the author's actual foot/object contact heights. Author these
heights independently for each ratio and inspect occlusion in actual frames.

An optional `scene_graph.camera_path` has normalized `{cx,cy,zoom}` from/to viewports
and a narrative `reason`. Zoom is 1–2; the viewport must stay inside the native
scene. Physical layers move together; fixed text remains readable. Camera transforms
use SVG attribute interpolation to avoid GSAP origin changes on reverse seek with
negative or changing geometry bounds. A camera move must reveal narrated information;
it cannot replace the missing object action or justify a generic repeated diagram.

`editorial-audit.json` compares actual background/action geometry while ignoring
names, labels and simple fill/stroke recolors. It flags one background occupying
more than half the film and the same action returning more than twice. These are
review warnings, not automatic artistic acceptance or a quota demanding unrelated
location changes. Different geometry still does not establish semantic novelty.

Before rendering a marked project, transcribe its **actual** prepared audio:

```bash
python3 scripts/trending/review_audio.py --audio <project>/voiceover.wav \
  --summary <project>/summary.json --out <project>/review/speech --model base
node scripts/trending/tests/browser_scene_graph.cjs <project>
```

Speech review requires faster-whisper plus FFmpeg in the selected Python environment.
It detects unexpected repeated eight-token spans relative to the authored script;
changing speech/text/transcript invalidates its receipt. A supplied timestamped ASR
cache is allowed only when it really transcribes this exact audio, never the script.
ASR does not prove word-perfect pronunciation, prosody or complete semantic coverage.
Listen when audio audition is available; state explicitly when it is not.

The browser check exercises actual tool pivots and reverse-seek PNG identity at every
shot. Use an available Playwright package via `PLAYWRIGHT_MODULE` and Chrome via
`PUPPETEER_EXECUTABLE_PATH`. It checks mechanics, never expression or artistic quality.
The Pharaoh revision is an authored integration example, not a universal scene template.

## Review

```bash
python3 scripts/trending/preview.py --out outputs/trending-style-preview
python3 -m unittest discover -s scripts/trending/tests -v
```

The preview is silent SVG illustration only, without narration or a finished video.
Open via a renderer/browser and capture snapshots, rather than reviewing SVG source.
review_edits.py also calls review_direction.py to extract actual performance/transition
frames; the final batch rejects missing/stale directing review images. Extraction does
not equal visual approval. Inspect every final cut, action start/contact/reaction, both aspect ratios, bottom
captions and source correctness. Structural tests alone do not establish acting
quality, semantic closure, human listening, or audience retention.

Every composition now emits editorial-audit.json with repetition risks, excluding
asset IDs as a proxy for novelty. It deliberately never grants artistic approval.
Follow criteria.md's viewer/director revision loop and watch encoded action sequences.
`episodes/notification_attention.py` is a bespoke original picture revision preserving
existing measured narration. Its page/phone actions are specific to that explanation,
not a generic template or a reusable profile/seated animation rig. Use
`captions.phrase_layout=true` for pixel-measured, two-line verbatim bottom captions;
within-cue timings remain estimated and reading speed still needs review.

For that episode only, with its prior real production bundle available:

```bash
python3 scripts/trending/episodes/notification_attention.py \
  --source outputs/behavior-checking --out outputs/behavior-checking-revision \
  --gsap /path/to/gsap.min.js
```

The source must contain measured vi/en narration, timelines and summaries for both
ratios plus the sourced direction ledger. This command composes pictures; it does
not synthesize audio or render a finished MP4. Run render and encoded review for
every resulting project. Absent prior production audio must fail, never create silence.


## Complete fictional example and silent visual fixture

`examples/call-back/` contains complete original vi/en scripts and shot plans (including
native portrait staging). It is a short directing example, not a researched trending
selection or a scientific claim. For actual narration, prepare each summary using
video.py and compose against the resulting measured timeline as above.

For explicitly synthetic browser tests only:

```bash
python3 scripts/trending/demo.py --synthetic-timing --gsap /path/to/gsap.min.js
```

This creates outputs/trending-direction-demo/{vi,en}/{youtube,tiktok} with synthetic
silence/timing and explicit fixture markers. It is never a replacement for real speech
in the daily job; production video verification rejects the silent audio. Browser-based
silent preview exports are for judging visuals, not a finished narrated video.


New longform batch plans must retain the visual_style marker in the master and every
short; batch.py rejects dropping it or omitting factual/behavioral-mechanism sources.
Existing approved legacy projects are not regenerated. Custom SVG colors/view/acting
must be reviewed against the direction; preset palette application is automatic only
for the code-drawn sets. Directional light is also applied to custom phase resources.

Commissioned cross-topic example: `episodes/after_breakup.py` and
`examples/after-breakup/` (original fiction; owner-selected, no trend claim).
`ensemble.py` independently scopes up to four authored actors inside native SVG;
`verify_ensemble.py` checks actual browser wrists against each actor's own keys.
The original conversation, scarf and locations are not a new default scene template.
See `character-direction.md` for support surfaces, elbow bending and review limits.

Cross-topic check / đối chiếu tập khác: chạy
`python3 scripts/trending/editorial_audit.py --project <new-project> --compare-project <recent-other-topic-project>`
(có thể lặp --compare-project). Lưu các project thực đã đối chiếu và đọc cảnh báo
matching_action_geometry; không tính bản dịch/tỷ lệ khác của cùng content_id là
một chủ đề mới. Kiểm tra này cần scene_layers để so riêng hành động; tập legacy
phẳng vẫn phải xem hình và đối chiếu thủ công, không báo “không lặp” từ dữ liệu thiếu.

For supported objects, `Stage.rest_on(target, at=.995)` adds a scene-graph contact
against the actual `.support-surface` geometry created by `surface_at()`. The browser
compares the transformed object's bottom with the transformed support top (<=2px,
including the pre-cut sampling margin), and requires horizontal overlap. Missing
physical targets fail compilation. Encoded review also samples these contacts.
A deliberately floated 20px negative control must be detected. These bounds check
simple resting objects, not finger articulation, collision simulation or all actors.
Marked render also inspects the structured HyperFrames report: exit 0 alone cannot
bypass source lint, text-layout or contrast warnings. Reading-time findings remain
explicit editorial warnings; they are not silently reclassified as a pass.

### Authored color layers (2026-12-04)

Optional `stage.color_direction` is applied during `Stage.write` through
`color_direction.py`: version/name/reason/continuity, protected semantic colors,
and explicit source→target maps under roles background/action/foreground/overlay.
Only SVG fill/stroke/stop-color attributes change; maps are simultaneous and never
rewrite prose, coordinates or timing. Author counterparts for each actual set;
`paper_evidence(reason)` is a starting neutral workspace, not a universal grade.
Legacy exports without the field keep their original SVGs. Compare actual native
snapshots and contrast before a picture revision. Example silent still study:
`python scripts/trending/examples/color-direction/preview.py`. This does not render
or approve a production video. See tiktok/references/color-direction-2026-12-04.md.

Before authoring a new scene, follow the mandatory scene/object visual-research
pass in `criteria.md` and `.github/prompts/create-reviewed-video.md`: script → scene
and object inventory → viewed primary references → supported geometry/action →
native snapshots → encoded comparison. Keep `scene-research.md` with the edition's
research. A claim URL, scene ID or passing receipt cannot establish that an object
looks or moves correctly. Newly introduced objects require research before drawing.
