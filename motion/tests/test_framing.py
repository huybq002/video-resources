"""Regression checks for framing actors at different scene depths."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from director import Film


class FramingTests(unittest.TestCase):
    def setUp(self):
        self.f = Film.__new__(Film)
        self.f.size = [1920, 1080]
        self.f.shots = []
        self.scene = {"id": "room", "cast": {
            "near": {"x": 600, "y": 930, "s": 1},
            "far": {"x": 1100, "y": 840, "s": 0.5}}, "actions": []}

    def test_small_actor_has_same_projected_head_size(self):
        near = self.f.shot(self.scene, 0, 3, "medium", on="near", push=0)
        far = self.f.shot(self.scene, 3, 6, "medium", on="far", push=0)
        self.assertAlmostEqual(near["cam"]["z"][0], far["cam"]["z"][0] * 0.5)
        self.assertEqual(far["cam"]["subject"], "far")

    def test_explicit_zoom_is_honoured(self):
        shot = self.f.shot(self.scene, 0, 3, "close", on="far", z=1.8)
        self.assertEqual(shot["cam"]["z"][0], 1.8)

    def test_two_shot_contains_both_silhouettes_at_both_zoom_ends(self):
        self.scene["cast"]["far"].update(x=1550, s=1.4)
        shot = self.f.shot(self.scene, 0, 3, "two", on=("near", "far"))
        for z in shot["cam"]["z"]:
            cx, cy = shot["cam"]["c"][0]
            for c in self.scene["cast"].values():
                left, right = cx - 960/z, cx + 960/z
                top, bottom = cy - 540/z, cy + 540/z
                self.assertGreaterEqual(c["x"] - 80*c["s"], left)
                self.assertLessEqual(c["x"] + 80*c["s"], right)
                self.assertGreaterEqual(c["y"] - 360*c["s"], top)
                self.assertLessEqual(c["y"], bottom)

    def test_point_detail_does_not_become_character_tracking(self):
        shot = self.f.shot(self.scene, 0, 3, "detail", on=(800, 730))
        self.assertNotIn("subject", shot["cam"])
        self.assertEqual(shot["cam"]["c"][0], [800, 730])

    def test_floor_marks_preserve_character_identity(self):
        self.f.places = {"home": {"marks": {"left": {"x": 700, "y": 920, "facing": 1}}}}
        self.scene["place"] = "home"
        self.scene["cast"]["near"]["as"] = "hero"
        self.f.block(self.scene, "near", "left", facing=-1)
        self.assertEqual(self.scene["cast"]["near"]["as"], "hero")
        self.assertEqual(self.scene["cast"]["near"]["y"], 920)
        self.assertEqual(self.scene["cast"]["near"]["facing"], -1)

    def test_prop_rests_on_surface_and_cannot_overhang(self):
        self.f.places = {"home": {"surfaces": {"desk": {"x": 1400, "y": 718, "w": 340}}}}
        self.scene.update(place="home", props=[])
        prop = self.f.prop_on(self.scene, "bag", "bag", "desk", s=0.45, bottom=0.85)
        self.assertAlmostEqual(prop["y"] + (0.85 - 0.5) * 256 * 0.45, 718)
        with self.assertRaises(ValueError):
            self.f.prop_on(self.scene, "bag", "bag", "desk", offset=300)
        with self.assertRaises(ValueError):
            self.f.block(self.scene, "near", "nonexistent")

    def test_handoff_keeps_one_owner_at_contact_and_preserves_prop_size(self):
        self.scene.update(t0=0,t1=5,props=[dict(id="bag",prop="bag",s=.45)])
        transfer=self.f.handoff(self.scene,"bag","near","far",1,3,contact=2,point=[850,700],to_hand="back")
        prop=self.scene["props"][0]
        self.assertEqual(prop["s"],.45)
        self.assertEqual(prop["held"][0]["t1"],prop["held"][1]["t0"])
        self.assertEqual(prop["held"][1]["hand"],"back")
        self.assertEqual(transfer["contact"],2)
        with self.assertRaises(ValueError):
            self.f.handoff(self.scene,"bag","near","far",1,3,point=[850,700])

    def test_handoff_rejects_contact_outside_the_reach_interval(self):
        self.scene.update(t0=0,t1=5,props=[dict(id="bag",prop="bag",s=.45)])
        with self.assertRaises(ValueError):
            self.f.handoff(self.scene,"bag","near","far",1,3,contact=4,point=[850,700])


if __name__ == "__main__":
    unittest.main()


class RestTimingTests(unittest.TestCase):
    def test_rest_copies_anchor_and_requires_time_to_recline(self):
        f=Film.__new__(Film)
        anchor=dict(kind="bed",x=960,y=865,w=500,floor=930)
        f.places={"room":dict(supports=dict(bed=anchor))}
        scene=dict(id="bed",place="room",cast=dict(hero=dict(x=960,y=930)),actions=[])
        with self.assertRaisesRegex(ValueError,"2.4 seconds"):
            f.rest(scene,"hero","bed",1,2)
        f.rest(scene,"hero","bed",1,5)
        self.assertEqual(scene["actions"][0]["verb"],"lie")
        scene["actions"][0]["support"]["x"]=800
        self.assertEqual(anchor["x"],960)
