"""Silent scene study: establish the room, show the gesture, read the reaction, return to the pair.

python motion/examples/scene-study/direct.py outputs/scene-review/after
The times are authored for visual review; this example does not synthesise narration.
"""
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile

MOTION = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(MOTION))
import worlds

module_path = os.environ.get("SCENE_STUDY_DIRECTOR", str(MOTION / "director.py"))
spec = importlib.util.spec_from_file_location("study_director", module_path)
director = importlib.util.module_from_spec(spec)
spec.loader.exec_module(director)

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    story = {"scenes": [{"id": 1, "lines": [{"who": "hero", "t": ""}]}]}
    (tmp / "story.json").write_text(json.dumps(story))
    (tmp / "timing.json").write_text(json.dumps({"duration": 16, "lines": [{"start": 0, "end": 16}]}))
    f = director.Film(tmp / "story.json", tmp)

f.look("hero", shirt="#d65b48", bottom="shorts", bottomColor="#334a70", hair="#4a3024")
f.look("friend", shirt="#508d86", bottom="skirt", bottomColor="#6a4b88", hairStyle="long")
f.place("room", worlds.tavern() if os.environ.get("SCENE_STUDY_BASELINE") else worlds.room())
s = f.scene("study", "room", 0, 16, cast={"hero": dict(x=810, y=920, s=0.90), "friend": dict(x=1160, y=920, s=1.0, facing=-1)})
if os.environ.get("SCENE_STUDY_BASELINE"):
    f.prop(s, "missing-bag", "bag", 1510, 700, s=0.45)
else:
    f.block(s, "hero", "left")
    f.block(s, "friend", "right")
    f.prop_on(s, "missing-bag", "bag", "desk", s=0.45, offset=-90, bottom=0.85)
f.act(s, "hero", "point", 4, 8, emotion="worried")
f.act(s, "friend", "sit", 8, 12, emotion="sad")
f.act(s, "friend", "give", 12, 16)
f.shot(s, 0, 4, "wide", push=0.04)
f.shot(s, 4, 8, "medium", on="hero", push=0.04, hide=["friend"])
f.shot(s, 8, 12, "close", on="friend", push=0.02)
f.shot(s, 12, 16, "two", on=("hero", "friend"), push=0.02)
f.save()
