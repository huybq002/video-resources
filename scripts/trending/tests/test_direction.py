import json
from pathlib import Path
import tempfile
import unittest
from test_compose import fixture, compose
from direction import AXES, verify_project


class DirectionTests(unittest.TestCase):
    def test_each_axis_is_required_and_claims_are_bound(self):
        cases=[('direction',None,'version=1'),('script',None,'opening_question'),
               ('acting',None,'intent'),('camera',None,'view'),('lighting',None,'source'),
               ('palette',None,'palette'),('set',None,'set'),('transition','spin','transition')]
        for field,value,error in cases:
            with self.subTest(field=field):
                s,t,p=fixture()
                if field=='direction':p.pop('direction')
                elif field=='script':p['direction']['script']={}
                elif field in ('acting','camera','lighting'):p['editions']['youtube'][0][0][field]={}
                else:p['editions']['youtube'][0][0][field]=value
                with self.assertRaisesRegex(ValueError,error):compose.compile_shots(s,t,p)
        s,t,p=fixture();p['direction']['claims'][0]['source']='https://unapproved.example.org'
        with self.assertRaisesRegex(ValueError,'sources bound'):compose.compile_shots(s,t,p)

    def test_labels_alone_are_not_acting_and_future_cause_is_rejected(self):
        s,t,p=fixture()
        for phase in p['editions']['youtube'][0][0]['acting']['phases']:
            phase.update(pose='rest',emotion='neutral')
        with self.assertRaisesRegex(ValueError,'visibly change'):compose.compile_shots(s,t,p)
        s,t,p=fixture();p['direction']['script']['beats'][1]['cause_from']=[3]
        with self.assertRaisesRegex(ValueError,'earlier local beats'):compose.compile_shots(s,t,p)

    def test_transition_bounds_and_native_acting_rendering_and_integrity(self):
        s,t,p=fixture()
        p['editions']['youtube'][0][1].update(transition='dissolve',transition_ms=400)
        p['editions']['youtube'][1][0].update(transition='wipe',transition_ms=500)
        edit=compose.compile_shots(s,t,p)
        self.assertEqual([x['type'] for x in edit['transitions']],['dissolve','wipe'])
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name,value in [('summary.json',s),('timeline.json',t),('plan.json',p)]:
                (root/name).write_text(json.dumps(value))
            (root/'voiceover.wav').write_bytes(b'explicit unit-test audio fixture')
            (root/'gsap.js').write_text('// test only')
            compose.compose(root/'summary.json',root,root/'plan.json',root/'gsap.js')
            self.assertEqual(verify_project(root)['criteria'],list(AXES))
            doc=(root/'index.html').read_text()
            self.assertIn('clipPath',doc);self.assertIn('s0-p2',doc)
            self.assertIn('radialGradient',(root/'assets/shot-001-phase-1.svg').read_text())
            (root/'assets/shot-001-phase-1.svg').write_text('changed drawing')
            with self.assertRaisesRegex(ValueError,'artifacts changed'):verify_project(root)
        s,t,p=fixture();p['editions']['youtube'][0][0].update(transition='dissolve',transition_ms=400)
        with self.assertRaisesRegex(ValueError,'outgoing shot'):compose.compile_shots(s,t,p)

    def test_custom_character_requires_real_phase_assets(self):
        s,t,p=fixture();p['editions']['youtube'][0][0]['svg_asset']='custom.svg'
        with self.assertRaisesRegex(ValueError,'actual SVG asset per phase'):compose.compile_shots(s,t,p)

    def test_render_marker_requires_receipt_and_legacy_books_still_work(self):
        from video import check_trending_direction
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            check_trending_direction(root,{'genre':'book-summary'})
            with self.assertRaises(FileNotFoundError):
                check_trending_direction(root,{'visual_style':compose.STYLE})

    def test_final_review_rejects_stale_video(self):
        from direction import digest
        from review_direction import verify_review, expected_samples
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);out=root/'review/direction';out.mkdir(parents=True)
            (root/'output.mp4').write_bytes(b'explicit test video fixture')
            (root/'direction-check.json').write_text('{}')
            (out/'frame.jpg').write_bytes(b'test frame')
            (out/'sheet.jpg').write_bytes(b'test contact sheet')
            (out/'frame2.jpg').write_bytes(b'second test frame')
            (out/'frame3.jpg').write_bytes(b'third test frame')
            plan={'shots':[{'id':'object','framing':'insert','acting':{},'startMs':0,'endMs':1000}]}
            (root/'edit-plan.json').write_text(json.dumps(plan))
            samples=expected_samples(plan)
            for sample,file in zip(samples,('frame.jpg','frame2.jpg','frame3.jpg')):
                sample.update(file=file,sha256=digest(out/file))
            receipt={'video_sha256':digest(root/'output.mp4'),'direction_sha256':digest(root/'direction-check.json'),
                'samples':samples,
                'sheets':['sheet.jpg'],'sheet_sha256':{'sheet.jpg':digest(out/'sheet.jpg')}}
            (out/'frames.json').write_text(json.dumps(receipt))
            verify_review(root)
            receipt['samples']=samples[:1]
            (out/'frames.json').write_text(json.dumps(receipt))
            with self.assertRaisesRegex(ValueError,'every planned'):verify_review(root)
            receipt['samples']=samples
            (out/'frames.json').write_text(json.dumps(receipt))
            (root/'output.mp4').write_bytes(b'changed video')
            with self.assertRaisesRegex(ValueError,'stale'):verify_review(root)

    def test_preflight_rejects_missing_or_empty_native_shots(self):
        from direction import validate_direction
        from visuals import EMOTIONS,POSES
        for invalid in (None, [], [[],[],[],[]], [[None]]*4):
            with self.subTest(invalid=invalid):
                summary,_,plan=fixture();plan['editions']['youtube']=invalid
                with self.assertRaisesRegex(ValueError,'native shot list'):
                    validate_direction(summary,plan,'youtube',EMOTIONS,POSES)

    def test_invalid_speech_timing_fails_before_picture_compilation(self):
        for start,end in ((5000,12000),(6000,27000),(6000,6000),(6000.5,12000)):
            with self.subTest(start=start,end=end):
                s,t,p=fixture();t['cues'][1].update(startMs=start,endMs=end)
                with self.assertRaisesRegex(ValueError,'Measured cues'):
                    compose.compile_shots(s,t,p)


if __name__=='__main__':unittest.main()
