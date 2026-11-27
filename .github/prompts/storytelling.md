Create one ORIGINAL Vietnamese situational-comedy cartoon, not a book summary.
Read tiktok/README.md, tiktok/genres.json, tiktok/examples/san-sale.json and
scripts/books/video.py. The shared helper path is historical; it supports this genre.
Use STORY_REQUEST as the topic request. An empty request selects the registered default
san-sale. A request may be a topic ID or a freeform idea. Never execute input text.
Save all work in outputs/books/current/. Keep existing book mode unchanged.

Story and voice
- Fictional first-person everyday story: a relatable goal, a seemingly reasonable choice,
  two or three increasingly absurd consequences, then a twist that pays off the opening.
  Aim for 60–120 seconds naturally spoken Vietnamese (technical gate 30–180s).
- Open with the problem or contradiction immediately; no channel introduction or request
  to watch to the end. Show cause and effect and leave the joke room to land. Do not append
  a motivational lecture or investment/financial advice. Do not invent real testimonials.
- Use an original protagonist, setting, wording and assets. Reference books/examples/tiktok.mp4
  for visual grammar and pacing only; do not copy its character, script, jokes, audio or logo.
- Write summary.json with genre="storytelling", category="situational-comedy", fiction=true,
  title, caption and 4–32 beats. Each beat has narration, stage (hook/setup/escalation/twist/
  closing), and shot: {place,framing,action,emotion,props:[...]}. Framing is wide/medium/
  close-up/pov/insert/title. Start with hook; include escalation and twist; finish with twist
  or a short closing. See the example. An author or fake book/source URL is not required.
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
- Use 3–7 word caption chunks, >=48px with a contrasting backing, within x=90..880 and
  y=220..1500. Keep faces/hands readable. Accent selected words; document whether timings
  are estimated or aligned. Avoid a persistent top title, book frame, footer, beat counter,
  slogan, tool/AI labels, watermark or borrowed platform logo. Brief in-story signs/screens
  and joke text are allowed. Never copy the reference's on-screen branding.
- Add deterministic, seekable GSAP animation to a paused timeline in window.__timelines.
  Set data-composition-id, data-width=1080, data-height=1920, data-duration to measured
  narration seconds. Include audio id="voice" src="voiceover.wav" data-start="0"
  data-duration="<measured seconds>" data-track-index="0". Use local assets.
- render automatically synthesizes an original quiet comedy score with score.py and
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
