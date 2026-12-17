"""Regression cases for cross-actor animation leakage and impossible contact staging."""
import copy,sys,unittest,xml.etree.ElementTree as ET
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ensemble import validate_ensemble,draw_ensemble,compile_ensemble
from episodes.after_breakup import actor,CAST
from performance import geometry,drawing,validate

class EnsembleTests(unittest.TestCase):
    def actors(self):
        return [{'id':'nhi','x':.24,'floor':.79,'scale':1,'performance':actor('nhi',15,mode='self')},
                {'id':'an','x':.76,'floor':.79,'scale':1,'performance':actor('an',15,facing='left',mode='listen')}]
    def svg(self,actors):return '<svg xmlns="http://www.w3.org/2000/svg">'+draw_ensemble(actors,CAST,1200,675)+'</svg>'
    def test_compiler_scopes_every_animation_to_its_own_actor(self):
        actors=self.actors();js=compile_ensemble(actors,self.svg(actors),'#s0-p0',0,1)
        self.assertTrue(js)
        self.assertTrue(all('#s0-p0 .actor-nhi .rig-' in line or '#s0-p0 .actor-an .rig-' in line for line in js))
        self.assertFalse(any('"#s0-p0 .rig-' in line for line in js))
        self.assertNotEqual(geometry(actors[0]['performance'],.6)['pose'],geometry(actors[1]['performance'],.6)['pose'])
    def test_rejects_missing_duplicate_or_shared_svg_targets(self):
        actors=self.actors();svg=self.svg(actors)
        for wrong in (svg.replace('class="actor-an"','class="not-an"'),svg.replace('class="actor-nhi"','class="actor-an"'),svg.replace('class="rig-head"','class="lost-head"',1)):
            with self.subTest(svg=wrong[:40]),self.assertRaises(ValueError):compile_ensemble(actors,wrong,'#s0-p0',0,1)
        tree=ET.fromstring(svg);scope=next(e for e in tree.iter() if e.get('class')=='actor-an');head=next(e for e in scope.iter() if e.get('class')=='rig-head');scope.append(copy.deepcopy(head))
        with self.assertRaisesRegex(ValueError,'one independent'):compile_ensemble(actors,ET.tostring(tree,encoding='unicode'),'#s0-p0',0,1)
    def test_empty_duplicate_unknown_and_nonfinite_placement_fail(self):
        for mutation in ('empty','duplicate','unknown','nan','bool','malformed'):
            actors=self.actors()
            if mutation=='empty':actors=[]
            if mutation=='duplicate':actors[1]['id']='nhi'
            if mutation=='unknown':actors[1]['performance']['actor']='missing-design'
            if mutation=='nan':actors[1]['x']=float('nan')
            if mutation=='bool':actors[1]['scale']=True
            if mutation=='malformed':actors[1]=None
            with self.subTest(mutation=mutation),self.assertRaises(ValueError):validate_ensemble(actors,CAST)
    def test_self_touch_elbow_stays_on_forward_side_and_bones_do_not_stretch(self):
        import math
        spec=actor('nhi',15,mode='self');g=geometry(spec,.6)
        self.assertGreater(g['elbows']['right'][0],g['shoulders']['right'][0])
        self.assertAlmostEqual(math.dist(g['shoulders']['right'],g['elbows']['right']),96)
        self.assertAlmostEqual(math.dist(g['elbows']['right'],g['pose']['right']),90)
        for invalid in (0,True,2):
            wrong=copy.deepcopy(spec);wrong['arm_bend']['right']=invalid
            with self.assertRaises(ValueError):validate(wrong)
    def test_held_cup_is_pinned_to_visible_surface_while_listener_moves_independently(self):
        cup=actor('an',16,facing='left',mode='cup');listener=actor('nhi',16,mode='listen')
        self.assertIn('fill="#fff4df"',drawing(cup,'#486777'))
        for at in (.4,.55,.72,1):self.assertEqual(geometry(cup,at)['pose']['right'],[175,-235])
        self.assertNotEqual(geometry(listener,.4)['pose']['right'],geometry(listener,.72)['pose']['right'])
    def test_editorial_audit_catches_ensemble_reuse_after_actor_and_intent_renaming(self):
        from editorial_audit import audit
        shots=[]
        for i in range(4):
            actors=self.actors()
            for a in actors:
                a['id']+='-'+str(i)
                for key in a['performance']['keys']:key['intent']='Renamed editorial direction '+str(i)
            shots.append({'id':'new-'+str(i),'set':'cafe','framing':'medium','svg_asset':'different-'+str(i)+'.svg','ensemble':actors,'new_information':'Claimed novelty'})
        report=audit({'shots':shots})
        self.assertTrue(any('same authored performance' in finding for finding in report['findings']))
        self.assertEqual(report['articulated_shot_count'],4)
        self.assertEqual(report['articulated_actor_count'],8)
    def test_second_performance_cannot_animate_the_ensemble_again(self):
        from test_compose import fixture
        from compose import compile_shots
        summary,timing,plan=fixture();shot=plan['editions']['youtube'][0][0]
        plan['cast']=CAST;shot.update(ensemble=self.actors(),performance=actor('nhi',15,mode='self'),svg_asset='native.svg')
        shot['camera']['view']='profile'
        with self.assertRaisesRegex(ValueError,'without a second performance'):compile_shots(summary,timing,plan)
    def test_empty_ensemble_cannot_bypass_direction_preflight(self):
        from test_compose import fixture
        from compose import compile_shots
        summary,timing,plan=fixture();plan['editions']['youtube'][0][0]['ensemble']=[]
        with self.assertRaisesRegex(ValueError,'one to four'):compile_shots(summary,timing,plan)
    def test_end_contact_samples_stay_before_the_encoded_cut_and_eof(self):
        from review_direction import expected_samples
        shot={'id':'return','framing':'insert','acting':{},'startMs':8000,'endMs':10000,
          'motion':[{'target':'.scarf','end':1}]}
        samples=expected_samples({'shots':[shot]})
        contact=next(s for s in samples if 'contact .scarf' in s['label'])
        self.assertEqual(contact['seconds'],9.96)
        self.assertLess(contact['seconds'],10-1/30)
        self.assertEqual(expected_samples({'shots':[shot]},version=1)[-1]['seconds'],10)
    def test_review_includes_each_actor_key_and_pinned_contact(self):
        from review_direction import expected_samples
        actors=self.actors();actors[1]['performance']=actor('an',16,facing='left',mode='cup')
        samples=expected_samples({'shots':[{'id':'meeting','framing':'medium','startMs':0,'endMs':5000,'acting':{},'ensemble':actors}]})
        labels=[s['label'] for s in samples]
        self.assertTrue(any('actor nhi Own the feeling' in s for s in labels))
        self.assertIn('meeting actor an pinned right',labels)

    def test_costume_details_stay_inside_the_unique_animated_torso(self):
        for outfit in ('cardigan','collared-shirt'):
            svg=drawing(actor('nhi',15,mode='self'),'#bd6b62',{'outfit':outfit})
            tree=ET.fromstring('<svg>'+svg+'</svg>')
            torso=[e for e in tree.iter() if e.get('class')=='rig-torso']
            self.assertEqual(len(torso),1)
            self.assertTrue(any(e.tag=='g' for e in torso[0]))
            for side in ('left','right'):
                arm=next(e for e in tree.iter() if e.get('class')=='rig-arm-'+side)
                self.assertEqual(arm.get('stroke'),'#bd6b62')
            self.assertTrue(any(e.get('class')=='rig-hand-right' for e in tree.iter()))
        with self.assertRaisesRegex(ValueError,'outfit'):
            drawing(actor('nhi',15),'#bd6b62',{'outfit':'invented'})

if __name__=='__main__':unittest.main()
