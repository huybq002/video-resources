# Reference channels, round 2: audio, voice and how to build each type

Measured on the 11 downloaded reference videos (3 x 88taichinh, 3 x bee.bo176, 2 x moneyinmono, 3 x nolledge) with ffmpeg (EBU R128 loudness),
librosa (spectrum, onsets) and faster-whisper `tiny` (is there speech, how much). Nothing here was listened to by a person; "Vietnamese
word counts" are approximate (tiny model). Pace/visual numbers are in `ref-findings-v1.md`.

| channel | speech | words / s | loudness | spectrum | what carries the video |
|---|---|---|---|---|---|
| moneyinmono | NONE (0-3 s of noise in 62-64 s) | 0 | -17 / -16 LUFS | 53-90 % of the energy below 150 Hz | a bass-heavy beat + a sound for every coin / hit; text only in labels, a YEAR chip and a two-line end card |
| nolledge (EN) | continuous (98-100 % of the time) | 2.8-3.6 | -9 LUFS (very hot, little dynamics) | bass 20-48 %, mids 38-60 % | voice over a loud bouncy bed, a sound on every pop of the picture |
| bee.bo176 (VI) | continuous | 4.2-5.2 | -13 LUFS | 28-31 % below 150 Hz | voice over a driving bass + beat bed |
| 88taichinh (VI) | continuous | 3.8 | -21 LUFS | nothing below 150 Hz | the voice alone (a phone-recording sound), no music |

## moneyinmono (silent diorama) - how to build it
- One continuous shot, 62-64 s. Two sides, each with a label on a white plaque (`MONTHLY PAYMENTS` / `PAY CASH`, `COUCH` / `SIDE HUSTLE`).
- A `YEAR n` chip at top centre counts up (year 1 .. 7-8). Every year something visibly changes: piles grow, a red DEBT jar appears,
  a house gets built, "MISSED" / "PAID" stamps, small tags (`+2`, `+6`, `PAY 3/HIT`, `SIDE JOB 14/YEAR`).
- Two (white) stick figures per side doing a repeated job; coins fly every second; the picture changes by events inside the frame, not by cuts.
- The last 4-5 s: the labels leave and a two-line end card appears (line 1 plain, line 2 in gold): `SAME PAY. SAME RAISES.` / `MONTHLY PAYMENTS VS CASH.`
- Watermark `@moneyinmono` bottom centre; no voice, no karaoke, no running captions.
- The references are dark (black room, warm lamps). Our house rule is a bright, saturated look (owner), so we keep the structure and a bright `dio` room.
- Sound: a steady beat with a heavy low end, and a different sound for each event (coin clink, hit, whoosh, tick while a counter runs).
  Built in `scripts/trending/scenegen/sound.py` (profile `dio`); spec flag `"silent": true`.

## nolledge / bee / taichinh
- nolledge: voice is fast (3 words/s) and the picture never waits: one huge keyword per phrase on paper, a sound on each pop, a loud bright bed.
- bee: longest videos (97-120 s), ~600 words, a driving bed; one-word karaoke.
- taichinh: voice only. Do not add a loud bed; a very quiet pad and tiny effects (profile `taichinh`).

## Music and sound-effect sources (research, 2026-12-14)
Licences were read from search results only; check each model card / licence file before shipping.
- Our own synthesis (`sound.py`, numpy): no samples, no licence question. Used now. Limits: it sounds synthetic; nobody has listened yet.
- Procedural effects generators (code/output usable commercially, check each repo): jsfxr (npm), pyfxr (PyPI), bfxr2, rFXGen - coin, hit, pop, blip presets.
- CC0 effect packs (OpenGameArt: Kenney interface sounds, "GUI Sound Effects" by Lokif, chiptune SFX pack): good quality, but opengameart.org is not on this
  session's network allow-list; the owner can download and drop the files into the repo (`assets/sfx/`).
- Text-to-music models: Stable Audio 3.0 (community licence, free commercial use under a revenue threshold), MiniMax Music 3 weights (sources disagree:
  commercial with attribution vs CC BY-NC) - read the Hugging Face model card first; Stable Audio Open 1.0 and (to check) MusicGen are non-commercial.
  Heavy to run on CPU; weights come from huggingface.co (allowed).
- CC0 music: the Free Music Archive metadata on Hugging Face can be filtered for CC0 + instrumental, but the audio must be fetched from the archive
  site and each licence verified.
