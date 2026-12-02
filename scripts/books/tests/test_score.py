import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
import soundfile as sf

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from score import fade_at,score


class ScoreTests(unittest.TestCase):
    def test_long_video_fade_never_amplifies_or_inverts_music(self):
        length=532*48000
        points=[0,1,480000,length//2,length-480000,length-1]
        values=fade_at(points,length,48000)
        np.testing.assert_allclose(values,[0,1/120000,1,1,1,0],rtol=1e-6,atol=0)
        self.assertTrue(np.all((values>=0)&(values<=1)))

    def test_mix_preserves_voice_file_and_has_quieter_stereo_music(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);sr=16000
            speech=(.25*np.sin(np.arange(sr*6)*2*np.pi*180/sr)).astype(np.float32)
            sf.write(p/'voiceover.wav',speech,sr);before=(p/'voiceover.wav').read_bytes()
            (p/'summary.json').write_text(json.dumps({'genre':'book-summary'}))
            score(p)
            mix,rate=sf.read(p/'mix.wav')
            report=json.loads((p/'mix.json').read_text())
            self.assertEqual(before,(p/'voiceover.wav').read_bytes())
            self.assertEqual(mix.shape,(len(speech),2));self.assertEqual(rate,sr)
            self.assertLess(np.max(np.abs(mix)),.98)
            self.assertLess(report['music_bed_rms_db'],report['voice_rms_db']-8)

    def test_dramatic_score_leaves_room_for_confession(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);sr=8000
            speech=(.2*np.sin(np.arange(sr*20)*2*np.pi*180/sr)).astype(np.float32)
            sf.write(p/'voiceover.wav',speech,sr)
            (p/'summary.json').write_text(json.dumps({'genre':'storytelling','score_style':'drama','score_direction':{'quiet_beat':5,'warm_from_beat':8}}))
            (p/'timeline.json').write_text(json.dumps({'cues':[{'startMs':i*2000,'endMs':(i+1)*2000} for i in range(10)]}))
            score(p);music,_=sf.read(p/'score.wav');report=json.loads((p/'mix.json').read_text())
            quiet=np.sqrt(np.mean(music[10*sr:12*sr]**2));before=np.sqrt(np.mean(music[8*sr:10*sr]**2))
            self.assertLess(quiet,before*.4);self.assertEqual(report['style'],'drama')
