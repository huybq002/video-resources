# Time compression — color picture revision, 2026-12-07

Status: six final native exports rendered, reviewed, independently verified and packaged.

Owner requested applying the colored characters to the existing video. Source is
outputs/time-compression-v2, new root outputs/time-compression-color. The authored
revision script replaces the licensed person groups in the existing native shot
plans, preserving placement, contours and edit timing. Linh wears teal, friend
terracotta and the older adult muted blue. The independent color asset manifest
preserves original CC0 attribution to Pablo Stanley and records paint/mask changes.
Standing/seated silhouettes use the existing outfit family; these are not one
continuous action or new articulated acting.

Research/preview: the reviewed six-color asset sheets were consulted before
replacement. Actual browser snapshots of all 38 person-bearing scenes per language
were viewed across the three native editions, including wide study comparison,
dinner and portrait dusk close views. Floor/aspect negative controls and browser
scene/contact/seek checks ran. They do not replace final encoded viewing.

The analytical field in person-bearing diagrams was made lighter so dark trousers
separate from the backdrop. Physical day/rain/dusk/night scenery remains as before.
The first full VI export was rejected: director_pass detected 2.2 s at 81.9 s and
2.333 s at 98.567 s. Both actual encoded frames were extracted and viewed. Lightening
all conceptual backgrounds had made small motions less detectable in the clock/
recall and clock/filmstrip diagrams. The correction restores the original background
for diagrams without people, retaining improved separation only where needed for
colored figures. The rejected MP4/log/check are under rejected/round-01-background-freeze.
No detector threshold was relaxed and no warning was overridden.

Eight licensed-people regression tests passed (library-tests.log). No new narration
was synthesized. Final verify_color.py must independently require byte-identical
approved voiceover.wav, mix.wav, score.wav, summary.json and timeline.json in all
six editions, in addition to the existing full-decode/delivery/scene/research/direction/
actual-viewing and exact-PCM portrait requirements. These final gates ran and passed:
outputs/time-compression-color/final-command-exits.json records verify=0 and package=0.

Actual encoded review covered 1,146 planned samples on 97 viewing boards, including
phase/contact and dissolve samples. All current boards were viewed and observations
bound to their current MP4 hashes in each project's editorial-observations.json.
Byte-identical sampled images share a visible tile; their sample indices remain mapped.

| Edition | Seconds | Encoded samples | Viewed boards | Remaining craft warnings |
|---|---:|---:|---:|---:|
| VI 16:9 | 220.570 | 284 | 24 | 73 |
| VI portrait 1 | 108.220 | 144 | 12 | 51 |
| VI portrait 2 | 114.100 | 141 | 12 | 56 |
| EN 16:9 | 244.530 | 288 | 24 | 1 |
| EN portrait 1 | 118.270 | 148 | 13 | 3 |
| EN portrait 2 | 128.010 | 141 | 12 | 1 |

All six passed full audio/video decoding, current delivery/source/frame hashes,
native dimensions at 30 fps, exact PCM portrait narration excerpts, research/provenance,
browser floor/contact/reverse-seek checks and final video verification. The final
detector reports zero frozen intervals and zero black intervals in every export.
verify_color.py independently compared voiceover.wav, score.wav, mix.wav, summary.json
and timeline.json against time-compression-v2: all five files are byte-identical in
all six projects. Actual new master MP4 ASR checks completed for VI and EN; no new
narration was synthesized. ASR is not a guarantee of every spoken word.

Viewed findings: teal Linh, terracotta friend and muted-blue older adult remain
recognizable on physical and analytical backgrounds. Standing/seated proportions
and chair/floor placement are retained. Day/rain/dusk/night scenery keeps its logic;
concept backgrounds with people alone are lightened. Existing limits remain:
illustrations have static body poses, some closer framing puts bottom captions over
shoes, and secondary diagram annotations are small at phone scale. Retained craft
warnings concern caption reading time; color revision does not fix them. Sample
inspection is not continuous playback/listening, acoustic approval, perfect acting
or evidence of audience retention.

Delivery: outputs/time-compression-color/Time_Compression_Color_VI_EN_6_videos.zip
contains six MP4, two thumbnails, VI/EN descriptions, credits, README and two no-music
voice auditions. Fourteen entries passed actual ZIP CRC and SHA256 comparison.
Size: 148,635,343 bytes. ZIP SHA256:
b157432d8a644950676e9cee9b566ac9aaca72c1ea093831acef7fa32f182aaa.
See verification.json, zip-manifest.json and final-verify/package-confirmed.log in the
new output root for machine evidence. Original v2 exports and ZIP remain available.
No commit, schedule, upload or posting performed.
