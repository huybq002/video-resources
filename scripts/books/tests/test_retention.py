import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
import numpy as np
import soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from retention import finish_narration,validate_plan,check_project

class RetentionTests(unittest.TestCase):
    def fixture(self):
        t={'durationMs':11000,'cues':[{'endMs':9000}]}
        s={'genre':'storytelling','beats':[{'stage':'closing'}], 'retention':{'resolution':'The choice has consequences','hook_payoff':'The opening mystery is answered'}}
        cuts=[(0,2500,'hook','warning'),(2500,5500,'b-roll','letter'),(5500,8000,'payoff','choice'),(8000,11000,'ending','home')]
        return {'shots':[dict(startMs=a,endMs=b,role=r,asset=n,subject=n,action='show '+n) for a,b,r,n in cuts]},t,s
    def test_resolved_edit_covers_audio_and_tail(self):
        p,t,s=self.fixture();self.assertEqual(validate_plan(p,t,s)['ending_hold_ms'],2000)
    def test_missing_final_audio_or_unresolved_ending_rejected(self):
        p,t,s=self.fixture();p['shots'][-1]['endMs']=8500
        with self.assertRaisesRegex(ValueError,'full audio'):validate_plan(p,t,s)
        p,t,s=self.fixture();s['retention']['resolution']=''
        with self.assertRaisesRegex(ValueError,'resolved'):validate_plan(p,t,s)
    def test_gaps_repeated_crops_and_long_static_shots_rejected(self):
        p,t,s=self.fixture();p['shots'][1]['startMs']+=100
        with self.assertRaisesRegex(ValueError,'gaps'):validate_plan(p,t,s)
        p,t,s=self.fixture();p['shots'][1].update({k:p['shots'][0][k] for k in ('asset','subject','action')})
        with self.assertRaisesRegex(ValueError,'Repeated'):validate_plan(p,t,s)
        p,t,s=self.fixture();p['shots'][-1]['endMs']=18000
        with self.assertRaisesRegex(ValueError,'too long'):validate_plan(p,t,s)
    def test_ending_padding_preserves_speech_samples_and_cue_times(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);sr=8000
            voice=np.sin(np.arange(sr)*.08).astype(np.float32)*.2
            sf.write(p/'voiceover.wav',voice,sr,subtype='PCM_16');original=sf.read(p/'voiceover.wav')[0]
            timing={'durationMs':1000,'cues':[{'startMs':0,'endMs':1000,'text':'End'}]}
            before=copy.deepcopy(timing);new=finish_narration(p,timing,2000);after,rate=sf.read(p/'voiceover.wav')
            np.testing.assert_array_equal(after[:sr],original)
            self.assertEqual(len(after),sr*3);self.assertTrue(np.all(after[sr:]==0))
            self.assertEqual(timing,before);self.assertEqual(new['cues'],before['cues'])
            self.assertEqual(new['durationMs'],3000)
    def test_legacy_approved_project_remains_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'summary.json').write_text('{}');self.assertIsNone(check_project(p))
    def test_pauses_move_speech_words_and_scene_times_together(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);sr=8000;audio=(np.sin(np.arange(sr*2)*.08)*.2).astype(np.float32)
            sf.write(p/'voiceover.wav',audio,sr,subtype='PCM_16');old=sf.read(p/'voiceover.wav')[0]
            t={'durationMs':2000,'cues':[{'index':1,'startMs':0,'endMs':1000,'words':[{'startMs':0,'endMs':1000}]},
                                        {'index':2,'startMs':1000,'endMs':2000,'words':[{'startMs':1000,'endMs':2000}]}],
               'scenes':[{'cueRange':[1,2],'startMs':0,'endMs':2000,'sceneDurationMs':2000}]}
            new=finish_narration(p,t,2000,[250,500]);after,_=sf.read(p/'voiceover.wav')
            np.testing.assert_array_equal(after[:sr],old[:sr]);np.testing.assert_array_equal(after[10000:18000],old[sr:])
            self.assertTrue(np.all(after[8000:10000]==0));self.assertEqual(new['cues'][1]['startMs'],1250)
            self.assertEqual(new['cues'][1]['words'][0]['endMs'],2250);self.assertEqual(new['scenes'][0]['endMs'],2250)
            self.assertEqual(new['endingHoldMs'],2000)
