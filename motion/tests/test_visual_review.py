"""Review samples must expose legs even when the authored camera is a close-up."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from review import body_review, motion_windows
import worlds


class VisualReviewTests(unittest.TestCase):
    def test_shared_real_worlds_supply_layers_and_life(self):
        for place in [worlds.room(),worlds.room("night"),worlds.street(modern=True),
                      worlds.gate_night(),worlds.farm(),worlds.tavern(),worlds.courtyard()]:
            layers=[place.get(k,[]) for k in ("far","mid","front","near")]
            self.assertGreaterEqual(sum(bool(l) for l in layers),2)
            self.assertGreaterEqual(len({e["type"] for l in layers for e in l}),3)
            self.assertTrue(place["ambient"])

    def test_full_body_cut_removes_captions_and_covers_travel(self):
        film=dict(duration=4, scenes=[dict(id="walk",t0=0,t1=4,cast={"hero":dict(x=500,y=920,s=1)},
                  actions=[dict(who="hero",verb="walk",t0=.2,t1=3.8,to=[1400,920])])],
                  shots=[dict(kind="close")],captions=[dict(text="covering feet")],cards=[dict(text="card")])
        review,times=body_review(film)
        self.assertEqual(review["captions"],[])
        self.assertEqual(review["cards"],[])
        self.assertEqual(film["shots"][0]["kind"],"close")
        self.assertGreaterEqual(len(times),5)
        cam=review["shots"][0]["cam"];z=cam["z"][0];x,y=cam["c"][0]
        self.assertLess(x-960/z,500-215)
        self.assertGreater(x+960/z,1400+215)
        self.assertGreater(y+540/z,920)

    def test_short_demo_excludes_later_review_times(self):
        film=dict(duration=10,scenes=[dict(id="a",t0=0,t1=10,cast={"hero":dict(x=960,y=920)},
                  actions=[dict(who="hero",verb="look",t0=6,t1=9)])])
        _,times=body_review(film,seconds=2)
        self.assertTrue(times)
        self.assertTrue(all(0<=t<2 for t in times))

    def test_body_review_includes_both_sides_of_contact(self):
        film=dict(duration=4,scenes=[dict(id="exchange",t0=0,t1=4,cast={"hero":dict(x=960,y=920)},
                  actions=[],transfers=[dict(t0=1,contact=2,t1=3)])])
        _,times=body_review(film)
        for t in (1,1.98,2,2.02,3):
            self.assertIn(t,times)


class MotionWindowTests(unittest.TestCase):
    def test_windows_cover_start_stop_contact_and_never_cross_cuts(self):
        film=dict(duration=10,scenes=[dict(id="a",t0=0,t1=5,actions=[
            dict(verb="walk",t0=.2,t1=4.8),dict(verb="run",t0=.3,t1=4.6)],transfers=[]),
            dict(id="b",t0=5,t1=10,actions=[],transfers=[dict(contact=7)])])
        windows=motion_windows(film)
        self.assertEqual(len(windows),4)
        self.assertEqual(windows[0],dict(scene="a",t0=0,t1=1.4))
        self.assertEqual(windows[2],dict(scene="a",t0=4,t1=5))
        self.assertEqual(windows[3],dict(scene="b",t0=6.2,t1=7.8))
        shortened=motion_windows(film,seconds=4.3)
        self.assertTrue(all(w["t1"]<=4.3 for w in shortened))
        self.assertEqual(len(shortened),3)

    def test_already_resting_pose_still_gets_a_continuous_review(self):
        f=dict(duration=10,scenes=[dict(id="rest",t0=5,t1=10,
            actions=[dict(verb="lie",t0=0,t1=20)])])
        self.assertEqual(motion_windows(f)[0],dict(scene="rest",t0=5,t1=6.1))

    def test_support_art_and_contact_share_coordinates(self):
        place=worlds.room()
        anchor=worlds.add_support(place,"chair",kind="seat",x=700,y=873.5,w=100)
        art=place["mid"][-1]
        for key in ("x","y","w","floor"):
            self.assertEqual(anchor[key],art[key])
        with self.assertRaises(ValueError):
            worlds.add_support(place,"chair",kind="seat",x=700,y=873.5,w=100)

    def test_bed_review_covers_complete_entry_and_rise(self):
        f=dict(duration=14,scenes=[dict(id="bed",t0=0,t1=14,cast={"hero":dict(x=960,y=930)},
            actions=[dict(who="hero",verb="lie",t0=1,t1=9,support=dict(kind="bed"))])])
        self.assertEqual(motion_windows(f),[dict(scene="bed",t0=.7,t1=3.7),
                                            dict(scene="bed",t0=8.4,t1=11.7)])
        _,times=body_review(f)
        for t in (1.85,2.8,3.4,9.85,10.8,11.4):
            self.assertIn(t,times)
