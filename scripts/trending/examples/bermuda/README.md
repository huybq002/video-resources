# Bermuda: physics, exposure and evidence

Commissioned bilingual maritime explainer, not a claim of current market demand.
One narrator per language, 28 beats. VI Ngọc Linh and EN Emma metadata; no acoustic
approval is inferred. Native wide masters and portrait [0,14), [14,28) excerpts
preserve the exact master PCM. Duration follows measured speech.

Sources are bound in every summary and shot plan. NOAA's Bermuda page is an agency
explanation originally posted in 2010, not a newly analyzed accident database.
NCEI explains local magnetic declination; zero declination is alignment, not compass
malfunction. NOAA describes the Gulf Stream and rogue-wave mechanisms. OpenStax
supports buoyancy. May & Monaghan (2003), DOI 10.1119/1.1582187, was checked through
the publisher-deposited Crossref abstract; full AIP access returned 403. Its North
Sea motivation and conditional floating-body result do not establish a Bermuda case.
No unreviewed experiment dimensions, hydrate geography or historical incident cause
are asserted. See outputs/bermuda/research/source-ledger.json for retrieval hashes.

All ships, coastlines, routes, weather, records and wave plots are original SVG
illustrations. No AIS records, actual traffic counts, observed Bermuda compass angles,
accident reconstructions, laboratory footage or full CFD are generated. The two sine
components have an exact plotted sum in arbitrary model units; this is not a forecast.
The ocean scenes are distinct from the previous manuscript documentary and breakup.

```bash
python scripts/books/video.py prepare --summary scripts/trending/examples/bermuda/summary-vi.json --project outputs/bermuda/vi/youtube/project
python scripts/books/video.py prepare --summary scripts/trending/examples/bermuda/summary-en.json --project outputs/bermuda/en/youtube/project
python scripts/trending/episodes/bermuda.py
python scripts/books/video.py render --project outputs/bermuda/vi/youtube/project
python scripts/books/review_edits.py --project outputs/bermuda/vi/youtube/project
```

Repeat render/review for the remaining five editions. View actual encoded frames
before writing hash-bound editorial observations. `verify.py` then independently
checks all six productions, delivery alternatives, exact PCM excerpts, native sizes,
source cache hashes, complete direction sampling and full audio/video decoding.
Neither extraction nor verification establishes artistic approval, continuous listening
or audience results. Silent motion studies remain diagnostics, never narrated exports.
Picture-only work must not regenerate voice. No schedule, commit or posting is enabled.

Owner soundtrack revision: use original solo acoustic piano, not the default synthetic
book bed. `scripts/trending/episodes/bermuda_piano.py` writes sparse curious opening,
clear explanatory phrases, a careful laboratory question, wave energy and a quiet
resolution against measured narration cues. It uses Alexander Holm's Salamander
Grand Piano samples (CC BY 3.0); cached source/license hashes are in
`outputs/bermuda/music/sample-license.json`. Include the supplied music attribution
in the publishing description. No existing song is reused.

After ALL six picture renders, run the piano command once; `video.py render` otherwise
replaces the bed with its legacy default. Then rerun delivery and encoded-frame review
for every edition before independent verification. The piano command verifies identical
encoded video payload and narration-file hashes across its audio-only remux. Portrait
music is excerpted from the master's composition, with native part fades.

```bash
python scripts/trending/episodes/bermuda_piano.py
python scripts/books/delivery.py --project outputs/bermuda/vi/youtube/project
python scripts/books/review_edits.py --project outputs/bermuda/vi/youtube/project
```

Repeat the final two commands for all six editions. Acoustic approval is not inferred
from waveform, loudness, sample provenance or successful decoding.
