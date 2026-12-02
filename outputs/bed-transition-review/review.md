# Complete bed transition review — 2026-11-26

Actual renders:
- `motion-review.mp4`: 24-second silent fixture at 1280×720, 24 fps / 576 frames. Walk 0–5, run 5–10, chair entry/exit 10–15, complete bed sequence 15–24 seconds.
- `bed-transition.mp4`: actual source 15–24 s, re-encoded to an exact 9-second H.264 clip, 1280×720, 24 fps / 216 frames (ffprobe). No narration/music was generated.

Decoded the final bed clip at 4 fps and inspected all 36 samples in `encoded-motion-sheet.png`. Both actors (male shorts, female long hair/skirt) use the shared rig, opposed facings, scales 1 / .9.

Bed clip local times:
- 0–.5: standing.
- .5–1.35: sit on the edge; soles remain on floor.
- 1.35–2.9: lower torso behind hip and lift feet onto mattress.
- 2.9–5.5: lying hold; both soles and head/body meet the mattress, skirt follows knees.
- 5.5–7.05: raise torso/lower feet.
- 7.05–7.9: rise from seated to standing.
- 7.9–9: standing.

Corrections found during review: direct rotation was replaced by a staged transition; default far-arm IK now preserves its elbow side at entry; fully straight knees no longer acquire an artificial bend at the IK boundary; final ankle targets put both soles on the mattress. Earlier iteration stills in out/ preceded the final foot-settle adjustment; encoded-motion-sheet.png is the final decoded reference.

Validation: 25 JS + 17 Python tests passed (42 total), including continuous fixed-length bones at .009-second samples across two facings/three scales, head/mattress clearance, final sole contact, pose continuity, deterministic backwards seeks, look-cue stability, release/travel timing, minimum action duration and complete review-window coverage. Visual preflight passed the final fixture. Eight anatomy poses and five cross-topic snapshots were rendered again and inspected; see anatomy-sheet.png and ../visual-regression-v4/contact-sheet.png.

Shared authoring: Film.rest bed action needs t1-t0 >= 2.4 s, plus any desired lying hold; travel resumes no earlier than t1+2.4. Continuous review windows and body snapshots cover all phases. This remains a stylised 2D rig; authored blocking, furniture occlusion and wardrobe still require review. No commit or publication.
