import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from episodes.whale52 import slice_motion
class MotionSliceTest(unittest.TestCase):
 def test_oscillation_split_has_no_overlapping_static_tweens(self):
  source=[{'target':'.water','start':i/3,'end':(i+1)/3,'from':{'x':(-16 if i%2==0 else 16)},'to':{'x':(16 if i%2==0 else -16)}} for i in range(3)]
  for lo,hi in [(0,.5),(.5,1),(.1,.2)]:
   result=slice_motion(source,lo,hi)
   self.assertTrue(result)
   for a,b in zip(result,result[1:]):self.assertLessEqual(a['end'],b['start'])
  self.assertEqual(source[0]['end'],1/3)
if __name__=='__main__':unittest.main()
