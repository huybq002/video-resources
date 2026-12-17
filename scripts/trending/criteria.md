# Seven required criteria for new trending productions

The owner requires all seven axes in the actual directing plan. The compiler blocks
missing fields and unsupported effects; render/final batch checks bind the resulting
HTML, speech, timing and assets and reject stale review frames. These are completeness
and integrity checks. A person/agent still has to view the result and assess meaning.
Keep original character/set designs; the reference channel's assets are not resources.

For actor mechanics and continuous profile standing/seated acting, read
character-direction.md. Author intent-specific performance keys, grounded feet and
visible support contacts. Review the encoded key/contact frames, including motion
between them. Reusing a rig is useful; recycling its complete action across unrelated
stories is still grounds for rejection. Legacy staged drawings remain separate.

| Axis | Author before render | Check in actual images/story |
|---|---|---|
| Acting | An intention and eye line per shot; actor shots contain anticipation, contact and reaction at increasing fractions, with pose/emotion/gaze. Held props stay on the same hand socket. Object shots state their visible action. | Action reads without narration; hand touches the intended prop; reaction has a cause; listener reacts. No three identical states labeled as acting. |
| Setting | Named original location, story purpose, at least three described layers and fixed continuity anchors. Create native resources for new locations/models. | Figures stand on the floor; scale and routes make sense; props/windows remain consistent. Library rooms must fit this actual story. |
| Lighting | Source (window/lamp/moon/ambient), side, color, intensity and narrative reason. Compiler draws a directional glow separately from the set palette. | Face/hands separate from background. Source direction is plausible. A lighting change is intentional; a color wash is not a claim of physically simulated light. |
| Color | Named palette states with wall/floor/sky/trim values and semantic meanings. Story states can share a palette; never change color merely to hit a quota. | Character identity and diagram variable colors stay stable. Warm/cool progression supports the situation, with sufficient value contrast. |
| Camera | Motivated framing, view and screen axis. Optional native placement and restrained travel/push have their own reason. Author both aspect ratios. | Establish place, show action, show reaction/causal object. Check eyes/hand placement and axis continuity. A crop alone is not a new action. |
| Transition | Every cut has a reason. Supported: hard cut, 150–600ms dissolve, 150–600ms left-to-right wipe. Soft transitions need a preceding shot and may occupy at most one third of adjacent shots. | Actual overlap/mask is visible without a black flash, double subtitles or lost information. Prefer cuts for new information; use dissolve for a justified state/time change and wipe for a motivated handoff. No decorative effect quota. |
| Script | Opening question, contradiction, mechanism, payoff, limits; one purpose/visual-evidence record per local beat; earlier-beat causal links; sourced claim IDs bound to approved summary.sources. | Narration actually fulfills the opening promise. Psychology distinguishes fictional events from sourced mechanisms. Phenomena shows the causal model and its limits. No source mapping or field label is proof of scientific truth. Each short resolves its own question. |

Schema: `examples/shot-plan.json` (synthetic test fixture). Complete original fictional
example: `examples/call-back/summary-{vi,en}.json` and `plan-{vi,en}.json`. This is an
example of directing, not a claim about demand or a scientific psychology explainer.

`direction.version=1` lives in the shot plan. `direction.script.beats` uses LOCAL beat
indices, including in split shorts. `direction.claims` lists id/text/source (URLs must
be in the approved localized summary). `direction.sets` maps shot set IDs to kind,
identity, continuity and layers. `direction.palettes` maps shot palette IDs to hex
colors and meaning. Every shot then has `lighting`, `camera`, `acting`, `palette`,
`transition` and `transition_reason`; non-cut transitions add `transition_ms`.

Actor phases: `{stage,at,pose,emotion,gaze,description}`; stage order is anticipation,
contact,reaction; first at=0, last <=0.85. Gaze supports forward/right/left/down. New
poses are rest/point/think/phone/open/call. `held_prop=phone` preserves the same prop
through all phases; changing pose does not create/destroy it. Custom actor drawings
need a real `svg_asset` for every phase with provenance; metadata alone is rejected.

The implemented acting changes authored pose drawings at the phase times and adds
small settling gestures/blinks. It is not skeletal interpolation, natural locomotion
or phoneme animation. Profile/seated/walk rigs and object-match transitions require
additional authored work; do not promise them in production plans.

Preflight `direction.py --summary ... --plan ...` before speech. Compile with compose.py
against measured narration, render using video.py, and run review_edits.py. That last
step now extracts actual phase and transition samples into review/direction/. View
all sheets, fix defects, rerender and re-extract before writing review.md. Final batch
verification checks those snapshots still match this video and directing receipt.

## Viewer/director rejection loop (owner correction, 2026-12-01)

Technical success is not editorial acceptance. Before animation, describe what each
shot reveals in `new_information`; name its `visual_family` honestly. Do not rename
the same room/diagram/pose sequence to manufacture variety. Inspect repeated actions
across the current film AND recent released/rejected films. Shared character design
is continuity; using the same performance for unrelated topics is not.

The compiler writes editorial-audit.json. Its status is always
requires-viewer-director-review, even with no findings. Counts cannot judge meaning.
It compares adjacent custom SVG bytes, so renaming identical drawings still flags
them. Different motion can justify a return; inspect whether it adds information or
restarts an action. Different hashes do not establish different meaning.
Watch chronological action sequences from the encoded output, not just attractive
midpoints: can a silent viewer follow intention, contact and consequence? Does a
returning image show a changed state/payoff? Would the scene fit any other topic if
its labels changed? Reject generic substitutions and author the missing action.

Record concrete defects, revisions and remaining limitations per round in review.md;
rerender and replace stale snapshots after picture changes. Include every cut, actor
phase, object start/middle/end and authored contact point in the review. Do not add
camera drift merely to evade freeze detection. Stop claiming an artistic pass from
lint, different asset hashes, snapshot counts or a self-issued numerical score.

Custom SVGs may use `motion` with a class target, normalized start/end, bounded from/to
transforms and a reason (see motion.py). Animate the actual interacting object, with
the target present in every phase. This supplies authored object motion, not an
automatic seated/walking rig. `captions.phrase_layout=true` enables measured two-line,
verbatim caption wrapping with estimated within-cue timing; inspect reading speed.

For simultaneous characters, use independently scoped `ensemble` actors and
different listener timing. Inspect elbow folding, shared table height, door-side
blocking, weather occlusion and prop continuity. A dry shelter must actually hide
rain over its occupants. No early payoff prop on a table if the script still puts
it in a bag. `verify_ensemble.py` compares each wrist to its own authored actor;
encoded action/transition frames remain mandatory after every picture revision.

## Owner narration and illustration direction (2026-12-01)

Trending story editions use one third-person storyteller throughout, with one voice
per language. On-screen people are illustrative actors, not alternating narrators.
Paraphrase their admissions/questions in the storyteller's voice instead of writing
spoken character exchanges. Do not infer vocal acting from written emotion tags.
Keep characters simple and distinguishable as the authored man/woman identities;
extra costume detail is not a quality goal. Prioritize gaze, pauses and reactions.

For each spoken beat, author the visible subject/action/detail that lets a viewer
understand that particular sentence: a remembered shelter, a shut door, an object
kept then returned, a hand leaving a cup, someone allowing a pause. A general seated
gesture or a chapter card does not establish this connection. Reuse a meaningful
motif only when its state changes or the narration makes a deliberate callback.
Review the encoded image against the actual sentence; a mapping field is not approval.

## Writer, screenwriter and director review

Use these as three editorial passes, not three independent people or votes. Before
speech, the writer checks for a specific desire, something the person cannot yet
admit, a concrete emotional cost and an ending earned by an observable choice.
Replace generic reassurance and diagnoses with authored details. Psychology explains
part of a person's experience; a study must not interrupt the story merely to sound
authoritative or predict an individual relationship.

The screenwriter checks cause and consequence: each beat changes what someone knows,
does or risks. An object can recur when its meaning/state changes. Remove repeated
explanations, duplicate emotional conclusions and dialogue assigned to different
narrators. Each portrait part still needs its own question and bounded payoff.

The director checks actual encoded chronological frames against the spoken words,
including action start, contact and consequence. A long beat must not restart the
same gesture or repeat an identical insert merely to satisfy a shot-length limit.
Hands, cups, reflections and remembered objects must have a visible cause/support.
Record what was rejected, what changed and which new encoded evidence was inspected.
Re-render affected editions and invalidate stale reviews. Do not stop because three
self-assigned scores say “excellent”; report remaining defects and the actual scope
of visual/audio review. Audience emotion and retention require viewer evidence.

## Layered setting and real speech gates (2026-12-03)

For new trending work, retain `scene_contract=1` on the localized master and all
parts. Read README.md's authored-locations contract. Draw actual native background,
state-changing action and foreground layers per shot; `narration_link` must equal
the actual local sentence. Explicit floor/surface contacts and motivated viewport
paths support staging; metadata and recoloring cannot replace new geometry/actions.
Review actual geometry-usage warnings against recent episodes before encoding.

Run review_audio.py on the actual prepared narration. A repeated generated phrase
can exist even when the script has no duplicate and the WAV decodes cleanly. Reject
unexpected ASR repetition, repair the affected speech deliberately, then regenerate
measurement/parts/pictures if timings changed. Do not blanket-resynthesize approved
speech for a picture-only change. Render/verify checks hash-bound speech receipts
for the new contract. ASR and sample counts never establish acoustic approval.

Cross-topic check / đối chiếu tập khác: chạy
`python3 scripts/trending/editorial_audit.py --project <new-project> --compare-project <recent-other-topic-project>`
(có thể lặp --compare-project). Lưu các project thực đã đối chiếu và đọc cảnh báo
matching_action_geometry; không tính bản dịch/tỷ lệ khác của cùng content_id là
một chủ đề mới. Kiểm tra này cần scene_layers để so riêng hành động; tập legacy
phẳng vẫn phải xem hình và đối chiếu thủ công, không báo “không lặp” từ dữ liệu thiếu.

## Color direction after the owner's palette rejection (2026-12-04)

Read `tiktok/references/color-direction-2026-12-04.md`. Author a color script by
narrative section: actual light/material, background value, subject separation,
semantic accent, and the reason for a change or hold. Do not cycle a preset by
shot number. A mystery need not tint every explanatory desk blue; a light neutral
evidence section can separate observation from analysis, while real night/sea/earth
retain their own lighting/materials. Keep causal marker and character colors stable.

Stage authors can set `stage.color_direction` (version 1, name, reason, continuity,
protected hex colors, per-role explicit color maps); `stagecraft.write` applies it
to actual layers with `color_direction.py`. Maps do not replace geometry, acting,
lighting or topic-specific composition. The opt-in API leaves legacy assets intact.
Always compare actual native before/after snapshots, inspect thin diagram strokes
and text against their immediate backgrounds, fix failed contrasts, and review the
encoded result if delivering a revised video. A palette name/receipt is not approval.

Owner clarification: color must obey time and light, not decorate the sequence.
Declare color context mode (physical/diagram), time (day/night/dawn/dusk, or
not-applicable only for diagrams), actual light source and actual sky colors.
Do not turn a physical night into cream daylight. A bright night sky requires a
specific visible luminous-event reason; windows/lights illuminate local surfaces,
not the entire sky. Dawn/dusk changes require a narrated time transition or an
explicitly labelled different explanatory view. Warm/cold air colors in a diagram
are semantic encodings, not evidence that real air glows. Preserve light direction,
cast/material identity and time continuity across cuts in the same place.

## Scene and object research before drawing (owner rule 2026-12-04)

After the narration/script pass, decompose each beat into its location, important
objects, interfaces and actual physical change. Before authoring geometry, create
`scene-research.md` or equivalent JSON: beat/narration, object, viewed primary visual
reference (figure/frame/location, cached image when available), observed shape,
relative scale, material/color, structure/support/contact, action path and outcome,
proposed simplification, uncertainty and misleading alternative interpretation.
Research newly introduced objects before drawing them. A bare URL is not evidence
that its image was viewed; identify what was actually observed. Knowledge-source
mapping alone does not establish visual accuracy or permission to reuse images.

Reject a scene if its unlabelled picture reads as a different object/process, if
motion has no supported cause/contact/outcome, or if inferred subsurface geometry
looks like direct observation. Compare native preflight and encoded frames against
the references; record concrete rejection → geometry/action fix → reviewed image.
Do not use titles, unique IDs or mechanical passes to excuse a misleading picture.
For Blood Falls, distinguish a glacier-face brine seep and rust-colored deposit fan
from a volcanic cone, lava eruption or an observed red underground lake. This is a
mandatory editorial gate; current automated receipts do not certify it semantically.

### Gate chất lượng hình và phối màu — owner correction 2026-12-04

Không bàn giao hoặc báo video hoàn thành khi chất lượng hình chưa đạt. Sau mỗi lần render phải mở hình từ MP4 thực và đánh giá lại: tách vật thể khỏi nền, tương phản màu/sáng tối, cỡ chữ ở kích thước xem thực, phân cấp điểm nhìn, màu vật liệu đúng nguồn, chuyển động và ý nghĩa khớp câu kể. Kiểm thêm bản thu nhỏ như trên điện thoại; chữ phụ hoặc màu nhạt không được làm mất cơ chế chính. Trạng thái đầu/giữa/cuối phải rõ; không kéo opacity thấp suốt câu khiến vật thể khó thấy. Không tăng bão hòa tùy tiện làm sai màu tự nhiên.

Nếu còn khó nhìn, hình sai nghĩa hoặc chất lượng chưa đạt: ghi trạng thái nội bộ **rejected / đang sửa**, sửa và render lại rồi xem lại. Không lấy pass kỹ thuật, số ảnh đã xem, hash hay báo cáo làm thay thế chất lượng thị giác. Chỉ xuất gói bàn giao sau khi không còn lỗi hình đã nhận diện; báo cáo cuối phải nêu bằng chứng trước/sau và giới hạn thật. Nhận xét chất lượng của chủ dự án có ưu tiên hơn self-review trước đó.

## Curiosity and rhythmic narration (owner correction, 2026-12-04)

Use `tiktok/references/viewer-rhythm-2026-12-04.md`: a concrete opening question,
early partial answer, motivated follow-up and resolved ending are hypotheses to
check against real viewing analytics. Do not turn cognition papers into watch-time
claims or prescribe constant fast cuts. Each picture must reveal action/evidence.
Author a beat's vocal intent and natural phrase boundaries before synthesis. Vary
real pauses and use only the chosen engine's supported controls. Do not infer
emotion from tags, alter approved audio for a picture-only fix or silently switch
voices on failure. With `delivery.version=1`, run normal prepare and retain the
phrase/PCM receipt; actual narration and exact excerpt integrity are gated during
render/verify. Supply a no-music audition and report the scope of listening honestly.

### Research phải quyết định hình dựng — owner rejection 2026-12-04

Có file nguồn hoặc đã xem một figure chưa đủ. Trước khi tạo **mỗi vật thể quan trọng**, nghiên cứu riêng hình dáng ngoài, tỷ lệ, chất liệu/bề mặt, màu và ánh sáng thực, cấu tạo/quan hệ không gian và cơ chế cần minh họa. Ghi rõ nét nào trong tài nguyên tạo ra tương ứng với đặc điểm nào quan sát ở nguồn; mở đối chiếu ảnh nguồn và hình dựng cạnh nhau. Nếu chưa đủ căn cứ để tạo vật thể thì nghiên cứu thêm, không lấp bằng hình học sơ sài rồi thêm nhãn đúng.

Đối với hiện tượng có thật, không được coi khối tam giác, tường trắng, nét ống gấp khúc hay các chấm màu là ngoại hình chân thực của địa điểm/vật thể. Sơ đồ có thể giản lược cơ chế nhưng không thay thế toàn bộ trải nghiệm thị giác và cảnh quan quan sát được. Nhãn “minh họa” không cứu được hình kém, sai đặc trưng hoặc không có sức hấp dẫn thị giác. Màu sinh động phải đến từ chất liệu, ánh sáng và phân lớp có chủ đích, không chỉ tăng saturation hoặc tô màu mạnh lên hình sai.

Trước khi chạy toàn bộ sáu bản, dựng thử **một cảnh thực địa chủ đạo và một cảnh cơ chế khó nhất**, xem ở kích thước thật và kích thước điện thoại, đối chiếu nguồn. Bác thử nghiệm nếu địa điểm không nhận ra được, vật thể thiếu cấu tạo/chất liệu, bố cục giống slide sơ sài hoặc không truyền đạt điều đáng xem. Chỉ nhân rộng hướng thiết kế sau khi tự giải quyết các lỗi này. Không tự xóa trạng thái owner-rejected chỉ nhờ sửa palette, đủ số ảnh kiểm hoặc pass kỹ thuật. Bản bị chủ dự án bác phải được đánh dấu lịch sử, tách khỏi gói bàn giao hiện hành.

Research correction after second visual rejection (2026-12-04): a real Blood Falls deposit may have cone/fan relief (2022 study introduction and Fig1). Earlier instructions against a cone mean **no volcanic/lava interpretation**, not flattening genuine terrain into a carpet. Preserve observed relief, fissures, irregular channels, crust, debris, scale and light. A source must determine those visible features before replacement object creation; do not keep the rejected geometry and only repaint it. Research evidence and rule updates are not a deliverable-quality video.

Profile leg review: both knees bend toward the authored facing direction; the
whole actor mirrors for reverse facing. Check actual sole/floor contact in standing
and seated shots, independently visible near/far legs, and furniture posts that
can be mistaken for an extra shin. Do not certify anatomy from fixed bone lengths
alone. `verify_ensemble.py` now checks these browser constraints with a deliberately
raised-shoe negative control; encoded silhouettes still need visual review.

Owner character correction (2026-12-04): standing people must look upright, without
bowed or crouched knees when the story calls for standing still. Stationary scenes
may use a visually reviewed Internet illustration with a verified reuse license,
pinned source/hash and credits. Prefer coherent head/body variants from one collection.
Do not rig/deform static art merely to add movement; show narrated actions through
purposeful hand/object shots. Place feet and seated hips against visible supports,
preserve aspect ratio and inspect native-size samples. A passing floor/bone test does
not approve the character's appeal. Current pinned option: Open Peeps (CC0),
`scripts/trending/licensed_people.py`; the old profile look is owner-rejected for this
revision. Do not silently reuse it for stationary people in subsequent videos.


Owner correction 2026-12-07: narration captions and explanatory annotations use text only, no filled background boxes or enclosing borders that obscure the picture. Use restrained text shadow/outline for legibility, maintain bottom narration placement and validate actual encoded readability. Existing approved media are not regenerated automatically.
# Owner reference style — 2026-12-09

For new psychology/story illustrations, read
`tiktok/references/aiducation-study-2026-12-09.md`: original paper/ink composition,
limited coral/yellow accents, simple colored-shirt people and causal progressive
reveals. `whiteboard.py` authors real native scene_graph assets and bounded motion;
select `captions.theme=paper-ink` for dark text-only bottom captions. This preference
supersedes a blanket requirement for shaded cutout imagery on those segments.
It does not waive sourced physical appearance, day/night lighting, claim checks,
full native editions, encoded review or writer/screenwriter/director revisions.
Do not copy the channel's scripts/assets or dark caption pill. A repeated paper
canvas is a workspace, not evidence of varied storytelling. Author new object
relationships/actions, and preserve diagrams' result states long enough to read.
