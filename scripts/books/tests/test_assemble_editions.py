import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assemble_editions import assemble


class AssembleEditionsTests(unittest.TestCase):
    def test_reorders_real_samples_and_adjusts_word_times(self):
        with tempfile.TemporaryDirectory() as temp:
            source=Path(temp)/'source';source.mkdir()
            audio=np.concatenate([np.full(4800,.25),np.full(4800,-.25)])
            sf.write(source/'voiceover.wav',audio,48000,subtype='PCM_16')
            cues=[{'index':1,'text':'one','startMs':0,'endMs':100,'words':[{'text':'one','startMs':0,'endMs':100}]},
                  {'index':2,'text':'two','startMs':100,'endMs':200,'words':[{'text':'two','startMs':100,'endMs':200}]}]
            (source/'timeline.json').write_text(json.dumps({'durationMs':200,'cues':cues}))
            dest=Path(temp)/'assembled'
            assemble([(source,1),(source,0)],{'beats':[{'narration':'two'},{'narration':'one'}]},dest)
            got,rate=sf.read(dest/'voiceover.wav')
            np.testing.assert_array_equal(got,np.concatenate([audio[4800:],audio[:4800]]))
            timeline=json.loads((dest/'timeline.json').read_text())
            self.assertEqual(rate,48000)
            self.assertEqual(timeline['durationMs'],200)
            self.assertEqual(timeline['cues'][0]['words'][0]['startMs'],0)
            self.assertEqual(timeline['cues'][1]['words'][0]['startMs'],100)

    def test_refuses_narration_text_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            source=Path(temp);sf.write(source/'voiceover.wav',np.ones(4800)*.1,48000)
            (source/'timeline.json').write_text(json.dumps({'cues':[{'text':'actual','startMs':0,'endMs':100}]}))
            with self.assertRaisesRegex(ValueError,'does not match'):
                assemble([(source,0)],{'beats':[{'narration':'wrong'}]},source/'out')
