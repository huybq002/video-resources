"""Regression for default/custom score sections; synthetic PCM, no listening approval."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
import soundfile as sf

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from episodes.bermuda_piano import compose


class PianoSectionRegression(unittest.TestCase):
    def score(self,custom=None):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);sr=8000
            sf.write(root/'voiceover.wav',np.sin(np.arange(sr*28)*.1)*.1,sr)
            (root/'timeline.json').write_text(json.dumps({'cues':[
                {'startMs':i*1000,'endMs':(i+1)*1000} for i in range(28)]}))
            def sample(_):
                t=np.arange(sr)/sr
                tone=(np.sin(2*np.pi*330*t)*np.exp(-t*6)).astype(np.float32)
                return np.column_stack((tone,tone))
            return compose(root,sample,sections=custom)

    def test_original_default_sections_have_notes_before_closing(self):
        music,sr,metadata=self.score()
        self.assertEqual(len(metadata['sections']),5)
        self.assertEqual(metadata['sections'][0]['intent'],'curiosity')
        self.assertGreater(len(metadata['events']),20)
        self.assertGreater(np.sqrt(np.mean(music[:sr*3]**2)),.001)
        self.assertTrue(any(7<e['seconds']<13 for e in metadata['events']))

    def test_custom_sections_survive_result_collection(self):
        sections=[(0,12,'first custom section',60,[[48,55]],[[72,74]],.6),
                  (12,28,'second custom section',66,[[50,57]],[[74,76]],.6)]
        _,_,metadata=self.score(sections)
        self.assertEqual([x['intent'] for x in metadata['sections']],
                         ['first custom section','second custom section'])
        self.assertEqual(len(sections),2)
        self.assertTrue(any(.1<e['seconds']<10 for e in metadata['events']))
        self.assertTrue(any(12<e['seconds']<23 for e in metadata['events']))


if __name__=='__main__':unittest.main()
