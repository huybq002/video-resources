# Vox / Kurzgesagt / Fern style study (2026-12-17)

Source: `doorlessai/explainer-video` @ `87e202fa6ffae90bac864def87792cfb425f0c62` (MIT), styles
`vox-halftone`, `kurzgesagt-cosmos`, `fern-3d-crime-room`. Read from a shallow clone: STYLE.md, style.json
and file sizes. **No upstream code was installed or run** (npm install was not permitted in this session), so
nothing here claims the upstream demos render, pass readcheck or look as described. Viewed no frames.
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
- Upstream runtime, readcheck and `tts_align.py` untried. Evaluate in an isolated directory with the owner's OK to
  `npm install`; compare readcheck to our caption/layout gates before any adoption. Pin by the SHA above.
- Presets are inspiration-level; each video still needs its own scene research and encoded review (AGENTS.md gates).
- No evidence of audience performance for any of these looks.
