import json,math,shutil,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from licensed_people import catalogue,illustration,LIBRARY
class LicensedPeopleTests(unittest.TestCase):
 def test_all_sources_and_derivatives_are_pinned(self):
  data=catalogue();self.assertEqual(len(data['assets']),6)
  self.assertTrue(all(a['sources'] for a in data['assets']))
 def test_color_library_preserves_approved_monochrome_manifest(self):
  from licensed_people import COLOR_LIBRARY,digest
  self.assertEqual(digest(LIBRARY/'manifest.json'),'1c2a7cd21f70687056c8d1df1e276c7ac909a249b1b1f1c353181f5de4258bc2')
  data=catalogue(COLOR_LIBRARY);self.assertEqual(len(data['assets']),6)
  for actor in ('linh','friend','older'):
   pair=[a for a in data['assets'] if a['id'].startswith(actor)]
   self.assertEqual(pair[0]['palette'],pair[1]['palette'])
 def test_color_variant_roundtrips_actual_visible_art(self):
  import xml.etree.ElementTree as ET
  from licensed_people import verify_project,digest
  with tempfile.TemporaryDirectory() as t:
   root=Path(t);svg,item=illustration('adult-woman-standing-color',450,900,650)
   self.assertEqual(item['asset'],'linh-standing-color');self.assertIn('#327B83',svg)
   item['transform']=ET.fromstring(svg).get('transform');f=root/'scene.svg'
   f.write_text('<svg xmlns="http://www.w3.org/2000/svg">'+svg+'</svg>')
   record={'manifest_sha256':item['manifest_sha256'],'scenes':[{'file':f.name,'sha256':digest(f),'people':[item]}]}
   (root/'licensed-people.json').write_text(json.dumps(record));self.assertEqual(verify_project(root)['people'],1)
   f.write_text(f.read_text().replace('#327B83','#FF0000'))
   record['scenes'][0]['sha256']=digest(f);(root/'licensed-people.json').write_text(json.dumps(record))
   with self.assertRaisesRegex(ValueError,'Visible character differs'):verify_project(root)
 def test_uniform_scale_and_floor_anchor_in_both_directions(self):
  for facing in ('left','right'):
   svg,r=illustration('linh-standing',450,900,650,facing=facing)
   self.assertEqual(r['floor_anchor'],[450,900]);self.assertIn('data-static="true"',svg)
   self.assertIn('scale('+('-' if facing=='left' else ''),svg)
   a=next(a for a in catalogue()['assets'] if a['id']=='linh-standing')
   self.assertAlmostEqual(r['uniform_scale']*a['view_box'][3],650)
 def test_changed_source_cannot_pass_just_because_derivative_unchanged(self):
  with tempfile.TemporaryDirectory() as t:
   root=Path(t)/'people';shutil.copytree(LIBRARY,root)
   item=catalogue(root)['sources'][0];(root/item['file']).write_text('<svg/>')
   with self.assertRaisesRegex(ValueError,'provenance'):illustration('linh-standing',0,0,500,root=root)
 def test_changed_visible_path_fails_even_if_scene_hash_is_updated(self):
  import xml.etree.ElementTree as ET
  from licensed_people import verify_project,digest
  with tempfile.TemporaryDirectory() as t:
   root=Path(t);svg,item=illustration('linh-standing',450,900,650)
   item['transform']=ET.fromstring(svg).get('transform');file=root/'events.svg'
   file.write_text('<svg xmlns="http://www.w3.org/2000/svg">'+svg+'</svg>')
   scene={'file':'events.svg','sha256':digest(file),'people':[item]}
   receipt={'manifest_sha256':digest(LIBRARY/'manifest.json'),'scenes':[scene]}
   (root/'licensed-people.json').write_text(json.dumps(receipt))
   self.assertEqual(verify_project(root)['people'],1)
   r=ET.parse(file).getroot();node=next(n for n in r.iter() if n.tag.endswith('path'));node.set('d',node.get('d')+' M0 0L20 20');file.write_text(ET.tostring(r,encoding='unicode'))
   scene['sha256']=digest(file);(root/'licensed-people.json').write_text(json.dumps(receipt))
   with self.assertRaisesRegex(ValueError,'Visible character differs'):verify_project(root)
 def test_normal_render_gate_requires_actual_people_receipt(self):
  from unittest.mock import patch
  sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'books'))
  import video,direction,character_research
  with tempfile.TemporaryDirectory() as t:
   root=Path(t);(root/'index.html').write_text('<svg><g data-person="linh-standing"/></svg>')
   with patch.object(direction,'verify_project'),patch.object(character_research,'verify'):
    with self.assertRaises(FileNotFoundError):video.check_trending_direction(root,{'visual_style':'layered-cutout-explainer-v1'})
 def test_invalid_geometry_or_unpinned_selection_is_rejected(self):
  for name,x,height in [('unknown',0,500),('linh-standing',math.nan,500),('linh-standing',0,-10)]:
   with self.assertRaises(ValueError):illustration(name,x,0,height)
if __name__=='__main__':unittest.main()
