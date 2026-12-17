# Vox / Kurzgesagt / Fern style study (2026-12-17)

Source: `doorlessai/explainer-video` @ `87e202fa6ffae90bac864def87792cfb425f0c62` (MIT), styles
`vox-halftone`, `kurzgesagt-cosmos`, `fern-3d-crime-room`. Read from a shallow clone: STYLE.md, style.json
and file sizes. Runtime trial was added later the same day, see "Runtime trial" at the end.
The three names are style cards inspired by those channels, not the channels' own tools or assets.

## What each style is
| Style | Look | Tech upstream | Size |
|---|---|---|---|
| Vox "editorial halftone & relief map" | satellite relief, warm paper, ink labels, yellow keyword strips, leader lines | Three.js terrain + canvas, 4 embedded JPEGs | 1.6 MB single HTML, 24 s |
| Kurzgesagt "flat vector cosmos" | saturated flat vector, dark neighbour for every light object, radial light for real emitters | Canvas 2D | 43 KB, 24 s |
| Fern "3D isometric crime room" | steel/concrete maquette, timed walk, clock + ruler, closing floor plan | Three.js, IK legs, shadows | 54 KB, 24 s |

Each demo is one bespoke 24 s scene authored by hand, not a reusable template; the shared part is the
`core/runtime` (ExplainerStage, readcheck, Playwright render, ffmpeg, procedural Foley).

## Fit with this project
This project already has its own engines (`motion/` PixiJS/Three-less film engine, `scripts/trending` SVG+GSAP
compiler, whiteboard paper-ink). Adopting the upstream runtime would add a third engine, a Node/Three stack, and
re-trigger the approval fingerprint (`skill_hash.py`) for little gain.

| Style | Verdict | Why |
|---|---|---|
| Vox | **Adopt the grammar, partly** | Matches "real imagery first" (terrain, NASA, Wikimedia with credits) and geography/urban/economics topics. Scale-hop structure, yellow-only-on-attention, leader lines are cheap to author in SVG. The Three.js terrain renderer is not adopted. |
| Kurzgesagt | **Adopt palette + light rules for diagram mode** | Good for space/optics mechanism scenes where no real image exists. Conflicts with the owner's real-imagery-first rule if used by default, and physical day/night continuity still applies. Do not copy the channel's characters or assets. |
| Fern | **Adopt only the timing/plan grammar** | Clock + ruler + closing plan view is reusable for any timed reconstruction. The 3D crime-room itself needs Three.js and a true-crime frame; policy allows fiction with invented names only. |

## Integrated
- `scripts/trending/style_presets.py`: three presets (`editorial-map`, `flat-vector-cosmos`,
  `reconstruction-plan`) with palette tokens, type rules, shot grammar, applicability and cautions;
  `suggest(topic)` and `color_direction_roles(...)` give a skeleton `color_direction` plan (empty role maps, authored per
  story). `tests/test_style_presets.py`: 4 tests pass (hex/palette integrity, suggest, unknown preset, skeleton passes
  `color_direction.validate`).
- Nothing is wired into compose/render automatically; no existing production, narration or approval changes.

## Not integrated / open
- Upstream runtime and readcheck were tried (see trial below); `tts_align.py`, `build-film` and `npm test` are untried.
  Compare readcheck to our caption/layout gates before any adoption. Pin by the SHA above.
- Presets are inspiration-level; each video still needs its own scene research and encoded review (AGENTS.md gates).
- No evidence of audience performance for any of these looks.

## Runtime trial (2026-12-17, isolated clone in the session scratchpad, `npm install` = playwright-core + three)
- `core/render/readcheck.mjs --aspect both`: passed for all three styles in 16:9 and 9:16 (0 issues; pixel-std 21-48,
  no frozen/blank frames). It checks text bounds/collisions and blank/frozen frames only, not design quality.
- Viewed 5 frames per style per aspect (30 PNGs; contact sheets). All three are clearly more finished than a flat
  cutout: Vox relief map/paper map/inset/isometric tower/night globe; Kurzgesagt flat characters with consistent light;
  Fern lit vault with clock + ruler + plan. Observed: Vox frame at ~11 s shows an empty yellow keyword strip below the
  photo (strip leads the word; not verified whether the word appears later); Fern burns in bottom captions plus
  top HUD (`?nocap=1` hides captions); Vox/Kurzgesagt use filled chips/strips.
- Real MP4 renders (headless Chromium software GL, no audio): Kurzgesagt 9:16 12 fps 24 s in 21 s (h264 1080x1920);
  Vox 16:9 4 fps in 12 s (~8 fps -> about 90 s per 24 s at 30 fps); Fern 16:9 6 fps in 142 s (~1 fps -> about 12 min
  per 24 s at 30 fps per aspect). Fern output 1920x1080 24 s.
- Not tested: upstream TTS/mix/`build-film`, `npm test`, Foley, any custom scene. Frame review is a sample, not
  continuous playback.

### Conclusion after the trial
The runtime works here and is a credible **optional insert-clip generator** (relief map, isometric 3D room, flat
diagram) for scenes our SVG compiler cannot draw. It is not a drop-in: each scene needs its own authored HTML on
`core/runtime`; the demos are fixed fictional 24 s pieces; filled chips/strips and burned-in captions conflict with the
owner's text-only rule (2026-12-07) unless the author removes them; Fern-class 3D costs ~12 min per 24 s per aspect.
If adopted: pin SHA 87e202f in a lock file, render to silent MP4 clips, composite under our narration/captions, and pass
our encoded-frame review. Needs an owner decision; nothing here is wired into production.

### 60 fps check (2026-12-17, owner request)
`render-video.mjs --fps 60` works (frames are a pure function of t). 16:9, 24 s, no audio: Kurzgesagt 112 s, Vox 155 s
to render; both ffprobe 1920x1080, 60/1, 1440 frames. mpdecimate kept 1423 and 1392 of 1440 frames (a few static
holds), freezedetect found no frozen interval >= 0.5 s. Cost scales with frame count: Fern-class 3D would be ~24 min
per 24 s per aspect (extrapolated from 1 fps, not rendered). Playback smoothness was not viewed in motion.
Project pipelines (scripts/books/video.py, HyperFrames) still render at 30 fps; unchanged.
