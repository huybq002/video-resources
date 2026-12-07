# Commissioned magnetar explainer

Authoring script: `author.py`; native episode: `../../episodes/magnetar.py`.
Primary sources and viewed visual evidence are cached under
`outputs/magnetar/research/`; source/crop usage hashes under `media/manifest.json`.
NASA concepts are labeled as artwork, never surface photographs or measured field
maps. The film has no people and is not market-selected.

Prepare the localized master summaries using the normal `scripts/books/video.py
prepare` entry point, then run `scripts/trending/episodes/magnetar.py` to compose
all six native editions. The script assembles exact-PCM portrait halves from the
measured master cues. It refuses narration drift against production-plan.json.
Review actual speech using `review_audio.py`, native scene-graph browser checks,
source-backed prototypes and all native layout/contrast checks before mass render.

For each edition run the ordinary render, then apply the original episode piano
with `scripts/trending/episodes/magnetar_piano.py --root outputs/magnetar --language
vi --edition youtube` (substitute language/edition). Re-run video verification,
delivery and review_edits after piano remuxing. Ordinary render restores default
music, so piano must be reapplied after any picture revision.

View the actual encoded action/transition samples, record truthful observations
bound to the current MP4, and fix any visual failures. `verify.py --root
outputs/magnetar` independently checks all six sources/audio/native sizes, exact
excerpts, score, full decoding, delivery and viewed-frame integrity. Only after
actual editorial review and independent verification may `package.py` create the
six-MP4 ZIP and verify archive CRC and every entry SHA256. The completed dated
director report records rejected iterations, actual scope and limits; counts are
not artistic approval or continuous listening.
