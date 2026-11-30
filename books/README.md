# Latest trending direction — owner update 2026-11-29

Trending now follows a long 16:9 master (working target 8–12 minutes) plus multiple
native portrait parts, not two copies of one short script. Read
[481-frame Rover study](../tiktok/references/rover-explains-study-2026-11-29.md) and
[production direction](../tiktok/references/trending-visual-direction.md).
Book editions keep their existing dual-short-format behavior. A batch with N portrait
parts per trending language has 4 book videos + 2 trending masters + 2N portrait parts;
if localized part counts differ, the manifest records the actual total.

Set `edition_mode="longform-with-shorts"` on each trending edition in plan.json. The
master summary uses video_format=youtube. `shorts` contains zero-based, half-open
`start_beat`/`end_beat` ranges and complete portrait `summary` objects. Ranges cover
the full master once, in order, with identical narration text; each part has a local
hook and resolved closing, plus native captions/scene direction. `batch.py validate-plan`
stages youtube/ and shorts/part-NN/. Prepare master audio once, then run:

    python3 scripts/books/batch.py split-narration --lane trending --language vi

Repeat for en with its independently measured master. Each portrait part is 30–180s
with an added silent ending hold; never speed up speech. `verify` checks every listed
project and compares excerpt PCM with master cues/provenance. Author each frame ratio
separately; do not crop a finished landscape movie into portrait. No new video has
been rendered solely by adding this configuration.

**Repository state at this update:** `.github/workflows/daily-bilingual.yml` is absent
from the current checkout, although the earlier documentation below describes it.
This research change updates production prompts/helpers; it does not restore a deleted
workflow or activate a GitHub schedule. Those historical workflow references do not
prove a scheduled job currently exists.

---

# Book summaries and daily bilingual videos

## Daily batch (owner request 2026-11-29)

Workflow: **Daily — Books & Trends VI+EN (8 videos)** in
`.github/workflows/daily-bilingual.yml`, scheduled at 00:00 Vietnam time (GitHub may delay).
Each run selects ONE book/arc and ONE trending subject and delivers eight native videos:

| Content | Vietnamese | English |
|---|---|---|
| Book | 1080×1920 + 1920×1080 | 1080×1920 + 1920×1080 |
| Trending | 1080×1920 + 1920×1080 | 1080×1920 + 1920×1080 |

Trending is limited to **behavioral psychology told through original fiction** and
**sourced explanations of phenomena**. Prefer alternating pillars by Vietnam date,
choosing the other if demand evidence is stronger. Research at least three candidates;
the selected subject requires two distinct dated evidence URLs with signals observed
within 30 days. Structural checks cannot establish that a trend claim is true; review
`research.md`. No verified interest means a failed selection, never fabricated metrics.

Before planning, a separate **market** job applies the project-local
[youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) modules
`yt-viral`, `yt-script`, `yt-package` and `yt-seo` (MIT, pinned commit recorded in
`.claude/skills/youtube-agent.lock.json`; upstream files are kept unchanged).
It compares >=2 books and >=3 trending candidates, collects vi/en public video evidence
from >=2 channel cohorts with >=4 videos each, and runs actual `yt-viral/swipe.py`.
Outliers are multiples over each sampled channel median, not subscriber counts or
proof of causation. A thin/blocked sample fails before scripts/tasks are staged.
`market.py` validates fresh research, sources, selected trend recency and original/cleared
asset instructions, then exports `research/tasks/{book,trending}.json`. Each brief has
vi/en queries, supported claims, visual ideas and props/sets/diagrams to create.
These are planned resources, not claims that finished assets already exist.

Flow: **market → plan → render (4 workers) → complete**. The planner must preserve
selected content IDs and bind to the validated research SHA-256; the final job rechecks
the binding. `research/market.json`, `outliers.json`, `research.md`, task/resource briefs
and lock receipt are downloadable in `daily-market-*` and preserved with the plan.
Plan uses the repo editorial profile `.claude/youtube/voice.md`, runs actual hook/title
tools and preserves their panels in `hooks/` and localized `publishing-plan.json`.
Heuristics are English-centric; they do not prove retention or override natural Vietnamese.
The skills' interactive approval questions are superseded by the owner's authorization
for automated artifact preparation; actual posting remains manual. No external credentials
are needed for public research; no runner image rebuild is needed for these stdlib tools.
No market research or rendered result is implied by installing/configuring the skills.

A planning job writes one shared plan and four localized scripts; four render workers
(content × language) each create two aspect editions. Vietnamese uses VieNeu v3turbo;
English uses the existing online Edge TTS adapter (network required). Within a language,
both aspect editions reuse identical measured narration. Pictures and captions are
staged independently for native portrait/landscape, without stretching/padding video.
Book target 90–150s, trending 60–120s, all batch editions 30–180s. Landscape in this batch
is the SAME short story; the legacy standalone 8–12 minute book edition is still manual.

Inputs `book`/`topic` optionally guide selection. Outputs are `outputs/daily/` with
`plan.json`, `research.md` and `<book|trending>/<vi|en>/<tiktok|youtube>/project`.
Download four `daily-video-*` artifacts, the research artifact and verified batch manifest
from the same run (30-day retention). Each worker independently verifies both video/audio
exports; final aggregation rechecks all eight against the exact selected scripts and
checks identical narration between aspect editions. Partial output is preserved on
failure; a partial batch is not successful. Manual review/posting only, no commits/releases.

The former book-summary and Hezb night workflows are now **manual only**, preventing
extra scheduled videos. Their historical instructions below apply only to manual runs.
The new schedule becomes active only after the owner commits/pushes/merges the workflow
onto the repository's default branch. There is no persistent cross-day book/part queue
or deduplication history yet. No render is implied by configuring the workflow.

## Legacy standalone workflow

Independent HyperFrames job, Vietnamese narration exclusively through VieNeu v3turbo.
One original 90–150 second summary per run (verification allows 30–180s).
Native 1080×1920 TikTok or 1920×1080 YouTube (format=youtube, target 8–12 minutes),
30 fps, H.264 with narration and original background music. No social upload.

## GitHub Actions
Workflow: **TikTok — Books & Storytelling 9x16** (.github/workflows/book-summary.yml).
Select `genre=book-summary` (the default). For original situational-comedy cartoons,
select `storytelling` and see tiktok/README.md. The two modes have separate directing prompts.
Manual inputs: book title/author, optional VieNeu voice ID override and optional series part number.
Empty book = agent selects. Large books may become multiple self-contained videos:
the agent saves a series outline and renders one requested part per run (default part 1).
Later parts remain planned until actually rendered; there is no automatic series queue yet.

Example: books/examples/nha-gia-kim/series.json contains four authored parts covering
the entire narrative arc. youtube.json is the continuous landscape edition.
The standalone workflow is now manual-only; the daily schedule belongs to the bilingual batch.
Scheduled workflows only activate on the default branch. A branch version must be pushed and selected for
a manual run after GitHub recognises the workflow.
Requires the existing runner image (VieNeu model, Node, Chrome, ffmpeg),
CLAUDE_CODE_OAUTH_TOKEN and package access through GITHUB_TOKEN.
HyperFrames is resolved by npx as in the existing Studio renderer.
Uses checkout's code2video source rather than the image's older installed source.

Download the run artifact (30-day retention): output.mp4, original audio,
timeline.json, HTML/assets, sourced summary/caption and review snapshots/report.
Failed runs also preserve available work. Review before posting; enable TikTok's
AI-generated label for synthetic narration. The caption includes an AI disclosure.
This workflow does not commit or release videos. It has no cross-run resume/dedup queue.

## Local production
Install tools/code2video with its tts extra, plus Node/Chrome/ffmpeg and HyperFrames.
Write summary.json following .github/prompts/book-summary.md. Then:

    python scripts/books/video.py prepare --summary summary.json --project outputs/books/local/project
    # Author native portrait project/index.html against the resulting timeline.json.
    python scripts/books/video.py render --project outputs/books/local/project
    python scripts/books/video.py verify --project outputs/books/local/project

prepare uses VieNeuAdapter directly, with no alternate TTS or silent dry-run.
Without an explicit voice, voices.py selects from the installed catalogue using the
script tone; voice.json records the choice and reason. See tiktok/references/vieneu-voices.md.
render checks native composition size/audio/timing, runs HyperFrames check/render,
then synthesizes an original ducked score with score.py, probes the actual video and
runs the existing director_pass. The approved voiceover.wav is preserved.
It then automatically runs delivery.py: exports voiceover.mp3, output-mp3.mp4
(H.264 + the soundtrack MP3 packets), output-opus.webm (VP9 + Opus), and delivery.json.
The original output.mp4 remains available. All files are included in the job artifact.
The delivery check decodes all audio, checks volume/duration/codecs, compares MP3 packet
hashes and detects changed source/output files. This checks the file, not every player.
To export alternatives from an existing render without repeating rendering or TTS:

    python scripts/books/delivery.py --project outputs/books/local/project
    python scripts/books/delivery.py --project outputs/books/local/project --check

Source and editorial checks and visual review are the directing agent's responsibility;
technical validation does not prove book accuracy or automatically prove TTS provenance.

## Reproduce the illustrated trial

    python scripts/books/video.py prepare --summary books/examples/nha-gia-kim/part-01.json --project outputs/books/nha-gia-kim-01/project
    python scripts/books/compose.py --summary books/examples/nha-gia-kim/part-01.json --project outputs/books/nha-gia-kim-01/project
    python scripts/books/video.py render --project outputs/books/nha-gia-kim-01/project

compose.py draws original vector motifs and copies GSAP locally for offline rendering.
Part 1 covers the opening arc; all four parts together summarize the entire novel.
The initial 50-second trial was replaced by a 152.74-second narrative version covering
the complete opening arc through the decision to join a caravan. The revised local
render is in outputs/books/nha-gia-kim-01-v2/; the initial trial is retained separately. Cue boundaries are measured from audio;
short caption chunks currently use estimated timing within each cue, not word alignment.
The source publisher page verifies the book premise; narrative details are an original
paraphrase of the novel. No passages or cover artwork are reproduced.
On-screen text is limited to book/author, series part, story headings and narration
captions. Tool/AI voice labels, generic slogans, beat counters and production footers
are omitted; AI disclosure and spoiler notices belong in the publishing caption.

## Detailed scenes and action

The current picture revision uses an authored plan with one place/action per narration
beat, layered SVG settings and persistent character designs:

    python scripts/books/compose.py --summary books/examples/nha-gia-kim/part-01.json --project outputs/books/nha-gia-kim-01-v3/project --visual-plan books/examples/nha-gia-kim/visuals.json

First copy the approved voiceover.wav, timeline.json and summary.json into this new
project. Picture-only revisions preserve the approved audio. Then render/verify as above.
scenic.py provides the example's shops, market, ruins and desert plus deterministic GSAP
actions. Other books require their own authored plans and appropriate sets. The composer
without --visual-plan retains simple symbolic study frames; those are not the final
visual standard for narrative summaries.

scenic.py also animates eyes, head reactions and hand gestures. exterior.py draws the
example's layered coast/town, doors/shutters, paving, stalls, ruin masonry, pasture,
hilltop shop terrace and desert camp/tracks. Display and tea beats now establish the
outside of the shop. These are original interpretive illustrations, not documentary
reconstructions. New books must author appropriate exterior details in their own plans.

## Original music and publishing editions

render automatically calls scripts/books/score.py: warm 76 BPM arpeggios for books,
bright 108 BPM for comedy, synthesized locally without sampled recordings. The music
fades at both ends and ducks against measured narration RMS. mix.json records voice,
music and peak levels. All video alternatives use the same mix; voiceover.mp3 remains
speech only and soundtrack.mp3 contains speech plus music.

    python scripts/books/score.py --project <existing-project>
    python scripts/books/video.py verify --project <existing-project>
    python scripts/books/delivery.py --project <existing-project>

This replaces an existing video's audio without re-rendering its picture. Re-export
and verify delivery after changing a mix. Reproduction of the four-part/YouTube edition
uses assemble_editions.py to preserve measured cue audio, then compose.py with each
visual plan; new voice patches are generated through VieNeu first. package_release.py
--root outputs/publish collects six checked exports, codec alternatives, estimated SRT,
posting text, YouTube chapters and original thumbnail into video-pack.zip for manual review.

## Additional authored editions

books/examples/hoang-tu-be/ contains a sourced original Vietnamese retelling/commentary,
four TikTok scripts, a continuous YouTube script and 36 original prince_scenes.py sets.
This is a summary/interpretation, not an unabridged audiobook. Generate the continuous
VieNeu track once, then split_series.py reuses exact measured cue samples for the
explicit episode scripts; it refuses mismatched text, uncovered cues and parts >180s.
Compose each edition with its visual plan, then render as usual. publishing.py --spec
<release.json> packages arbitrary verified projects into a video-only ZIP and a separate
publishing ZIP with captions, estimated SRT, chapters, thumbnail and codec alternatives.

### Retention and authored cutaways (2026-11-28)

See [research and measurement notes](../tiktok/references/audience-retention.md).
New editions can opt in with `retention: {version: 1, tail_ms: 2000}` in summary.json.
Keep approved narration for picture revisions. A visual-plan beat may contain
`shots`, each with a scenic `set`, `framing`, concrete `action`, `subject`, `role`
(hook/action/reaction/b-roll/payoff/ending) and positive `weight`. The composer
renders distinct illustrations/actions inside the same measured narration cue,
writes `edit-plan.json`, and checks full coverage, opening, purposeful cutaways and
pacing through retention.py. All beats must have shots for an opted-in edition.
An optional `hold_reason` allows a deliberate emotional shot up to 11 seconds;
ordinary shots default to at most 7 seconds. Metadata does not replace viewing cuts.
Legacy approved videos stay unchanged; the new book direction has no measured
retention results yet. See tiktok/references/audience-retention.md for the review plan.
After rendering an edit-plan edition, `python scripts/books/review_edits.py --project
<project>` extracts every cut midpoint and three ending frames, with source hashes.
View those images; the script does not itself approve the pictures or listen to speech.

Owner caption preference (2026-11-29): narration subtitles stay at the **bottom**.
caption_layout.py applies the shared portrait/landscape bottom anchor in all new
compositions. Picture/caption revisions preserve approved narration. The caption-only
safe-band exception does not exempt in-story text or other layout validation.
