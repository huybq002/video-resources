# Color direction — owner reference, 2026-12-04

Owner reference: https://vt.tiktok.com/ZSsgPJoMD/ resolves to
https://www.tiktok.com/@minhhai.property2/video/7714857105416539444
(OCRia-nano-1 explainer). Owner confirmed this channel as the current reference.
Actual study scope: ONE 45.58s video, 23 frames every 2s across the clip, viewed on
two boards. Public page metadata resolved author/video identity; direct media CDN
returned 403, yt-dlp also failed. A public media lookup returned the same video ID
and description and supplied the downloaded video. Profile listing attempts failed;
this is not a multi-video/channel-wide analysis. No audio/transcript audition or
verification of the reference's OCR/product claims. No competitor assets reused.
Cached page/metadata/media and research boards: outputs/research/color-2026-12-04/.

## Observed visual grammar

- 1–7s: warm off-white field, ivory chips/paper, almost-black text, terracotta/coral
  highlights. Mild gray/brown shadows give depth without tinting the whole frame.
- 9–15s: product card/cube/CPU scale comparisons stay in the same neutral family.
  Composition and object scale change more than background hue.
- 17–29s: pale document and laptop surfaces remain distinguishable by edges,
  shadow and dark ink; coral identifies the active element. The human presenter
  occupies a persistent separate lower strip. We learn color hierarchy, not that
  this presenter/layout should be copied to our videos.
- 31–39s: chart bars, values and limitation crosses use coral against pale neutral
  surfaces. Color directs attention to the compared information.
- 41–45s: the visual family holds through the conclusion; it does not rotate
  unrelated palettes at every cut.

Reference approximations from viewed frames: off-white/cream base, charcoal ink,
terracotta accent, warm gray material/shadow. These are descriptive families, not
an extracted exact brand palette. Persistent footer/presenter branding contributes
some color; distinguish it from the central explanatory picture.

## Diagnosis of our output

Skyquakes uses one `sky-science` palette for all shots, and many individual sets
hard-code the same blue-gray background, teal diagram mark and gold highlight.
Changing geometry did not separate analysis, sea, geology and dawn enough. A single
hue shift/global saturation filter would retain that sameness and may harm text.

## Authoring rules

Write a color script with section/beat, location/light/material, dominant value,
subject-vs-ground separation, causal accent and a reason to hold/change. Choose for
the actual story, not a fixed topic-to-preset or shot-number cycle. Possibilities
include dark indigo for a real night, neutral bright analytical workspace, clear
marine blue for water, material earth hues and warmer dawn for a resolution.
A different story may require different choices. Preserve semantic marker and cast
colors; separate color meaning with labels/shapes as well.

Use `stage.color_direction` with `color_direction.py` for explicit per-layer
correspondences. No automatic inference of artistic quality. The tool rewrites only
SVG color attributes in one pass and keeps old Stage exports unchanged when opt-in
is absent. Author new role maps for actual sets. Its protected colors reject
accidental replacement of causal markers, but do not guarantee contrast.

Compare native before/after images at both aspect ratios. Check text against the
immediate surface, thin diagram strokes, face/clothes, foreground depth, and cuts
between light/dark sections. Preserve motion/timing/narration during picture-only
work. Full revised production delivery still needs actual render/encoded review.

## Actual local proof and rejection

`python scripts/trending/examples/color-direction/preview.py` authors six still
comparisons in each ratio using existing Skyquakes geometry: 24 native browser PNGs
(before/after), viewed in two comparison boards. This is a silent still experiment,
not a new production video or proof of motion/caption layout.
First proof was rejected: gold labels over light evidence panes and teal waves on
a pale blue field lost contrast. Retained dark charcoal evidence panes, added a
charcoal backing behind the dated evidence label, and darkened the immediate sky
behind the wave diagram. Revisited the actual browser images. Paper, night, sea,
material earth and dawn now have separate value/hue intent; simple drawing geometry
remains, and these snapshots contain no production narration captions.
Artifacts: outputs/research/color-2026-12-04/proof/comparison-{youtube,tiktok}.jpg.
Three focused tests pass: simultaneous substitution/prose/geometry preservation,
protected semantic color rejection, and actual Stage export/legacy isolation.
No existing six Skyquakes MP4s/approved narration/ZIP were regenerated in this task.

## Seed TTS investigation

Official research: https://arxiv.org/abs/2406.02430
Official evaluation repo: https://github.com/BytedanceSpeech/seed-tts-eval
It explicitly includes English evaluation and states original Seed-TTS source/model
weights are not released there. An evaluation repo is not a local inference engine.
Official commercial voice catalogue:
https://www.volcengine.com/docs/6561/1257544
The retrieved catalogue lists American English (Adam, Amanda, Jackson), British
English (Smith, Anna), Australian English (Sarah, Dryw), among others. The catalogue
has multiple generations; these examples must not be claimed to share one API/model
version or availability in every account/region. Confirm the purchased service,
current endpoint/resource/voice IDs and account access before implementing calls.
BytePlus documentation routes attempted returned navigation shells, not verified
API request specifications. No guessed endpoint/model ID is integrated.

Current project English narration adapter is Edge, not Seed. No relevant Seed,
Volcengine or BytePlus credential environment variable names were found. No secret
values were printed or searched. No Seed synthesis/voice comparison was run.
English could use an explicitly selected authenticated commercial adapter, leaving
VI VieNeu policy unchanged; select the actual service/voice and audition a short
sample before replacing narration. Re-measure cues and rebuild native parts/pictures
if generated speech timing changes. Do not silently fall back to Edge and label it
Seed, infer emotional quality from model branding, or claim a paid API is local.

## Owner correction: physical day/night continuity

Color variety must follow actual scene time and light. `context` now requires
physical/diagram mode, explicit time and source. Night-sky target colors above the
helper's conservative luminance threshold require a specific luminous-event reason;
this is an authoring warning/error guard, not a physical light simulation. Diagrams
may have a neutral paper field without implying outdoor daytime. Existing night,
sea/earth/day and explicit dawn examples declare their own contexts. Two additional
regressions reject an unexplained pale night sky and missing physical time. Five
focused tests now pass, superseding the earlier count of three. A declared reason
cannot substitute for seeing its source and continuity in actual rendered frames.
