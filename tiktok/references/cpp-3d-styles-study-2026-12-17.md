# petergpt/cpp-3d-styles study (2026-12-17)

Source: https://github.com/petergpt/cpp-3d-styles @ `839fc738a85513fc7bd14fb36076029e3d6ac89f` (MIT; third-party
Apple footage/audio excluded). Read: README, AGENTS.md, skill SKILL.md, references/filmmaking.md + rendering.md,
example `examples/wet-enamel`, recipe/extract for #527. **The C++ was NOT compiled or run** (build/run was refused in
this session), so render speed, output quality and the "builds cleanly" claims below are upstream's, unverified here.

## What it is
630 six-second silent style studies (24 fps, 1024x576 in the extracted study), 15 longer films, each with a recipe
(form/surface/light/motion/check-frame) and complete C++ source. A CPU renderer in C++20 writes raw PPM frames piped to
ffmpeg/libx264; no GPU, assets or network needed. `styles.py find|show|code|extract|sample` is a Python lookup over an
SQLite index. The skill's workflow (prove the hardest beat first, matched controls, independent encoded review) is
close to our own gates.

## Fit with this project
| Aspect | Assessment |
|---|---|
| Look quality | Real lit 3D (materials, shadows, orthographic cutaways, optics, wireframe) beyond what SVG/GSAP cutouts give. Useful for mechanism inserts: e.g. #527 isometric cutaway, #536 hidden-line wireframe, #287 air-gap interference, #126 time-as-altitude. |
| Authoring cost | Every scene is bespoke C++ (study ~hundreds of lines; films far more). No narration-driven timeline: shots must be hand-timed to our measured `timing.json`. |
| Render cost | Unmeasured here. CPU rendering per frame; our night job has a hard deadline and 60 fps was just requested for other clips. Measure on one study before any commitment. |
| Policy | Fits "draw only when no real image exists / the motion explains a principle" (AGENTS 2026-12-16). Silent clips only; our narration, original music, text-only bottom captions and credits stay ours. Their flat-vector-character ban is theirs, not ours. Their review step names a model/plugin we do not have; our own encoded-frame review applies. |
| Aspect/fps | Frame count, width (multiple of 16, 160-3840) and fps are parameters of the study, so 16:9/9:16 and 30/60 fps are possible in principle; each needs per-scene framing review. |

Verdict: **optional insert-clip lane, not a replacement engine.** Adopting it as the main renderer would add a third
engine (with `motion/` and the trending SVG compiler) for little gain.

## Integrated
- `scripts/media/cpp3d_styles.py`: pinned (SHA above) read-only wrapper for `install/find/show/extract` into
  `.cache/cpp-3d-styles`. Verified: install, `find "isometric cutaway"`, `show 527`. It never compiles or renders.

## Open / next
- Owner-approved trial: build one extracted study (#527) in an isolated dir, time 1 frame at 1920x1080 and 1080x1920,
  inspect the source first as upstream instructs, then decide whether a silent-clip composite step is worth writing.
- No audience or retention evidence; nothing is wired into production.
