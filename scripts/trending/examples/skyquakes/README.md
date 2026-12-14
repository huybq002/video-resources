# Commissioned Skyquakes explainer

One original third-person narrator per language. Vietnamese uses the owner's science
voice, Hải Đăng; English uses Emma. A content-led landscape master has two contiguous
native portrait parts, `[0,18)` and `[18,32)`, per language. The short narrations use
exact PCM master excerpts; their illustrations are authored for the portrait frame.

`author.py` writes the localized summaries. Eight primary-source URLs are included.
The USGS publications were consulted as publisher-deposited abstracts, not full papers.
Source caches/hashes and the precise supported scope belong under
`outputs/skyquakes/research/`. No current market-demand claim is made.

The source is separate from its propagation. An inversion can return distant sound
toward the ground; it does not generate a boom. Audible low pitch is distinguished
from infrasound. Ocean microbaroms, supersonic shocks, documented airbursts and some
small shallow earthquakes are mechanisms or examples, not diagnoses of an arbitrary
viral recording. The historical unidentified reports retain their uncertainty.

`scripts/trending/episodes/skyquakes.py` authors original geometry, changing pressure
paths, native camera movements, event-evidence comparisons and scene graphs. Its
scenery overrides the shared stage constructor; it does not reuse another episode's
drawings. The ordinary observer is illustrative, not an actual historical witness.
Arcs, traces and surface-coupling blocks are qualitative diagrams, not measurements
or quantitative acoustic simulations. The lamp has a fixed visible wall-bracket pivot and the
air particles return near their initial positions while the disturbance travels.

Prepare the two master narrations with `scripts/books/video.py prepare`, then run:

```bash
python scripts/trending/episodes/skyquakes.py
node scripts/trending/tests/browser_scene_graph.cjs outputs/skyquakes/vi/youtube/project
python scripts/books/video.py render --project outputs/skyquakes/vi/youtube/project
python scripts/trending/episodes/skyquakes_piano.py --language vi --edition youtube
python scripts/books/video.py verify --project outputs/skyquakes/vi/youtube/project
python scripts/books/delivery.py --project outputs/skyquakes/vi/youtube/project
python scripts/trending/review_direction.py --project outputs/skyquakes/vi/youtube/project
```

Repeat the browser/render/piano/verify/delivery/direction commands for all six native
projects. Render the master before its parts because each piano part binds to its
master score. Use the project's pinned working FFmpeg/Chrome environment. Applying
ordinary `video.py render` again replaces the piano mix; reapply the episode piano
and regenerate delivery/review afterward. The score uses Alexander Holm's Salamander
Grand Piano (CC BY 3.0) with original notes/timing. A quiet synthesized audible rumble
is explicitly labelled as illustration, never authentic field audio or infrasonic
playback. The scientific microbarom section has no fake audible microbarom recording.

Before delivery, transcribe the six actual WAV files and two final master MP4 audio
streams with `scripts/trending/review_audio.py`; preserve hashes and recognition
errors. Inspect all encoded direction samples, record concrete observations bound
to the current video hashes, and fix problems before independent verification:

```bash
python scripts/trending/examples/skyquakes/publishing.py
python scripts/trending/examples/skyquakes/verify.py
python scripts/trending/examples/skyquakes/package.py
```

`verify.py` requires the actual speech, browser, piano, render, direction, viewing and
delivery receipts; it does not manufacture artistic approval. `package.py` checks the
verified MP4 hashes and tests every ZIP entry's CRC/SHA256. Production results and
limits are documented in the dated director report. A script or receipt alone is
not evidence that a person listened, that every word is correct, or that viewers
will enjoy the video. No automatic publishing, schedule change or commit occurs.
