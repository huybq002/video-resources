# Blood Falls — commissioned director review, 2026-12-04

Owner request: sourced Blood Falls science explainer using create-reviewed-video.md, with explicit rejection of volcano-like imagery and a permanent scene/object research rule. No market-demand claim, posting, schedule or commit.

## Research and script decisions

Consulted the full-text primary studies cached in outputs/blood-falls/research (abstracts, introduction/background/methods and relevant figure captions): Badgeley et al. 2017 (https://doi.org/10.1017/jog.2017.16) and Sklute et al. 2022 (https://doi.org/10.3389/fspas.2022.843174). Opened field-setting Figure 1 and TEM Figure 9; observed features and per-beat decisions are in research/scene-research.md. The web tool failed with HTTP 404; direct HTTPS supplied the usable article bodies and figures. Blocked/failed attempted pages are not evidence. Reference figures are not reproduced in the video.

Writer: rejected a horror premise without scientific payoff; the opening resolves “not blood.” Screenwriter: rejected oxidation-only explanation because it left liquid water inside cold ice unexplained; first half explains salt, inferred pressurized pathways and freezing heat, second half explains surface chemistry. The original “millions of years” idea is qualified: ancient salt history does not date every drop. Reservoir shape is inferred, not an observed giant lake. The 2022 sample result is amorphous iron-bearing/chlorine-bearing nanospheres, not necessarily familiar crystalline rust; no claim that crystals cannot occur anywhere.

## Concrete visual rejection and fixes

The first vivid triangular red fan and pointed surroundings read as volcano/lava. Rejected output is archived under outputs/blood-falls/rejected/volcano-like-v1. Revised pictures use a broad pale grooved ice cliff, rounded distant slopes, rough ochre surface deposits and branching outlet channels, based on the actual field reference. This remains a simplified original 2D illustration, not a photoreal reconstruction. Below-ice water is a neutral-blue labelled cutaway; reaction particles become orange only after air contact. Salt and freshwater panels now visibly distinguish liquid ripples from ice symbols. TEM-inspired clusters are uneven and overlapping; the microscope icon is symbolic and explicitly not a micrograph or an instrument reconstruction.

Dissolving title overlays produced confusing doubled text and were replaced by motivated cuts. Portrait beaker/microscope illustrations were raised to clear notes while notes stayed inside the safe band. An EN portrait heat scene failed frozen detection (2.1s around 57.3s); closer framing makes boundary growth and heat arrows visible, and the rerender passed without relaxing the detector. Render failures and independent-verifier failures were fixed rather than waived. Missing post-piano master delivery manifests were regenerated and independently rechecked.

## Permanent owner rule

Updated .github/prompts/create-reviewed-video.md, scripts/trending/criteria.md, scripts/trending/README.md and AGENTS.md: script → scene/object inventory → actual viewed visual references → geometry/contact/motion decisions → native image inspection → encoded video review/revision. Each scene must document observed shape/material/scale/environment, causal movement, references actually opened, unknowns, simplification and misleading alternatives. A URL, label, counter or hash is not semantic approval. Rights to reproduce are assessed separately from research access.

## Production and review limits

One narrator per language: VI Hải Đăng (local VieNeu v3turbo), EN Emma (Edge). All picture revisions preserve the initially prepared narration bytes. Two native portrait halves per language cover all 20 beats using exact PCM excerpts and measured silent ending holds. Bottom captions retain verbatim narration; within-cue word timing is estimated. Original quiet piano arrangement uses the credited Salamander Grand Piano by Alexander Holm (CC BY 3.0); no claim of acoustic approval.

Viewed 320 final encoded direction samples across 30 boards: VI 76/38/42 and EN 80/42/42 (master/part1/part2). These include before/middle/after and authored contact/transition coverage. Per-edition editorial-observations.json binds the viewed boards to the final video hash. Browser reverse-seek and scene-graph checks establish deterministic mechanics; these diagrams have no character-hand contacts. Recent-output comparison found no matching custom action geometry with the compared skyquakes production; the older Bermuda renderer is not fully comparable. Neutral analytical backgrounds intentionally recur and are not evidence of visual novelty.

No continuous playback/listening, perfect artistic quality, acoustic voice approval, retention improvement or current-trend evidence is claimed. ASR repetition checks can miss errors. Remaining caption reading-speed warnings are retained below; typography/layout/contrast errors are not waived.

## Independent final verification

All six editions passed independent verification: source/reference/instrument hashes, initial narration preservation, voice identity, piano mix and unchanged encoded picture payload, 30fps native dimensions, full audio/video decoding, exact portrait PCM excerpts, deterministic browser seek, current direction receipts, all expected frame hashes, delivery codecs/hashes and viewed-board coverage. Zero detected frozen or black intervals in all six; zero source lint/layout/contrast warnings. Remaining craft warnings concern caption reading speed.

| Language | Edition | Seconds | Native dimensions | Viewed encoded samples | Reading-speed warnings |
|---|---|---:|---|---:|---:|
| vi | youtube | 127.860 | 1920×1080 | 76 | 41 |
| vi | shorts/part-01 | 59.590 | 1080×1920 | 38 | 31 |
| vi | shorts/part-02 | 69.520 | 1080×1920 | 42 | 35 |
| en | youtube | 156.100 | 1920×1080 | 80 | 1 |
| en | shorts/part-01 | 74.166 | 1080×1920 | 42 | 1 |
| en | shorts/part-02 | 83.184 | 1080×1920 | 42 | 0 |

Reproduction evidence: outputs/blood-falls/verification.json and independent-verify.log; per-project review/editorial-observations.json, review/direction/ and review/viewing-boards/; source and scene ledgers under research/; production-plan.json binds original narration. Native source authors: scripts/trending/examples/blood-falls/author.py and scripts/trending/episodes/blood_falls.py; piano in blood_falls_piano.py. verify.py independently checks, package.py packages only those verified video hashes. The final ZIP is CRC-tested and each entry is SHA256 compared to its source; outputs/blood-falls/zip-manifest.json records the package hash.
