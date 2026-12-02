# Còn duyên, hai người có quay lại?

Original commissioned fiction about Nhi and An after a breakup. The scarf, empty
chair, rain shelter and closed threshold are story-specific, not replacement stock
scenes for other topics. Neither the narration nor the studies predict an individual
reunion or establish fate. No current-trend claim is made for this owner-selected topic.

`research.json` records live Crossref publisher-deposited abstracts, access limits
and two DOI links. Full papers were not reviewed. The scripted factual statements
stay within the abstracts: breakup/self-concept/distress, and an observational
association between relationship cycling and distress.

`summary-{vi,en}.json` are independently voiced landscape masters. Each has 26 beats.
`short-{1,2}-{vi,en}.json` cover contiguous master beat ranges [0,13), [13,26),
retaining verbatim narration and complete local endings. Their audio is exact PCM
excerpts plus measured silent holds. Duration follows the measured narration, not
an eight-minute quota. This is a commissioned trial, outside the scheduled market job.

```bash
python scripts/books/video.py prepare --summary scripts/trending/examples/after-breakup/summary-vi.json --project outputs/after-breakup/vi/youtube/project
python scripts/books/video.py prepare --summary scripts/trending/examples/after-breakup/summary-en.json --project outputs/after-breakup/en/youtube/project
python scripts/trending/episodes/after_breakup.py --root outputs/after-breakup --gsap /path/to/gsap.min.js
python scripts/trending/verify_ensemble.py outputs/after-breakup/vi/shorts/part-02/project
python scripts/books/video.py render --project "$PWD/outputs/after-breakup/vi/youtube/project"
python scripts/books/review_edits.py --project "$PWD/outputs/after-breakup/vi/youtube/project"
```

Repeat render/review for both masters and all four native portrait parts. The
browser checker resolves existing `motion`/runner Playwright dependencies or an
explicit PLAYWRIGHT_MODULE. It does not install packages or render the production
video. Render/extraction success is not viewer/director approval. Review actual
encoded actions, close framing, weather occlusion, supported cups and scene cuts.
See the dated director report for actual completed checks and remaining limits.

The current narrative revision uses one indirect third-person storyteller per language.
Ngọc Linh is the VI voice candidate; rejected Thiện Minh / Anh Khôi is blacklisted.
Pictures use simple original Nhi/An identities. Current review iterations are kept in
outputs/after-breakup-v4 through -v7; intermediate exports are not interchangeable
with the final reviewed delivery. The dated style/voice report identifies completed
files and exact review limits. See the psychology YouTube study for public reference
sampling; this owner-selected story is not certified as a current market trend.
