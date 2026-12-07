import copy,json,math,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from performance import validate,geometry,state,compile_animation,ik
from performance_demo import performances
from test_compose import fixture,compose

class PerformanceTests(unittest.TestCase):
    def test_profile_knees_bend_forward_together_instead_of_bowing_out(self):
        spec=performances()[0]
        for stance in ('standing','seated'):
            spec['stance']=stance
            g=geometry(spec,0)
            for hand in ('left','right'):
                straight_x=(g['hips'][hand][0]+g['feet'][hand][0])/2
                self.assertGreater(g['knees'][hand][0],straight_x)
    def test_far_and_near_legs_remain_visually_distinct(self):
        import xml.etree.ElementTree as ET
        from performance import drawing
        spec=performances()[0];svg=ET.fromstring(drawing(spec,'#ba6254',{'trousers':'#50676b'}))
        legs={e.attrib['class']:e for e in svg.iter() if e.attrib.get('class','').startswith('rig-leg-')}
        self.assertNotEqual(legs['rig-leg-left'].get('stroke'),legs['rig-leg-right'].get('stroke'))
    def test_renaming_intent_and_actor_does_not_hide_repeated_action(self):
        from editorial_audit import performance_pattern
        original=performances()[1]; renamed=copy.deepcopy(original)
        renamed['actor']='different-name'
        for key in renamed['keys']:key['intent']='different editorial wording'
        for contact in renamed.get('contacts',[]):
            contact['reason']='another reason';contact['support']='renamed-support'
        self.assertEqual(performance_pattern(original),performance_pattern(renamed))
        renamed['keys'][1]['head_tilt']=7
        self.assertNotEqual(performance_pattern(original),performance_pattern(renamed))
    def test_constant_bone_lengths_and_stationary_feet_across_different_actions(self):
        for spec in performances():
            validate(spec);initial=geometry(spec,0)['feet']
            for n in range(181):
                g=geometry(spec,n/180)
                self.assertEqual(g['feet'],initial)
                for hand in ('left','right'):
                    for a,b,length in [(g['shoulders'][hand],g['elbows'][hand],96),(g['elbows'][hand],g['pose'][hand],90),(g['hips'][hand],g['knees'][hand],130),(g['knees'][hand],g['feet'][hand],130)]:
                        self.assertAlmostEqual(math.dist(a,b),length,places=7)
    def test_contact_stays_pinned_while_body_changes(self):
        spec=performances()[3]
        self.assertNotEqual(geometry(spec,.3)['shoulders'],geometry(spec,.65)['shoulders'])
        for t in (0,.1,.3,.55,.65,.82,1):self.assertEqual(geometry(spec,t)['pose']['right'],[175,-235])
    def test_unreachable_and_snapping_contacts_are_rejected(self):
        spec=performances()[1];spec['keys'][1]['right']=[900,900]
        with self.assertRaisesRegex(ValueError,'boundaries'):validate(spec)
        spec=performances()[0];spec['keys'][1]['right']=[900,900]
        with self.assertRaisesRegex(ValueError,'unreachable'):validate(spec)
    def test_contact_requires_actual_drawn_support(self):
        spec=performances()[1];spec.pop('supports')
        with self.assertRaisesRegex(ValueError,'visible support'):validate(spec)
    def test_contact_boundary_cannot_borrow_wrong_stance_default(self):
        spec=performances()[3]
        spec['contacts'][0]['target']=[82,-258]
        spec['supports'][0]['point']=[82,-258]
        for key in spec['keys']:key.pop('right')
        with self.assertRaisesRegex(ValueError,'boundaries'):validate(spec)
    def test_invalid_key_order_nan_and_floor_sliding_are_rejected(self):
        for mutation in ('order','nan','foot','incomplete','version'):
            spec=performances()[0]
            if mutation=='order':spec['keys'][1]['at']=0
            if mutation=='nan':spec['keys'][1]['lean']=float('nan')
            if mutation=='foot':spec['feet']={'left':[-32,20],'right':[32,-12]}
            if mutation=='incomplete':spec['keys'][-1]['at']=.9
            if mutation=='version':spec['version']=8
            with self.subTest(mutation=mutation),self.assertRaises(ValueError):validate(spec)
    def test_face_and_pupils_follow_intent_not_constant_smile(self):
        spec=performances()[2]
        a,b=state(spec,.25),state(spec,.8)
        self.assertNotEqual(a['mouth'],b['mouth']);self.assertNotEqual(a['pupil'],b['pupil'])
        self.assertNotEqual(a['head'],b['head'])
    def test_compiled_animation_is_seekable_without_callbacks(self):
        js=''.join(compile_animation(performances()[1],'#s0-p0',2,6))
        self.assertNotIn('onUpdate',js);self.assertNotIn('Date.',js)
        self.assertIn('rig-hand-right',js);self.assertIn('"attr"',js)
    def test_encoded_review_covers_keys_and_pinned_contact_inside_cut(self):
        from review_direction import expected_samples
        shot={'id':'lever','framing':'medium','startMs':2000,'endMs':8000,
              'acting':{},'performance':performances()[1]}
        samples=expected_samples({'shots':[shot]})
        by_label={sample['label']:sample['seconds'] for sample in samples}
        self.assertEqual(by_label['lever performance Reach the lever handle'],3.5)
        self.assertEqual(by_label['lever pinned right'],4.4)
        self.assertEqual(by_label['lever performance Compare with the initial state'],7.96)
        self.assertTrue(all(2<=s['seconds']<8 for s in samples))
    def test_native_composer_uses_single_continuous_rig_and_binds_receipt(self):
        from direction import verify_project
        s,t,p=fixture();shot=p['editions']['youtube'][0][0]
        p['cast']['characters']={'buyer':{}};shot.update(performance=performances()[0]);shot['camera']['view']='profile'
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name,obj in [('summary.json',s),('timeline.json',t),('plan.json',p)]: (root/name).write_text(json.dumps(obj))
            (root/'voiceover.wav').write_bytes(b'unit fixture not speech');(root/'gsap.js').write_text('// unit fixture')
            compose.compose(root/'summary.json',root,root/'plan.json',root/'gsap.js')
            doc=(root/'index.html').read_text()
            self.assertIn('rig-hand-right',doc);self.assertNotIn('id="s0-p1"',doc)
            verify_project(root)
        shot['camera']['view']='front'
        with self.assertRaisesRegex(ValueError,'profile actor'):compose.compile_shots(s,t,p)

if __name__=='__main__':unittest.main()
