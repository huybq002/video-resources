"""Review samples must expose legs even when the authored camera is a close-up."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from review import body_review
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
