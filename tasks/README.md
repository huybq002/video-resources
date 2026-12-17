# Tasks

**You do not write tasks.** Every night at 00:00 Vietnam time the job, in this order:

1. re-checks YouTube and TikTok policy and updates `data/platform-policy.md`
2. researches the market with `scripts/research_youtube.py --update-channel`, which asks YouTube
   through yt-dlp what ranks for every keyword of every topic in `channel.json` and writes the new
   keywords it finds back into `channel.json`
3. turns the digest into ideas with the `claude-youtube` skill, records them in `data/ideas.md`,
   and drops the ones that break policy
4. writes the best surviving idea as a task and makes the video (both 16:9 and 9:16)
5. writes the publishing pack, so you only download and post

`scripts/policy_check.py` runs on the task, the spec and the publishing pack. It fails the build on
a claim that an invented story is true, a real organisation or case, graphic detail, advice, or a
missing AI disclosure. Crime stories here are fiction by design: see `data/platform-policy.md`.

Edit `channel.json` to steer what gets made. Write a task by hand only when you want one specific
video first:


1. Copy `templates/task-template.md` to `tasks/pending/NNN-name.md` (NNN = run order).
2. Fill it in, commit, and push to `main` before 00:00.
3. At night the job takes pending tasks in order, works until the usage limit, and:
   - writes results to `outputs/<id>/`
   - notes progress in the task's "Progress notes"
   - moves finished tasks to `tasks/done/` with `status: done`
   - leaves unfinished tasks in `tasks/pending/` with `status: in-progress`
4. All work is committed to the `night` branch. Merge `night` into `main` when you have reviewed it.

If `tasks/pending/` has no runnable task at 00:00, the job does nothing (Claude is not started).

## Video tasks

Use `templates/video-task-template.md` (`type: video`). The job follows the `hezb-story` skill (story, voice, stickman-video-director picture):
spec in `specs/<id>.json`, then ONE command `ci/run_pipeline.py` (resources, voice-over, render, thumbnail, metadata).

- **Every video task produces two films from one spec**: `outputs/<id>/landscape` (16:9 1920x1080, YouTube) and `outputs/<id>/portrait` (9:16 1080x1920, Shorts). They are not the same pixels cropped: each is generated for its frame, so the three.js backgrounds are re-rendered at that resolution with the camera pulled back in portrait, characters are rescaled, shot sizes eased and captions lifted out of the Shorts UI. The voice-over is made once and copied, because `script.srt` is identical.
- `scripts/publish_release.py` attaches `landscape.mp4` + `landscape-bundle.zip`, `portrait.mp4` + `portrait-bundle.zip`, thumbnails and metadata to a **GitHub Release** (tag `<id>-<run id>`). Only the small `outputs/<id>/manifest.json`, thumbnails, specs and series memory are committed.
- Render cost doubles: budget about 7 s of wall time per video second **per cut**. A 9-minute story is roughly 70 min x 2 and will not fit one night with anything else.
- A vertical cut longer than 3 minutes is no longer a Short on YouTube; for reach, publish it as a normal vertical video or write a separate 45-60 s teaser task.
- Before committing, the job runs `scripts/verify_bundle.py` twice: on the bundle (exact length, contiguous cues, <= 14 words per cue, scene count and length vs the spec, required files) and on the video (length, audio present and not silent, frame size). A failing check means the job fixes and re-renders instead of committing.
- Render takes about 7 s of wall time per video second at 30 fps (a 9-minute video is about 70 minutes). Keep the total of all tasks inside the 300-minute cap; long videos should go in their own night.
- YouTube upload only happens with `upload: true`, needs secrets `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`, and is `private` by default.
- Series memory (`series/<name>/series-bible.json`) is committed to the `night` branch.

- `renderer: tool` (default) uses `code2video-job` (VieNeu voice, Whisper alignment, HyperFrames) for the best voice and video quality; `renderer: skill` uses the skill's own edge-tts + render as a fallback.

## Demo first, then production

Any change to how videos look (the generator skill or the render tool) changes a fingerprint
(`scripts/skill_hash.py`). Until you approve that fingerprint, the night job only makes a 30-45 s
**demo** of the next video, both cuts, published as a `demo-...` Release, and its report starts with
"DEMO ONLY - waiting for approval". Watch it, then approve:

```
python scripts/approve_demo.py --demo <release url>
git add data/approval.json && git commit -m "Approve look" && git push
```

The next night publishes full videos again, until the skill or tool changes.

## Time and usage limits

- The job starts at 00:00 Vietnam time. Claude stops at 05:45 and the whole job ends by 06:00 at the latest.
- Before starting a task or a render the job checks the time left (render takes about 7 s per video second). It does not start work it cannot finish.
- On a usage-limit error, or with less than 15 minutes left, Claude stops at once, commits its notes and leaves the task in `tasks/pending/` with `status: in-progress`. The next night picks it up again and continues from the notes.
- Bundles and voice-over of unfinished tasks are kept in the Actions cache (restored the next night; the cache is evicted after about 7 days without use).

## Trending job (4 video types, 8 videos a night)

Separate from the night job above; its tasks live in `tasks/trending/` so the legacy job never picks them up.
OFF until the repository variable `TRENDING_JOB_ENABLED` is `true` (the manual "Run workflow" button always works).

1. `trending-research.yml` (00:00 Vietnam): `scripts/trending/job/research.py` ranks trending / high-view videos for the 4 types
   (`data/trending-types.json`: moneyinmono, nolledge, bee, taichinh), `plan.py` puts the best new idea of each on the queue
   (`tasks/trending/DATE-TYPE.md`, no repeats: `data/trending/history.json`), Claude writes `specs/trending/DATE/TYPE.json`
   (`.github/prompts/trending-specs.md`), `specs.py check` marks the task `ready` and stamps `data/trending/last_update.json`.
2. `trending-render.yml`: starts `delay_minutes` (10) after the last task update and makes, per type, a 9:16 and a 16:9 video
   (`render.py`): voice by the content rule, pack build, render, motion gate (`scripts/refs/gate.py`), `manifest.json`.
   Outputs: workflow artifact `trending-DATE` (`TYPE-9x16.mp4`, `TYPE-16x9.mp4`, `manifest.json`).
No repeats: `data/trending/themes.json` keeps a theme taxonomy and history; a theme is blocked for `cooldown_days` (30) for every video type,
`plan.py` ranks by how far a video beat its batch (not raw views) and `specs.py check` rejects a spec whose `idea.theme` is cooling down.
Idea-specific scenes: a spec with `engine: scenegen` carries its own scene script (`scripts/trending/scenegen/`, a small DSL of figures, coins, stacks, bars,
trees, counters...) written for that idea; each type keeps its own look (`palette`: moneyinmono=dio bright toy-room diorama, nolledge=nol bright paper line drawing, bee=bee squared paper, taichinh=taichinh news cards; checked by `specs.py`), both 9:16 and 16:9 are laid out natively (no blurred side bars), the voice is made first and every beat lasts as long as its sentence (narration-driven: voiced about 85% of the time, like the reference channels); `specs.py check` builds it in both formats and reports overlaps, off-canvas text and dead stretches until it is clean.
The video is marked `needs_review` with a contact sheet. Without it, the fixed packs below only vary numbers and wording.
Limits: moneyinmono is SILENT (music + sound effects only, `scenegen.silent`), nolledge is a fixed-metaphor template (numbers, currency, wording and narration change; a new metaphor needs a new scene).
16:9 is native for nolledge; for the other three it is the portrait video centred on a blurred copy (`layout: pillarbox` in the manifest).
