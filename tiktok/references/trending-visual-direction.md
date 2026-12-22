# Trending direction — layered 2D character explainers

Owner reference: Rover Explains, studied in rover-explains-study-2026-11-29.md with
481 sampled frames across two public long videos. Read evidence and limitations there.
The visual ID below describes OUR implementation, not the reference creator's workflow.

## Required production brief

For each trending master author `visual-bible.json` and `shot-plan.json` beside its
summary, then per-aspect actual edit-plan.json in each project. Research asset briefs
must describe resources needed by this direction, not generic stock imagery.

visual-bible.json:
- style_id: layered-cutout-explainer-v1
- cast: original IDs, silhouette, head/body proportion, hairstyle, costume, signature
  color, expression states, front/three-quarter/profile/back views, hand/prop sockets.
- sets: foreground/midground/background layers, floor plane, routes, doors/windows,
  practical light sources, story-specific props, day/night variants, scale anchors.
- palette: proposed hex values and their semantic role; keep diagram variables stable.
- lighting: source/direction/color, separation of face/hands from background, shadow plane.
- original_asset_manifest: file paths, creator/generation/drawing method and provenance.
Do not reuse Rover's costumes/characters, exact compositions, dialogue or audio.

shot-plan.json: each planned shot names master beat range, purpose, set/cast IDs,
framing (wide/medium/close-up/over-shoulder/reverse/insert/diagram), angle, composition,
actual visible action, prop contact/reaction, light/palette state, transition/motivation,
portrait adaptation and continuity notes. Record actual timings only after narration.
No claim that these planned shots exist until actually drawn/rendered.

## Proposed defaults — not measured Rover specifications

Large expressive heads (rough starting point: head height 35–45% of full character),
compact clothed body, visible hands and feet, readable at phone scale. Use the project's
shorts/skirt character rule where applicable; do not default to the thin-limb comedy
example if it prevents the fuller cutout silhouette the owner requested. Rig eyes,
lids, brows, mouth, head and both arm segments independently. At least seven emotional
states and several authored verb poses; preserve shape through every camera size.
A pose change must serve the action; do not sell idle bobbing as performance.

Palette starting suggestions: warm room #E6D5B8 / #785843, daylight #A9C7CF / #69846A,
night #202B48 / #65718F, contrast accent #D49A3A. These are NEW editorial proposals,
not sampled brand colors. No global grey filter; use warmth/coolness intentionally.
Lighting uses soft ground/contact shadows, ambient value separation, window/lamp
accents and restrained gradients. Conceptual overlays may use a brighter accent but
must not imply an actual recorded experiment. Effects never hide the explanation.

Camera: establish place, show the decision/action at medium distance, cut to reaction,
then show the causal object/model. Use back/three-quarter views and meaningful object
inserts when appropriate. Do not invent arbitrary lens/f-stop metadata for 2D cameras.
For a far-back character, author an actual separate close-up framing and inspect it.

Editing: ordinary authored shots usually 2–5s, inserts 1–3s when readable, emotional
holds 4–7s. These are working ranges, not compulsory metronomic cuts or measured
retention claims; existing retention limits still apply. Prioritize information and
reaction, not maximum number of cuts. Hard cuts for information changes; short dissolve
for time/memory/state; transitions triggered by objects only when motivated. Continuous
camera drift is not a substitute for actual acting. Use different drawn shots, not just
crop names on the same picture. Dialogue/listeners need eye line and reaction continuity.

Writing: third-person narrator is allowed and often suitable for an explainer. Start
with a concrete contradiction/consequence and return to its explanation. No boilerplate
intro. Book-style bordered panels and permanent talking-head presentation are wrong
for this trending direction. Psychology needs original narrative, sourced mechanism,
choice/consequence and resolution. Phenomena needs question, model/observation, causal
explanation and limits. Specific factual claims always map to the researched ledger.
Do not replace explanation with long dramatic scenes having no explanatory role.

## Long master → vertical parts

Trending master: 1920×1080, target 8–12 minutes for now. Author chapters that also work
as standalone 30–180s vertical parts, prefer 60–150s. Shorter chapter boundaries are
chosen by coherent meaning and measured narration, never fixed minute slicing. Each
part resolves its own local question; no pronouns without antecedents or unfinished
sentence at the boundary. Long script retains continuous logic, avoids repetitive
channel introductions/outros. Localized beat indices and part ranges are authored.

Use edition_mode=longform-with-shorts in each trending edition; summary.video_format=
youtube; shorts=[{start_beat,end_beat,summary}] with zero-based half-open contiguous
ranges covering the entire master. Every short summary is native tiktok with the
same content_id/language/genre and EXACT narration from that range; localized title,
caption, part label and stage/shot metadata may differ. Story shorts still need hook,
escalation, twist, closing and resolution metadata. Plan arcs with these in mind.

Generate master speech ONCE in each language. `batch.py split-narration` reuses measured
cues, updates times, preserves PCM and adds silent end hold. If measured duration fails,
revise chapter boundaries before render; no speed changes or independent replacement
TTS. Verifier compares actual excerpt samples to master PCM and checks all parts.
Never turn the finished wide picture into a portrait crop. Re-stage people, labels,
diagrams, inserts and captions natively; keep bottom captions. Inspect both framings.

Production acceptance: actual expression/prop-action snapshots, every-cut contact sheet,
continuity and readability review; source ledger and originality record; actual native
render/audio/delivery checks. No end-to-end render/voice/retention claim based solely on
this specification or on reference frame sampling.


## Implemented starting point (2026-11-30)

The reusable compiler is now scripts/trending/compose.py; see its README and example
shot-plan schema. It implements original cutout silhouettes, seven expressions, five
hand poses, grounded shadows, layered room/lab/street drawings, three light palettes,
native shot staging, cue-derived cuts and bottom captions. New scientific/story assets
must be authored with provenance; the limited library is not an automatic illustration
of every topic. Profile views, walking/seated rigs, dissolves and detailed lip-sync from
the aspirational brief above are not yet implemented. Silent snapshots and synthetic
browser fixtures are visual checks, not a long narrated production or retention result.


Seven-axis implementation update (2026-11-30): scripts/trending/criteria.md and
 direction.py now make these requirements a checked authoring contract. The compiler
renders three pose/emotion/gaze phases, six poses including phone-to-ear, persistent
phone contact, authored directional glow and palette states, motivated camera moves,
and cut/dissolve/wipe transitions. The older hard-cut-only/five-pose notes above are
historical. Actual phase/transition extraction is part of review_edits and final batch
integrity checks; semantic/factual and performance review remain mandatory.

Owner rejection 2026-12-01: the first notification explainer passed technical checks
but repeated one room and rest/think/open throughout. Read
reports/2026-12-01-director-rejection.md and scripts/trending/criteria.md's revision
loop. Different labels, asset IDs and crop sizes are not different dramatic actions.
Author the topic's physical/conceptual operations, inspect chronological encoded
sequences and record defects/fixes. The episode-specific profile reader and object
motion are authored additions, not evidence that a universal seated/walking rig exists.
