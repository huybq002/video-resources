# Visual quality for every topic

Use the shared `motion/` rig and place library for every film, including money, mysteries, relationships and explainers.
Never copy a character drawing or patch a pose inside one video's direct.py. Fix anatomy, clothes and hair in the engine.

## Characters

- Define each identity once with `f.look`. Scene blocking changes position, scale and facing; it must not accidentally
  change skin, hair or clothes. A deliberate scene override needs a `costume_change` string explaining the story event.
- `bottom` is `none`, `shorts` or `skirt`; never trousers. Historical robes are explicit `robe=True`.
- Use supported `hairStyle`: short, long, curly or bald. Long hair uses the back layer behind shoulders and a separate
  fringe; neck, chin, eyebrows and eyes stay readable. Check both facing directions and bent poses.
- Check the complete silhouette: shoulders attach to torso, cuffs cover upper arms, garments cover hips, knee bends
  keep bone lengths, calves have no seam or skin cap beneath footwear, and soles meet the floor without floating.
- Breathing moves the upper body, not planted feet. Check several walk/run phases and the transition into sitting or
  kneeling. A mathematical skeleton pass alone does not prove that the drawing looks right.

## Places

- Choose a world appropriate to the era and subject. Shared modern starting points: `worlds.room()`,
  `worlds.street(modern=True)`, `worlds.courtyard()`. `farm`, `tavern`, village `street()` and `gate_night` remain available.
- Adapt architecture, colours, lighting, furnishings and signature objects to this story. Do not reuse an unchanged
  office or street for unrelated subjects, or place modern houses into a historical story.
- Scenic B2/B3 sets need readable depth: distant context, midground furniture/landmarks, and restrained framing accents.
  The automatic minimum is two populated layers and three distinct element types; that is a structural check, not a
  beauty score. Put details inside the actual camera framing and keep faces and hand actions clear.
- Add ambient life suited to the location: curtains/dust indoors, wind/foliage/passers outdoors, lamp glow at night.
  Do not add unrelated motion just to pass a check. Trigger environmental changes when the story asks for them.
- B1 remains deliberately minimal. Abstract B2/B3 scenes may set `visual_mode="minimal"` with a nonempty
  `visual_reason` explaining the story purpose; do not use this to excuse an unfinished physical setting.

## Acting and object contact

- Author attention with `f.gaze(scene, who, actor_or_prop_id_or_world_point, t0, t1)`. Let the speaker look at the listener,
  then at the object when it matters. An intentional look away should have a story reason. Avoid scanning-eye loops.
- Emotion actions ease in/out. Use `reaction_delay` for a brief response beat and `hold` to keep an expression across
  narration or a cut. Sadness does not automatically mean crying; request `tears=True` only when the script calls for it.
- Held props need a grip on their actual handle/contact surface, not the texture centre. Built-in grips cover common
  props; customise with `grip=[u,v]` if needed. Do not add a compensating pose or arbitrary y offset to hide bad contact.
- For an exchange, create the prop and call `f.handoff(scene, id, giver, receiver, t0, t1, contact=tm, point=[x,y])`.
  Block the actors within arm's reach. Both hands meet at contact, ownership switches there without resizing or
  teleporting, and hands release/retract afterward. Preflight blocks impossible reach and inconsistent ownership.
- Keep the exchange visible through release. A close-up that hides the carrier must also hide the carried prop;
  placed objects remain in the set. Check both sides of contact and the following close-up. Do not disguise a missing
  handoff with a cut. One helper handoff per prop per scene is supported; split more complex exchanges into scenes.

## Walking and furniture contact

- Walk/run feet use a distance-driven world-space stance/swing plan. Do not keyframe legs separately or add bob to
  the complete actor. Block a clear path and allow enough time for it; this is a stylised 2D gait, not collision physics.
- Draw furniture and its contact anchor together with
  `worlds.add_support(place, "chair", kind="seat", x=700, y=873.5, w=100, floor=930, facing=1)`.
  For a scale-1 actor the chair top is about 56.5 world units above the floor; scale this height and width with the actor.
  Use `kind="bed"` and a mattress width that contains the complete body for a lying shot.
- Place the actor on the same x/floor mark and face the chair correctly, then use
  `f.rest(scene, "hero", "chair", t0, t1)` instead of an unanchored sit/lie for a physical seat/bed.
  Walk to the anchor first; travel must finish before the rest action starts. Wait 1.2 seconds after a seat action
  ends, or 2.4 seconds after a bed action ends, before travel resumes.
  Preflight rejects incompatible furniture dimensions, position, and simultaneous travel/rest.
- Supported sitting keeps soles on the floor, hip on the cushion and default hands on the lap. Skirts fold over knees;
  explicit `top="tunic"` remains available. Supported lying aligns the body and skirt to the mattress surface.
  A bed action now sits on the edge for .85 seconds, then reclines/lifts feet until 2.4 seconds after t0.
  Give t1-t0 at least 2.4 seconds, plus any desired lying hold. At t1 the reverse transition begins; the actor is
  standing again at t1+2.4. The head ends behind the hip, feet rest on the mattress, and skirts follow the knees.
  Make the bed height reachable from the floor (about 65*scale) and keep the complete body inside its width.
  Do not add a separate sit action over the bed action. Review the full entry, hold and exit, including hair and occlusion.

## Review before delivery

1. Run `motion/make_film.py ... --stills-only --motion-review` when there is walk/run/rest/contact action. The renderer automatically runs the common visual preflight and rebuilds
   a stale engine bundle. Fix every preflight error; never bypass it for a different topic.
2. Inspect **both** `stills/contact-sheet.png` and `stills/body-sheet.png`. The body sheet removes captions and uses a
   diagnostic full-body camera on the actual cast and actions, so story close-ups cannot hide bad legs. Check individual
   PNGs in `stills/bodies/out/` where needed. These are diagnostic views, not the final story framing.
3. Inspect normal framing for background detail, readable objects, identity, hair and clothing. Check at least one
   full-body frame per character/setting, and each distinct walking, running, sitting, kneeling or lying pose present.
   The body sheet also samples before, on and after handoff contact. Check the grip and ownership in these individual
   frames, and verify held-prop visibility in actual story shots that hide the carrier.
4. Inspect `stills/bodies/motion-*.mp4` as continuous clips, using `windows.json` for scene/time spans. The
   `--motion-review` flag renders start/stop, mid-gait and handoff-contact windows with the full-body camera at 24 fps.
   Bed windows include the complete 2.4-second entry/release, with body-sheet samples in each phase.
   Windows are deduplicated and stop at scene cuts or `--seconds`; they are silent diagnostics. Stills alone cannot
   establish that feet stay planted or that a pose transition is smooth.
5. Render and run `scripts/verify_bundle.py video ...`; this repeats preflight on adjacent `film.json` and checks the
   encoded video/audio. Review encoded frames and movement as well. Report what was checked, with timestamps.

When changing the renderer, run `node --test motion/tests/*.test.mjs` and
`python -m unittest discover -s motion/tests -v`, then render the anatomy and cross-topic studies. Reproduce the latter:
`python motion/examples/visual-regression/direct.py outputs/visual-regression`, then
`node motion/tools/render.mjs outputs/visual-regression --still 1.5,4.5,7.5,10.5`.
These cover a furnished room, a night mystery, a courtyard and a deliberately minimal scene with the same cast, poses,
hair, skirts/shorts and footwear. Add the triggering pose to the study when fixing another visual regression.

For gait/furniture changes also generate `python motion/examples/motion-contact/direct.py outputs/motion-contact-review`
and render its complete 24-second clip. Check walking (0–5 s), running (5–10 s), sitting/standing (10–15 s), and
stand → sit → lie → sit → stand (15–24 s), both facings and scales. Never describe this silent fixture as a voiced story.
