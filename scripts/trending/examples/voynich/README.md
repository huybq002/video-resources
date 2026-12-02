# Voynich: evidence, not a claimed decipherment

Owner-commissioned bilingual scientific-mystery documentary. This is not market-selected
trend evidence and does not identify a language, writer or decoded word. One narrator
per language. Full scripts have 24 measured beats; portrait parts use [0,12), [12,24).
Duration follows content. VI Ngọc Linh and EN Emma are separate narration recordings.

Primary factual sources:
- [Current Yale highlight](https://beinecke.library.yale.edu/collections/highlights/voynich-manuscript): MS408 identity, unidentified author/script, scientific-material consistency with fifteenth-century manuscripts, six illustration-based sections, bookseller/namesake in 1912, undeciphered status in the consulted description.
- [Yale detailed catalog](https://pre1600ms.beinecke.library.yale.edu/docs/pre1600.ms408.HTM): physical structure and illustration sections. Its old dating estimate is not an exact scientific date.
- [McCrone materials report, 1 April 2009](https://library.yale.edu/sites/default/files/2026-06/voynich_analysis.pdf): page 1 was visually inspected; vellum and brown-black writing. Do not claim the whole scanned report was OCR-read or all chemistry verified.

The withheld-page test, consistency and replication are original explanations of
testing principles, explicitly labeled illustrations. They are not reported successful
Voynich experiments. The mark→sound→word→meaning chain illustrates one proposed
reading method; it is not a claim that every writing system is strictly phonetic.
“No accepted reading” means the checked Yale description still calls it undeciphered;
it does not mean an exhaustive review of every recent claimed solution.

Authentic manuscript pictures come from public-domain Yale scans rehosted in
[Archive item voynich_MS_408](https://archive.org/details/voynich_MS_408), whose metadata
carries Public Domain Mark 1.0. The source PDF MD5 is pinned in `fetch_sources.py`.
The asset ledger records PDF page indices, not invented manuscript folio numbers.
Original SVG layouts, arrows and abstract geometric tokens do not reconstruct glyphs.

Rebuild (Python environment with existing project dependencies plus `pymupdf`):

```bash
python scripts/trending/examples/voynich/fetch_sources.py
python scripts/books/video.py prepare --summary scripts/trending/examples/voynich/summary-vi.json --project outputs/voynich/vi/youtube/project
python scripts/books/video.py prepare --summary scripts/trending/examples/voynich/summary-en.json --project outputs/voynich/en/youtube/project
python scripts/trending/episodes/voynich.py
python scripts/books/video.py render --project outputs/voynich/vi/youtube/project
python scripts/books/review_edits.py --project outputs/voynich/vi/youtube/project
```

Repeat render/review for the other five staged editions. Picture-only revisions run
only the composer and preserve master narration. Exact PCM excerpt verification is
part of staging. Browser/encoded frames and integrity gates are evidence, not a
claim of continuous listening, perfect direction or future audience retention.

`captions.py` now balances a wrapped sentence tail across its previous caption
instead of flashing one word alone. Deliberate short sentences retain their boundary.
Regression checks: `python scripts/trending/test_captions.py`. Independent final bundle
check: `python scripts/trending/examples/voynich/verify.py` after all six renders/reviews.
