# AGENTS.md — project context for AI agents

Read this file instead of exploring the repo. It is accurate as of 2026-11-15. If code contradicts it, trust the code and fix this file.

## Book-summary workflow (2026-11-27)
The same workflow now offers `genre=book-summary` (default, including schedule) or
`genre=storytelling` (Vietnamese fiction: situational comedy or speculative drama). The router is
`.github/prompts/tiktok.md`, registry `tiktok/genres.json`, first story script/shot plan
`tiktok/examples/san-sale.json`; see `tiktok/README.md`. Storytelling authors full-frame
HyperFrames character animation with its own prompt; the book composer rejects this genre.
Both modes share VieNeu prepare/render/delivery and outputs/books/current/ artifacts.
format=youtube supports native 1920×1080 book editions (8–12 minutes); default TikTok
is 1080×1920. render invokes scripts/books/score.py for original music ducked under
speech, preserving approved narration. All video alternatives carry the same mix.
The four-part Nhà giả kim and continuous YouTube scripts live in books/examples/nha-gia-kim/.
Hoàng tử bé adds a second four-part/continuous edition in books/examples/hoang-tu-be/,
with prince_scenes.py and split_series.py. voices.py selects local voices by script tone
when no explicit voice is supplied, and writes voice.json; see tiktok/references/vieneu-voices.md.
Cloud v4 catalogue names are distinct from the local v3turbo engine used by this job.
`.github/workflows/book-summary.yml` is an independent Vietnamese TikTok pipeline using native 1080x1920 HyperFrames and VieNeu v3turbo exclusively. See `books/README.md`. Hezb Stories fiction-only/three-lane/16:9 constraints do not apply: real book titles/authors and sourced original summaries are intentional. Results are workflow artifacts for manual review, without social upload or commits.
`scripts/books/video.py render` also invokes `delivery.py` to export standalone MP3, MP4/MP3 and WebM/Opus alternatives with a checked delivery manifest; the workflow rechecks it independently. `scenic.py` handles character acting and `exterior.py` contains layered exterior sets for the example. Update these tools and the job prompt when improving the example; picture-only revisions must reuse approved narration.
Book videos show book/author, series part, story headings and narration captions. Do not burn in voice/tool/AI labels, generic slogans, beat counters or production footers; keep disclosure/spoiler notices in the publishing caption.

## What this is
Automation for a YouTube channel ("Hezb Stories", English, US/UK/AU market): animated stick-figure short films about decisions and their cost (money, psychology, invented mysteries). A nightly GitHub job researches the market, writes a story, voices it, directs and renders the picture in both 16:9 and 9:16 with the pinned kaomei/stickman-video-director runtime (one of its visual styles), and prepares a publishing pack. The owner only reviews and posts. Owner works in Vietnamese; narration language comes from `channel.json` (`lang`, now `en`).

## Layout
| path | what |
|---|---|
| `channel.json` | the only file the owner edits: niche, topics, seed keywords, hard rules |
| `.claude/skills/hezb-story/` | **how a video is made**: story script (`stories/<id>.json`), voice, directing the stickman runtime, style choice, approval |
| `stickman/lock.json`, `scripts/stickman/` | the pinned stickman-video-director runtime (MIT) + `install.sh`, `narrate.py` (voice + timing), `assemble.py` (project.json, sound, validate, render) |
| `scripts/media/` | `score.py` (room tone per place, original score), `sfx_bank.py`, `director_pass.py`, `make_metadata.py`, `upload_youtube.py` |
| `.claude/skills/{claude-youtube,html-thumbnail,video-thumbnail}/` | strategy/SEO, HTML thumbnails (no API), Gemini thumbnails |
| `tools/code2video/` | Python app; the night job uses its TTS (edge-tts voices, VieNeu for vi, `direction_prosody`) |
| `scripts/` | night-job helpers: `research_youtube.py`, `policy_check.py`, `make_publish_pack.py`, `publish_release.py`, `verify_bundle.py`, `approve_demo.py`, `skill_hash.py` |
| `.github/workflows/` | `night-job.yml` (00:00 UTC+7, nine crons 09:17-17:17 UTC because GitHub starts them up to ~9 h late; a run starting after 22:45 UTC does nothing), `autofix.yml`, `build-image.yml`, `claude.yml`, `research-check.yml` |
| `data/` | `ideas.md` backlog, `learnings.md`, `known-issues.md` (read before any fix), `platform-policy.md`, `approval.json`, `thumbnail-results.csv` |
| `tasks/{pending,done}`, `outputs/<id>/`, `reports/YYYY-MM-DD.md` | task queue, results (videos go to GitHub Releases, not git), morning report |
| `Dockerfile` | prebuilt runner image (ghcr `video-resources-runner`); rebuild via "Build runner image" when tools/deps change |

Read `README.md` and `tasks/README.md` only for operations detail.

## Video pipeline (2026-11-15, owner decision)
The old HyperFrames generator (preset 3D sets, stick rigs, `spec.json`) was removed from main; it is kept on the branch
`backup/pre-stickman-director-2026-11-15`.

1. **Story** `stories/<id>.json` (`.claude/skills/hezb-story/references/story-schema.md`): style, cast with a look, scenes
   with a story-specific `place`, acted lines (`emote`). Gate: `.claude/skills/hezb-story/scripts/lint_story.py` +
   `scripts/policy_check.py spec`.
2. **Voice** `scripts/stickman/narrate.py story outputs/<id>/voice` -> `narration.wav` + `timing.json` (line/scene times,
   one-line captions). Natural pace; the picture follows the voice.
3. **Picture** the night job directs it: `outputs/<id>/shots-16x9.json` / `shots-9x16.json` written against the runtime's
   references (`$STICKMAN/references/`), with its own SVG drawings in `assets`.
   `scripts/stickman/assemble.py` writes the runtime's `project.json` (adds captions, room tone, score, sfx), runs
   `validate` and renders.
4. **Check** `scripts/verify_bundle.py bundle|video` (+ `scripts/media/director_pass.py`), publishing pack, Release.

Styles: `stickman/lock.json` `enabled_styles` (B1, B2, B3: code-drawn, no paid API). A1-A6, B4, B5 and B6 need an image or
video generation API and are off until a key is added. Each style is approved once
(`python scripts/approve_demo.py --style B3 --demo <url>`); `data/approval.json` `styles`.

## Commands
```bash
bash scripts/stickman/install.sh                                # pinned runtime into .cache/stickman-director (image: /opt/stickman-director)
python3 .claude/skills/hezb-story/scripts/lint_story.py stories/<id>.json
python3 scripts/stickman/narrate.py stories/<id>.json outputs/<id>/voice [--dry-run]
python3 scripts/stickman/assemble.py --story stories/<id>.json --voice outputs/<id>/voice --shots outputs/<id>/shots-16x9.json --ratio 16:9 --out outputs/<id>/landscape [--check | --seconds 20]
python3 scripts/media/director_pass.py outputs/<id>/landscape/output.mp4
python3 scripts/skill_hash.py                                   # approval fingerprint
```

## Rules and gotchas
- **Night volume** (`channel.json` `night`): every run writes >= 3 new ideas dated tonight into `data/ideas.md` (`scripts/plan_night.py check-ideas` gates it) and makes >= 2 videos; each video's length is chosen per idea inside `night.duration_range_min` (1-8 min), and `plan_night.py budget --durations a,b` checks they fit before `$DEADLINE_EPOCH`. A scheduled run GitHub starts after the 22:45 UTC window (up to 05:00 UTC) catches up with a 5 h budget instead of doing nothing.
- **Lint gate:** `scripts/verify_bundle.py bundle` fails while any story-lint WARNING is open or the runtime's validate has not passed (`--max-warnings N` to override, must be justified in the report).
- **Approval gate:** `skill_hash.py` hashes the skill's scripts/assets/references/SKILL.md and `tools/code2video/src` (not examples). Any change there invalidates `data/approval.json`, so the next night makes a short demo; the owner runs `scripts/approve_demo.py` after reviewing. Rebuild the runner image after skill changes.
- Content policy (`scripts/policy_check.py`, `data/platform-policy.md`): fiction only, invented names, no real people/brands/prices, no advice or returns, no graphic violence, AI disclosure in the publish pack.
- Nothing reaches `main` without the owner: improvements go to branch `improve/YYYY-MM-DD` via PR. Commit only when asked. Commit messages end with the attribution line from the session reminder.
- Render cost ≈ 7 s per video-second per cut at 30 fps. Do not claim a render, audio or alignment exists unless you ran it.
- Don't open generated HTML/SVG/SRT to "check" them: run lint/validate and look at snapshots.
- Characters: full stick figures, no long trousers (`bottom` none/shorts/skirt). Hero wears a colour no extra wears.
- Windows-era notes in SKILL.md (Git Bash paths) don't apply on this Linux box.

## Known visual weak spots (open work)
Fixed 2026-11-09: a seat facing away from the camera (back-wall desk, audience rows) is drawn from behind (engine `sit` dir `"b"`, `back_sit()` in build_project: feet on the floor, figure clipped at the seat); lying on a sofa rests on the cushion; meeting podium/screen sit at the back wall and the presenter stands behind the podium (catalog `stand="behind"`, legs clipped; `via="podium"` sends "presents the slides" there); abstract places (mind/dream/memory/void) become the `void` style (dark stage, one light pool, named objects, dream/flashback grade); WEAK synonyms ("tea", "notes", "screen", "stage"...) count only as plain nouns, idioms stripped (`catalog.WEAK`, `IDIOMS`). Fixed 2026-11-10: a close-up on someone seated from behind switches them to profile (reverse angle); a sleeper in a bed lies under a cover drawn over the body (`blanket` in build_project, bed colour from `anchors` `c`); a profile sitter rests the hands on the lap (engine `sit`); props come from nouns too ("A message lights up the screen" -> phone; `autofill` prop check uses `noun=True`); `policy_check.py spec` fails a spec that repeats one of the last 8 in `specs/` (inauthentic-content policy of 16 July 2026). Motion 2026-11-10: `use:<act>@<object>` walks the hero in from the side when the object is new in the scene, then acts (turned to it); reach/point have anticipation + overshoot; a line with no verb match that names an object with a `use` affordance uses it (generic fallback in `autofill.beats`); the room window is a synthetic anchor (`sets._win`, `anchors.compute`) so "looks out the window" stands at it. Remotion / Motion Canvas were evaluated and NOT adopted (the weak part is the rig/poses, not the renderer; Remotion is free only for <=3 people; Motion Canvas has no headless render, Revideo fork does). Still open: **close-up zoom on a small seated figure at the back of a room does not render** (data has zoom 2.2-2.6, the snapshot stays wide; reproduced on HEAD 0d4a09f, cause not found; see data/known-issues.md); standing idle is less stiff since 2026-11-10 (breathing/sway periods and phase vary per character; listeners nod and blink once per line someone else speaks) but arms still hang still; OpenMontage was checked for idle/pose code and NOT used (AGPL-3.0, and it has no idle logic; its mocap clips are CMU data, free to use directly if mocap is ever added); dialogue close-ups crop feet by design; extras and settings still look stock. No long full video has yet been generated and reviewed end to end with the new `craft:`/`voice:` rules.

## Recent history (git log is the source of truth)
Scene logic (actions bring objects) → film devices (look, spot, angle, POV, graph, clock) → extras → hero stands out → spoken-voice lint, short-film craft lint, `_cinematic_pass`, lying-pose fix → autofill (picture follows words), 4 new room styles + surface clutter, lint gate in verify_bundle/run_pipeline (uncommitted as of 2026-11-09).

## Books/story retention update (2026-11-28)
Independent book/story pipeline now supports storytelling categories situational-comedy
and speculative-drama. See tiktok/references/audience-retention.md (primary sources and
limits). Newly authored editions opt into summary.retention.version=1; prepare inserts
per-beat pause_after_ms and a measured ending hold, updating cue/word/scene times without
speed changes. render/verify gate contiguous actual edit-plan.json coverage, hook,
cutaways, excessive shot length/repetition and a resolved story closing. Legacy approved
outputs are not regenerated. scripts/books/compose.py supports visual-plan beats with
multiple weighted scenic shots; storytelling/emotional_cartoon.py is a separate authored
future-self family drama. Its profile chooses local Thiện Minh; old Adam bựa comedy stays
intact. Local v3turbo ignores style/emotion parameters; delivery direction is punctuation,
voice reference and explicit PCM pauses, not promised per-line emotional acting.

## Bottom captions / YouTube references (2026-11-29, owner correction)
Narration captions must be at the bottom, not in the middle. caption_layout.py is
shared by all book/story composers: portrait bottom=220px, landscape bottom=70px.
Only narration captions opt out of HyperFrames' conservative central social-safe
band; in-story text keeps ordinary layout validation. This supersedes the earlier
central-caption suggestion. Picture/caption revisions preserve approved narration.
YouTube primary examples, timestamp observations, sampling limits and directing
lessons: tiktok/references/youtube-storytelling-2026-11-29.md. The emotional cartoon
adds authored warn/alarm/weary/regret/listen poses, wrist-attached phone at the ear,
intentional gestures and staggered blinking; these are examples, not an automatic
copy of reference styles. Retention improvement still requires real posting analytics.

## Daily bilingual batch (owner decision 2026-11-29)

`.github/workflows/daily-bilingual.yml` replaces scheduled book-summary/night production
with one 00:00 Vietnam run: ONE book/arc + ONE trending topic, each vi/en × native
9:16/16:9 = eight videos. Older book-summary.yml/night-job.yml are manual-only.
Research `.github/prompts/daily-plan.md` writes shared plan/four localized scripts;
four workers follow daily-render.md, each producing two aspect editions with identical
measured narration. vi uses local VieNeu v3turbo, en uses existing online Edge TTS.
Trending pillars ONLY behavioral-psychology through original fictional storytelling and
phenomena-explained (new sourced `explainer` genre). Prefer alternating pillars; actual
recent demand evidence controls selection. No unverified trend claims or fake metrics.
`scripts/books/batch.py` validates plan/scripts, stages eight editions, reuses narration,
and independently verifies video/delivery and plan identity for all eight outputs.
Batch landscape shares the short script (30–180s); legacy manual book YouTube may
remain 8–12 minutes. Outputs `outputs/daily/`, artifacts only, manual review/posting,
no auto commits/releases. No cross-day queue/dedup yet. Default-branch merge is needed
for schedule activation; configuration is not evidence of a rendered batch.

### Pre-task YouTube market research (2026-11-29)

Daily workflow now gates plan on a separate market job. It explicitly reads pinned
project-local youtube-agent-skill modules yt-viral/yt-script/yt-package/yt-seo from
Jakeschincariol (MIT; .claude/skills/youtube-agent.lock.json records SHA and file hashes).
`market.py rank` validates fresh vi/en evidence, >=2 channels × >=4 comparable videos,
>=2 book / >=3 trending candidates, sourced claims and original/licensed asset briefs;
it runs actual upstream swipe.py and writes outliers + research/tasks/{book,trending}.
Planner binds selected IDs/pillar and research_sha256, runs hook/title tools, and hands
resource briefs to render. `market.py verify-plan` blocks selection/hash drift before
staging and at final verification. Outputs outputs/daily/research/, artifact daily-market-*.
No fabricated metrics or competitor footage reuse; thin public access fails honestly.
Repo .claude/youtube/voice.md is an editorial profile, not inferred channel analytics.
Owner-authorized autonomous preparation overrides upstream interactive approval prompts;
manual posting remains required. No yt-plan weekly quota or global profile mutation.

### Rover reference and trending long master (owner correction 2026-11-29)

Owner wants Rover Explains-style visual/storytelling grammar for trending, with long
16:9 videos and multiple small native 9:16 parts. Study: 481 sampled frames, 17 sheets
from two public videos; read tiktok/references/rover-explains-study-2026-11-29.md and
trending-visual-direction.md. No verified knowledge of Rover's tools/AI/voice pipeline.
Use original full-bodied expressive 2D cutout designs, detailed layered settings,
palette/light states, purposeful framing/cuts and causal explanations; third-person
narration allowed. Do not copy Marvel characters/scripts/assets. Two topic pillars stay.
Trending plan edition_mode=longform-with-shorts: youtube master target 8–12min, shorts
with contiguous half-open beat ranges + full local summaries covering all narration.
Books retain dual-short editions. Count is variable, not always eight videos.
batch.py stage/split-narration/verify handles staged short projects, exact PCM excerpts,
retimed cues and silent end holds; assemble_editions now preserves summary.language.
No new end-to-end video/retention claim from reference research. Latest checkout has
NO .github/workflows/daily-bilingual.yml; earlier schedule documentation is historical.
Do not claim schedule activation or restore the deleted workflow without task scope.


### Original trending cutout compiler (2026-11-30)

`scripts/trending/compose.py` now consumes an authored per-edition weighted shot plan
against prepared summary/timeline/voiceover. It draws native 16:9/9:16 original compact
cutout characters, seven expressions, five poses with attached phone, room/lab/street
sets, three palette/light states, wide/medium/close/reverse/insert/diagram cuts, verbatim
bottom captions and deterministic GSAP. It preserves audio, emits actual edit-plan and
asset-hashed visual-bible, and runs retention gates. Read scripts/trending/README.md.
Custom native SVG assets with provenance are required for concepts the library cannot
show; presets are not a universal visual explanation. Current rig has front/three-quarter/
back, hard cuts and simple gestures; no profile/walk/seated rig, dissolves or phoneme sync.
Daily planner/render prompts call this compiler; local part plans use local beat indices.
`preview.py` is silent illustration only. Browser smoke tests use explicitly synthetic
fixtures, not production narration or completed videos. No workflow restored or schedule
activation claimed. Existing book composers remain independent.


### Seven directing criteria are mandatory (2026-11-30)

New trending summaries carry visual_style=layered-cutout-explainer-v1. Their per-edition
shot plans require direction.version=1; see scripts/trending/criteria.md. direction.py
preflights script/claim mapping, original set continuity/layers, semantic palettes,
source/direction/intensity of lighting, motivated camera/axis, acting phases and gaze,
and transition reasons. compose.py now renders three pose/expression/gaze phases with
persistent held props, six poses including phone-to-ear, actual directional light,
custom set colors, motivated camera travel/push, and cut/dissolve/wipe transitions.
Soft blends preserve outgoing picture and cue timing. Metadata is not semantic approval.
The previous five-pose/hard-cut-only limitations above are superseded; profile/walk/
seated rigs, skeletal interpolation and phoneme sync remain unavailable.
Compiled direction-check.json hashes source/audio/timing/HTML/assets; video.py render
and verify block missing/stale receipts for marked productions. review_edits.py also
extracts actual phase/transition images via review_direction.py, and final batch verify
requires these images to match the video/receipt. Workers must view them and assess
facts/story/acting; extraction alone is not approval. Complete original short fictional
vi/en example: scripts/trending/examples/call-back/. demo.py explicitly creates silent
synthetic browser fixtures only, never production speech or trend evidence. No workflow
restored. Preserve approved book narration/pictures unless separately requested.

Longform batch validation also requires the visual_style marker on every master/part
and factual/behavioral-mechanism sources. Dropping the marker cannot bypass the new
render checks. The synthetic fictional demo is intentionally outside daily market
selection and has no scientific claims. Current short demo previews are 34s at 8fps
without audio; neither they nor the fixture WAVs are production narration.

## Owner rejected generic trending scenes (2026-12-01)

The first notification-attention production passed technical checks but repeated one
room and rest/think/open. It is rejected; see reports/2026-12-01-director-rejection.md.
criteria.md/daily-render.md now require an explicit viewer/director revision loop,
recent-output comparison and chronological encoded action review. compose emits a
non-approving editorial-audit.json; counts/IDs never establish novelty. Authored custom
SVG motion is supported by motion.py and reviewed at object start/middle/end/contact.
episodes/notification_attention.py is a bespoke revision preserving the real vi/en
narration, not a universal topic template or a new automatic profile/seated rig.
Optional phrase_layout captions are measured two-line wrapping, still estimated timing.
Do not claim listening, perfect artistic quality or retention from these checks.
Native picture revision now exists locally in outputs/behavior-checking-v5/ (four
vi/en × 16:9/9:16 files, original narration preserved). All four decoded and passed
delivery/direction integrity with zero detected frozen/black intervals or layout
warnings; 605 chronological direction frames were inspected. Caption reading-speed
warnings remain 35/51/0/1 (vi wide/portrait, en wide/portrait). See
reports/2026-12-01-notification-revision.md for hashes, failed iterations and limits.
This is no claim of continuous playback/listening, perfect acting or audience results.

### Trending validation review (2026-12-01)

Preflight now rejects missing/empty native shot lists and unsupported framing.
compile_shots validates integer, ordered, nonoverlapping measured cue bounds against
positive timeline duration while preserving pauses. Review extraction/verification
share expected_samples; final verification requires every planned phase/transition
label/time and distinct frame files, alongside existing image/source hashes. This
proves completeness, not semantic or visual approval. direction.digest streams 1 MiB
chunks instead of reading an entire video. See reports/2026-12-01-trending-review.md;
no new picture/voice render or audience-retention result from this source review.

### Reusable character performance (2026-12-01)

Trending shots may opt into `performance.version=1` with `camera.view=profile`.
Read scripts/trending/character-direction.md. performance.py provides continuous
authored standing/seated profile poses facing either side, fixed-length two-link
arms/legs, grounded feet, gaze/face keys, visible supports and pinned wrist contacts,
plus phone/card/ball held in one hand. Three cast hair silhouettes/colors are optional.
This supersedes the blanket profile/seated limitation only for this opt-in rig;
legacy staged/custom figures are not automatically upgraded. Walking, view turns,
finger articulation and phoneme sync remain unavailable. Author intentions/actions
per story; never reuse complete fixture performances as a topic template.
review_direction includes authored keys/contact holds in encoded frame coverage;
editorial audit flags repeated physical keys even when editorial names change.
performance_demo.py and review_performance.cjs produce explicitly silent cross-topic
fixtures, browser contact/bone/seek checks and native 12fps exports, not narration.
episodes/character_revision.py integrates the rig with preserved vi/en narration and
bespoke scenery. Book composers and schedules are unchanged. See the character report
for actual rendered editions, review findings and limitations; mechanics are not
artistic approval or proof of retention.

### New-topic character direction trial (2026-12-01)

Owner commissioned breakup psychology, “will fate bring us back?”. Authored vi/en
scripts and live publisher-deposited abstract evidence: trending/examples/after-breakup
under scripts/; no claim of current market demand. `ensemble.py` adds independently
scoped simultaneous profile actors with original cast designs; performance supports
cup/letter, bob hair, a short shared surface and fixed elbow-bend direction.
`verify_ensemble.py` compares actual browser wrists to each actor's own intent keys
and checks bone/contact constraints and deterministic seek. This is not acting
approval. `episodes/after_breakup.py` is bespoke, not a universal topic template.
Final encoded review and remaining limitations belong in the dated director report;
no schedule/workflow changes. Prior approved narration remains separate.


### Breakup episode and reusable ensemble review (2026-12-01)

Original commissioned psychology fiction lives in scripts/trending/examples/after-breakup/
and episodes/after_breakup.py; it is not market-selected trending evidence. Separate vi/en
masters and two native portrait parts per language follow measured narration. Read the
dated breakup director report for completed render checks and artistic limits. The
reusable ensemble.py scopes each actor independently; performance.py supports authored
elbow bend, held cups/letters and visible surface contacts. Short actions bake at least
120 intervals without relaxing geometry tolerances. verify_ensemble.py checks each
browser wrist against its own actor and reverse-seek pixels, using existing motion
Playwright dependencies. Encoded direction review v2 samples 40 ms before cut/EOF;
old v1 receipts retain their original verifier. Renaming actors/intents cannot hide
repeated physical performances in editorial audit. No auto artistic approval, walking,
finger articulation, view turns or phoneme sync. Keep in-story portrait text clear of
right-side controls; caption-only bottom placement remains the owner's preference.


### Owner voice rejection and costume revision (2026-12-01)

Thiện Minh / Anh Khôi is blacklisted in tiktok/voices.json for future book/trending
local narration, overriding explicit-first selection including normalized aliases.
Historical approved audio is retained. Breakup revision uses Ngọc Linh as an unapproved
listening candidate, not a guaranteed acoustic match. performance costume options
cardigan/collared-shirt retain a single animated torso and independent skinned hands;
gender is authored cast identity metadata, not inferred from appearance. New rapid
VI timing exposed bone error at 120 intervals; baking now uses >=240 intervals /60Hz
without relaxing the 0.15 browser tolerance. Read the dated style/voice report for
actual rendered results and remaining limits. No schedule or posting changes.

### Single storyteller / emotional revision loop (2026-12-01)

Owner wants one third-person narrator per language and simple distinguishable adult
woman/man illustrations, with pictures matching each narrated sentence. No multi-voice
character exchanges. Current canonical breakup scripts have 26 beats and exact-PCM
portrait halves; duration follows content. The empty chair, unreturned scarf, closed
door/pause and returned scarf form an authored emotional arc, not a topic template.
YouTube research: tiktok/references/psychology-youtube-study-2026-12-01.md records
actual public-page swipe comparisons and 72 inspected frames from three references;
rounded lifetime views do not prove current trends, and no competitor audio/transcript
was reviewed. criteria.md and daily prompts now require writer/screenwriter/director
passes with concrete rejection/fix evidence, not three self-awarded scores.
Intermediate v4/v5/v6 exports were rejected after encoded review. See the style/voice
revision report for final production paths, checks, reviewed samples and limitations.
No listening or automatic artistic approval, schedule restoration, commit or posting.

Adjacent custom SVG byte identity is now reported by editorial-audit, including
renamed files. It is a review warning: motion/state can differ, while different
bytes still do not prove novelty. Continuous emotional/object holds need a reason
and remain bounded to 11s by retention checks; do not reset the action just to cut.

Latest owner duration preference supersedes the historical 8–12 minute target:
the trending master follows complete content, without padding to eight minutes.
batch.py checks finite measured duration >=30s for a series master; individual
portrait parts and book dual-short editions retain 30–180s checks. The native-picture,
claim, exact-PCM excerpt and direction-review requirements remain mandatory.


### Commissioned Voynich documentary (2026-12-02)

`scripts/trending/examples/voynich/` and `episodes/voynich.py` author a sourced
scientific-mystery documentary with real public-domain manuscript scans and original
explanatory diagrams, one narrator per language (VI Ngọc Linh, EN Emma). Six native
editions exist locally under outputs/voynich: two content-led masters and four
exact-PCM portrait excerpts. Final independent verify.py reruns production verification,
full audio/video decoding, direction-frame hashes and delivery checks; 923 encoded
direction samples were viewed. Read reports/2026-12-02-voynich-director-review.md
for rejected iterations, remaining reading-speed warnings and limits. Sample review
is not continuous listening or acoustic/artistic approval. captions.py rebalances
wrapped sentence tails without changing words or deliberate short-sentence boundaries;
three regression tests passed. No market-demand, schedule, commit or posting claim.


### Commissioned Bermuda explainer and piano revision (2026-12-02)

`scripts/trending/examples/bermuda/` and `episodes/bermuda.py` create six local native
scientific-maritime editions under outputs/bermuda, one narrator per language, with
exact-PCM portrait halves. Sources distinguish magnetic declination from malfunction,
conditional methane experiments from case evidence, and rogue waves from a universal
Bermuda cause. Original schematic maps/models are not measurements or reconstructions.
The owner requested piano: episodes/bermuda_piano.py replaces the default score with
an original cue-directed acoustic-piano arrangement using Alexander Holm's Salamander
Grand Piano (CC BY 3.0; cached source hashes/credits). Apply AFTER picture renders,
then regenerate delivery/review; ordinary video.py render restores its default score.
Final independent verification passed all six, full decoding, source/audio/picture
hashes and exact excerpts; 730 encoded direction samples were viewed. ZIP entry CRC
and SHA256 passed. Read reports/2026-12-02-bermuda-director-review.md for actual rejected
iterations and remaining reading-speed warnings (VI 64/57/54, EN 0/0/0). No continuous
listening, acoustic/artistic approval, current-trend evidence, schedule or posting claim.


### Owner final Vietnamese voice selection (2026-12-02)

Future local VI narration uses ONLY Đức Trí, Ngọc Linh, Hải Đăng, Thanh Bình and
Mai Anh (tiktok/voices.json allowlist). Books/stories prefer Đức Trí or Ngọc Linh;
mystery decoding Đức Trí; science Hải Đăng; behavioral psychology Thanh Bình.
Mai Anh is flexible; infer other topics within this pool, one narrator per video.
voices.py and direct TTS enforce allowed names/aliases before synthesis; automatic
character voice pools also filter policy. narrative is the book/story default.
Historical approved audio is retained; no new production was requested with this
selection. This supersedes older Adam/other-voice recommendations for future work;
English Edge and local v3turbo engine choice are unchanged.

### Reusable commissioned-video prompt (2026-12-02)

`.github/prompts/create-reviewed-video.md` is the owner's copyable Vietnamese
handoff prompt for an AI without conversation history. It covers request/idea,
source verification, writer/screenwriter/director revisions, narration-to-picture
mapping, topic voice policy, native editions, actual encoded review, scoped fixes,
independent final verification and checked ZIP delivery. Its gates describe work
to perform; the prompt itself is not evidence of a rendered or approved video.


### Commissioned supercooling explainer (2026-12-02)

`scripts/trending/examples/supercooling/` and `episodes/supercooling.py` author
six native scientific editions under outputs/supercooling (VI Hải Đăng / EN Emma).
Supercooling is distinguished from inverse Mpemba; the idealized ~6% mass estimate
is not bottle data, and the ending explains the latent-heat limit. Original topic
art and five-section piano preserve measured speech and exact PCM portrait halves.
All six independently passed full audio/video decoding, source/picture/voice/review/
delivery hashes, zero frozen/black and zero layout/contrast warnings. 894 final encoded
samples were viewed; reading-speed warnings remain VI 96/69/76, EN 0/0/1. ZIP CRC and
entry SHA256 passed. Read reports/2026-12-02-supercooling-director-review.md for rejected
iterations, actual paths and limits. HF preflight can return ok/exit 0 with layout
warnings: inspect structured findings before render. No continuous listening,
artistic/perfect-quality, trend/retention, posting or schedule claim.

### Commissioned Pharaoh documentary (2026-12-03) — OWNER REJECTED

The owner subsequently rejected this v1 despite technical checks: repetitive scenes
and generated speech repetition. Retain it as rejection evidence, not an approved
example. Actual ASR found a Vietnamese clause repeated around 31–41s although the
script contained it once. The new tool/revision work is documented below.

`scripts/trending/examples/pharaoh/` and `episodes/pharaoh.py` author six native
editions under outputs/pharaoh, VI Đức Trí / EN Emma, with preserved narration and
exact-PCM portrait halves. BMJ's 44 recorded Westerners are not the whole excavation
workforce: exposure/comparison pools are 25/19, known death dates 25/11; mean ages
70/75 are not years since excavation. Non-significance does not prove equivalence.
CDC establishes general Aspergillus risk, not a confirmed 1923 diagnosis or the
millennia-long survival of implicated spores. All original art is schematic.
`episodes/pharaoh_piano.py` applies five new piano sections after picture rendering;
the checked Salamander sample ledger includes Fs2 for the low register. Final
independent verification passed all six, full audio/video decoding, source/audio/
picture/review/delivery hashes, zero frozen/black and zero layout/contrast/lint
warnings. 724 encoded direction samples were viewed (723 unique frame hashes across
the six editions). Two reading-time warnings remain in EN portrait part 2; all other
editions have none. ZIP CRC and entry SHA256 passed. See the dated Pharaoh director
report for rejected iterations, final paths and limits. Sample review is not
continuous listening or acoustic/artistic approval; no trend/retention, posting,
commit or schedule claim.

### Owner rejected stock backgrounds; reusable scenic contract (2026-12-03)

New trending work opts into summary.scene_contract=1 (master and every part), as
required by daily/manual handoff prompts. scene_graph.py compiles original native
background/action/foreground SVG geometry plus fixed readable overlays, with exact
local narration_link, before/after states and source-layer hashes. stagecraft.py
supplies optional scenic construction primitives and eleven starting spaces, plus
authored floor_at/surface_at contact heights. Extend the geometry for each actual
story; these are not universal topic templates. motion.py supports native wrist
pivots; camera_path uses narrated viewports and SVG attribute interpolation, fixing
a real reverse-seek origin shift with negative geometry bounds.

editorial_audit compares actual background/action geometry without names/text/simple
recolors; --compare-project compares isolated action geometry against explicit other
topics and reports legacy flat drawings as uncomparable, never a novelty pass.
review_audio.py checks real timestamped ASR for generated repeated phrases absent
from the script; marked video.py render/verify requires current WAV/summary/transcript
hashes and no flagged repeats. ASR is not word-accuracy, listening or prosody approval.
Existing approved legacy contracts stay intact. Local trial/revision is authored in
examples/pharaoh-revision and episodes/pharaoh_revision.py; the rejected v1 remains
in outputs/pharaoh. No workflow activation, posting or automatic commit.

Final v2 proof: all six local editions in outputs/pharaoh-v2 independently verified,
81 unit/regression tests passed, browser pivot/support/negative-control/seek checks
passed, and 616 final encoded direction samples were viewed. Three portrait editions
retain 1/1/4 reading-time warnings; no final layout/contrast/lint warning or detected
frozen/black interval. Two encoded revisions were rejected before final correction.
ZIP entry CRC/SHA256 passed. See reports/2026-12-03-scene-tool-pharaoh-revision.md for
actual checks, rejected frames, remaining simple/text-led illustration limits and
the absence of continuous playback/listening or automatic artistic approval.

### Commissioned Skyquakes explainer (2026-12-03)

`scripts/trending/examples/skyquakes/` and `episodes/skyquakes.py` author six native
editions under outputs/skyquakes: VI Hải Đăng / EN Emma masters and two exact-PCM
portrait parts per language. Eight cached primary pages support source/propagation
separation, inversion, sonic shocks, documented airbursts, ocean microbaroms and
some shallow quakes; USGS access is deposited abstracts, not full-text reading.
No universal cause or current market-demand claim. Waveforms/rays are schematic;
the labelled opening rumble is original audible synthesis, not field infrasound.
`skyquakes_piano.py` applies an original five-section Salamander piano arrangement
AFTER ordinary render; reapply after re-render, then regenerate delivery/review.
First encoded master was rejected for nine near-static intervals; subsequent native
portrait review rejected floating shoreline/sensor positions. Both rejected exports
and reasons remain under outputs/skyquakes/rejected. Final independent verify passed
all six, full decoding, native sizes, direction/delivery and source/audio hashes;
814 encoded direction samples were viewed. Reading-time warnings remain VI 68/53/47,
EN 0/2/0; no final lint/layout/contrast warnings or detected frozen/black intervals.
65 selected tests passed in the appropriate venv. ZIP CRC/SHA256 passed. Read
reports/2026-12-03-skyquakes-director-review.md for sources, failed iterations, simple
illustration/caption limits and absence of continuous playback/listening approval.
No schedule change, posting or commit.


### Owner: every improvement must update the tool (2026-12-04)

Do not keep owner-requested fixes only in a commissioned episode. Update the
applicable reusable helpers/gates, meaningful regressions for logic fixes and
production instructions. Music-video Cairo tools are documented in
scripts/musicvideo/README.md: characters.py supplies restrained curved figures,
scene_camera includes supports, and shot_audit.py/studio.py compare actual
pictures excluding lyrics in preflight and encoded review, bound to helper hashes.
New Finding My Own Beat v7 uses these modules. Its new shot plan is specific to
that song, not a generic topic template. v6 is rejected for repeated scenes;
61 near-duplicate image pairs are not 61 distinct semantic issues. Historical
audio/video remain intact. Actual render/review status belongs in its report;
no schedule, posting, continuous-listening or automatic artistic-approval claim.

### Owner palette rejection / Seed investigation (2026-12-04)

Read tiktok/references/color-direction-2026-12-04.md. Owner's TikTok link resolves
one @minhhai.property2 OCR explainer; 23 actual frames from that clip were viewed,
not a channel-wide sample (profile listing inaccessible). Stage.write now supports
opt-in stage.color_direction via color_direction.py: authored per-layer exact color
maps, reason/continuity, protected semantic colors; no automatic palette cycling.
Legacy without opt-in remains intact. Future criteria/handoff require narrative color
scripts and real contrast review. Silent before/after study uses 24 native browser
PNGs, six scenes in each ratio; rejected pale label/wave contrast was corrected.
Three focused tests pass. No old MP4/voice/ZIP regenerated or new video claimed.
Seed English support was verified from official research/evaluation and commercial
Volcengine voice catalogue. No configured Seed service credentials or synthesis test;
EN remains Edge. Original seed-tts-eval is evaluation, not local inference weights.
Confirm service generation/endpoint/voice/account availability before integration.
See reports/2026-12-04-color-direction.md; no commit or schedule change.
Owner clarification: color variety must obey day/night and light continuity.
color_direction.context declares physical/diagram, time, source and sky colors;
unexplained bright night skies are rejected. Neutral diagrams do not change the
exterior time. Five focused tests pass after the two light/time regressions.

### Scene/object visual research before drawing (owner rule 2026-12-04)

Commissioned-video prompt and trending criteria now require script → scene/object
inventory → research actual appearance/structure/material/contact/action using viewed
primary visual references → original geometry → native snapshot and encoded review.
Keep scene-research.md/JSON with per-beat references, observed features, simplifications,
uncertainty and concrete rejection/fix evidence. Bare URLs/labels/hash checks do not
prove visual research or correctness. Blood Falls' first triangular scarlet fan was
rejected for reading as a volcano/lava; compare real glacier-face/deposit geometry
before replacement. This is an editorial requirement, not automatic semantic approval.


### Commissioned time-perception explainer (2026-12-04)

`scripts/trending/examples/time-compression/` and episodes/time_compression.py create
six native VI/EN editions under outputs/time-compression (Thanh Bình/Emma, original
reflective piano). Sources distinguish experienced passage, retrospective event
duration and decade-passage judgments; the 120-person study did not support the
shortcut that fewer autobiographical memories explains faster perceived decades.
Actual final verification/package both exited 0; 810 final encoded direction samples
were reviewed, with an archived label-occlusion/phone-ownership rejection and picture
revision preserving narration. See reports/2026-12-04-time-compression-director-review.md
for retained reading warnings and limitations: simplified character motion, no
continuous listening/acoustic approval, supplementary visual references added late
rather than falsely claimed as pre-drawing research. ZIP CRC/per-entry hashes passed.
No schedule, posting, commit or audience-retention claim.

### Gate chất lượng hình và phối màu — owner correction 2026-12-04

Không bàn giao hoặc báo video hoàn thành khi chất lượng hình chưa đạt. Sau mỗi lần render phải mở hình từ MP4 thực và đánh giá lại: tách vật thể khỏi nền, tương phản màu/sáng tối, cỡ chữ ở kích thước xem thực, phân cấp điểm nhìn, màu vật liệu đúng nguồn, chuyển động và ý nghĩa khớp câu kể. Kiểm thêm bản thu nhỏ như trên điện thoại; chữ phụ hoặc màu nhạt không được làm mất cơ chế chính. Trạng thái đầu/giữa/cuối phải rõ; không kéo opacity thấp suốt câu khiến vật thể khó thấy. Không tăng bão hòa tùy tiện làm sai màu tự nhiên.

Nếu còn khó nhìn, hình sai nghĩa hoặc chất lượng chưa đạt: ghi trạng thái nội bộ **rejected / đang sửa**, sửa và render lại rồi xem lại. Không lấy pass kỹ thuật, số ảnh đã xem, hash hay báo cáo làm thay thế chất lượng thị giác. Chỉ xuất gói bàn giao sau khi không còn lỗi hình đã nhận diện; báo cáo cuối phải nêu bằng chứng trước/sau và giới hạn thật. Nhận xét chất lượng của chủ dự án có ưu tiên hơn self-review trước đó.

### Research phải quyết định hình dựng — owner rejection 2026-12-04

Có file nguồn hoặc đã xem một figure chưa đủ. Trước khi tạo **mỗi vật thể quan trọng**, nghiên cứu riêng hình dáng ngoài, tỷ lệ, chất liệu/bề mặt, màu và ánh sáng thực, cấu tạo/quan hệ không gian và cơ chế cần minh họa. Ghi rõ nét nào trong tài nguyên tạo ra tương ứng với đặc điểm nào quan sát ở nguồn; mở đối chiếu ảnh nguồn và hình dựng cạnh nhau. Nếu chưa đủ căn cứ để tạo vật thể thì nghiên cứu thêm, không lấp bằng hình học sơ sài rồi thêm nhãn đúng.

Đối với hiện tượng có thật, không được coi khối tam giác, tường trắng, nét ống gấp khúc hay các chấm màu là ngoại hình chân thực của địa điểm/vật thể. Sơ đồ có thể giản lược cơ chế nhưng không thay thế toàn bộ trải nghiệm thị giác và cảnh quan quan sát được. Nhãn “minh họa” không cứu được hình kém, sai đặc trưng hoặc không có sức hấp dẫn thị giác. Màu sinh động phải đến từ chất liệu, ánh sáng và phân lớp có chủ đích, không chỉ tăng saturation hoặc tô màu mạnh lên hình sai.

Trước khi chạy toàn bộ sáu bản, dựng thử **một cảnh thực địa chủ đạo và một cảnh cơ chế khó nhất**, xem ở kích thước thật và kích thước điện thoại, đối chiếu nguồn. Bác thử nghiệm nếu địa điểm không nhận ra được, vật thể thiếu cấu tạo/chất liệu, bố cục giống slide sơ sài hoặc không truyền đạt điều đáng xem. Chỉ nhân rộng hướng thiết kế sau khi tự giải quyết các lỗi này. Không tự xóa trạng thái owner-rejected chỉ nhờ sửa palette, đủ số ảnh kiểm hoặc pass kỹ thuật. Bản bị chủ dự án bác phải được đánh dấu lịch sử, tách khỏi gói bàn giao hiện hành.

Research correction after second visual rejection (2026-12-04): a real Blood Falls deposit may have cone/fan relief (2022 study introduction and Fig1). Earlier instructions against a cone mean **no volcanic/lava interpretation**, not flattening genuine terrain into a carpet. Preserve observed relief, fissures, irregular channels, crust, debris, scale and light. A source must determine those visible features before replacement object creation; do not keep the rejected geometry and only repaint it. Research evidence and rule updates are not a deliverable-quality video.

### Stationary character replacement (owner correction, 2026-12-04)

Owner rejected the profile rig's appearance even after mechanical knee/sole fixes.
Standing people must look upright. For still scenes use a reviewed, properly licensed
Internet illustration instead of deforming that rig. `licensed_people.py` supplies
Open Peeps (Pablo Stanley, CC0), with original source/derivative hashes, mirror commit
and credits under `scripts/trending/assets/people/open-peeps/`. Same head across
standing/seated variants; separate authored seats/supports, aspect-preserving placement
and explicit foot anchors. No walking or articulated acting is claimed for still art.
Use causal hand/object inserts for narrated actions. The render/verify gate checks
source and actual scene bindings; `review_licensed_people.cjs` checks browser floor
bounds, uniform scale and a deliberately floating negative control. These do not
approve aesthetics. `time_compression_v2.py` opts into the new art; new narration and
accepted v1 remain separate. Final encoded status belongs in the dated revision report;
source changes/browser checks alone are not proof of six completed replacement videos.

Owner follow-up 2026-12-04: **every newly authored video containing characters must
research/view suitable Internet character references before selecting/drawing them**,
including books, fiction, explainers, still and animated people. The shared static
Open Peeps library is installed above. Read scripts/trending/character-research.md;
write per-project cached-source/license observations and cast decisions in
character-research.json, then actual native-preview observations before render.
New summaries/plans opt into character_research_version=1; historical approved audio
is not resynthesized to add it. compose.py gates opted plans and licensed people;
normal video.py render/verify gates opted summaries/receipts and licensed people.
The gate validates evidence/hashes/declared decisions, not that an author read sources
or artistic quality; unmarked legacy hand drawings are not automatically identified.
Never drop a required marker/receipt to bypass the owner's research rule.

Time-compression replacement completion (2026-12-04): six native editions now exist
under outputs/time-compression-v2 with reviewed licensed static people and new
phrase-directed narration (VI Thanh Bình, EN Emma). Independent verification/full
decoding and 14-entry ZIP CRC/hashes passed; 1,146 encoded direction samples on 97
boards were viewed. Eight rejected picture rounds remain separate. Read
reports/2026-12-04-time-compression-rhythm-character-revision.md for actual changes,
reading-speed warnings, small secondary annotation limits and evidence. Static art
is not articulated acting; no continuous listening or retention result is claimed.


### Blood Falls documentary remake after visual rejection (2026-12-04)

New outputs/blood-falls-remake replaces the rejected illustrated delivery with credited
CC BY 4.0 Sklute et al. 2022 field/TEM crops and original qualitative shaded sections;
source scale bars/colors are retained. Per-object research precedes replacement art.
Author: episodes/blood_falls_remake.py; shared scene_graph/compose now validate and
hash-bind declared local raster assets with source/creator/license/adaptation metadata.
Fifteen scene-graph/raster tests passed. Six native VI/EN editions preserve narration
and piano, including four exact-PCM portrait excerpts. Actual final encoded review
viewed 426 frames on 38 boards; two internal failed revisions remain archived.
Independent verification/full decoding and ZIP CRC/entry hashes passed. Read
reports/2026-12-04-blood-falls-remake.md for reading-speed warnings and limits.
Original outputs/blood-falls remains rejected. Sample review does not establish
continuous listening, owner artistic approval or audience results. No posting/commit.

### Colored character availability (owner follow-up, 2026-12-07)

`licensed_people.py` now supports six `*-color` standing/seated Open Peeps variants
in assets/people/open-peeps-color, with independent manifest/source hashes. Neutral
aliases adult-woman/adult-man/older-adult accept the suffix. Prefer a suitable color
palette for future character videos; research sources first, maintain each cast's
skin/hair/costume colors and review light/dark background separation in native and
phone-size previews. Do not treat color as new articulated acting. The original
monochrome catalogue, existing videos/audio and their receipts remain unchanged.
See reports/2026-12-07-colored-characters.md for actual preview/test evidence;
this change produces a library/preview, not a newly rendered production video.

### Time compression color picture revision (2026-12-07)

Owner subsequently requested applying the colored figures to the existing video.
`episodes/time_compression_color.py` now produces six native editions locally under
`outputs/time-compression-color`, preserving approved v2 narration, piano score/mix,
summary and timeline byte-for-byte. Teal Linh, terracotta friend and muted-blue older
adult replace the monochrome figures at their existing anchors; only person-bearing
concept backgrounds are lightened for separation. An overly broad initial background
change failed freeze detection and was rejected, then corrected without threshold
overrides. Actual encoded review covered 1,146 samples on 97 viewed boards; independent
verification/full decoding and the 14-entry ZIP CRC/SHA checks passed. See
`reports/2026-12-07-time-compression-color.md` for paths, hashes, retained reading-speed
warnings, small labels/shoe-level caption overlaps and static-pose limits. No continuous
listening, new articulated acting, posting, schedule or commit claimed.


### Commissioned magnetar documentary (2026-12-07)

`scripts/trending/examples/magnetar/` and `episodes/magnetar.py` author an independent
NASA-sourced science explainer, with licensed credited NASA/JPL-Caltech and Goddard
artist concepts, a Blue Marble photographic composite and original causal diagrams.
Six native VI Hải Đăng/EN Emma editions under outputs/magnetar passed independent
verification; four portrait cuts preserve exact master PCM. Original four-section
piano uses credited Salamander samples, including low C2/D-sharp2 notes. Actual final
420 encoded direction samples across 38 boards were viewed; rejected label overlaps
and native receiver stillness were repaired without changing detector thresholds.
Read reports/2026-12-07-magnetar-director-review.md for rejected iterations, caption
reading warnings, actual checks and scientific/artistic limits. Artist close-ups are
not observations of a resolved surface; field curves and receivers are schematic,
flare energy is estimated and universal FRB origins remain open. Checked six-video ZIP
is local; no continuous listening, owner artistic approval, audience result, schedule,
commit or posting is claimed.

### Text-only captions and annotations (owner correction 2026-12-07)

New video narration captions and explanatory annotations must not have filled
background boxes or enclosing panels that obscure the picture. Use text with a
restrained outline/shadow where useful; preserve bottom narration placement.
caption_layout.py and trending compose.py implement the caption default. Episode
annotation backgrounds must also be removed by their author. Recheck actual native
and encoded typography because removing a panel can expose overlaps underneath.
Historical approved media are not automatically regenerated.


### Commissioned black-hole causal-boundary video (2026-12-08)

scripts/trending/examples/black-hole/ and episodes/black_hole.py produce six native local VI/EN editions under outputs/black-hole. NASA GSFC/Jeremy Schnittman simulation is credited and distinguished from telescope data; original local PG-inspired cones restrict inward-future claims to classical nonrotating uncharged Schwarzschild geometry. All captions/source annotations are text only, without backplates; semantic diagram shading remains. Independent verification passed all six; 637 encoded direction samples on 57 boards were actually viewed. Reading warnings remain VI 30/21/24 and EN 0/1/1. Original four-section licensed-sample piano, exact-PCM portrait halves and preserved narration are checked. See reports/2026-12-07-black-hole-director-review.md for rejected iterations and limits. No continuous listening, audience approval, commit, posting or schedule change.

### Optional fixed picture viewport (2026-12-08)
Scene graphs may opt into `picture_viewport: [x,y,width,height]` (native pixels).
The compiler clips the moving world inside a fixed parent while reading overlays stay
outside; no filled background/border is added. Bounds are validated. The default path
is unchanged. Authored camera inserts still require viewing for cropped objects and
labels; a correct clip does not establish editorial quality. The lensing commission
uses this to separate picture inspection from fixed text-only annotations/captions.
See scripts/trending/README.md and the scene-graph regression tests. No old approved
outputs or narration are regenerated by adding this optional capability.


### Commissioned superfluid helium film-flow video (2026-12-08)

scripts/trending/examples/superfluid/ and episodes/superfluid.py author six native VI/EN editions under outputs/superfluid, with Hải Đăng/Emma narration, original glass/dewar/film diagrams and cue-directed Salamander piano. Primary film-flow methods and public small reference thumbnails informed objects before drawing; no external pixels reused. All captions/annotations are text only; lower panel/rules were removed. Rejected tiny motion, an opaque liquid-level mask and resetting levels between cuts; later views now retain the drained level. Independent final verification passed all six;317 final encoded samples on29 boards were actually viewed. Remaining VI reading warnings35/24/24, EN0/0/0. See reports/2026-12-08-superfluid-director-review.md for sources, rejected iterations and limitations. Zero viscosity is component-specific; film thickness/color and particles are schematic, not imaged measurements. No continuous listening, artistic/audience approval, posting, schedule change or commit claim.


### Superfluid soundtrack rejection and ambient revision (2026-12-08)

Owner rejected piano as unsuitable for this episode. Current post-render soundtrack is scripts/trending/episodes/superfluid_ambient.py: original low-intensity additive pads and sparse soft glass-like accents, no external samples, drums or lead tune. Apply after ordinary render, which otherwise restores its own default score. The prior superfluid_piano.py and rejected-piano-owner ZIP are historical. Audio-only revision preserves original speech, encoded picture payload and every video packet timing/size/flag; explicit per-edition music-v2-lineage receipts transfer previously viewed picture evidence without claiming a new viewing. Updated independent verifier checks the ambient generator provenance, lineage and regenerated audio/delivery; new package path is outputs/superfluid/final-ambient-v2/. Scope is this commission; no universal piano ban or subjective listening approval is inferred.


### Commissioned Rogue Planets heat/detection video (2026-12-08)

scripts/trending/examples/rogue-planets/ and episodes/rogue_planets.py author six native VI/EN editions under outputs/rogue-planets with Hải Đăng/Emma and preserved exact-PCM portrait halves. Cached primary ESO, Stevenson1999 publisher abstract and Mróz2020 paper distinguish formation routes, conditional thick hydrogen, unresolved IR, microlensing and possible wide hosts. Original artist exteriors and rocky/thermal/detection diagrams are researched illustrations, not resolved rogue surfaces; no external pixels reused. Captions and annotations are text only. New rogue_planets_music.py provides four cue sections of original sparse additive ambient, applied after normal render. Actual encoded review rejected layout/material errors, subtle detection motion and small heat arrows exposed by portrait/longer English timing; fixes retain narration and thresholds. Independent final verification passed all six;298 planned encoded samples on27 boards were actually viewed. VI reading warnings34/23/26 remain, EN0/0/0. ZIP CRC and every entry SHA256 checked. See reports/2026-12-08-rogue-planets-director-review.md for sources, revisions and limits. No continuous playback/listening, acoustic/artistic approval, audience result, posting, schedule or commit claim.


### Full portrait editions and bespoke music (owner correction 2026-12-09)

For newly commissioned videos, create-reviewed-video.md now defaults to FOUR outputs:
VI/EN, each one full 1920×1080 landscape and one full native 1080×1920 portrait.
Do not split portrait into parts unless explicitly requested. Both aspects of each
language retain the complete identical narration PCM/timeline, with native staging.
Duration follows content; the historical 30–180s short-part limit does not apply to
these full portrait editions. This supersedes older default six-edition/split rules;
historical productions and explicit short-part workflows remain historical/opt-in.
Each new episode must also create its own original background music, chosen for the
actual topic, emotional progression and edit rhythm, with cue/quiet-section planning.
Do not reuse an earlier episode score or default universally to piano/ambient.
Aspect/language alternatives of the same episode may share its new musical material,
arranged against their measured timelines. Review suitability as well as technical
levels; when listening is unavailable, disclose that and provide actual listening
previews without claiming acoustic/artistic approval. Full details in the prompt.


### Commissioned Derinkuyu documentary (2026-12-09)

`scripts/trending/examples/derinkuyu/` and `episodes/derinkuyu.py` produce four full
VI/EN native editions under `outputs/derinkuyu/final/`, following the current prompt,
not portrait excerpts. Đức Trí/Emma; same whole narration PCM/timeline across each
language’s ratios. Ministry source describes eight levels; popular18/20000 and1963
wall anecdote are distinguished from verified primary-source claims. Modern field
photographs by astique (actual Flickr CC BY-SA2.0 pages checked) supplement original
functional diagrams; final audiovisual adaptations are CC BY-SA4.0 with credits.
The generic vault, low-change export and overcropped/mistimed door-photo variants
were rejected; final266 encoded samples on24 boards were actually viewed. Full
decode/delivery/direction/browser/source/audio integrity and ZIP CRC/entry hashes
passed. See reports/2026-12-09-derinkuyu-director-review.md for evidence and limits:
phrase timings estimated, no continuous listening/playback or audience approval.
`derinkuyu_music.py` authors a new damped-pluck/wood-like56bpm cue; listening previews
provided, no acoustic approval claimed. A validated credited local raster image now
counts as scene geometry without adding dummy shapes; five raster regression tests
passed, source/creator/license/adaptation/hash requirements remain intact. No schedule,
posting or commit change.
### Owner TikTok reference / original paper-ink tool (2026-12-09)

Owner requested colors and visual grammar of @tm.l.hc.aiducatio (Tâm lý học
Aiducation). Read tiktok/references/aiducation-study-2026-12-09.md: official creator
embed supplied 11 IDs; three matching MP4s were sampled into 89 viewed frames,
plus six covers. This is visual research, not current-demand/retention evidence,
continuous playback, listening, factual endorsement or knowledge of their tools.
For appropriate NEW psychology/story illustrations, prefer original warm-paper/
black-ink composition, sparse meaningful coral/yellow, simple colored-shirt people
and narration-led progressive reveals. This supersedes a blanket shaded-cutout
preference, not physical day/night/material accuracy or mandatory production gates.
whiteboard.py exports native scene_graph layers and motion; its stroke method
uses real normalized SVG path reveals, and plan.captions.theme=paper-ink provides
dark text-only bottom narration. Patrick Hand is an explicitly chosen OFL font
with bundled source/license/hashes, not identified as the channel's exact font.
Static rest/open/point people have short/bob hair and neutral/concerned/warm faces;
no automatic acting/walking or simulated drawing hand is claimed. Author new
geometry/actions per script; do not treat a repeated paper canvas as diverse scenes.
The paper-ink example is a 24s silent fictional style fixture in two native ratios,
not new production narration or a finished psychology episode. Keep approved
outputs/audio, voice policy, schedules and unrelated work intact. Tests/actual
export review and limitations are recorded in the dated director report.

### Commissioned kilonova explainer (2026-12-09)

`scripts/trending/examples/kilonova/` and `episodes/kilonova.py` author four complete
native VI/EN × landscape/portrait editions under outputs/kilonova/final/ (115.133s VI,
131.333s EN), using Hải Đăng / Emma. Original scientific diagrams separate capture,
beta-minus and radioactive heating; NASA artist artwork and actual ESO spectral/
Orion imagery retain credits and evidence limits. `kilonova_music.py` writes a new
cue-directed harmonic/metallic score, applied AFTER rendering; default render would
replace it. All captions/annotations are text only. Independent verify.py passed
full decoding, delivery, source/audio/picture hashes and 368 actually viewed encoded
samples on 32 boards. Final detection found no black/frozen intervals. The checked ZIP
contains four MP4s and real voice/music/mix listening previews. See
reports/2026-12-09-kilonova-director-review.md for rejected encoded iterations and
remaining VI reading warnings (27 wide/54 portrait; EN zero), estimated caption timing
and no direct listening/continuous playback/artistic-approval claim. The shared raster
guard rejects opaque all-near-black extracted images; six focused tests passed, not
semantic approval. No schedule, posting or commit changes.

### Publish criteria (owner request 2026-12-16) — a video is NOT sent to the owner until it passes this review
Run `python3 scripts/trending/scenegen/review.py SPEC.json VIDEO.mp4` (automatic part) and tick the manual part by looking at the frames. Report the result to the owner (PASS/FAIL list) together with the video. Videos are built and sent ONE AT A TIME so the owner can review each.
Automatic (a FAIL blocks sending):
- S1 plan present (analysis/cast/props/scenes), every spoken noun is a drawn object, not a reskin of an earlier video.
- S2 hook in the first beat (a number, a question or a contrast) — the first frame already carries it.
- S3 disclaimer said or shown inside the LAST 3 beats. The footer note alone is not enough: the app UI (title/channel) covers the bottom ~15% of a Short.
- S4 assumptions / "example" stated in the video. S5 end: VI = the fixed follow line; EN = a question or follow prompt.
- S6 `publish` package in the spec: `title` (<= 70 chars), `description` (>= 200 chars, with the disclaimer and the assumptions), `hashtags` (>= 3).
- S7 on-screen text size >= 30. S8 >= 8 beats. V1 1080x1920 30 fps. V2 length 20-58 s. V3 loudness -16..-12 LUFS.
- Plus the motion gate (`gate.py`) and `qa.run` (no overlap / cut-off) — never lower thresholds.
Manual (look at the frames, say what was checked):
- M1 first frame shows the hook. M2 nothing overlaps or is cut off; key text inside the safe zone (5% sides, 6%-80% height).
- M3 every counter ends on the exact narrated number (check the frame at the END of the beat, not mid-count).
- M4 each spoken noun is visible; the picture explains the idea with the sound off.
- M5 objects are big enough (main prop >= 20% of the stage width; no tiny prop in an empty room).
- M6 numbers computed by a model script, rounding stated; no real brands/people/news; original scenario.
- M7 voice/music: the agent cannot listen, so say so and ask the owner to listen.
Lessons from the 2026-12-20..23 videos (fixed in the tool or the checklist): a `stack` needs `to` (= max blocks) or its blocks never exist; counters caught mid-count in a sheet are not errors, but check the end frame; jars/phones drawn too small look empty; a silent video still needs a hook text and a disclaimer in its last beats; the footer note sits at y=1850 (hidden by the app UI).

### Post-build logic review is mandatory (owner correction 2026-12-16)
After EVERY render and BEFORE sending, look at one frame per beat and answer in writing, beat by beat, "is this believable?": the place fits the object (a shopping cart belongs in a supermarket or on a street, never in a living room; a bank counter in a bank; a car on a road), the props are the right size for each other, the people/characters present make sense, the picture matches the narration, and nothing was moved only to dodge a QA overlap. A QA fix may never make the scene illogical: if a clean set does not exist, ADD the set (e.g. `supermarket` in `scenegen/sets.py`) instead of using the wrong one. `review.py` checks the object/place pairs automatically (S9) and lists M8 as a manual item; the review report sent with each video must name what was checked and what was changed.

## moneyinmono: one place per topic (owner request 2026-12-16)
Owner noticed every moneyinmono video shared one layout (same toy room, lamps, bunting, floor). Upgrade: dio specs now carry `scenegen.backdrop` (a name from `sets.NAMES`: bank, supermarket, office, apartment, street, living, phoneshop, restaurant, night); `scenegen_pack.backdrop()` draws that place under a white veil (`veil`, default .62) so labels and jars stay readable, and drops the toy-room lamps, bunting and planks. Pick the place from the topic (savings rate = bank, raise spent on things = apartment, shopping = supermarket). `review.py` check S10 fails a dio video with no backdrop or the same backdrop as an earlier dio video. Do not add new moneyinmono topics until the owner asks.

Layout per topic (owner request 2026-12-16): the two-sided split is only one arrangement. A dio spec also carries `scenegen.layout` naming how the beat is arranged: `split` (two columns, the old default), `lanes` (two stacked lanes, each with its own floor strip, saver, jar, label and counter, YEAR chip on top; used by the savings-rate video), `solo` (one hero, a room that fills up; raise video). Choose by what the story compares: two rates over time = lanes, one person changing = solo, two people side by side with props = split. `review.py` check S11 fails a dio video with no layout or the same layout as an earlier dio video. Keep text clear of lane labels and floor strips (QA flags overlaps), tags at x>=300 so the left edge is never cut.

## Reference channels Vox, Kurzgesagt, Fern: what we took (owner request 2026-12-17)
All three are YouTube channels, not code (the GitHub project `fern-api/fern` is an unrelated API-docs/SDK generator). Researched via WebSearch only (secondary sources; vendors' marketing pages are weak evidence). Taken: **Kurzgesagt** verifies every fact and plans a visual metaphor per scene before drawing, so `review.py` S12 now recomputes every stated number from `facts` [{claim, expr, value, tol}] in the spec (spec fails if under 3 facts or any formula disagrees; expressions run with no builtins except sum/range/abs/round/min/max/math); **Vox** uses a highlight sweep behind key words, so a `text` item with `sweep: true` and a `sweep` anim (`d` seconds) wipes a marker bar behind the words (keep sweep text under ~25 characters or QA flags it off-canvas); both channels record narration first, which `scenegen` already does. Not taken: Fern is long-form (about 21 minutes) documentary animation, which does not fit 20-58 s Shorts; Kurzgesagt-scale illustration (about 1,200 hours a video) and After Effects are out of reach. Every spec built from 2026-12-20 on carries `facts`.

## 3D test renderer (`scripts/trending/render3d/`)

Experimental, silent, one scene only: "$6 a day" as two 3D coin towers (copper = spent, gold = grown at 7%).
`towers.cpp` is an original CPU SDF raymarcher (no code taken from petergpt/cpp-3d-styles); `render3d.py OUTDIR [--width 720] [--spp 2]`
compiles it, renders every frame, overlays text with PIL and encodes `coins3d-9x16.mp4` via ffmpeg.
Cost: ~5 min for 14.6 s at 720 px / 2 spp on 4 cores. Numbers must match the 2D spec `2026-12-27/moneyinmono.json`.
It is NOT part of the scenegen pipeline, has no voice and no review.py coverage; still run `scripts/refs/gate.py` on its output.
