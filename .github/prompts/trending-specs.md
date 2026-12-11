# Trending job: write the four video specs

The research step already put four tasks in `tasks/trending/` (today's date, `status: needs-spec`), one per video type:
moneyinmono (diorama pack), nolledge (nolledge pack), bee (bee pack), taichinh (taichinh pack).
Each task names the best trending idea and the source videos with their view counts.

For EACH task write `specs/trending/DATE/<type>.json`, then run
`python3 scripts/trending/job/specs.py check specs/trending/DATE/<type>.json` until it prints `ok: ready to render`.
If a source theme is already covered by a video in `scripts/trending/*/examples/`, take the next-ranked source from the task instead and say so in `idea.why`.

## Rules (hard)
- ORIGINAL script and numbers. Never copy a source's words or footage. No real person, company, brand, news event or case.
- Example numbers only, round, and the video says so; education, not advice, no promise of returns (see `data/platform-policy.md`).
- Narration is plain text for TTS: spell out numbers in words, one idea per cue/beat. English for moneyinmono and nolledge, Vietnamese for bee and taichinh.
- Vietnamese videos end with `Theo dõi Huy Ba Bit để học thêm nhiều điều hay.`
- Do not set a voice. The content rule picks it and the blacklists (`tiktok/voices_*.json`) stay in force.

## Formats (the pack scene list is fixed; text, numbers and order inside it are yours)
Common: `type`, `language`, `idea: {title, why, evidence: [{url, views}]}`.
- moneyinmono (fixed 60.5 s picture, beats at 0.6, 7.5, 15, 25, 36, 46, 56.5 s): `params: {monthly, currency, text: {chip_l, chip_r, car_values[8], end_save, hook[2], verdict[2], caps[7]: [at, text] with at -1 = end}}`,
  `cues: [{at, text}]` (6+ cues, in order, each must be speakable before the next starts, last `at` <= 58.5).
  Example: `scripts/trending/diorama/examples/loan-vs-save/cues_en.json`.
- nolledge (fixed 47 s picture): `params: {amount, rate, currency, text: {intro[5], years[10], outro[7], ...}}`, `cues` like above (last `at` <= 45).
  Example: `scripts/trending/nolledge/examples/savings-bucket/cues_en.json`.
- bee / taichinh: `script` = the pack's script.json (beats with scene + fields + `narration`; the last beat is the outro).
  Examples: `scripts/trending/bee/examples/*/script.json`, `scripts/trending/taichinh/examples/*/script.json`. Scene field lists: `NEED` in `scripts/trending/job/specs.py`.
