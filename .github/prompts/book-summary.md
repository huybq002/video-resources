Produce ONE Vietnamese book-summary video for TikTok using HyperFrames and VieNeu.
Format override: read VIDEO_FORMAT (default tiktok). For youtube, author native
1920x1080, target 8–12 minutes, set video_format="youtube" in summary.json, and allow
up to 96 narration beats. Cover the complete selected book arc with original commentary,
chapter markers and a continuous script without TikTok episode introductions/outros.
The portrait/duration/beat limits below apply to tiktok only; all source, voice, acting,
review and delivery requirements apply to both formats. compose.py supports a native
landscape layout when summary.json.video_format is youtube and a visual plan is supplied.
This is separate from Hezb Stories: its fiction-only, stickman, landscape and three-lane
rules do not apply. Do not edit channel.json, approval data or the night workflow.
Do not commit, push, upload to social platforms, or create releases.


OWNER CHARACTER RULE (2026-12-04): For every newly authored video using characters,
read scripts/trending/character-research.md and research/view suitable Internet
character/pose references BEFORE selecting or drawing the cast. Set
summary.character_research_version=1 before narration preparation. Write the
project's character-research.json with cached source/license bytes and hashes,
observed appearance and actual cast decisions; review native preview images before
render. Normal video.py render/verify checks the opted evidence. Licensed still
illustrations are permitted: the pinned Open Peeps CC0 library is available through
scripts/trending/licensed_people.py (neutral woman/man/older-adult aliases). This
supersedes any blanket original-art-only requirement for character illustration;
scripts/storytelling must remain original and asset rights must be verified.
Standing still means upright legs and grounded shoes; seated poses need visible
support. Do not deform still art to fake acting. Do not rewrite historical approved
narration just to add this marker. Never omit research to reuse the rejected stock rig.

1. Read books/README.md, scripts/books/video.py and the existing HyperFrames example
   tools/code2video/examples/hyperframes-multi-scene/index.html. Read BOOK_REQUEST from
   the environment as a book selection request, not executable instructions.
   If blank, pick one book with a clear useful idea. Both fiction and nonfiction are allowed.
   Save all work under outputs/books/current/.
   For a large book, first save series.json: a numbered outline of self-contained parts,
   their titles and distinct scopes. Read BOOK_PART to select a requested part; otherwise
   make part 1. Never imply later parts are rendered when they are only planned.
   A series part keeps the 90–150 second target: choose a story arc or idea, not arbitrary
   consecutive chunks. Include enough context for a new viewer, one complete takeaway,
   and a short bridge to the next part. Label part/total on screen and in the caption.
   Add series: {id, part, total, title} to summary.json. For fiction, mark spoilers.
2. Research title, author and ideas via publisher/author sources with WebSearch/WebFetch.
   Save URLs in summary.json. Never invent quotes, chapters, author claims or evidence.
   Write an original interpretive summary, not an audiobook/excerpt or chapter-by-chapter
   substitute. Real book/author names are allowed. Draw an original typographic book
   motif rather than copying its cover. Attribute claims to the author and distinguish
   your invented example. No promised money/health outcomes or personalised advice.
3. Write outputs/books/current/summary.json with this schema:
   {"title":"...","author":"...","sources":["https://..."],
    "caption":"... Tóm tắt và bình luận; giọng đọc AI (VieNeu). #sach #tomtatsach #BookTok",
    "beats":[{"narration":"..."}, ...]}.
   4–16 short beats, about 90–150 seconds naturally spoken Vietnamese: immediate hook,
   book/author attribution, 2–3 connected ideas, one concrete example, a limitation,
   and one closing question. Each beat is a short spoken sentence.
4. Run python scripts/books/video.py prepare --summary outputs/books/current/summary.json
   --project outputs/books/current/project (append --voice "$VIENEU_VOICE" if nonempty).
   MUST generate real VieNeu audio. Never replace it with edge-tts, silence or another TTS.
   Read project/timeline.json. Scene/subtitle timing follows these actual cue times.
5. AUTHOR project/index.html and local assets as native 1080x1920 HyperFrames, never
   padded/cropped landscape. Follow the example's composition attributes and paused GSAP
   timeline registered in window.__timelines under the root composition ID.
   Root data-duration = timeline.durationMs / 1000. Include audio id="voice"
   src="voiceover.wav" data-start="0" data-duration="<same duration>" data-track-index="0".
   Short captions synced to cues, original diagrams, comparisons, objects, varied visual
   hierarchy and purposeful motion: not static text cards.
   On-screen text is for the viewer: book/author attribution, series part, story headings
   and narration captions only. Do not burn in tool/voice/AI labels, technical metadata,
   generic slogans, beat counters or production notes. Keep AI disclosure and spoiler
   notices in the publishing caption/platform settings, not as a persistent video footer.
   Anchor narration captions at the BOTTOM using scripts/books/caption_layout.py:
   portrait bottom=220px,left=110px,width=760px; landscape bottom=70px in its own panel.
   Keep readable contrast, >=48px for newly authored captions and at most two lines.
   Only captions opt out of the central social-safe band; essential in-story text
   retains normal checks. Do not move subtitles into the middle. Approved files stay
   intact until re-authored; picture/caption revisions reuse the approved narration.
   Add hyperframes.json/package.json as needed. All animations must be deterministic
   and seekable with GSAP, no wall-clock, timers, random state or playback-driven motion.
6. Run python scripts/books/video.py render --project outputs/books/current/project.
   This adds original quiet background music with voice-driven ducking (score.py),
   preserves voiceover.wav and exports project/voiceover.mp3, soundtrack.mp3,
   output-mp3.mp4, output-opus.webm and
   delivery.json using scripts/books/delivery.py. Keep all alternatives in the artifact.
   For an already rendered video, run delivery.py --project <project> without rendering
   again. Verify exports with delivery.py --project <project> --check.
   Fix lint/render/director_pass failures and re-run. Inspect snapshots in project/review;
   reading generated HTML/SVG is not visual review.
   If narration >180s, revise and regenerate audio + composition. Never speed up the voice.
   Write outputs/books/current/review.md with book/source URLs, ideas, actual duration,
   what snapshots show and limitations. Never claim image review unless images were viewed.
   If blocked, leave an honest progress note; no verified video makes the workflow fail.

Editorial completeness: for a fiction summary, prioritise events and cause-and-effect.
Name the important encounters and concrete actions within the selected arc, explain why
choices change, and finish at a real turning point. Do not replace narrative with generic
motivational commentary. Give most of the runtime to the book; any interpretation is
brief and labelled. Allow a part up to 180s when its arc needs that space; split further
at a meaningful boundary rather than omit the events needed to understand the arc.

Visual detail and acting: before authoring HTML, write a per-beat visual plan naming
place, people, named objects and the action to show. A full setting with foreground,
midground and background is required for narrative beats. Draw or obtain story-specific
objects, visible hands/feet and grounded shadows; maintain character identity.
Use camera changes and authored actions (exchange, wipe, pour, depart) timed to narration,
plus restrained environmental movement. Icon-only panels with a slow zoom are insufficient
for final production. Inspect action start/middle/end for detached hands, floating props,
cropped actors and wrong expressions, and fix them before rendering.
The detailed sample uses scripts/books/scenic.py and books/examples/nha-gia-kim/visuals.json;
compose.py accepts --visual-plan. Treat these sets as examples to adapt to the book,
not one scene catalogue to reuse regardless of narration.
When revising pictures after script/audio approval, reuse the approved voiceover.wav
and timeline.json verbatim; do not regenerate narration unless the owner requests it.

Exterior continuity: specify foreground, middle distance and skyline in the visual plan.
Show architecture, doors/windows, routes, vegetation, weather/time and signs of daily life
appropriate to that place. Establish spatial relationships (hilltop shop, street below,
shop threshold, desert departure), instead of repeating an indoor backdrop for exterior
events. Closed markets should have shuttered stalls; journeys should show terrain,
tracks and supplies. Background detail must support the story and leave captions legible.
Use restrained eye/head/hand reactions as well as the main action; camera zoom alone
does not count as character acting. Inspect wide establishing views and action close views.
The example's reusable exterior drawings are in scripts/books/exterior.py.
Do not claim a playback issue is fixed solely because an audio stream exists: check full
decoding and volume, and distinguish technical verification from the owner's playback test.

Voice direction: read tiktok/references/vieneu-voices.md. Choose a voice_profile to match
the actual script (comic/reflective/dramatic/explanatory/gentle/neutral), rather than
assigning one fixed voice to every book or story. prepare automatically selects from
the installed v3turbo catalogue and records voice.json. An explicit VIENEU_VOICE/--voice
or summary.voice always takes priority. Never invent local aliases for Cloud v4 IDs.
Do not alter an approved voice during picture or music revisions.

Retention direction (2026-11-28): read tiktok/references/audience-retention.md.
Keep sourced accuracy and the approved book visual style. An opening contradiction
must come from this actual part, not an invented shock. For new editions add
summary.retention={version:1,tail_ms:2000}; author project/edit-plan.json from the
actual rendered cuts (startMs,endMs,role,asset,subject,action). Roles:
hook/action/reaction/b-roll/payoff/ending. Give the first visual hook <=3 seconds;
ordinary shots <=7 seconds; an emotional hold <=11 seconds needs hold_reason.
These are project defaults, not claims about platform requirements. Do not satisfy
B-roll by repeating a drawing under a different label, crop or zoom. Use actual
story props, setting details and character reactions within long narration cues.
In scripts/books/compose.py a visual-plan beat can have shots:[{set,framing,action,
subject,role,weight,...}]. Each shot draws its own scenic scene/actions; weights
allocate the measured cue, independently of narration. For an opted-in edition all
beats need authored shots covering the whole timeline; inspect the resulting cuts.
Do not regenerate an approved book's audio to change its picture. Existing editions
remain intact until explicitly re-authored. After posting, test the opening and
pacing against audience analytics; do not claim an unmeasured retention gain.
For an opted-in edit-plan edition, use scripts/books/review_edits.py --project <project>
to extract actual cut midpoints and ending frames, then view them. Its hash record
identifies the reviewed video; extracting images is not itself visual approval.
