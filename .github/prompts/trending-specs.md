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
- Vietnamese videos end with `Bấm theo dõi để học thêm nhiều điều hay.`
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

## STEP 0 (mandatory, all four types): ANALYSE THE IDEA, STORYBOARD IT, THEN BUILD IT
A video is never a template with new text. For every idea, in this order:
1. ANALYSE: write `scenegen.plan.analysis` = `insight` (the ONE thing it teaches, with the fact/number behind it), `audience`, `metaphor` (the visual idea that carries it: a scale, a race, a leaking bucket, a staircase, a subscription "vampire"... chosen for THIS idea, never the same as an earlier video), `twist` (what the viewer does not expect: the hook) and `difference` (how this video looks and plays unlike the previous ones).
2. CAST AND PROPS: `plan.cast` = people (name, role, the figure ids that draw them) and `plan.props` = every object (id, kind, purpose). Pick the objects the idea needs: a library kind, or invent one with `kind: "shapes"` (a custom prop drawn from rect/circle/ellipse/line/path/text primitives, see `scenegen_pack.shapes_svg`) when the library has none (a subscription remote, a loan contract, a thermometer...).
3. STORYBOARD: `plan.scenes` = 3-8 chapters, each with `title`, `goal`, `beats` (indexes, in order, covering every beat once), `visual` (what the frame looks like, DIFFERENT in every chapter) and `motion` (what moves).
4. ONLY THEN build the `beats` chapter by chapter so each one delivers its `goal`/`visual`/`motion`. Print the storyboard with `python3 scripts/trending/job/specs.py storyboard specs/trending/DATE/TYPE.json` and re-read it against the pictures.
`specs.py check` enforces it (specs dated 2026-12-19 or later): missing/short analysis, a prop or figure in the plan that is not drawn, a spoken noun (coffee, card, thẻ, xe...) with no object in that beat, scenes that do not cover the beats, and a picture that is >93% the same composition (objects, animation verbs, sets) as an earlier video of the same type or reuses its metaphor.
Each type keeps its reference look (moneyinmono diorama, nolledge `mc` sets, bee notebook, taichinh news cards) but the SCENES, OBJECTS, CAST and CHOREOGRAPHY must be invented for the idea: vary where it happens (`set` per beat in `mc`), who is on screen, which objects tell the story, how the numbers move (count, grow, tilt, move, burst), not only the words.

## Idea-specific scenes (engine: scenegen) - use it for ALL four types (moneyinmono, nolledge in English; bee, taichinh in Vietnamese)
The fixed packs (loan-vs-save diorama, bucket with a hole) are only for numbers-only variations. A NEW idea gets its OWN scenes:
set `"engine": "scenegen"` and write `scenegen` (a scene script: `palette`, `lang` = the type's language, `note`, `beats`) instead of `params`. NO `cues` and no times.
EACH TYPE HAS ITS OWN LOOK, set by `scenegen.palette` (must equal `palette` of the type in `data/trending-types.json`; `specs.py check` rejects another). The four types are NOT one style:
- moneyinmono = `dio`, SILENT (no voice at all, like @moneyinmono): set `"silent": true` in `scenegen`; beats have NO `say` and NO `caption`, only `d` (seconds, 4-6; the whole video 55-70 s) and the picture is ONE continuous two-sided diorama: two label boxes on top (`SPEND` / `INVEST`, `RENT` / `BUY`...), a `counter` with `fmt: "YEAR %d"` counting up one year per beat, two figures and two piles/objects that change every year (all with `life: "all"` and animated from later beats via `target`), a `SAVED $%d` counter per side, and a two-line `text` end card (the first line plain, the second the result). Words appear only in labels, counters and the end card. The sound is a bass-heavy beat plus a typed sound for every coin / move / pop (generated by `scenegen/sound.py`). See `specs/trending/2026-12-17/moneyinmono.json`.
- nolledge = `mc` (MoneyChoices-style, upgraded): TWO-PERSON COMPARISON, 37-52 s, 94-140 words. Script formula: hook with a twist + a number -> name both people and the same start amount -> person A acts -> "meanwhile" person B acts -> time jump (a `counter` with `pill: true`, `fmt: "MONTH %d"`) -> results in numbers -> a one-line lesson -> an A-or-B question. Every beat uses `set` (the persistent one is `split`), two `kid` figures (x=270 / 810, `s` 1.2, `life: "all"`, different hoodies/skin/hair), two `cash` cards (y=300) that `count`, a yellow `pill` title on beats with `"title": true`, tags at y=415-432. The numbers MUST come from a model you can show (compound interest, loan amortisation) and be consistent between narration, cards and tags; put `EXAMPLE NUMBERS. ... NOT FINANCIAL ADVICE.` in `note`. The old `nol` look (lone stick figure) is retired for this type. `qa.py` checks every spoken noun (coffee, car, phone, house...) has a drawn object in that beat. Examples: `scripts/trending/scenegen/examples/mc-{card-debt,start-early,emergency-fund}.json`, scripts in `mc-scripts.md`, numbers in `mc_scripts_model.py`.
- bee = `bee`: cream squared notebook paper, navy title top-left with a yellow marker on its last line, one hand-drawn diagram that builds step by step (receipt, calendar, bars, checklist, chart), ONE karaoke word at the bottom. Vietnamese.
- taichinh = `taichinh`: cream news-hook infographic, big coloured headline with marker, big illustrated cards/objects (gift, piggy, bag, scale, pie, calendar, phone, receipt) and at most ONE recurring kid character that only reacts (max 40% of the beats, never `life: "all"`), karaoke in an orange pill banner at the bottom. Vietnamese.
EVERY TYPE NOW USES THE KID CHARACTER (round head, big eyes, hoodie) instead of the stick figure: give each person their own `hoodie` (green|red|blue|purple|yellow|teal|navy), `hairstyle` (spiky|flat|bowl), `hair` colour and `skin` (light|tan|brown|deep) so two people never look alike; poses idle|cheer|shrug|sad|point|think|shock|wide|hold. It is wider than the old stick figure: use `s` 0.75-1.2 and keep figures >= 300 px apart (qa.py checks cut-off and overlap). Old committed specs written for stick figures are history and are not re-validated.
THE FIGURE IS NOT A TEMPLATE FIXTURE. Do not put the same figure in every beat (the references do not): bee and taichinh are mostly diagram/cards, bee may show a figure in at most 40% of the beats (hook, one reaction, the end) and never `life: "all"`, taichinh has none; moneyinmono keeps two people but they WALK (`move`) to the objects and react; nolledge's lone figure always does something (walks to the drawing, points, climbs) and some beats are pure drawing (`fade` it, bring a new one later). `qa.py` rejects a figure standing in place for more than 4 beats.
The 16:9 video is NOT the 9:16 one with a side panel: the engine lays the same scene out across the wide frame (x is spread, caption on top or top-right), so write x in 150..930 and keep objects at least 250 apart.
Read the docstring of `scripts/trending/scenegen/scenegen_pack.py` and the full examples `scripts/trending/scenegen/examples/{coffee-vs-invest,bee-demo,taichinh-demo}.json`.
The video is NARRATION-DRIVEN: the voice is made first, sentences back to back, and each beat lasts exactly as long as its sentence. The narrator never waits for the picture.
How to do it well:
1. Pick ONE visual metaphor the viewer understands without sound (a tree that grows, a bucket that leaks, a seesaw, two roads...). Not a reskin of an earlier video.
2. 8-16 beats; each beat has `say` = ONE short sentence (<= 22 words, a spoken phrase, no filler), `caption` = the 2-5 words to remember (<= 46 characters). Vietnamese: last beat `say` ends with "Theo dõi Huy Ba Bit để học thêm nhiều điều hay."
2b. ILLUSTRATE EVERY NOUN. Each concrete thing the narration names (a coffee, a phone, a house, a suitcase, a card) must be a visible object in that beat, never only in the caption; a viewer must not hear "coffee" and see no coffee. Available objects include `coffee` (takeaway cup, `home: true` = mug), `suitcase`, `cup`, `phone`, `bag`, `gift`, `stack`, `coin`; if one is missing, add a kind to scenegen before writing the spec. The `mc` look (bright MoneyChoices-style sets, `kid` characters, `set`/`sign` per beat) is in `scripts/trending/scenegen/sets.py`; example `scripts/trending/scenegen/examples/mc-demo.json`.
3. `t` in items/anims/anim is a FRACTION 0..1 of the beat (0.3 = 30% into the sentence); `d` is seconds. Put the new object on the word it illustrates. Total spoken length 20-90 s.
4. Several things happen in each beat (item pops, `pose` changes of the figure, `count`, `grow`, `move`, `burst`); the engine adds camera push, clouds, dots, karaoke subtitles, whooshes and a pop at least every ~0.85 s, so you never need to fill silence.
5. Keep objects apart (x/y in the 1080x1080 stage, y = the foot line; figures about 200 px wide, stacks 180, trees 250; bars: keep `grow` height <= 330) and `fade` a persistent object before a later beat needs its space.
6. Run `python3 scripts/trending/job/specs.py check specs/trending/DATE/TYPE.json`. It builds both formats, opens them in a browser and lists every problem
   (out-of-canvas or overlapping text, overlapping objects, dead stretches, unknown kinds). Fix the spec and re-run until `ok: ready to render`. Never skip a problem.
The job marks a scenegen video `needs_review` and saves a contact sheet (`TYPE-9x16-sheet.png`) next to it for a human look.

ALL VIDEOS ARE BRIGHT AND ILLUSTRATIVE: saturated colours, never a dark screen; show the idea with literal everyday props (a coffee `cup`, a shopping `cart`, a `wallet`, a `bank`, a `sprout`, a `phone`, a `house`) instead of abstract boxes and plain text, and give every beat 2-3 concrete drawn details. Objects: cup cart bank wallet sprout figure coin stack bar bucket bag tree house car clock tag counter box circle arrow text, plus scale (balance; `tilt` anim leans it), road (fork: `left`/`right` labels),
ladder, piggy, gift, phone, calendar, card, chart (`pts` 0..1, draws itself), magnifier, checklist (`items`, `grow` anim reveals rows), pie (`parts`), receipt (`items`).
Palettes: moneyinmono `cream`, nolledge `line`, bee `bee`, taichinh `taichinh`. For Vietnamese: captions in capitals, sub line lower case, outro
`BẤM THEO DÕI` / `để học thêm nhiều điều hay`, narration cue on the last beat ends with `Bấm theo dõi để học thêm nhiều điều hay.`
