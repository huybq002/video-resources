# hezb-motion: the film engine

Since 2026-11-17 (owner decision) every Hezb Stories video is drawn by this engine, replacing the stickman-video-director
runtime. A film is a web page with `render(t)`. Headless Chromium renders it frame by frame. Everything is code: no
image or video model, no paid API.

```
story.json ──narrate.py──► voice/ (narration.wav, timing.json) ──align.py (faster-whisper)──► voice/words.json
      │
      └─ direct.py (you, the director, with director.py + worlds.py) ──► film/film.json
                                                            │
             tools/score.mjs (Tone.js) ──► film/out/score.wav
             tools/render.mjs (Chromium + the engine) ──► film/out/video.mp4
             mix.py (voice + score + room tone + foley, −14 LUFS) ──► the film
```

## What each library does

| library | job in the engine | file |
|---|---|---|
| PixiJS | the stage: parallax layers, actors, props and the camera, rendered on WebGL | `engine/index.js` |
| paper.js | hand-inked vector drawings: houses, hills, fences, tables, doors, props | `engine/places.js` |
| p5.js | generative painting: skies, paper grain, wheat and grass strokes, mud, planks, stones, stars | `engine/places.js` |
| OGL | the final GPU composite: grade, vignette, grain and light; 3D insert shots (`three3d.js`) | `engine/post.js`, `engine/three3d.js` |
| GL Transitions | the transition shaders between shots (MIT ones only) | `engine/post.js` |
| glTF-Transform | builds the 3D story props (ring, coin, cup, lantern) as `.glb` | `tools/props3d.mjs` |
| tsParticles | weather and air: rain, drizzle, dust, leaves, fireflies, smoke, confetti, snow, flies | `engine/particles.js` |
| Rapier | rigid props that fall, bounce and settle: coins on a table, a thrown hoe, spilled food | `engine/physics.js` |
| Matter.js | hanging things on ropes: lanterns that swing when a story moment hits them | `engine/physics.js` |
| react-spring | its spring presets, solved in closed form: pose blends with anticipation and settle; captions that spring in | `engine/springs.js`, `engine/overlay.js` |
| React | the caption layer, rendered on every frame | `engine/overlay.js` |
| anime.js | scene title cards and story text: timelines that are only seeked, never played | `engine/overlay.js` |
| Tone.js | the original score, composed from the film's sections and hit points, rendered offline | `engine/score.js`, `tools/score.mjs` |
| faster-whisper | word timings: mouths move on the speaker's words, captions light up word by word, actions land on their word | `align.py` |

Each frame is a pure function of `t`. Nothing reads the clock or `Math.random`.
- Physics is simulated once at load.
- Particles are stepped from a seeded start.
- Springs are closed-form.
- Anime timelines are seeked.

So any frame renders the same on every run, and the workers can split the film.

## The direction rules (owner, 2026-11-17)

1. **No motion without a purpose.** A character at rest only breathes and blinks. Every other movement is a verb in the
   action list that the story asks for (walk out, hand over the bag, kneel, run with open arms). There are no gesture
   loops.
2. **The world lives around the story and reacts to it.** Birds cross; smoke rises; wheat bends in gusts; rain falls on
   the pig farm; the tavern crowd toasts. Story moments trigger the world: birds scatter when the father runs, the
   lanterns swing when the coins slam down, wind sweeps the wheat when the hoe is thrown.
3. **A new picture often.** A shot lasts at most about 6 s. Shot kinds vary (wide, medium, close, two, over, detail,
   track, reveal, 3D insert). Never use the same kind three times in a row. `director.py` checks this on save.
4. **Objects the words name are on screen when they are named**, big enough to read: the bag, the coins, the bread, the
   ring, the robe.
5. Sound follows the picture:
   - every visible action has a sound;
   - the score has real silences before turns;
   - the score swells on hit points.

## Commands

```bash
bash motion/install.sh                                            # node modules + bundle (runner: links the image's modules)
python motion/align.py outputs/<id>/voice                         # words.json (faster-whisper)
python outputs/<id>/direct.py                                     # film/film.json
node motion/tools/props3d.mjs outputs/<id>/film/models ring coin  # 3D props used by insert3d shots
node motion/tools/render.mjs outputs/<id>/film --still 5,20,40    # review stills (out/still-*.png)
node motion/tools/score.mjs outputs/<id>/film                     # out/score.wav
node motion/tools/render.mjs outputs/<id>/film --workers 3        # out/video.mp4 (RENDER_GL=gpu where a GPU exists)
python motion/mix.py outputs/<id>/film outputs/<id>/voice outputs/<id>/<id>.mp4
```

The worked example is `examples/prodigal-son/direct.py`: a 5-minute film with 120+ shots, 11 scenes and 125+ actions.

## Credits and licences

- Libraries: PixiJS (MIT), paper.js (MIT), p5.js (LGPL-2.1, loaded unmodified as a library), OGL (Unlicense),
  gl-transitions (MIT; only MIT shaders are used), glTF-Transform (MIT), tsParticles (MIT), Rapier (Apache-2.0),
  Matter.js (MIT), react-spring (MIT), React (MIT), anime.js (MIT), Tone.js (MIT), faster-whisper (MIT), Playwright
  (Apache-2.0), esbuild (MIT).
- Font: Patrick Hand (SIL OFL 1.1, `fonts/OFL.txt`).
- Techniques were learned from these projects. Their code was not copied, and none of their characters, films or style
  texts are used:
  - lemo-opuscar (code MIT; docs CC BY-NC 4.0): frame-by-frame capture with workers, one timeline driving picture and
    sound, the review loop;
  - mg-styles-15 and mg-video (MIT);
  - huashu-art-motion (MIT; its demo characters are excluded from that licence).

## Reference for the director

**Place elements** (`far`, `mid`, `front`, `near` lists in a place spec; coordinates in the 1920x1080 world):
- paper.js: `hills`, `dune`, `ground`, `road`, `house`, `shack`, `tree`, `palm`, `fence`, `wall`, `floor`, `window`, `door`, `table`, `shelf`, `pen`, `trough`, `well`, `gate`, `stall`, `sign`, `boulder`.
- p5.js: `field`, `grass`, `mud`, `planks`, `bricks`, `stones`.
- Sky: `{top, bottom, sun:[x,y,r], moon:[x,y,r], stars:true}`.

**Ambient life** (`ambient` list, drawn with the camera): `clouds`, `birds` (`scatter` = story time they burst up), `smoke`, `wheat` (`gusts`), `pigs`, `glow`, `cloth`, `ripples`, `fire`, `passers`.

For lived-in modern locations, add `bookcase`, `desk_items`, `wall_clock`, `sunbeam`, `townhouse`, `paving`, `gardenbed` and `courtyard_wall` to the place layers. `townhouse` accepts `wall`, `roof`, `door` and `glass` colours. Ambient `curtain` (`x,y,w,h,phase`) and `foliage` (`x,y,s,color,seed`) add a restrained breeze. Put details where the authored camera sees them; keep faces and hand actions clear. Layer far architecture, mid furniture/planting and limited foreground accents rather than filling every empty space.

**Particles** (`particles` list; `near: true` = in front; `t0`/`t1` limit them to part of a scene): `rain`, `drizzle`, `dust`, `leaves`, `fireflies`, `smoke`, `confetti`, `snow`, `flies`.

**Props** (`f.prop(scene, id, prop, x, y, s=...)`, with `held=[{who, t0, t1}]` to put it in a hand, `follow={who, dx, dy}` to carry it along with someone, `pop=t` to spring it in, `keys` to move it, `from`/`until` to show it for part of the scene):
`bag coin cup bread ring robe sandals lantern pod stick donkey bed jar bandage`. New props are small paper.js functions in `engine/places.js` (`PROPS`).

Held props attach by a texture grip (`grip=[u,v]`, coordinates 0..1); common grips are in `engine/staging.js`.
Bag grips sit on the handle. Attachment offsets `held[].dx/dy` default to zero. Held size is in world units so changing
owners cannot resize the object; `scale_with_actor=True` is an explicit option for a single carrier. Held/following
props disappear with a hidden/exited owner, while placed props remain. All poses are evaluated afresh before drawing,
including hidden actors, so seeks and reverse angles never reuse stale hand positions.

Use `f.handoff(scene,"bag","giver","receiver",t0,t1,contact=tm,point=[x,y])` after creating the prop. It owns the held
timeline: giver before contact, receiver from contact onward. Both hands reach the same world point and then retract,
using fixed-length two-bone IK. The prop keeps its size and position across contact. Block actors close enough to reach;
preflight rejects unreachable contacts, overlapping owners, gaps and owner changes without a handoff. `from_hand` and
`to_hand` accept `front`/`back`. One handoff per prop per scene is currently supported; the helper rejects an existing
held timeline instead of replacing it silently. Inspect contact and the complete release, including reverse shots.

Author attention with `f.gaze(scene,"listener","speaker",t0,t1)`; the target can also be a prop id or `[x,y]` world point.
Pupils ease into/out of the direction, with no idle gaze loops. Emotion actions use a short smooth onset/release;
`reaction_delay=.12` delays expression and `hold=t` keeps it through a reaction shot. `tears=True` explicitly requests
tears; sadness alone no longer creates flashing tears. Nods/shakes are single beats rather than repeated cycles.

**Actor looks** (`f.look`): `shirt sleeve longSleeve vest apron belt shoes skin hair hairStyle(short|long|bald|curly) beard moustache headcloth band robe skirt rags mantle sash trim`.

Clothes are explicit: `top="shirt"` ends at the hip; the legacy default is a longer tunic. `bottom="shorts"` or `bottom="skirt"` uses `bottomColor`; `bottom="none"` leaves the legs uncovered. Legs use the skin colour, never automatic long trousers. The old `legs` colour is a fallback for `bottomColor`. `robe=True` keeps the long historical garment; `longSleeve=False` can override its default long sleeves. Use the same base `f.look` for a character throughout the film, with scene overrides only for an intentional costume change.

For example: `f.look("hero", shirt="#d65b48", top="shirt", bottom="shorts", bottomColor="#334a70", hair="#4a3024")`. Keep the hero's shirt colour exclusive to the hero. `motion/examples/wardrobe/film.json` exercises shorts, skirts, tunics, robes, sleeve lengths and seated/kneeling/walking/running poses. Render review snapshots with `node motion/tools/render.mjs motion/examples/wardrobe --still 0,2,4` after building the engine.

**Verbs** (`f.act(scene, who, verb, t0, t1, emotion=...)`): `walk run` (`to=[x,y]`, `open`, `carry`), `give take beg point wave cheer toast drink eat count sigh shout armsOpen carry look nod shake turnAway crossArms dig kneel sit lie despair hug face(dir=+-1)`.
Emotions: `neutral happy sad angry worried surprised ashamed`.

**Shot kinds** (`f.shot`): `wide medium close two over detail track reveal`, plus `f.insert3d` (a 3D prop turning in light: models built by `tools/props3d.mjs`: ring, coin, cup, lantern).
Transitions (`transition=` on a shot): any MIT shader of gl-transitions, for example `fade`, `wipeLeft`, `Dreamy`, `directionalwipe`, `CrossZoom`, `swap`.
Looks (`look=` on a shot or a place): `{grade: day|warm|dusk|cool|grey|night, vignette, grain, light:[x,y,amount]}`.

`Film.default_cy` sets the camera height of wide and reveal shots: raise it when the actors stand low in the frame.


### Compose scenes around the story

Use `worlds.room()` for a modern interior with a floor plane, side wall and an open acting area. Customise `wall`, `floor`, `accent`, furnishings and the story's props instead of reusing one unchanged room. Its default acting area is x=650..1300, feet y=900; the desk stays at the right and the rug lies under the actors. New place elements: `room`, `rug`, `picture`, `plant`, `desk` (world coordinates, same far/mid/front layering as other elements). Keep large furniture out of faces and important hand actions; reserve `front` for intentional occlusion.

Establish where we are, then cut to the action or reaction that matters. `medium`, `close`, and `over` now compensate for actor scale and follow the rendered head/hip pose, including sitting. `z=` overrides the automatic zoom; `lookroom=` sets screen-space room in the direction the subject faces (default 0.10 of frame width). `two` fits both actors' scales and positions. Use `hide=` deliberately if an unrelated actor creates a distracting sliver at the frame edge. `detail` on a point remains a fixed object shot. Inspect the contact sheet: a tighter shot must reveal useful information rather than just repeat the wide.

`python motion/examples/scene-study/direct.py outputs/scene-review/after` creates a silent 16-second visual study (establishing, gesture, seated reaction, pair). Build the engine, render snapshots at 2,6,10,14 seconds, then render the clip. Regression checks: `python -m unittest discover -s motion/tests -v`.


Place floor marks and surfaces alongside the drawings: `marks={"left": {"x":810,"y":920,"s":0.9,"facing":1}}`, `surfaces={"desk":{"x":1445,"y":718,"w":340}}`. `f.block(scene,"hero","left")` applies a floor mark while preserving the character identity. `f.prop_on(scene,"bag","bag","desk",s=0.45,offset=-90,bottom=0.85)` rests the bag on the desktop; `bottom` is the artwork's bottom edge as a fraction of its texture (the bag ends at 0.85). Unknown marks/surfaces and props exceeding a surface's width raise an error. If you move or resize furniture, update its surface coordinates too. Use deliberate differences between scenes: where the action happens, signature objects, time of day, colour and foreground; changing only the wall colour is not a new story location.


### Character geometry

Floor marks are the bottom of the shoe outline. Calves taper into a flat ankle inside a closed shoe/sandal silhouette;
there is no separate knee outline or rounded skin cap underneath the sole. Breathing compresses the upper body while
planted legs remain fixed. `legOutline` and `legSupport` share the rendered leg geometry with the floor-contact checks.

Every `tools/render.mjs` call runs `tools/visual-check.mjs` on the actual film before opening Chromium, and rebuilds a
stale engine bundle. The preflight checks pose samples, bone lengths/contact, supported wardrobe, accidental scene
appearance changes and minimum scenic depth/life. Intentional appearance overrides use a `costume_change` explanation
on the scene cast member. Deliberately abstract settings use `visual_mode="minimal"` plus `visual_reason`; B1 is already
minimal. Structural checks cannot judge composition or beauty: inspect both story and full-body sheets.

`make_film.py --stills-only` also writes `stills/body-sheet.png` and individual diagnostic frames in
`stills/bodies/out/`, with captions removed and full-body camera framing. Final-video verification reruns the preflight
when an adjacent film.json exists. The authoring rules for all topics are in the story skill's `references/visual-quality.md`.
Shared furnished/animated places: `worlds.room()`, `worlds.street(modern=True)` and `worlds.courtyard()`; village/historical
worlds remain available. Change the set for the story instead of treating the defaults as finished direction.

Long hair is drawn in two layers: shaped back hair behind shoulders and clothing, then a parted fringe above the face. Keep the neck and chin exposed; avoid drawing a full dark oval over the torso. Both layers mirror with the character's facing.

`engine/skeleton.js` owns the shared body dimensions and joint positions. Legs keep fixed thigh/shin lengths: floor contact shifts the pelvis as a whole, instead of clamping an ankle and shortening the shin. Seated legs have a forward thigh and a downward shin; kneeling and crouching use bent joints. Upper body proportions, slimmer limbs and fitted sleeve cuffs avoid the old long-leg and detached shoulder silhouette. One-handed gestures use the visible near arm; the resting far arm hangs outside the torso silhouette. Left/right turns mirror the same geometry.

`motion/examples/anatomy/film.json` is a diagnostic pose study, not a finished story: standing, walking, running, sitting, kneeling, lying, waving and despair, in both directions. Render stills at 1,3,5,7,9,11,13,15 seconds. It intentionally has no chairs or narration. Check bone-length, floor-contact and mirror invariants with `node --test motion/tests/skeleton.test.mjs`, then inspect rendered poses. Rebuild the engine bundle after changes.


### Planted feet, furniture and continuous review

Walk/run uses world-space stance feet, fixed-length leg IK and a distance/scale-aware step count. Swing feet lift
and settle with zero endpoint velocity; travel eases into/out of motion. The final landing matches the standing pose.
This shared rig applies to every topic. It does not plan routes around obstacles or simulate airborne running.

Use `worlds.add_support(place, "seat", kind="seat", x=700, y=873.5, w=100, floor=930, facing=1)` to draw/register a
chair, and `f.rest(scene, "hero", "seat", t0, t1)` after blocking the actor on x=700, floor=930. The seat surface is
56.5*actor_scale above the floor; width is about 100*scale. `kind="bed"` draws/registers a daybed (w≈470*scale).
The rig keeps seated feet on the floor, hip on the seat and hands on the lap; skirts fold over the knees. Lying body
and skirt meet the mattress. Preflight blocks mismatched/too small furniture and overlapping travel/rest.
Supported bed actions use the seekable `engine/bed.js` sequence: sit on the edge (.85 s), recline/lift feet
(until t0+2.4 s), hold until t1, then reverse to standing by t1+2.4 s. Require t1-t0≥2.4 s; reserve the 2.4 s
release before walking. A reachable mattress height is about 65*scale above the floor. The head ends behind the hip,
both soles rest on the mattress and skirts follow knees. Look/emotion cues preserve the body pose. Preflight samples
entry/release and blocks too-short actions or premature travel. Review clothes and furniture occlusion in every film.

`make_film.py ... --stills-only --motion-review` adds silent continuous full-body clips at 24 fps in
`stills/bodies/motion-*.mp4`, with original scene/time spans in `windows.json`. It includes start/stop, mid-gait and
handoff contact, merges overlapping windows, and respects scene cuts / `--seconds`. Inspect these in addition to
story/body sheets when motion or contact is present. This flag also works in a complete film run.

Reproduce the 24-second silent motion/contact fixture:
```bash
python motion/examples/motion-contact/direct.py outputs/motion-contact-review
node motion/tools/render.mjs outputs/motion-contact-review --size 1280x720 --fps 24 --workers 2
```
It shows walking (0–5 s), running (5–10 s), chair entry/exit (10–15 s), then a complete stand/sit/lie/rise/stand
sequence (15–24 s). Continuous review windows and body snapshots include all bed phases.
