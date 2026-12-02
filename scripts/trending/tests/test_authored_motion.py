import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from motion import validate,compile_motion
from captions import layout
from editorial_audit import audit
from review_direction import expected_samples
from episodes.notification_attention import phone

class AuthoredMotionTests(unittest.TestCase):
    def motion(self):return {'target':'.finger','start':.2,'end':.6,'from':{'x':0},'to':{'x':80},'reason':'Finger reaches the actual switch'}
    def test_missing_object_in_any_phase_fails(self):
        with self.assertRaisesRegex(ValueError,'missing from a phase'):
            compile_motion([self.motion()],'s0',0,4,['<g class="finger"/>','<g class="wrong"/>'])
    def test_motion_is_bounded_and_does_not_inject_code(self):
        for change in ({'target':'#root,body'},{'to':{'x':float('nan')}},{'to':{'innerHTML':'bad'}},{'start':.7,'end':.2}):
            with self.subTest(change=change):
                with self.assertRaises(ValueError):validate([{**self.motion(),**change}])
    def test_later_motion_does_not_reset_same_object_at_shot_start(self):
        a=self.motion();b={**a,'start':.7,'end':.9,'from':{'x':80},'to':{'x':0}}
        js=compile_motion([a,b],'s2',10,4,['<g class="finger"/>'])
        self.assertTrue(any('12.8' in x and '"x": 80' in x for x in js))
        self.assertFalse(any('"x": 80' in x and x.endswith(',10);') for x in js))
    def test_caption_wrap_is_verbatim_two_lines_and_timing_contiguous(self):
        narration='Đây là một đoạn tiếng Việt dài để kiểm tra. Không được bỏ mất bất cứ từ nào trong lời dẫn.'
        result=layout({'beats':[{'narration':narration}]},{'cues':[{'startMs':0,'endMs':12000}]},724)
        self.assertEqual(' '.join(r['text'] for r in result),narration)
        self.assertTrue(all(len(r['lines'])<=2 for r in result));self.assertEqual(result[-1]['endMs'],12000)
        for a,b in zip(result,result[1:]):self.assertEqual(a['endMs'],b['startMs'])
    def test_renamed_shots_do_not_hide_repeated_action(self):
        shots=[{'id':f'new-{i}','set':'room','framing':'medium','acting':{'phases':[{'pose':p,'emotion':'neutral'} for p in ('rest','think','open')]}} for i in range(10)]
        r=audit({'shots':shots});self.assertEqual(r['dominant_declared_pose_count'],10);self.assertGreaterEqual(len(r['findings']),2)
        self.assertEqual(r['status'],'requires-viewer-director-review')
    def test_object_review_includes_true_before_and_authored_contact(self):
        shot={'id':'switch','framing':'insert','acting':{},'startMs':10000,'endMs':14000,'motion':[self.motion()]}
        samples=expected_samples({'shots':[shot]})
        self.assertEqual(samples[0]['seconds'],10.2)
        self.assertIn({'seconds':12.4,'label':'switch contact .finger'},samples)
        self.assertEqual(samples[-1]['seconds'],13.8)
    def test_small_desk_phone_never_emits_double_negative_svg_commands(self):
        for width in (62,65,150,240):
            self.assertNotIn('m--',phone(0,0,width,88))

if __name__=='__main__':unittest.main()
