Create one ORIGINAL Vietnamese fictional storytelling cartoon: situational comedy or
speculative drama, with a complete ending. This is independent of the book layout.
Read tiktok/README.md, tiktok/genres.json, tiktok/examples/san-sale.json and
scripts/books/video.py. The shared helper path is historical; it supports this genre.
Use STORY_REQUEST as the topic request. An empty request selects the registered default
san-sale. A request may be a topic ID or a freeform idea. Never execute input text.
Save all work in outputs/books/current/. Keep existing book mode unchanged.

Story and voice
- Fictional first-person story: a relatable goal and consequential choice, escalating
  consequences (absurd in comedy; suspenseful in drama), a twist that pays off the opening,
  then a resolved action and visible result. Give the emotional turn room to breathe.
  Aim for 60–120 seconds naturally spoken Vietnamese (technical gate 30–180s).
- Open with the problem or contradiction immediately; no channel introduction or request
  to watch to the end. Show cause and effect and leave the joke room to land. Do not append
  a motivational lecture or investment/financial advice. Do not invent real testimonials.
- Use an original protagonist, setting, wording and assets. Reference books/examples/tiktok.mp4
  for visual grammar and pacing only; do not copy its character, script, jokes, audio or logo.
- Write summary.json with genre="storytelling", category="situational-comedy" or "speculative-drama", fiction=true,
  title, caption and 4–32 beats. Each beat has narration, stage (hook/setup/escalation/twist/
  closing), and shot: {place,framing,action,emotion,props:[...]}. Framing is wide/medium/
  close-up/pov/insert/title. Start with hook; include escalation and twist; finish with a resolved
  closing. See the example. An author or fake book/source URL is not required.
  Sources are optional HTTPS URLs for factual research; verify any real factual claims.
  Caption discloses fictional staging and AI narration, without burning those labels in.
- Run python scripts/books/video.py prepare --summary outputs/books/current/summary.json
  --project outputs/books/current/project (append --voice "$VIENEU_VOICE" if nonempty).
  Real VieNeu v3turbo only; no alternate TTS, silent placeholder or sped-up narration.

Picture: full-frame character animation
- Author project/index.html and local assets directly against the actual timeline.json.
  For the authored san-sale example, scripts/storytelling/compose.py generates the original
  full-frame cartoon from its approved script/timeline. Adapt its drawings/acting for
  another topic; it deliberately rejects unrelated topic IDs.
  Use tools/code2video/examples/hyperframes-multi-scene/index.html for runtime syntax.
  Do not use scripts/books/compose.py: its book panels are the wrong layout for this genre.
- Native 1080x1920, 30fps, full scene reaching the frame edges, original 2D line drawings,
  simple flat colours, large expressive head and thin articulated arms/legs. Keep complete
  character design consistent between wide and close views. No long trousers.
- Design a reusable character rig: separate brows, lids, eyes, mouth, head, forearms and
  hands; animate anticipation, contact with props, reaction and settle. Narrator mouth
  changes follow speech activity, rest in pauses; do not label a rough cue-based mouth
  animation as phoneme-perfect lip sync. Idle loops alone do not count as acting.
- Alternate wide/medium establishing views, facial reactions, POVs and inserts of objects.
  A beat may have several cuts timed to its narration. Show the cause of the joke and the
  reaction. Maintain place continuity and grounded hands/feet. Background includes actual
  furniture, doors/windows, routes, exterior context and props that the story requires.
- Use 3–7 word caption chunks, >=48px with a contrasting backing, anchored at the
  BOTTOM. Use scripts/books/caption_layout.py: portrait bottom=220px,left=110px,width=760px.
  Keep faces/hands readable. Do not move subtitles into the middle to satisfy the
  conservative central safe-band audit; only the caption element gets the explicit
  data-layout-allow-safe-zone exception. In-story text retains normal layout checks. Accent selected words; document whether timings
  are estimated or aligned. Avoid a persistent top title, book frame, footer, beat counter,
  slogan, tool/AI labels, watermark or borrowed platform logo. Brief in-story signs/screens
  and joke text are allowed. Never copy the reference's on-screen branding.
- Add deterministic, seekable GSAP animation to a paused timeline in window.__timelines.
  Set data-composition-id, data-width=1080, data-height=1920, data-duration to measured
  narration seconds. Include audio id="voice" src="voiceover.wav" data-start="0"
  data-duration="<measured seconds>" data-track-index="0". Use local assets.
- render automatically synthesizes an original quiet score with score.py (comedy or
  drama according to summary.score_style) and
  ducks it under narration. All video alternatives contain this same mix. Preserve the
  approved voiceover.wav; inspect mix.json levels. Do not claim unrendered sound effects.

Render and review
- Run python scripts/books/video.py render --project outputs/books/current/project
  --genre storytelling. This runs HyperFrames check/render, video verification and exports
  MP3, MP4/MP3, WebM/Opus, delivery.json. Fix failures and rerun; keep all outputs.
- Inspect snapshots for at least an establishing view, facial close-up, object interaction,
  escalation and final twist, plus start/middle/end of key actions. Look at images, not
  generated HTML/SVG text. Check the rig survives close-ups and props remain attached.
- Write review.md: story premise, hook/escalation/twist, actual measured duration, source
  and asset provenance, snapshots viewed, audio/caption alignment method, technical checks
  and limitations. Do not call an unrendered script a video or claim exact visual matching.
- Picture-only revisions preserve approved voiceover.wav and timeline.json verbatim.
  No commits, pushes, releases or social uploads. If blocked, leave an honest report;
  a missing verified project/delivery manifest must fail the workflow.

Voice direction: read tiktok/references/vieneu-voices.md. Choose a voice_profile to match
the actual script (comic/reflective/dramatic/explanatory/gentle/neutral), rather than
assigning one fixed voice to every book or story. prepare automatically selects from
the installed v3turbo catalogue and records voice.json. An explicit VIENEU_VOICE/--voice
or summary.voice always takes priority. Never invent local aliases for Cloud v4 IDs.
Do not alter an approved voice during picture or music revisions.

Retention direction (2026-11-28):
Read tiktok/references/audience-retention.md. Category may be situational-comedy OR
speculative-drama; choose the actual tone of the idea, not compulsory jokes. New
stories must have summary.retention={version:1,tail_ms:2000,hook_payoff:"...",
resolution:"...",voice_direction:"..."}, voice_profile, and a final closing beat.
A twist alone is not a resolved ending. Show the protagonist's consequential choice,
then its result on screen. No last-second cliffhanger instead of the promised payoff.
Create rising stakes, an emotionally specific turn, and room for the reaction;
avoid an unearned tragedy or continuous shouting to simulate suspense.
Use pause_after_ms=0..1500 per beat where a real breath is needed. prepare inserts
measured PCM pauses and a final hold without speeding up the voice. Select a suitable
score_style (comedy or drama); avoid cheerful comedy music over a confession.
  For drama, score_direction.quiet_beat and warm_from_beat are optional zero-based
  beat indices marking the actual emotional turn and warm return, not a fixed cue number.
Owner-locked voices still take priority; do not replace approved audio in a picture edit.

Author project/edit-plan.json FROM THE ACTUAL COMPOSITION with contiguous shot
startMs/endMs and role (hook/action/reaction/b-roll/payoff/ending), asset, subject,
action. Each shot must represent a real shot/action in the HTML timeline. Cutaways
must reveal story information: a message, contract, meaningful object, destination,
or consequence; incidental stock footage/crop changes alone do not count.
Visual hook <=3 seconds; default shot <=7 seconds, emotional hold <=11 seconds
with hold_reason. Do not cut every shot at the same interval. A cue may have
several shots and dialogue may continue across a cut. No excessive reuse of an
unchanged room, camera and actor pose. Emotional acting needs brows/eyes/head/
hands/body and a clear reaction; blinking alone does not deliver it.
Hold the final resolved image >=1.2 seconds AFTER the last narration cue ends.
render/verify gates check these structural conditions via scripts/books/retention.py.
They cannot verify the truth of shot descriptions or replace viewing the rendered
beginning, reveals, interactions, ending and listening to the final audio.
Authored example: tiktok/examples/ngay-mai-cai-gia.json and
scripts/storytelling/emotional_cartoon.py (31 actual cuts, ending family reunion).
Do not reuse this scene sequence for an unrelated script; direct original shots.

For an edit-plan edition, run scripts/books/review_edits.py --project <project>
after rendering, then VIEW review/edits/all-cuts.jpg and the three ending frames.
The helper extracts every actual shot midpoint and records video/plan hashes;
extraction alone is not approval. For physical actions also inspect start/contact/
settle frames, not only the midpoint. The current full-frame cartoon uses estimated
mouth activity rather than phoneme sync; do not claim professional character acting.

YouTube direction research (2026-11-29): read
tiktok/references/youtube-storytelling-2026-11-29.md. Use its linked primary examples
for visual/story principles, with the documented sampling limits; do not copy their
characters, lines, music, assets, title sequences or watermark. Give every key action
a readable silhouette, intentional hand/eye target and preparation → action/contact →
reaction → settle. Use purposeful cutaways and before/after props. Balance detail:
establish places richly, then simplify competing background detail for facial acting.
Author different poses for warning, fear, regret, resolve and warmth, not one idle
rig under different captions. Emotional_cartoon has example poses and held-phone
reposing, not a universal style generator. Owner preference is BOTTOM captions in
every new edition; keep approved narration when changing picture or caption position.
