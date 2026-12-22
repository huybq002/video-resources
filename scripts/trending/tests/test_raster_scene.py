"""Licensed local raster assets must stay bound to source bytes and receipts."""
import copy,hashlib,sys,tempfile,unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scene_graph import materialize
from stagecraft import Stage
class RasterSceneTests(unittest.TestCase):
 def fixture(self,root):
  Image.new('RGB',(16,16),'blue').save(root/'photo.png')
  stage=Stage('youtube','lab','Field photograph');stage.bg='<rect width="1920" height="1080"/><image href="photo.png" width="1920" height="1080"/>'
  stage.action='<circle cx="200" cy="200" r="20"/>';stage.fg='<rect y="1000" width="1920" height="80"/>'
  graph=stage.write(root,'shot','Distant margin','Closer view of outlet','Narrated outlet')
  item={'file':'photo.png','sha256':hashlib.sha256((root/'photo.png').read_bytes()).hexdigest(),'source':'https://example.org/study','creator':'Study author','license':'CC BY 4.0','adaptation':'Native framing'}
  graph['layers'][0]['raster_assets']=[item]
  return graph
 def test_embeds_bytes_with_provenance(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);g=self.fixture(root);svg,records=materialize(g,root,1920,1080,'s0')
   self.assertIn('data:image/png;base64,',svg);self.assertEqual(records[0]['raster_assets'][0]['file'],'photo.png')
 def test_credited_image_is_valid_scene_geometry_without_dummy_shapes(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);g=self.fixture(root);p=root/g['layers'][0]['svg_asset']
   p.write_text(p.read_text().replace('<rect width="1920" height="1080"/>',''))
   svg,records=materialize(g,root,1920,1080,'photo-only')
   self.assertIn('data:image/png;base64,',svg)
   self.assertEqual(records[0]['raster_assets'][0]['creator'],'Study author')
 def test_missing_credit_and_changed_source_fail(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);g=self.fixture(root);bad=copy.deepcopy(g);bad['layers'][0]['raster_assets'][0].pop('license')
   with self.assertRaisesRegex(ValueError,'license'):materialize(bad,root,1920,1080,'s0')
   Image.new('RGB',(16,16),'red').save(root/'photo.png')
   with self.assertRaisesRegex(ValueError,'hash'):materialize(g,root,1920,1080,'s0')
 def test_unlisted_remote_image_fails(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);g=self.fixture(root);p=root/g['layers'][0]['svg_asset'];p.write_text(p.read_text().replace('photo.png','https://example.org/image.png'))
   with self.assertRaisesRegex(ValueError,'explicit local'):materialize(g,root,1920,1080,'s0')
 def test_single_quoted_reference_is_also_embedded(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);g=self.fixture(root);p=root/g['layers'][0]['svg_asset']
   p.write_text(p.read_text().replace('href="photo.png"',"href = 'photo.png'"))
   svg,_=materialize(g,root,1920,1080,'s0')
   self.assertIn('data:image/png;base64,',svg);self.assertNotIn("href = 'photo.png'",svg)
 def test_failed_black_extraction_rejected_but_dark_stars_retained(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);g=self.fixture(root)
   for lit in (False,True):
    im=Image.new('RGB',(16,16),(1,1,1))
    if lit:im.putpixel((8,8),(200,220,255))
    im.save(root/'photo.png')
    g['layers'][0]['raster_assets'][0]['sha256']=hashlib.sha256((root/'photo.png').read_bytes()).hexdigest()
    if lit:materialize(g,root,1920,1080,'stars')
    else:
     with self.assertRaisesRegex(ValueError,'near-black frame'):materialize(g,root,1920,1080,'failed-frame')
if __name__=='__main__':unittest.main()
