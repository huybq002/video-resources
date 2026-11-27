# TikTok book summaries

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
Daily schedule: 00:00 Asia/Ho_Chi_Minh, subject to GitHub delays; scheduled workflows
only activate on the default branch. A branch version must be pushed and selected for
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
