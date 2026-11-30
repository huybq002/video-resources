import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import compose


def fixture():
    summary={'genre':'explainer','content_id':'visual-fixture','language':'vi','title':'Fixture',
             'caption':'Test only','sources':['https://example.org/source'],
             'video_format':'youtube','retention':{'version':1},
             'beats':[{'narration':'Đây là lời giả lập dùng riêng cho kiểm thử.'} for _ in range(4)]}
    timing={'durationMs':26000,'cues':[{'startMs':i*6000,'endMs':(i+1)*6000} for i in range(4)]}
    def shot(i,role='action',framing='wide'):
        return {'id':f'original-{i}','role':role,'subject':'Original hero',
                'action':f'Authored action {i}','motivation':'Shows the next decision',
                'set':'room','light':'day','emotion':'curious','pose':'phone','framing':framing}
    beats=[[dict(shot(0,'hook','close-up'),weight=1),dict(shot(1),weight=2)],
           [dict(shot(2,'b-roll','diagram'),labels=['Tín hiệu','Lựa chọn','Kết quả'])],
           [shot(3,'reaction','medium')],[shot(4,'payoff'),shot(5,'ending')]]
    plan={'style_id':compose.STYLE,'content_id':'visual-fixture','language':'vi',
          'cast':{'hero_color':'#c48147','listener_color':'#6b879b'},
          'editions':{'youtube':beats,'tiktok':copy.deepcopy(beats)}}
    add_direction(summary,plan)
    return summary,timing,plan


def add_direction(summary,plan):
    plan['direction']={'version':1,
      'script':{'opening_question':'Why does the next alert change the decision?',
        'contradiction':'A small alert delays the intended action.',
        'mechanism':'This fixture models one fictional interruption, without scientific generalization.',
        'payoff':'The character returns to the original goal.','limits':'Synthetic test script, not market research.',
        'beats':[{'purpose':f'Advance the original decision {i}', 'visual_evidence':'Show action and consequence',
                  'cause_from':[i-1] if i else [],'claim_ids':['fixture-claim'] if i==1 else []} for i in range(4)]},
      'claims':[{'id':'fixture-claim','text':'Synthetic test claim only','source':summary['sources'][0]}],
      'sets':{'room':{'kind':'room','identity':'Original home office','continuity':'Window on left, phone held in right hand.',
                     'layers':['Window and shelf','Hero and desk','Plant and ground shadow']}},
      'palettes':{'normal':{'wall':'#eadfc9','floor':'#b7a58b','sky':'#b6d9df','trim':'#6d8c88','meaning':'Clear ordinary baseline'}}}
    for editions in plan['editions'].values():
        for beat in editions:
            for shot in beat:
                shot.update(palette='normal',held_prop='phone',transition='cut',transition_reason='New information changes the shot',
                  lighting={'source':'window','side':'left','color':'#fff0ca','intensity':.12,'reason':'Separate face from set'},
                  camera={'view':'front','axis':'left','reason':'Follow the same side of the phone action'},
                  acting={'intent':'Check the alert and decide','eyeline':'Toward the phone','continuity':'Same hand and phone',
                          'object_action':'Reveal the causal steps',
                          'phases':[{'stage':'anticipation','at':0,'pose':'rest','emotion':'curious','gaze':'down','description':'Notice the signal'},
                                    {'stage':'contact','at':.28,'pose':'phone','emotion':'worried','gaze':'right','description':'Lift the same attached phone'},
                                    {'stage':'reaction','at':.66,'pose':'phone','emotion':'resolved','gaze':'forward','description':'Choose the next action'}]})


class CompileTests(unittest.TestCase):
    def test_measured_cuts_cover_tail_and_preserve_input(self):
        summary,timing,plan=fixture();original=copy.deepcopy(timing)
        edit=compose.compile_shots(summary,timing,plan)
        self.assertEqual(edit['shots'][0]['endMs'],2000)
        self.assertEqual(edit['shots'][-1]['endMs'],26000)
        self.assertEqual(timing,original)

    def test_rejects_missing_native_plan_and_identity_drift(self):
        s,t,p=fixture();del p['editions']['youtube']
        with self.assertRaisesRegex(ValueError,'separate native'):compose.compile_shots(s,t,p)
        s,t,p=fixture();p['language']='en'
        with self.assertRaisesRegex(ValueError,'identity'):compose.compile_shots(s,t,p)

    def test_blocks_long_static_cut_and_unsupported_transition(self):
        s,t,p=fixture();t['cues'][1]['startMs']=11000
        with self.assertRaisesRegex(ValueError,'too long|first 3'):compose.compile_shots(s,t,p)
        s,t,p=fixture();p['editions']['youtube'][0][0]['transition']='spin'
        with self.assertRaisesRegex(ValueError,'Unsupported transition'):compose.compile_shots(s,t,p)

    def test_compose_native_formats_and_keep_prepared_audio(self):
        s,t,p=fixture()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);gsap=root/'local.js';gsap.write_text('// Unit-test stand-in; never render this file')
            for fmt,size in [('youtube','1920'),('tiktok','1080')]:
                project=root/fmt;project.mkdir();s['video_format']=fmt
                for name,value in [('summary.json',s),('timeline.json',t),('plan.json',p)]:
                    (project/name).write_text(json.dumps(value))
                audio=b'unit-test fixture, not speech';(project/'voiceover.wav').write_bytes(audio)
                compose.compose(project/'summary.json',project,project/'plan.json',gsap)
                self.assertEqual((project/'voiceover.wav').read_bytes(),audio)
                doc=(project/'index.html').read_text()
                self.assertIn(f'data-width="{size}"',doc)
                self.assertIn('data-caption-placement="bottom"',doc)
                self.assertIn('window.__timelines={trending:tl}',doc)
                self.assertEqual(len(list((project/'assets').glob('shot-*.svg'))),16)

    def test_rejects_custom_asset_wrong_aspect(self):
        s,t,p=fixture()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            p['editions']['youtube'][1][0].update(svg_asset='portrait.svg',provenance='Original fixture')
            (root/'portrait.svg').write_text('<svg viewBox="0 0 1080 1920"></svg>')
            for name,data in [('summary.json',s),('timeline.json',t),('plan.json',p)]:
                (root/name).write_text(json.dumps(data))
            (root/'voiceover.wav').write_bytes(b'test');(root/'gsap.js').write_text('')
            with self.assertRaisesRegex(ValueError,'native viewBox'):
                compose.compose(root/'summary.json',root,root/'plan.json',root/'gsap.js')


if __name__=='__main__':unittest.main()
