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

## Idea-specific scenes (engine: scenegen) - use it for ALL four types (moneyinmono, nolledge in English; bee, taichinh in Vietnamese)
The fixed packs (loan-vs-save diorama, bucket with a hole) are only for numbers-only variations. A NEW idea gets its OWN scenes:
set `"engine": "scenegen"` and write `scenegen` (a scene script) plus `cues`, instead of `params`.
Read the docstring of `scripts/trending/scenegen/scenegen_pack.py` for the format and `scripts/trending/scenegen/examples/coffee-vs-invest.json` for a full example.
How to do it well:
1. Pick ONE visual metaphor for the idea that a viewer understands without sound (a tree that grows, a bucket that leaks, a seesaw, two roads...). Not a reskin of an earlier video.
2. One beat per narrated sentence, `beats[].at` within 1.5 s of its cue. Caption = the 2-5 words the viewer should remember (max 46 characters).
3. Something new on screen at least every 1.2 s: items with `t`, `anim` and `anims` (pop, grow, count, move). Use `life: "all"` only for characters that stay.
4. Keep objects apart (x/y in the 1080x1080 stage; figures about 200 px wide, stacks 180, trees 250) and end a persistent object (`fade`) before a later beat needs its space.
5. Run `python3 scripts/trending/job/specs.py check specs/trending/DATE/TYPE.json`. It builds both formats, opens them in a browser and lists every problem
   (out-of-canvas or overlapping text, overlapping objects, dead stretches, unknown kinds). Fix the spec and re-run until `ok: ready to render`. Never skip a problem.
The job marks a scenegen video `needs_review` and saves a contact sheet (`TYPE-9x16-sheet.png`) next to it for a human look.

Objects: figure coin stack bar bucket bag tree house car clock tag counter box circle arrow text, plus scale (balance; `tilt` anim leans it), road (fork: `left`/`right` labels),
ladder, piggy, gift, phone, calendar, card, chart (`pts` 0..1, draws itself), magnifier, checklist (`items`, `grow` anim reveals rows), pie (`parts`), receipt (`items`).
Palettes: moneyinmono `cream`, nolledge `line`, bee `bee`, taichinh `taichinh`. For Vietnamese: captions in capitals, sub line lower case, brand outro
`THEO DÕI HUY BA BIT` / `để học thêm nhiều điều hay`, narration cue on the last beat ends with `Theo dõi Huy Ba Bit để học thêm nhiều điều hay.`
