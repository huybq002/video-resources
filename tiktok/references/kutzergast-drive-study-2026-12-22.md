# "kutzergast" skill (Drive folder "Hoạt hình giải thích khoa học") study, 2026-12-22

Source: Google Drive folder `1V94kRK-Iv4Er0TCMjAzSgb-aE_aznwLF`, owner linh21forwork (read-only for us). Read via the Drive
connector: SKILL.md, references/{direction,production,engine}.md, assets/studio/{package.json,production.json}, file
listing. **Not read** (binary/octet-stream, not retrievable as text): render.cjs, mix.cjs, voice.cjs, review.cjs,
sound.cjs, create.cjs, agents/openai.yaml; JS sources (main/room/world/end/eclipse/episode/films/timeline.js,
coastlines.js 249 KB) were listed but not opened. Nothing was downloaded, run or committed from the folder.
No LICENSE/credits file is in the folder; the author ("Finn's V6 Canvas studio", Kurzgesagt-style 2.5D) is not stated.

## What it is
Node >=22.12 + puppeteer-core 25.19.0 (+ Chrome, FFmpeg/libx264). A film is `films.custom = {duration, shots:[[t,name,fn]],
blur, cues}` drawn in code on a **1920x1080 Canvas, 30 fps**; frames are seeked deterministically, rendered headless,
muxed with voice + procedural score + SFX (`mix.cjs`, ducking, ~-15 LUFS target), reviewed by `review.cjs`
(adjacent frames, black/frozen check). Workflow is voice-first: script (110-125 words per 49 s) -> dry take or edge-tts
(`en-GB-RyanNeural`) -> `timing.json` -> shot sheet -> animate -> proof -> final. Samples: desk (benchmark), eclipse,
firefly. Guides add useful directing rules (eyes lead head; anticipation/contact/consequence per shot; foreground
pass, cutaway, quiet return; callback ending; phone-size and mono check; shot-start list tied to stressed words).

## Fit with this project
| Aspect | Assessment |
|---|---|
| Overlap | Another per-episode, hand-authored Canvas engine, parallel to `motion/` (Pixi) and `scripts/trending` (SVG+GSAP). Same deterministic render(t) idea we already have. |
| Aspect | Fixed 1920x1080 stage. Our current default is full native 9:16 + 16:9 per language (AGENTS 2026-12-09) and Shorts as separate teasers; portrait would need a re-authored stage. |
| fps | 30 fps with temporal samples only in blur windows. 60 fps would mean changing the engine; unknown without render.cjs. |
| Audio | Own voice/mix/score. We would bypass it: feed our measured narration + original per-episode music; our voice allowlist (VI Duc Tri/Ngoc Linh/Hai Dang/Thanh Binh/Mai Anh, EN Edge) replaces edge-tts RyanNeural. |
| Look | Kurzgesagt-like layered 2.5D with acting; fits "draw when motion explains a principle", conflicts with "real imagery first" as a default. Characters/assets must stay original (no channel copying). |
| Rights | No licence in the folder; "exclude materials without redistribution rights" is its own rule. Needs the owner's permission before it enters this repo. |

Verdict: **useful as a direction/production reference now; engine adoption needs three things first**: (1) the owner of the
folder confirms licence/redistribution, (2) the full source (zip or repo) gets to us — the Drive connector cannot save
binaries/large JS to disk, so I cannot import it myself, (3) a decision to re-author the stage for 9:16 and 60 fps or accept
16:9/30 fps clips. Until then, nothing is wired in.

## What can be adopted without the engine (documentation only)
Direction passes (blocking -> depth -> shape -> acting -> timing -> sound), a shot sheet per line (spoken phrase, stressed
word time, anticipation, contact frame, camera, effect peak, exit pose), 0.1 s = 3 frames timing discipline, transient on
the contact frame, ducking with lookahead, and the release check. These agree with our existing criteria.md and review gates;
no rule was changed.
