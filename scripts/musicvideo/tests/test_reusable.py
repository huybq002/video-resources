import sys,unittest,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import cairo
from PIL import Image,ImageDraw
from characters import scene_camera,validate_action
from shot_audit import audit,write_receipt
from studio import verify_bindings

class Regressions(unittest.TestCase):
 def test_renamed_scene_and_changed_caption_cannot_hide_repeat(self):
  a=Image.new('RGB',(300,500),'#81939a');ImageDraw.Draw(a).rectangle((60,150,200,350),fill='#d6b786')
  b=a.copy();ImageDraw.Draw(b).rectangle((0,440,300,500),fill='red')
  r=audit([{'start':0,'end':3,'id':'old'},{'start':3,'end':6,'id':'new'}],[a,b]);self.assertFalse(r['passed'])
 def test_new_subject_is_distinct(self):
  a=Image.new('RGB',(300,500),'#81939a');b=Image.new('RGB',(300,500),'#c7a681')
  self.assertTrue(audit([{'start':0,'end':3},{'start':3,'end':6}],[a,b])['passed'])
 def test_helper_change_invalidates_review_receipt(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'helper.py';p.write_text('first')
   receipt=write_receipt(Path(d)/'receipt.json',{'passed':True},sources=[p])
   verify_bindings(receipt);p.write_text('changed')
   with self.assertRaises(ValueError):verify_bindings(receipt)
 def test_gap_is_not_a_valid_edit_plan(self):
  im=Image.new('RGB',(300,500),'gray')
  with self.assertRaises(ValueError):audit([{'start':0,'end':3},{'start':4,'end':6}],[im,im])
 def test_camera_transforms_support_and_actor_together_and_restores(self):
  c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,200,200));before=tuple(c.get_matrix())
  with scene_camera(c,target=(20,40),anchor=(100,100),zoom=2):
   self.assertEqual(c.user_to_device(20,40),(100,100));self.assertEqual(c.user_to_device(20,50),(100,120))
  self.assertEqual(tuple(c.get_matrix()),before)
 def test_unavailable_actions_are_rejected(self):
  for a in ['walk','crouch','plant','reach']:
   with self.assertRaises(ValueError):validate_action(a)
  for a in ['stand','sit','hold-umbrella']:validate_action(a)
if __name__=='__main__':unittest.main()
