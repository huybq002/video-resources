# Character direction across topics

An actor is a person trying to do something, not decoration beside the subtitles.
First state the goal, obstacle, noticed information and resulting choice. Then author
what the viewer can see. A technically reachable arm or a changed expression is not
proof that the performance communicates the right intention.

Before accepting each actor shot:

- Can the silhouette communicate the action without the narration? Does the reaction
  follow something the actor actually noticed? Look first, act second, settle last.
- Does the eye line land on the person/prop/task? Avoid a permanent smile or a neutral
  face through every setback. Small reactions can work; do not exaggerate every word.
- Do the pelvis, chair, thighs, knees and shoes form a plausible supported pose? Shoes
  touch the floor; wrists stay on a desk/handle while the body reacts. Do not move the
  entire cutout around a pencil tip to mimic a real seated weight shift.
- Are props in the same hand, with fingers in front of the grip? No instant phone
  creation, hand changing sides or reaching beyond actual limb lengths.
- Is movement continuous and motivated? Include anticipation, contact, reaction and a
  settling hold. Constant bobbing, blinking or camera drift is not dramatic action.
- Does this action belong to this story? A buyer hesitates and withdraws a card; a
  tester maintains contact and inspects a result; a listener processes an answer.
  Do not paste any of those complete actions over an unrelated explanation.

Keep identity stable within a film, but author different cast silhouettes/designs when
needed. Hair, clothing and skin colors are design choices, not personality or social
role stereotypes. Preserve screen direction and dominant hand across cuts.

## Opt-in articulated profile actor

`performance.py` implements authored standing/seated profile drawings facing either
side. It interpolates intention keys and solves two-link arms and legs, baked into
seekable SVG attribute animation at >=30 Hz, with at least 120 intervals per cut
so short close-up reactions keep the same geometry tolerance. Both feet stay anchored; optional contact
intervals pin a wrist to an actually drawn support. There is no automatic walking,
turn-around, front-view rig, finger articulation, phoneme sync or inferred acting.
Legacy preset figures and original custom SVGs remain separate supported paths.

A shot adds `performance` and `camera.view=profile`. The existing acting contract and
three editorial review phases remain required; actual continuous movement comes from
performance keys. The native default drawing is used unless a custom original SVG
contains the required `rig-*` groups (see compose.py); custom scenery can therefore
keep its own original design around the reusable actor.

```json
{
  "version": 1,
  "stance": "seated",
  "facing": "right",
  "keys": [
    {"at": 0, "intent": "Read", "right": [175, -235], "gaze": [225, -235]},
    {"at": 0.5, "intent": "Notice the sound, keep the task", "right": [175, -235], "lean": 5, "gaze": [290, -310], "brow": 7, "mouth": -5},
    {"at": 1, "intent": "Return to reading", "right": [175, -235], "gaze": [225, -235]}
  ],
  "supports": [{"id": "desk", "kind": "desk", "point": [175, -235]}],
  "contacts": [{"hand": "right", "start": 0, "end": 1, "target": [175, -235], "support": "desk", "reason": "The reading hand remains on the tabletop"}]
}
```

Coordinates are local to the actor's floor anchor, before facing/mirroring/native
placement. Keys cover 0..1, strictly increase, and name their intention. Supported
channels: left/right wrist `[x,y]`, gaze target `[x,y]`, lean/head_tilt degrees,
brow/mouth curvature and eye_open (0..1). Unspecified channels use stance defaults
at each key, not an inferred performance. Arms are 96+90 local units; legs 130+130.
Unreachable sampled targets fail instead of stretching. Contacts require matching
entry/exit keys and a named visible support; desk, stationary lever and a short surface edge (for a shared authored table).
A stationary lever fixture tests gripping, not physical lever simulation.

Optional `prop={kind:phone|card|ball|cup|letter, hand:left|right}` stays under that hand's transform.
Optional blinks are explicit `{at,duration}` fractions; duration is 0.015–0.15 of a shot.
Optional `actor` resolves to `cast.characters[id]`. Designs support skin/hair/shirt/
trousers colors and wave/cropped/curls/bob hair silhouettes. Otherwise hero_design and
hero_color apply. This is a limited design vocabulary, not arbitrary character art.

## Evidence and review

`performance_demo.py` authors four independent silent test situations (choice,
experiment, dialogue, supported task), in both native formats. These are fixtures,
not scripts for a publishable multi-topic film and not a market-demand claim.

```bash
python scripts/trending/performance_demo.py --out outputs/character-performance-review --gsap /path/to/gsap.min.js
PLAYWRIGHT_MODULE=/path/to/playwright node scripts/trending/review_performance.cjs outputs/character-performance-review
python -m unittest discover -s scripts/trending/tests -v
```

Browser review checks actual SVG limb lengths/contact positions at nonchronological
times and pixel identity after reverse seeking, then exports native silent 12fps
videos. It does not grant artistic approval. Inspect encoded before/contact/reaction
frames. Production still uses real narration and normal 30fps render/delivery gates.
The episode-specific `episodes/character_revision.py` shows integration with preserved
narration and bespoke scenery; its complete scene blocking is not a reusable template.

## Independent actors in one shot

Use `ensemble` instead of `performance` for one to four named actors in the same
custom native SVG. Each entry has `id`, `performance`, normalized `x`/`floor` and
local `scale`. `draw_ensemble` creates an `actor-ID` scope; `compile_ensemble`
requires exactly one complete rig in each scope and directs only that actor.
Give listeners different timing, gaze and restrained reactions. Two duplicated
rigs under an unscoped selector are not a conversation. Empty/malformed ensembles,
unknown cast designs, duplicate scopes or rig targets fail.

Optional per-performance `arm_bend={right:-1}` (left/right signs ±1) chooses an
elbow's folding side for a chest-directed hand. It is constant during the shot;
interpolating the sign would collapse a bone. Inspect the actual silhouette, not
only a mathematically valid IK solution. A shared table's drawn surface must match
the wrist support; do not stack an unrelated table behind a floating cup.

`episodes/after_breakup.py` authors a commissioned new story with original cafe,
rain shelter, split hallway, flat and park sets. Its scarf, camera blocking and
acting are specific to that story. Do not relabel the complete sequence for a new
topic. The reusable parts are independent rig scopes, elbow direction, supported
props and the review protocol. No automatic walking or finger release is added.

```bash
PLAYWRIGHT_MODULE=/path/to/playwright python scripts/trending/verify_ensemble.py outputs/after-breakup/vi/youtube/project
```

This compares actual browser wrists against each actor's OWN authored performance,
checks bones/contact and reverse-seek pixel identity, then takes before/after stills.
It does not render production video or replace encoded direction-frame inspection.


Costume options: cast.characters[].outfit = cardigan or collared-shirt add full
sleeves, neckline/placket and garment detail nested inside the sole animated torso.
Legacy sleeveless remains the default. Keep skin/hair/outfit stable through dialogue;
cast gender is authored identity metadata, never inferred from hairstyle or used as a
mechanical body/gesture preset. Costume changes need actual motion-frame review.
