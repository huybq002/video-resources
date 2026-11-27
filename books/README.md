# TikTok book summaries

Independent HyperFrames job, Vietnamese narration exclusively through VieNeu v3turbo.
One original 90–150 second summary per run (verification allows 30–180s).
Native 1080×1920, 30 fps, H.264 with audio. No social upload.

## GitHub Actions
Workflow: **Book summary — TikTok 9x16** (.github/workflows/book-summary.yml).
Manual inputs: book title/author, optional VieNeu voice ID and optional series part number.
Empty book = agent selects. Large books may become multiple self-contained videos:
the agent saves a series outline and renders one requested part per run (default part 1).
Later parts remain planned until actually rendered; there is no automatic series queue yet.

Example: books/examples/nha-gia-kim/series.json outlines three parts;
part-01.json is the authored script for the first trial video.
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
render checks native composition size/audio/timing, runs HyperFrames check/render,
then probes the actual video and runs the existing director_pass.
Source and editorial checks and visual review are the directing agent's responsibility;
technical validation does not prove book accuracy or automatically prove TTS provenance.

## Reproduce the illustrated trial

    python scripts/books/video.py prepare --summary books/examples/nha-gia-kim/part-01.json --project outputs/books/nha-gia-kim-01/project
    python scripts/books/compose.py --summary books/examples/nha-gia-kim/part-01.json --project outputs/books/nha-gia-kim-01/project
    python scripts/books/video.py render --project outputs/books/nha-gia-kim-01/project

compose.py draws original vector motifs and copies GSAP locally for offline rendering.
The example is part 1 of a three-part outline, not a summary of the entire novel.
The initial 50-second trial was replaced by a 152.74-second narrative version covering
the complete opening arc through the decision to join a caravan. The revised local
render is in outputs/books/nha-gia-kim-01-v2/; the initial trial is retained separately. Cue boundaries are measured from audio;
short caption chunks currently use estimated timing within each cue, not word alignment.
The source publisher page verifies the book premise; narrative details are an original
paraphrase of the novel. No passages or cover artwork are reproduced.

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
