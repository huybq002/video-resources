# TikTok genres

The shared HyperFrames + VieNeu job supports two content genres, registered in genres.json.

| Genre | Content | Direction |
|---|---|---|
| book-summary | Sourced book summaries, including multipart arcs | Existing illustrated book layout; see books/README.md |
| storytelling | Original fictional comedy or speculative drama | Full-frame 2D cartoons, expressive large-headed characters, articulated thin limbs, close-ups, POVs and inserts |

Run **TikTok — Books & Storytelling 9x16** in GitHub Actions:

- Select `genre=storytelling` and optionally set `topic` to an ID below or your own idea.
- Leave `topic` empty for `san-sale` (Săn sale đến hết tiền).
- Choose `genre=book-summary` for the existing book workflow; use `book` and `part` there.
- `voice` selects the VieNeu voice in either mode. The legacy job is manual-only; daily runs use the bilingual batch documented in books/README.md.

Story topics: `san-sale`, `tro-ly-ai`, `nang-suat`, `dong-nghiep`, `luong-dau-tien`.
Their titles/hooks live in genres.json; these are creative ideas, not verified trend rankings.
Storytelling's structure is hook → setup → escalating consequences → final twist.

The reference books/examples/tiktok.mp4 was inspected as a 106.5-second portrait cartoon:
large expressive heads, thin limbs, consistent room, cutaways to objects/screens, short
captions and a twist ending. It is a reference only; do not distribute its assets, audio,
watermark, script or character as original work. New stories must use original assets.

The router .github/prompts/tiktok.md chooses the appropriate production prompt.
storytelling.md requires a per-beat shot plan and authoring a full-frame HyperFrames
composition. The book composer intentionally rejects storytelling to prevent accidentally
reusing its framed illustration/title layout. scripts/storytelling/compose.py now provides
an original full-frame character rig and authored shots for san-sale; other topics still
require adapted sets and action.

The first authored script and shot plan is examples/san-sale.json. Its real VieNeu
narration measures 75.38 seconds in outputs/publish/san-sale/project. Rendering/review
status is recorded by that project's verified.json and delivery.json.
To generate narration:

    python scripts/books/video.py prepare --summary tiktok/examples/san-sale.json --project outputs/books/local-story/project --genre storytelling

For this example, compose its authored cartoon; other topics follow the directing prompt:

    python scripts/storytelling/compose.py --summary tiktok/examples/san-sale.json --project outputs/books/local-story/project

Then:

    python scripts/books/video.py render --project outputs/books/local-story/project --genre storytelling
    python scripts/books/video.py verify --project outputs/books/local-story/project --genre storytelling
    python scripts/books/delivery.py --project outputs/books/local-story/project --check

The shared artifact directory remains outputs/books/current/ for both genres. It contains
video, original narration/timing, MP3, MP4/MP3 and WebM/Opus alternatives, delivery manifest,
source project and review report. Technical checks do not automatically grade acting,
comic timing, lip sync or originality: inspect snapshots and review the finished video.
No social upload, commits, releases or automatic cross-run story queue.

Every render now adds original background music via scripts/books/score.py. Comedy uses
108 BPM; the music ducks under narration. All video alternatives share the mix.
The example uses short editorial keyphrases held for comfortable reading; the publishing
pack also includes estimated full-narration SRT. These are not forced word alignments.

The second authored example is examples/ban-than-ngay-mai.json: an original office
comedy about hiring one's future self, with future_cartoon.py sets, portals, identifiable
copies and a loop ending. compose.py dispatches it separately from san-sale.
Voice selection now follows the script's tone and installed catalogue; explicit owner
choices win. Read references/vieneu-voices.md for engine distinctions and overrides.

## Retention and emotional storytelling (2026-11-28)

Storytelling now supports `situational-comedy` and `speculative-drama`.
The latter uses suspense and emotional choices without requiring a joke. Read
[research, editing rules and measurement limits](references/audience-retention.md).
New example: `examples/ngay-mai-cai-gia.json`, a separate revision of the future-self
premise, with a paid-off hook, meaningful cutaways and a resolved family ending.
`emotional_cartoon.py` draws the actual cut list. `video.py prepare` selects Thiện Minh
from the dramatic content profile, inserts authored pauses and preserves two seconds
of ending image after the final spoken cue. The earlier Adam bựa comedy is preserved.
`render` and `verify` check an opted-in edition's actual edit manifest with retention.py.
Book narration/style remains approved; its composer now supports multiple authored
scenes inside one narration cue. No claim of increased watch time before posting.

Owner correction 2026-11-29: captions are bottom-anchored via shared caption_layout.py
(portrait 220px bottom inset; landscape 70px). They do not move to the middle to meet
a conservative central safe band. Only narration captions get that layout exception.
[YouTube reference research](references/youtube-storytelling-2026-11-29.md) documents
primary examples, timestamp observations, sampling limits and applied pose/gesture fixes.

## Daily bilingual batch (2026-11-29)

See [daily operation and eight-output matrix](../books/README.md). The daily workflow
selects a book plus one trending subject from behavioral psychology through fiction or
explanations of phenomena. `explainer` is a separate sourced, non-book genre for the
latter, directed by `.github/prompts/daily-render.md`. vi uses VieNeu; en uses Edge TTS.
The legacy tiktok.md router remains for manual book/story runs, not daily batch routing.
