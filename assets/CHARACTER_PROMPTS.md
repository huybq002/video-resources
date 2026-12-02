# Gemini prompts: cut-out puppet character for the film engine

Goal: a cartoon character drawn as separate parts (a "cut-out puppet") so the engine can pose and animate it.
Send the PNG files back at original resolution. Generate each sheet in a NEW chat message in the same conversation so the style stays identical.

## Prompt A: body parts sheet (send first)

Create a character model sheet for 2D cut-out animation, in the style of a clean modern flat cartoon, no background scenery. VECTOR-FRIENDLY RULES (so the picture can be converted to clean SVG): thick, smooth, perfectly uniform dark outline; every colour is a FLAT solid fill with hard edges; use at most 6 flat colours per item, plus ONE darker flat shade colour for shadow (a hard-edged shape, never blended); NO gradients, NO soft or blurry shadows, NO glow, NO semi-transparent shapes, NO noise, grain, texture, hatching or halftone, NO tiny details thinner than the outline, NO anti-aliasing tricks like fuzzy edges; large simple shapes only..

Character: [DESCRIBE: e.g. "an adult woman reader, warm medium skin tone, short dark hair, grey cardigan over a white top, knee-length dark skirt, brown shoes"].

Draw the character DISASSEMBLED into separate parts on a plain, solid, bright green (#00FF00) background. Every part is fully separate, with clear green space around it, nothing overlapping, nothing touching, all parts at the SAME scale, viewed from the front. The parts:
1. head (blank face: no eyes, no eyebrows, no mouth; ears and nose allowed; neck stub included)
2. hair front (fringe / top layer), 3. hair back (the part that sits behind the head)
4. torso with the garment (shoulders to hips, no arms)
5. upper arm, 6. forearm, 7. hand (open hand, relaxed): draw LEFT and RIGHT versions
8. upper leg (thigh), 9. lower leg (shin), 10. foot / shoe: draw LEFT and RIGHT versions
11. skirt or lower garment as its own part if it hangs below the torso.
Each limb part must be drawn straight (not bent), and its two ends must be rounded and extend a little past where the joint will be, so the parts can overlap and rotate without gaps.
Under each part write nothing. No text anywhere. Also add, on the same image at the bottom, ONE assembled reference of the whole character standing straight, front view, arms slightly away from the body, same scale as the parts.
Resolution: as large as possible. Aspect ratio 16:9.

## Prompt B: face parts sheet (send second, same character)

Same character, same style and the same vector-friendly rules, same green (#00FF00) background. Create a face parts sheet for the head (blank face) from the previous image. Draw each item separately, clearly spaced, at the same scale as the head, no overlap:
- eyes (pair) in 6 states: open looking forward, looking left, looking right, half closed (tired), closed, wide (surprised)
- eyebrows (pair) in 5 states: neutral, raised, worried (inner ends up), angry (inner ends down), sad
- mouths in 8 states: closed neutral, closed smile, open smile, small open "o", wide open (talking), half open (talking), frown, wavy worried
- optional: a blush mark, a tear, a sweat drop
Do not draw any head or body. No text.

## Prompt C: seated + turn reference (optional, after A and B are accepted)

Same character, same style, plain white background: (1) side view standing, (2) back view standing, (3) side view sitting on a plain stool, (4) front view with arms raised. Assembled, full body, no parts separation.

## Next characters
Attach the accepted sheet from the first character and say: "Make a NEW character using exactly the same drawing style, line weight, proportions and shading as the attached sheet. Disassembled parts, same layout and same green background. Character: [description]." Then do Prompt B again.

## What to check before sending me the files
- Background is one flat green, parts do not touch each other.
- Left and right hands / legs are both there, limbs are straight, ends rounded.
- Same size for all parts, line weight consistent.
- No text, no extra decorations.
If Gemini mixes parts together or bends the limbs, say: "Redraw with every part fully separated and every limb straight, as in a paper cut-out puppet kit."

## Why the vector-friendly rules
I convert flat, simple pictures to SVG automatically (crisp at any zoom, colours I can change by script). Gradients, soft shadows, grain and tiny details make a messy SVG, so I would keep that picture as PNG instead.

## What I will do with the files
Cut the parts out automatically (green key), map each part to a joint of the engine skeleton, then render a short test (walk, sit, wave, talk, turn) and send you the clip to judge before any more characters are made.

## Costumes
- Keep one costume per character sheet. A different costume = a new sheet (Prompt A with a new outfit).
- I can recolour flat-colour garments and hair by script, and add simple props (book, cup, bag, lantern) from the engine. I cannot invent new garment shapes in the same drawing style.

## Prompt A2: missing body parts (use this after the first sheet; attach the first sheet as the reference)

Using EXACTLY this character from the attached image (same face shape, skin tone, hair, outfit, colours, line weight, drawing style), create a NEW sheet that contains ONLY the following body parts, each drawn large, fully separated on a solid bright green (#00FF00) background, nothing touching or overlapping, front view, all at the same scale. Vector-friendly rules as before (thick uniform outline, flat colours, one hard-edged shade colour, no gradients, no soft shadows, no grain, no tiny details). No watermark, no sparkle logo, no text.
1. hair back (the hair that sits behind the head and neck, as one shape)
2. hair front (fringe and top layer, as one shape)
3. neck (small)
4. torso: jacket and white top from shoulders to the hip line, drawn COMPLETE as if both arms were removed (the sides of the jacket and the armpit areas fully drawn), NO arms, NO skirt, NO legs
5. skirt, as its own part
6. upper arm (jacket sleeve from shoulder to elbow), straight: LEFT and RIGHT
7. forearm (sleeve from elbow to cuff, with the cuff), straight: LEFT and RIGHT
8. hand, open and relaxed, with a short wrist stub: LEFT and RIGHT
9. thigh (upper leg, skin), straight: LEFT and RIGHT
10. lower leg (shin and ankle, skin), straight: LEFT and RIGHT
11. shoe: LEFT and RIGHT (side-on, toes pointing right)
Every limb part: rounded ends that extend a little beyond the joint so parts can overlap and rotate without gaps.
Output: PNG, as large as possible.

## What I found in the first sheet you sent (for your reference)
- Style is consistent and the face parts (blank head, eyes with brows, mouths) are clean and usable as they are.
- Arms and hands are still attached to the torso, the hair is only on the assembled figure, and torso, skirt and legs are merged on the left figure. That is why A2 asks for them separately.
- File was WEBP (compressed, patchy colours). Please save or download as PNG.
- The sheet has a small star watermark at the bottom right (I can remove it, but ask Gemini for none).
- Resolution was 1376x768, so each part is small. Parts converted to SVG look smooth, so this is workable, but larger is better.
