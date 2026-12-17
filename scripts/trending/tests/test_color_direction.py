import sys,unittest,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from color_direction import remap,paper_evidence,validate
from stagecraft import Stage

class ColorDirectionTests(unittest.TestCase):
 def test_simultaneous_map_preserves_prose_and_geometry(self):
  svg='<path d="M0 0L4 5" fill="#aaaaaa" stroke="#bbbbbb"/><text>#aaaaaa</text>'
  out=remap(svg,{'#aaaaaa':'#bbbbbb','#bbbbbb':'#cccccc'})
  self.assertIn('fill="#bbbbbb" stroke="#cccccc"',out)
  self.assertIn('d="M0 0L4 5"',out);self.assertIn('<text>#aaaaaa</text>',out)
 def test_semantic_protection(self):
  p=paper_evidence('Data comparison');p['roles']['action']['#efbf75']='#000000'
  with self.assertRaises(ValueError):validate(p)
 def test_bright_night_requires_visible_source_reason(self):
  p=paper_evidence('Night study');p['context']={'mode':'physical','time':'night','light_source':'Moon','sky_colors':['#f6f3eb']}
  with self.assertRaises(ValueError):validate(p)
  p['context']['sky_colors']=['#201d38'];validate(p)
 def test_physical_time_cannot_be_unspecified(self):
  p=paper_evidence('Scene');p['context']['mode']='physical'
  with self.assertRaises(ValueError):validate(p)
 def test_actual_export_and_legacy_isolation(self):
  with tempfile.TemporaryDirectory() as t:
   s=Stage('youtube','street','Test');s.bg='<rect width="1920" height="1080" fill="#527e96"/>'
   s.action='<circle r="20" fill="#efbf75"/>';s.color_direction=paper_evidence('Comparison moves indoors')
   graph=s.write(Path(t),'graded','Before','After','Narration')
   self.assertIn('#f6f3eb',(Path(t)/'resources/graded/architecture.svg').read_text())
   self.assertIn('#efbf75',(Path(t)/'resources/graded/events.svg').read_text())
   self.assertIn('#527e96',s.bg);self.assertEqual(graph['color_direction']['version'],1)
   del s.color_direction;s.write(Path(t),'legacy','Before','After','Narration')
   self.assertIn('#527e96',(Path(t)/'resources/legacy/architecture.svg').read_text())
if __name__=='__main__':unittest.main()
