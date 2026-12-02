# Shared visual regression review — 2026-11-25

Generated with motion/examples/visual-regression/direct.py, using the production rig and shared worlds:
- 0–3 s: furnished day room, pointing and listening, shorts/skirt, long hair and sandals.
- 3–6 s: night gate, walking/running, opposite facing and different actor scales.
- 6–9 s: courtyard, giving/taking, trees and architecture.
- 9–12 s: intentionally minimal abstract scene, wave/crossed arms.

Rendered out/video.mp4: silent diagnostic only, 12 s, 960x540, 12 fps, 144 frames. Reviewed rendered snapshots at 1.5, 4.5, 7.5 and 10.5 s; topics-sheet.png compares the four locations. This is a visual fixture, not four finished narrated videos.

Also rendered and reviewed all eight anatomy poses at 1,3,5,7,9,11,13,15 s: standing, walking, running, sitting, kneeling, lying, waving and despair, both directions, shorts and long-haired skirt character. anatomy-sheet.png shows those diagnostic views; furniture/contact props are deliberately absent from the pose study.

Regression checks: 11 JavaScript checks (actual action transitions, fixed bones, floor contact, shoe artwork bounds, breathing, facing/scale, invalid wardrobe/identity/sets/geometry) and 9 Python checks (camera/prop blocking, shared world detail/life, full-body review framing and demo limits) pass. These numeric and structural checks do not replace visual review.
