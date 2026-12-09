import copy,json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scene_graph import materialize,geometry_hash
from stagecraft import Stage,circle,group
from direction import verify_project
from editorial_audit import audit,compare_recent
from test_compose import fixture
import compose

class SceneGraphTests(unittest.TestCase):
 def test_picture_viewport_is_unfilled_and_outside_camera_world(self):
  import xml.etree.ElementTree as ET
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);_,g=self.setup_graph(root)
   plain,_=materialize(g,root,1920,1080,'plain')
   self.assertNotIn('clipPath',plain)
   g['picture_viewport']=[0,160,1920,570]
   svg,_=materialize(g,root,1920,1080,'shot')
   doc=ET.fromstring(svg);ns={'s':'http://www.w3.org/2000/svg'}
   clip=doc.find('s:defs/s:clipPath',ns)
   self.assertEqual(clip.get('id'),'shot-picture-viewport')
   self.assertEqual(clip[0].attrib,{'x':'0','y':'160','width':'1920','height':'570'})
   parent=next(el for el in doc if el.get('clip-path'))
   self.assertEqual(parent.get('clip-path'),'url(#shot-picture-viewport)')
   self.assertEqual(parent[0].get('class'),'stage-world')
   # Overlays are siblings outside both the camera and the clipping group.
   self.assertTrue(any(el.get('class')=='layer-heading' for el in doc))
   for bounds in ([0,0,1921,10],[0,-1,10,10],[0,0,0,10],[0,0,float('nan'),1]):
    g['picture_viewport']=bounds
    with self.assertRaisesRegex(ValueError,'viewport'):materialize(g,root,1920,1080,'bad')
 def test_embedded_actor_requires_explicit_binding_and_real_scoped_geometry(self):
  from direction import validate_direction
  from compose import EMOTIONS,POSES
  from ensemble import draw_ensemble,compile_ensemble
  from test_ensemble import EnsembleTests,CAST
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);s,t,p=fixture();stage,g=self.setup_graph(root)
   g['narration_link']=s['beats'][0]['narration'];shot=p['editions']['youtube'][0][0]
   actors=EnsembleTests().actors();p['cast']=CAST
   shot.update(scene_graph=g,ensemble=actors,framing='medium');shot['camera']['view']='profile'
   with self.assertRaisesRegex(ValueError,'second drawing'):validate_direction(s,p,'youtube',EMOTIONS,POSES)
   g['embedded_ensemble']=True
   shot.pop('ensemble')
   with self.assertRaisesRegex(ValueError,'actual authored actor'):validate_direction(s,p,'youtube',EMOTIONS,POSES)
   shot['ensemble']=actors
   validate_direction(s,p,'youtube',EMOTIONS,POSES)
   # The marker never substitutes for matching SVG scopes and actual rig nodes.
   svg,_=materialize(g,root,1920,1080,'fixture')
   with self.assertRaises(ValueError):compile_ensemble(actors,svg,'#s0',0,2)
   stage.action+=draw_ensemble(actors,CAST,1920,1080)
   bound=stage.write(root,'bound','Actor notices','Actor responds',s['beats'][0]['narration']);bound['embedded_ensemble']=True
   svg,_=materialize(bound,root,1920,1080,'fixture')
   compiled=compile_ensemble(actors,svg,'#s0',0,2)
   self.assertTrue(any('.actor-nhi .rig-' in x for x in compiled));self.assertTrue(any('.actor-an .rig-' in x for x in compiled))
   from scene_graph import validate
   for wrong in (False,1,'true'):
    bound['embedded_ensemble']=wrong
    with self.assertRaisesRegex(ValueError,'explicitly be true'):validate(bound)
 def setup_graph(self,root,fmt='youtube',space='home'):
  s=Stage(fmt,space,'Synthetic fixture, not production');s.action=group(circle(s.x,s.y,60,'#b7a1cf'),'specimen');s.move('specimen',{'x':0},{'x':100})
  return s,s.write(root,'native','A specimen starts here','It reaches the surface','Synthetic narration demonstrates a physical transfer')
 def test_actual_layers_and_scoped_resources_are_native(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   for fmt,(w,h) in [('youtube',(1920,1080)),('tiktok',(1080,1920))]:
    s,g=self.setup_graph(root,fmt);svg,layers=materialize(g,root,w,h,'shot1')
    self.assertIn('class="specimen"',svg);self.assertTrue({'background','action','foreground'}<={r['role'] for r in layers})
    with self.assertRaisesRegex(ValueError,'native aspect'):materialize(g,root,h,w,'bad')
 def test_blocks_label_only_missing_depth_or_external_assets(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);s,g=self.setup_graph(root)
   bad=copy.deepcopy(g);bad['layers'][0]['svg_asset']='../escape.svg'
   with self.assertRaisesRegex(ValueError,'inside'):materialize(bad,root,1920,1080,'x')
   q=root/g['layers'][1]['svg_asset'];q.write_text('<svg viewBox="0 0 1920 1080"><text>Hello</text></svg>')
   with self.assertRaisesRegex(ValueError,'not scene geometry'):materialize(g,root,1920,1080,'x')
 def test_renaming_recoloring_and_titles_do_not_hide_one_background(self):
  a='<svg viewBox="0 0 1 1"><g id="old"><rect class="old" width="1" height="1" fill="#123456"/><text>A</text></g></svg>'
  b=a.replace('old','different').replace('#123456','#abcdef').replace('>A<','>Unrelated topic<')
  self.assertEqual(geometry_hash(a,geometry_only=True),geometry_hash(b,geometry_only=True))
  shots=[{'id':str(i),'framing':'insert','set':str(i),'startMs':i*1000,'endMs':(i+1)*1000,'scene_layers':[{'role':'background','geometry_sha256':geometry_hash(b,geometry_only=True)}]} for i in range(5)]
  r=audit({'shots':shots});self.assertEqual(r['background_geometry_count'],1);self.assertTrue(any('actual background' in x for x in r['findings']))
 def test_composer_binds_real_layer_source_changes(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);s,t,p=fixture();stage,g=self.setup_graph(root)
   g['narration_link']=s['beats'][0]['narration']
   shot=p['editions']['youtube'][0][0];shot.update(framing='insert',scene_graph=g,motion=stage.motions);p['direction']['sets']['room']['kind']='custom'
   for other in [v for beat in p['editions']['youtube'] for v in beat if v is not shot]:
    # Keep the other fixture shots in their ordinary built-in set.
    other['set']='legacy'
   p['direction']['sets']['legacy']={**p['direction']['sets']['room'],'kind':'room'}
   for name,data in [('summary.json',s),('timeline.json',t),('plan.json',p)]: (root/name).write_text(json.dumps(data))
   (root/'voiceover.wav').write_bytes(b'explicit synthetic fixture');(root/'gsap.js').write_text('// not a runnable fixture')
   compose.compose(root/'summary.json',root,root/'plan.json',root/'gsap.js');verify_project(root)
   (root/g['layers'][0]['svg_asset']).write_text('<svg/>')
   with self.assertRaisesRegex(ValueError,'changed'):verify_project(root)
 def test_camera_rejects_empty_reason_and_escape_instead_of_exposing_black(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);_,g=self.setup_graph(root)
   g['camera_path']={'from':{'cx':.5,'cy':.5,'zoom':1},'to':{'cx':.1,'cy':.5,'zoom':1.3},'reason':'Inspect the newly revealed contact'}
   with self.assertRaisesRegex(ValueError,'escapes'):materialize(g,root,1920,1080,'x')
   g['camera_path']['to']['cx']=.5;g['camera_path']['reason']=''
   with self.assertRaisesRegex(ValueError,'reason'):materialize(g,root,1920,1080,'x')
 def test_support_contact_must_resolve_to_physical_geometry(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);stage=Stage('youtube','lab','Synthetic contact fixture')
   from stagecraft import rect
   stage.action=group(rect(600,600,100,200,'#abcabc'),'vial');stage.surface_at(800);stage.rest_on('vial')
   g=stage.write(root,'contact','Raised vial','Supported vial','Synthetic contact check')
   materialize(g,root,1920,1080,'x')
   bad=copy.deepcopy(g);bad['contacts'][0]['support']='.invented-support'
   with self.assertRaisesRegex(ValueError,'missing'):materialize(bad,root,1920,1080,'x')
   bad=copy.deepcopy(g);bad['contacts'][0]['at']=float('nan')
   with self.assertRaisesRegex(ValueError,'fraction'):materialize(bad,root,1920,1080,'x')
 def test_scene_cannot_claim_an_unrelated_narration_link(self):
  from direction import validate_direction
  from compose import EMOTIONS,POSES
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);s,t,p=fixture();stage,g=self.setup_graph(root)
   shot=p['editions']['youtube'][0][0];shot.update(scene_graph=g,motion=stage.motions)
   with self.assertRaisesRegex(ValueError,'actual local spoken beat'):
    validate_direction(s,p,'youtube',EMOTIONS,POSES)
 def test_marked_production_rejects_legacy_stock_fallback(self):
  from direction import validate_direction
  from compose import EMOTIONS,POSES
  s,t,p=fixture();s['scene_contract']=1
  with self.assertRaisesRegex(ValueError,'scene_contract=1'):
   validate_direction(s,p,'youtube',EMOTIONS,POSES)
 def test_recent_topics_cannot_hide_reused_action_by_renaming(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp);(p/'summary.json').write_text(json.dumps({'content_id':'different-topic'}))
   shot={'id':'old-title','scene_layers':[{'role':'action','geometry_sha256':'actual-geometry'}]}
   (p/'edit-plan.json').write_text(json.dumps({'shots':[shot]}))
   current={'content_id':'new-topic','shots':[{**shot,'id':'renamed-new-scene'}]}
   r=compare_recent(current,[p]);self.assertEqual(r['matching_action_geometry'][0]['current_shots'],['renamed-new-scene'])
   current['content_id']='different-topic';self.assertEqual(compare_recent(current,[p])['references'],[])
 def test_three_unrelated_topics_have_real_distinct_architecture(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);hashes=[]
   for space in ('desert','home','lab'):
    stage,g=self.setup_graph(root,'youtube',space);_,layers=materialize(g,root,1920,1080,space);hashes.append(layers[0]['geometry_sha256'])
   self.assertEqual(len(set(hashes)),3)
if __name__=='__main__':unittest.main()
