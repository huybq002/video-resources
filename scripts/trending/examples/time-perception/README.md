# Vì sao ta thấy thời gian trôi nhanh hơn khi già đi?

Owner-commissioned Vietnamese explainer, not market-selected trend evidence.
Original native portrait diagrams; one Ngọc Linh narrator using local VieNeu v3turbo.

`summary.json` contains the narration and primary-source DOI links; `research.json`
retains publisher-deposited metadata retrieved through Crossref on 2026-12-02.
Wittmann & Lehnhoff (2005) reports small-to-moderate age effects (at most 10% of
variance), with methodological limits. It does not measure five-year-olds or establish
a fourfold perceptual difference. 20% / 5% = 4 is arithmetic only.
Avni-Babad & Ritov (2003) reports shorter remembered duration under routine versus
nonroutine conditions and a reversal for prospective judgments. Its abstract was
also retrieved from OpenAlex. Memory cards and everyday examples are conceptual
illustrations, not measured data or a guaranteed intervention.

Prepare and compose:

```bash
python3 scripts/trending/examples/time-perception/author.py --summary
python3 scripts/books/video.py prepare --summary scripts/trending/examples/time-perception/summary.json --project outputs/time-perception/vi/tiktok/project --voice 'Ngọc Linh'
python3 scripts/trending/examples/time-perception/author.py
python3 scripts/books/video.py render --project outputs/time-perception/vi/tiktok/project
python3 scripts/books/review_edits.py --project outputs/time-perception/vi/tiktok/project
```

`author.py` composes against real measured narration; it cannot substitute silent
fixtures. Shared SVG primitives are reused; the proportions, diagrams and motion
are authored for this topic. No image-generation service or competitor assets.
Local runner uses /tmp/voynich-venv and /tmp/voynich-bin for dependencies/ffprobe.
No publication, schedule changes, commits or modification of existing productions.
