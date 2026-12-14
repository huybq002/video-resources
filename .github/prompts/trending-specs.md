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
set `"engine": "scenegen"` and write `scenegen` (a scene script: `palette`, `lang` = the type's language, `note`, `beats`) instead of `params`. NO `cues` and no times.
EACH TYPE HAS ITS OWN LOOK, set by `scenegen.palette` (must equal `palette` of the type in `data/trending-types.json`; `specs.py check` rejects another). The four types are NOT one style:
- moneyinmono = `dio`: a BRIGHT toy room (sky-blue striped wall, bunting, two warm lamps, wooden floor), coloured stick people, the caption is a plaque hanging from strings. Compose TWO people (e.g. figure `color` default white and one `green`) with the same money and two choices; objects between them; year/amount counters.
- nolledge = `nol`: bright white paper, thick black line drawing with bright colour fills, a sun, clouds, a green hill with ONE horizon line, a lone figure acting out ONE metaphor. The caption is ONE huge keyword (1-2 words) with a tiny kicker in `sub` (letter-spaced). No subtitles.
- bee = `bee`: cream squared notebook paper, navy title top-left with a yellow marker on its last line, one hand-drawn diagram that builds step by step (receipt, calendar, bars, checklist, chart), ONE karaoke word at the bottom. Vietnamese.
- taichinh = `taichinh`: cream news-hook infographic, big coloured headline with marker, big illustrated cards/objects (gift, piggy, bag, scale, pie, calendar, phone, receipt) and NO stick figures, karaoke in an orange pill banner at the bottom. Vietnamese.
THE STICK FIGURE IS NOT A TEMPLATE FIXTURE. Do not put the same figure in every beat (the references do not): bee and taichinh are mostly diagram/cards, bee may show a figure in at most 40% of the beats (hook, one reaction, the end) and never `life: "all"`, taichinh has none; moneyinmono keeps two people but they WALK (`move`) to the objects and react; nolledge's lone figure always does something (walks to the drawing, points, climbs) and some beats are pure drawing (`fade` it, bring a new one later). `qa.py` rejects a figure standing in place for more than 4 beats.
The 16:9 video is NOT the 9:16 one with a side panel: the engine lays the same scene out across the wide frame (x is spread, caption on top or top-right), so write x in 150..930 and keep objects at least 250 apart.
Read the docstring of `scripts/trending/scenegen/scenegen_pack.py` and the full examples `scripts/trending/scenegen/examples/{coffee-vs-invest,bee-demo,taichinh-demo}.json`.
The video is NARRATION-DRIVEN: the voice is made first, sentences back to back, and each beat lasts exactly as long as its sentence. The narrator never waits for the picture.
How to do it well:
1. Pick ONE visual metaphor the viewer understands without sound (a tree that grows, a bucket that leaks, a seesaw, two roads...). Not a reskin of an earlier video.
2. 8-16 beats; each beat has `say` = ONE short sentence (<= 22 words, a spoken phrase, no filler), `caption` = the 2-5 words to remember (<= 46 characters). Vietnamese: last beat `say` ends with "Theo dõi Huy Ba Bit để học thêm nhiều điều hay."
3. `t` in items/anims/anim is a FRACTION 0..1 of the beat (0.3 = 30% into the sentence); `d` is seconds. Put the new object on the word it illustrates. Total spoken length 20-90 s.
4. Several things happen in each beat (item pops, `pose` changes of the figure, `count`, `grow`, `move`, `burst`); the engine adds camera push, clouds, dots, karaoke subtitles, whooshes and a pop at least every ~0.85 s, so you never need to fill silence.
5. Keep objects apart (x/y in the 1080x1080 stage, y = the foot line; figures about 200 px wide, stacks 180, trees 250; bars: keep `grow` height <= 330) and `fade` a persistent object before a later beat needs its space.
6. Run `python3 scripts/trending/job/specs.py check specs/trending/DATE/TYPE.json`. It builds both formats, opens them in a browser and lists every problem
   (out-of-canvas or overlapping text, overlapping objects, dead stretches, unknown kinds). Fix the spec and re-run until `ok: ready to render`. Never skip a problem.
The job marks a scenegen video `needs_review` and saves a contact sheet (`TYPE-9x16-sheet.png`) next to it for a human look.

ALL VIDEOS ARE BRIGHT AND ILLUSTRATIVE: saturated colours, never a dark screen; show the idea with literal everyday props (a coffee `cup`, a shopping `cart`, a `wallet`, a `bank`, a `sprout`, a `phone`, a `house`) instead of abstract boxes and plain text, and give every beat 2-3 concrete drawn details. Objects: cup cart bank wallet sprout figure coin stack bar bucket bag tree house car clock tag counter box circle arrow text, plus scale (balance; `tilt` anim leans it), road (fork: `left`/`right` labels),
ladder, piggy, gift, phone, calendar, card, chart (`pts` 0..1, draws itself), magnifier, checklist (`items`, `grow` anim reveals rows), pie (`parts`), receipt (`items`).
Palettes: moneyinmono `cream`, nolledge `line`, bee `bee`, taichinh `taichinh`. For Vietnamese: captions in capitals, sub line lower case, brand outro
`THEO DÕI HUY BA BIT` / `để học thêm nhiều điều hay`, narration cue on the last beat ends with `Theo dõi Huy Ba Bit để học thêm nhiều điều hay.`
