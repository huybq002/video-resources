# Production review — 2026-11-27

Six actual HyperFrames renders with real VieNeu narration and original synthesized music. Manual publishing only.

| Project | Actual seconds | Native resolution | Voice/music RMS gap |
|---|---:|---|---:|
| nha-gia-kim/tiktok-01/project | 152.74 | 1080×1920 | 15.2 dB |
| nha-gia-kim/tiktok-02/project | 133.86 | 1080×1920 | 13.8 dB |
| nha-gia-kim/tiktok-03/project | 100.34 | 1080×1920 | 15.4 dB |
| nha-gia-kim/tiktok-04/project | 143.93 | 1080×1920 | 14.3 dB |
| nha-gia-kim/youtube/project | 532.10 | 1920×1080 | 14.6 dB |
| san-sale/project | 75.38 | 1080×1920 | 15.2 dB |

## Picture review

Viewed actual MP4 frames in checked-book-frames.jpg (TikTok parts 1–3 and continuous YouTube), checked-part04.jpg (wind, pyramids, return and treasure) and checked-story.jpg (room, phone POV, reactions and final callback). Original layered settings and consistent illustrated cast; storytelling uses its own full-frame articulated cartoon. No production/voice AI label is burned into the picture. Book attribution and episode number remain visible. Viewed the packaged original 1280×720 YouTube thumbnail: title is legible and fully within frame.

## Audio and technical validation

All six passed HyperFrames check and actual H.264 resolution/duration/audio validation. director_pass reported zero frozen/black windows. Full delivery audio decode, duration/volume/codecs, MP3 packet comparison and source/output hashes passed; package_release.py checks deliveries again. This is technical validation, not a claim of human listening or universal player compatibility. AAC MP4, MP3 MP4 and Opus WebM carry the same scored mix. Standalone voiceover.mp3 is speech only.

Original locally synthesized book music at 76 BPM and comedy at 108 BPM; smoothed ducking follows narration RMS, with fades and a peak ceiling. No sampled recording or reference-video audio was used. Approved first-part voiceover hash is unchanged. Long YouTube fade precision is covered by a regression test. All 25 book/tool unit tests passed.

## Editorial and caption limits

Nhà giả kim is an original paraphrase and brief interpretation covering the narrative arc, including the ending; it is not an unabridged audiobook. Four TikTok episodes are approximately 2:33, 2:14, 1:40 and 2:24. The continuous YouTube edition replaces episode bridges with newly voiced cues and runs 8:52. Cue provenance and measured timings are saved with each assembled edition.

Sources: publisher listing https://www.harpercollins.co.uk/products/the-alchemist-paulo-coelho ; reading guide https://www.readinggroupguides.com/reviews/the-alchemist/guide ; plot cross-check https://en.wikipedia.org/wiki/The_Alchemist_(novel) . No copied novel passage, book cover or example-video asset. Săn sale đến hết tiền is original fictional situational comedy, 1:15.

Caption timing within measured narration cues is estimated, not forced word alignment or exact lip sync. Story on-screen captions are editorial keyphrases held for reading; full narration is available in the estimated SRT. Caption/posting files contain AI disclosure. Nothing has been uploaded to social platforms or committed.

Publishing archive verified: 34 files, six main videos, AAC/Opus alternatives; ZIP CRC check passed.
