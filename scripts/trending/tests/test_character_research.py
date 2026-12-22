"""Research evidence must be real local bytes and match the requested production.
These tiny source/preview fixtures are synthetic unit data, never market evidence.
"""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from character_research import verify
class CharacterResearchTests(unittest.TestCase):
 def fixture(self,p):
  sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
  (p/'summary.json').write_text(json.dumps({'content_id':'unit-fiction','language':'vi'}));(p/'source.txt').write_text('Synthetic unit reference, not an actual fetched source.')
  d={'version':1,'summary_sha256':sha(p/'summary.json'),'content_id':'unit-fiction','language':'vi','story_fit':'A simple adult illustrates an ordinary conversation.','references':[{'id':'source','url':'https://example.org/unit-reference','cached_file':'source.txt','sha256':sha(p/'source.txt'),'creator':'Synthetic unit fixture author','use':'reference-only','observations':['A full standing silhouette is visible in this fixture.','Separate shoes distinguish the figure from its support.']}],'cast':[{'id':'adult','reference_ids':['source'],'identity':'An invented adult in this synthetic fixture.','silhouette':'Full standing body with ordinary limb proportions.','clothing':'Simple everyday clothing without branding.','pose_support':'Both shoe bases sit on the authored floor.','scene_fit':'The adult is only a test of evidence bindings.'}]}
  self.save(p,d);return d
 def save(self,p,d):(p/'character-research.json').write_text(json.dumps(d))
 def test_source_changes_and_script_identity_drift_are_rejected(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);d=self.fixture(p);self.assertEqual(verify(p)['cast'],1)
   (p/'source.txt').write_text('Changed reference bytes')
   with self.assertRaisesRegex(ValueError,'reference changed'):verify(p)
   d=self.fixture(p);(p/'summary.json').write_text('{}')
   with self.assertRaisesRegex(ValueError,'another script'):verify(p)
 def test_reused_art_requires_actual_license_evidence(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);d=self.fixture(p);d['references'][0]['use']='reused-illustration';self.save(p,d)
   with self.assertRaisesRegex(ValueError,'reuse rights'):verify(p)
   ref=d['references'][0];ref.update(license='CC0-1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/',license_file='source.txt',license_sha256='incorrect');self.save(p,d)
   with self.assertRaisesRegex(ValueError,'license evidence'):verify(p)
 def test_native_preview_is_required_and_its_bytes_checked(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);d=self.fixture(p)
   with self.assertRaisesRegex(ValueError,'native character placement'):verify(p,True)
   from PIL import Image
   Image.new('RGB',(320,320),'blue').save(p/'preview.png')
   d['native_preview_review']=[{'file':'preview.png','sha256':hashlib.sha256((p/'preview.png').read_bytes()).hexdigest(),'observations':['The explicitly synthetic native fixture has a floor.']}];self.save(p,d);verify(p,True)
   (p/'preview.png').write_bytes(b'Replaced fixture')
   with self.assertRaisesRegex(ValueError,'preview changed'):verify(p,True)
 def test_compose_gate_requires_research_before_compiling_a_new_character_plan(self):
  from test_compose import fixture
  from compose import compose
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);summary,timing,plan=fixture();plan['character_research_version']=1
   for name,data in [('summary.json',summary),('timeline.json',timing),('plan.json',plan)]:
    (p/name).write_text(json.dumps(data))
   with self.assertRaises(FileNotFoundError):compose(p/'summary.json',p,p/'plan.json')
 def test_reference_for_unrelated_person_does_not_cover_actual_cast(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);self.fixture(p)
   (p/'licensed-people.json').write_text(json.dumps({'scenes':[{'people':[{'instance':'person-unresearched'}]}]}))
   with self.assertRaisesRegex(ValueError,'actually used'):verify(p)
 def test_cast_must_bind_to_observed_sources(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);d=self.fixture(p);d['cast'][0]['reference_ids']=['invented'];self.save(p,d)
   with self.assertRaisesRegex(ValueError,'Bind cast'):verify(p)
 def test_normal_render_gate_blocks_opted_in_video_without_research(self):
  sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'books'))
  import video
  with tempfile.TemporaryDirectory() as t:
   with self.assertRaises(FileNotFoundError):video.check_trending_direction(Path(t),{'character_research_version':1})
if __name__=='__main__':unittest.main()
