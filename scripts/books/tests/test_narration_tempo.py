from pathlib import Path
import sys,tempfile,unittest
import numpy as np,soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from narration_tempo import apply_tempo,scale_timeline
TL={'durationMs':10000,'narrationEndMs':9000,'endingHoldMs':1000,'cues':[{'startMs':0,'endMs':4000,'durMs':4000,'requestedStartMs':0,'pauseAfterMs':300,'words':[{'text':'a','startMs':0,'endMs':2000}]}],'scenes':[{'startMs':0,'endMs':10000,'sceneDurationMs':10000}]}
class Tempo(unittest.TestCase):
    def test_timeline_and_audio_shrink_together(self):
        with tempfile.TemporaryDirectory() as d:
            sf.write(Path(d)/'voiceover.wav',np.zeros(48000*10,dtype='float32'),48000)
            out=apply_tempo(d,TL,1.25 if False else 1.1)
            self.assertEqual(out['durationMs'],9091);self.assertEqual(out['cues'][0]['words'][0]['endMs'],1818)
            seconds=sf.info(Path(d)/'voiceover.wav').duration;self.assertAlmostEqual(seconds,10/1.1,delta=.05)
        self.assertEqual(TL['durationMs'],10000)
    def test_out_of_range_is_refused(self):
        with self.assertRaises(ValueError):apply_tempo('.',TL,1.4)
        with self.assertRaises(ValueError):apply_tempo('.',TL,0.9)
if __name__=='__main__':unittest.main()
