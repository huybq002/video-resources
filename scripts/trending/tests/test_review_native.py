"""Regression: contact thumbnails must not replace full encoded evidence."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image
from review_direction import review,verify_review

class NativeReviewTests(unittest.TestCase):
    def test_real_encoded_frame_keeps_native_pixels_and_sheet_is_small(self):
        for w,h in [(640,360),(360,640)]:
            with self.subTest(size=(w,h)),tempfile.TemporaryDirectory() as tmp:
                p=Path(tmp)
                subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i',f'color=c=navy:s={w}x{h}:r=30:d=0.5','-c:v','libx264','-pix_fmt','yuv420p',str(p/'output.mp4')],check=True)
                (p/'edit-plan.json').write_text(json.dumps({'shots':[{'id':'synthetic','startMs':0,'endMs':500,'framing':'insert','acting':{}}]}))
                (p/'direction-check.json').write_text('{}')
                with patch('review_direction.verify_project'):review(p)
                r=verify_review(p)
                self.assertEqual(r['frame_resolution'],'native')
                for f in r['samples']:
                    with Image.open(p/'review/direction'/f['file']) as image:
                        self.assertEqual(image.size,(w,h))
                    self.assertEqual(f['dimensions'],[w,h])
                with Image.open(p/'review/direction'/r['sheets'][0]) as sheet:
                    self.assertEqual(sheet.width,384*3)
                r['samples'][0]['dimensions']=[384,216]
                (p/'review/direction/frames.json').write_text(json.dumps(r))
                with self.assertRaisesRegex(ValueError,'dimensions changed'):verify_review(p)

if __name__=='__main__':unittest.main()
