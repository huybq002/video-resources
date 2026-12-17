# Finding My Own Beat — rendered MV, 2026-12-02

Owner-commissioned full-song 2D cutout MV, separate from the earlier whale documentary. Output: `outputs/music-video/finding-my-own-beat/delivery/`. Native 1920×1080, 30 fps, 5,424 frames, 180.8 s. Thirty authored shots across room / rain doorway / street / rooftop. The memory photograph, filled cup, catching balance, growing rhythmic gestures and closing the photograph drawer carry the separation-to-agency arc. Original owner-supplied character parts are chroma keyed; sets/props and procedural performances are drawn for this song.

## Actual validation

- HyperFrames final check passed, zero lint/runtime/layout/motion/craft/audio issues in its samples: render/check-final.log. Render completed with four capture workers; output.mp4 is an actual full render.
- Browser review: 90 start/middle/end images, no page errors, deterministic reverse seek passed.
- Both delivery MP4s fully decoded with ffmpeg -xerror. H.264 1920×1080 / 30 fps. Audio starts at zero. Encoded video packet hashes match across both editions.
- AAC primary is muxed from the original song at 320 kb/s; no added score, voice, filters, edits or arrangement changes. Its decoded mono 16 kHz waveform correlation to the source at zero lag is 0.999627997. This measures alignment/similarity, not perceptual approval.
- The original-audio edition copies MP3 packets exactly; audio packet hash equals source. Source file SHA256: `82724d241b44350626cbb2ec4d819752577a78db7a6ebe58666e56b6bd3c709a`.
- 118 actual encoded full-frame samples were viewed on eight chronological sheets, plus nine tap detail crops. Hashes and planned phases are in verification.json. No black intervals detected.

## Review findings and revisions

Initial previews were rejected for green-key color overflow, default GSAP seek suppressing canvas updates, folded resting arms, bowed standing legs, detached close-up forearms and a camera/seat mismatch. Fixed chroma math, property-setter drawing, full-scene camera transforms, reachable arm targets/hand rotation, leg proportions and close-up sleeve extension. Door contact follows the knob; room photograph sits on the dresser; the cup fills as water pours; hands withdraw before the drawer closes. The concluding walk continues toward the door during the fade.

Freeze detector flags were retained and assessed honestly: 6.20–8.37 s and 24.53–26.80 s hold the photograph before the hand advances; 127.67–130.50 s has small rhythmic wrist pulses. Nine encoded crops at 127.80–128.20 s show a skin centroid vertical range of 9.99 px. These are holds/low-motion passages, not a claim of zero detected freezes.

## Limits

This uses a simple front-facing cutout rig and stylized procedural steps/gestures; it is not naturalistic choreography, a multi-view character turn or phoneme sync. Some torso/limb joins remain visibly mechanical. Background staging is intentionally restrained. Estimated musical section boundaries and tempo are not verified lyric/downbeat alignment. No unverified lyric subtitles were added. Review was by sampled encoded images plus signal checks, not continuous viewing/listening or automatic artistic approval. No upload, schedule, release, commit or changes to prior commissioned audio/video.

Source: scripts/music_video/build_finding_beat.py, finding_beat.html, review_finding_beat.cjs and finish_finding_beat.py. Only the new MV source/output area is authored for this task.
