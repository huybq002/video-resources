# Colored stationary characters — 2026-12-07

Owner asked whether characters can have color. Six reviewed color variants are now
available through the same `licensed_people.illustration` API: woman, man and older
adult, each standing/seated. The original CC0 Open Peeps source is Pablo Stanley's
collection; local source/license evidence and the original pinned manifest remain
in the independent `assets/people/open-peeps-color/` catalogue. Only paint and new
interior vector masks change; original contour paths/transforms are retained.
`color_people.py` is the offline, reproducible authoring utility (segmentation uses
an actual 1000 px Inkscape export). Runtime uses SVG, without SciPy or a network call.

Palettes: teal, terracotta and muted blue distinguish cast; skin/hair/shoes have
separate paint. Standing/seated variants retain each identity's palette. Outfit
silhouettes differ between the existing sweater/shirt and seated jacket designs;
they must not be presented as one continuous-action costume change.

Actual Inkscape previews rendered and viewed:

- `outputs/character-color-preview/landscape.png` — 1600×900, light background.
- `outputs/character-color-preview/portrait.png` — 900×1600, blue background.
- `outputs/character-color-preview/phone-size.jpg` — both reduced to 360 px width.

The first dark-blue preview was rejected for insufficient dark trouser/background
separation. The revised background is lighter; actual revised images were viewed
again. A paint-order bug that overwrote the intended hair colors was also corrected
before the final exports. Hands/neck remain skin-colored rather than the shirt
color; shoes and older hair retain separate lighter regions. These are asset
sheets without scene supports, not lighting simulations or finished video scenes.
Fine facial details and labels become small in the reduced landscape asset sheet;
scene framing still needs appropriate close-ups and actual native scene review.
Static drawings do not acquire new poses, articulated acting or lip sync from color.

Eight `test_licensed_people.py` tests passed after the final asset regeneration:
source integrity, both-facing placement, original monochrome manifest identity,
consistent pair palettes, a real colored scene receipt roundtrip, deliberate visible
paint substitution despite an updated scene hash, and existing normal render gate
behavior. Actual output is retained at `outputs/character-color-preview/tests.log`.
`licensed_people.py list` lists all twelve monochrome/color aliases; `git diff
--check` passed. No production MP4/audio was regenerated, committed or posted.

The shared character research rule and AGENTS.md now require deliberate cast colors
and background separation. A new scene still needs its own research, support/pose
preview and encoded review. This work verifies library availability and reviewed
preview appearance, not universal suitability for every story/background.
