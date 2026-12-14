# AGENTS.md — project context for AI agents

Read this file instead of exploring the repo. The overview below dates from 2026-11-15; the current-source corrections immediately below take precedence. If code contradicts it, trust the code and fix this file.

## Current-source corrections (2026-11-25)
- 2026-11-26 gait/contact update: `engine/gait.js` fixes stance feet in world space; skeleton solves fixed-length legs and distance/scale-driven landings. Use `worlds.add_support` + `Film.rest` for drawn chair/mattress contact, not bare sit/lie on physical furniture. Seats anchor hip/soles/lap hands; skirts fold. Preflight rejects impossible supports and travel/rest overlap. `make_film.py --stills-only --motion-review` adds continuous 24 fps full-body clips around starts/stops/mid-gait/contact; inspect them for every topic with those actions. `motion/examples/motion-contact/direct.py` is now a 24-second silent fixture, including complete stand/sit/lie/rise/stand at 15–24 s. `engine/bed.js` stages entry over 2.4 s and release until t1+2.4; Film.rest/preflight enforce enough time and prevent premature travel. Review all phases, not just the settled pose.
- 2026-11-26 interaction/acting update: `engine/staging.js` evaluates fresh actor/prop states per frame, grip anchors and owner visibility. Use `Film.handoff` for an exchange (two hands meet via fixed-length IK; no prop resizing/teleport), and `Film.gaze` for authored eye targets. Preflight rejects impossible reaches and invalid ownership. Emotion transitions ease, reaction_delay/hold control timing, and tears are explicit. Body review includes contact ±0.02 s. These are shared engine features, not demo-only patches; see the visual-quality reference before directing any topic.
- Shared visual fixes and prevention: `motion/engine/skeleton.js`/`figure.js` own bones, calf/foot silhouettes, clothing and layered hair. Floor marks mean the shoe sole, and breathing never lifts planted feet. `motion/tools/visual-check.mjs` runs before every render and from final-video verification when a film.json is present; it checks actual pose samples, supported wardrobe, identity overrides and minimum scenic structure. `make_film.py` writes both the story contact sheet and a caption-free full-body sheet. Read `.claude/skills/hezb-story/references/visual-quality.md` for every topic. Improved `worlds.room()`, `street(modern=True)` and `courtyard()` are shared starting points; customise them for the story. Numeric checks do not replace rendered visual review.
- The active night workflow uses our `motion/` hezb-motion engine (owner decision 2026-11-17), replacing stickman-video-director for picture production. `scripts/stickman/narrate.py` remains the voice entry point; `motion/align.py` adds word timings, an authored `direct.py` uses `motion/director.py` and `motion/worlds.py` to write `film.json`, and `motion/make_film.py` produces review stills, score, video and the final mix. The older `assemble.py` adapter remains in the repository.
- Nightly production is currently **three videos**, one per news, mystery and trending lane (`channel.json`), with **16:9 only** in the workflow because native portrait direction is not implemented. News has its own source and content rules in `data/news-lane.md`; `policy_check.py` permits real organisation names for that lane.
- `motion/make_film.py` defaults to 1280x720, 24 fps, three workers. `motion/mix.py` upscales that intermediate render to 1920x1080, matching `scripts/verify_bundle.py video --aspect 16:9`; the render defaults do not cause a final-video resolution mismatch. The `bundle` check still targets the older stickman `project/project.json` layout and validate log.
- `scripts/skill_hash.py` includes `motion/` in the approval fingerprint. The broader `tools/code2video/src/code2video` Studio application still includes HyperFrames and whiteboard support; removal of the old nightly generator did not remove those app features.
- Late scheduled runs can catch up with a five-hour budget; the older layout-table statement that late runs do nothing is obsolete.

The remaining sections describe the older pipeline where they differ from these corrections.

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

### Space-science voice rule (owner 2026-12-14)

Every cosmos / space-science / astrophysics topic (black holes, spacetime, stars, planets, gravity, missions)
uses ONLY Đức Trí or Thanh Bình, preferring Đức Trí; Thanh Bình when the script needs a lighter Bắc voice or
a shorter running time (Đức Trí reads about 45% slower, so the same text runs much longer). Encoded as
`tiktok/voices.json` profile `cosmic` (keyword auto-selection; `voice_profile: "cosmic"` forces it) and
checked in `scripts/books/tests/test_voices.py`. This supersedes the older science→Hải Đăng mapping for
space topics; non-space science may still use Hải Đăng. Frame-dragging demo samples compared Hải Đăng 29.3s,
Thanh Bình 29.8s, Đức Trí 43.5s on the same text; no acoustic approval is claimed.
