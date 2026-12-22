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

## Addendum 2026-12-22: the two sibling folders
- "Giải thích khoa học 30 triệu view" (`1Zp46t...`): one Google Doc (untitled, identical to the install guide below) and
  `Giải thích khoa học.zip` (45 KB). Zip contents NOT read (binary; the connector cannot save it to disk). At 45 KB it is
  probably documentation/scripts, not the 249 KB+ studio, but that is a guess.
- "Skill Hoạt hình thế mặt Hoodie guy" (`1cGQ2I...`): the same install guide doc and `Ghép mặt hoạt hình Hoodie Guy.zip`
  (55.9 MB, NOT read). The guide names Node.js, Python, ffmpeg, `toon.ts` and `three.module.js`, so it is likely a
  Three.js toon-shaded animated character with a face composite; unverified.
- The guide (Vietnamese, for Claude Code on the user's own machine): unzip into a folder, ask Claude Code to check
  Node/Python/ffmpeg, run `setup.sh`/`setup.ps1`, test the first 20 s at 480p/720p, then give timestamped feedback with a
  lock ("fix only the glitch at 0:03, change nothing else"). The lock-the-rest feedback rule matches our approved-work
  preservation rules; the 20 s low-res trial matches our hard-passage-first rule.
- Not integrable yet: the actual skills are inside zips we cannot fetch. Needs the user to place the zips (or repos) in
  this environment/repo, plus licence confirmation, then inspect source before running (setup.sh runs installs).

## Addendum 2: the two zips, actually opened (2026-12-22)
Downloaded from the shared links after the owner allowed drive.google.com / drive.usercontent.google.com for the
`video-resources` environment (sizes matched: 45,438 B and 55,862,790 B). Unpacked in the session scratchpad only; read
SKILL.md, guides and scripts as text, viewed 4 of 47 sample frames. **Nothing was run** (no setup.sh, no render) and **no
third-party file was copied into the repo** (the 47 sample frames are cut from other creators' Shorts).

### A. `painterly-health-short` (45 KB) - from "Giải thích khoa học 30 triệu view"
Vertical 1080x1920 30 fps, 20-40 s, "3D painted" (WebGL Kuwahara + ink lines) acupressure / ice-cube health tips.
Workflow: script.txt + video.json (scene list from a fixed catalogue of 11 foot/ice/liver/X-ray scenes) -> mlx-whisper word
timing -> stills sheet -> render.sh (3 parallel Chrome jobs, ~1 s/frame, ~9 min per 30 s on a Mac) -> -14 LUFS mux.
Requires macOS Apple Silicon, Google Chrome path, mlx-whisper. Voice and music are NOT produced (voice file supplied).
| Verdict | Reason |
|---|---|
| Not integrated | Scene catalogue is a single health-tip topic; content is health/acupressure advice and claims, which our policy forbids (no advice, no unverified claims). Mac-only toolchain; our box is Linux. Keyword-highlight boxes conflict with the owner's text-only caption rule. |
| Ideas worth keeping | scene list as JSON with per-scene `start/end/out`; range re-render (`render.sh P name t0 t1`); a one-image stills contact sheet as the review step; rule "do not read engine code, change parameters". We already have the equivalents (shot plans, direction review). |

### B. `ghep-mat-hoat-hinh` "Hoodie Guy" collage face (55.9 MB) - from "Skill Hoạt hình thế mặt Hoodie guy"
Real photos of people/animals with flat 2D cartoon faces/eyes pasted on, 1080x1920 30 fps, fast cuts (1.5-3.5 s), Vietnamese
narration (Edge TTS `vi-VN-NamMinhNeural`/`HoaiMyNeural` at +18%, ~240 syllables/min), one-word ALL-CAPS captions
(Montserrat/Be Vietnam Pro, white with black outline), comic SFX (pop/whoosh/beep). The guide is a 1:1 reconstruction spec of
four specific Shorts; `tap-lenh/giong_doc.py` (96 lines) calls edge-tts for audio + word-boundary timing.
| Verdict | Reason |
|---|---|
| Not adopted as a style | It rebuilds particular creators' videos 1:1 from their frames (rights/originality risk, and the 47 frames must not be redistributed). Pasting faces on photos of real people conflicts with our "no real people" rule; animal photos from Wikimedia/NASA-class sources would be acceptable. Its Vietnamese voices are Edge cloud voices, outside our VI allowlist (local VieNeu only). Captions are one word at a time at TOP by default; the owner wants bottom captions. Mac Chrome path. |
| Adopted (small) | Shorts UI overlap zones for faces/props/in-story text: top y<130, right column x>940 & y>980, bottom y>1620 -> `scripts/media/shorts_zones.py` (advisory, 4 tests pass). Note: the owner's bottom caption (bottom=220 px) overlaps the bottom zone on purpose and stays. |
| Ideas worth keeping | deterministic seeded RNG for blinks; contact shadows for grounded cut-outs; waterline clipping; discrete mouth states held >=3 frames; Vietnamese all-caps diacritic headroom (~0.25 em) measured with `measureText`; 2 fps contact sheet from the final MP4 as a mandatory check; no unreadable tone fallbacks (`document.fonts.ready` before frame 0). All consistent with existing gates. |

### Updated overall verdict on the Drive folder
Docs + two zips are now fully read. None of the three engines (kutzergast Canvas studio, painterly-health, Hoodie collage) is
adopted: each is a fixed-topic or fixed-16:9/Mac-only tool, or reconstructs others' videos, and each overlaps an existing
engine here. The kutzergast engine still needs its licence confirmed and its `.cjs` files read (not in these zips).
