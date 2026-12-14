"""Independent regression cases for the four validation/hash fixes.

Video/frame bytes here are deliberately synthetic: these tests exercise validators,
not decoding, image quality, real speech or an end-to-end render.
"""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from test_compose import fixture, compose
from direction import digest, validate_direction
from visuals import EMOTIONS, POSES
from review_direction import expected_samples, verify_review


class FourFixRegressions(unittest.TestCase):
    def test_audit_identifies_renamed_adjacent_identical_drawings(self):
        from editorial_audit import audit
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in ('first.svg','renamed.svg'):
                (root/name).write_text('<svg><circle r="10"/></svg>')
            (root/'changed.svg').write_text('<svg><rect width="10"/></svg>')
            shots=[{'id':str(i),'svg_asset':name,'framing':'insert','acting':{},
                    'new_information':'Different prose does not change the drawing'}
                   for i,name in enumerate(('first.svg','renamed.svg','changed.svg'))]
            report=audit({'shots':shots},root)
            self.assertEqual(report['adjacent_identical_drawing_shots'],['1'])
            self.assertEqual(report['status'],'requires-viewer-director-review')

    def test_preflight_checks_both_native_editions_and_accepts_valid_plan(self):
        summary,_,plan=fixture()
        for fmt in ('youtube','tiktok'):
            validate_direction(summary,plan,fmt,EMOTIONS,POSES)
            saved=plan['editions'].pop(fmt)
            with self.assertRaisesRegex(ValueError,'native shot list'):
                validate_direction(summary,plan,fmt,EMOTIONS,POSES)
            plan['editions'][fmt]=saved

    def test_review_requires_actor_phases_and_transition_samples(self):
        plan={'shots':[
          {'id':'actor','framing':'medium','startMs':0,'endMs':3000,'acting':{'phases':[
            {'at':0,'stage':'anticipation'},{'at':.3,'stage':'contact'},{'at':.7,'stage':'reaction'}]}},
          {'id':'object','framing':'insert','startMs':3000,'endMs':5000,'acting':{}}],
          'transitions':[{'type':'dissolve','startMs':3000,'endMs':3400}]}
        # Hand-calculated oracle, independent of the extractor's schedule generator.
        expected=[(.45,'actor anticipation'),(1.5,'actor contact'),(2.55,'actor reaction'),
                  (3.1,'object object-before'),(4.0,'object object-middle'),(4.9,'object object-after'),
                  (3.02,'dissolve 0.05'),(3.2,'dissolve 0.5'),(3.38,'dissolve 0.95')]
        generated=expected_samples(plan)
        self.assertEqual([x['label'] for x in generated],[label for _,label in expected])
        for actual,(seconds,_) in zip(generated,expected):self.assertAlmostEqual(actual['seconds'],seconds)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);out=root/'review/direction';out.mkdir(parents=True)
            (root/'output.mp4').write_bytes(b'validator-only synthetic video fixture')
            (root/'direction-check.json').write_text('{}')
            (root/'edit-plan.json').write_text(json.dumps(plan))
            (out/'sheet.jpg').write_bytes(b'synthetic contact sheet')
            samples=[]
            for i,(seconds,label) in enumerate(expected):
                name=f'frame-{i}.jpg';(out/name).write_bytes(f'synthetic frame {i}'.encode())
                samples.append({'seconds':seconds,'label':label,'file':name,'sha256':digest(out/name)})
            report={'video_sha256':digest(root/'output.mp4'),'direction_sha256':digest(root/'direction-check.json'),
                    'samples':samples,'sheets':['sheet.jpg'],'sheet_sha256':{'sheet.jpg':digest(out/'sheet.jpg')}}
            def save(items):
                report['samples']=items;(out/'frames.json').write_text(json.dumps(report))
            save(samples);verify_review(root)
            for missing in (1,6):
                save(samples[:missing]+samples[missing+1:])
                with self.assertRaisesRegex(ValueError,'every planned'):verify_review(root)
            duplicate=[dict(x) for x in samples]
            duplicate[1].update(file='./frame-0.jpg',sha256=digest(out/'frame-0.jpg'))
            save(duplicate)
            with self.assertRaisesRegex(ValueError,'distinct frame'):verify_review(root)
            shifted=[dict(x) for x in samples];shifted[1]['seconds']+=.1
            save(shifted)
            with self.assertRaisesRegex(ValueError,'every planned'):verify_review(root)

    def test_timeline_accepts_pauses_and_rejects_bad_duration(self):
        summary,timing,plan=fixture()
        timing['cues'][0]['endMs']=5500  # valid 500ms pause before next cue
        compose.compile_shots(summary,timing,plan)
        for duration in (0,-1,True,26000.5):
            timing['durationMs']=duration
            with self.assertRaisesRegex(ValueError,'positive integer duration'):
                compose.compile_shots(summary,timing,plan)

    def test_hash_matches_sha256_without_whole_file_reads(self):
        payload=b'original bounded-read test\n'*140000
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'large.bin';path.write_bytes(payload)
            original_open=Path.open;requests=[]
            class Reader:
                def __enter__(self):
                    self.source=original_open(path,'rb');return self
                def __exit__(self,*args):self.source.close()
                def read(self,size=-1):
                    if not 0<size<=1024*1024:raise AssertionError('Unbounded or oversized file read')
                    requests.append(size);return self.source.read(size)
            with patch.object(Path,'read_bytes',side_effect=AssertionError('Whole-file read forbidden')):
                with patch.object(Path,'open',return_value=Reader()):
                    self.assertEqual(digest(path),hashlib.sha256(payload).hexdigest())
            self.assertGreater(len(requests),2)
            path.write_bytes(b'')
            self.assertEqual(digest(path),hashlib.sha256(b'').hexdigest())


if __name__=='__main__':unittest.main()
