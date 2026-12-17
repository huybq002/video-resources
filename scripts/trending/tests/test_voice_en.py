import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import voice_en


class VoiceRuleTest(unittest.TestCase):
    def test_rule_picks_by_content(self):
        v, p, _ = voice_en.pick_voice('Inflation eats your savings; returns and risk matter')
        self.assertEqual(p, 'explainer'); self.assertEqual(v, 'en-US-AndrewNeural')
        v, p, _ = voice_en.pick_voice('Two people, a car loan, a monthly payment, a house deposit')
        self.assertEqual(p, 'story'); self.assertEqual(v, 'en-US-BrianNeural')

    def test_default_and_request(self):
        self.assertEqual(voice_en.pick_voice('hello there')[1], 'explainer')
        self.assertEqual(voice_en.pick_voice('hello', 'en-US-AvaNeural')[0], 'en-US-AvaNeural')
        with self.assertRaises(SystemExit):
            voice_en.pick_voice('hello', 'en-US-NotListedNeural')
        for v in ('en-US-GuyNeural', 'en-US-JennyNeural'):
            with self.assertRaises(SystemExit):
                voice_en.pick_voice('hello', v)


if __name__ == '__main__':
    unittest.main()


class VoiceViRuleTest(unittest.TestCase):
    def test_vi_rule_and_blacklist(self):
        import json
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bee'))
        import voice
        news = {'title': 'Giá xăng giảm', 'beats': [{'narration': 'Giá xăng giảm, lãi suất ngân hàng tăng'}]}
        self.assertEqual(voice.pick_auto(news, 'taichinh'), 'Ngọc Huyền')   # news voices all blacklisted: falls back to explainer
        expl = {'title': 'Trả góp là gì', 'beats': [{'narration': 'Vì sao phí trả góp khác nhau? Cách tính công thức'}]}
        self.assertEqual(voice.pick_auto(expl, 'bee'), 'Ngọc Huyền')
        self.assertTrue({'Thiện Minh', 'Minh Đức', 'Thùy Dung', 'Mai Anh', 'Minh Triết', 'Quang Sơn', 'Thái Sơn'} <= set(voice.TREND['blacklist']))
        for p in voice.TREND['profiles'].values():
            self.assertNotIn('Thiện Minh', p['candidates'])


class SequenceTest(unittest.TestCase):
    def test_trim_and_sequence_back_to_back(self):
        import numpy as np
        sr = voice_en.SR
        clip = np.concatenate([np.zeros(sr), .5 * np.ones(sr // 2, np.float32), np.zeros(sr)]).astype(np.float32)
        self.assertAlmostEqual(len(voice_en.trim(clip)) / sr, .5 + .08, delta=.02)
        sig, spans, dur = voice_en.sequence(['One.', 'Two', 'Three.'], 'x', speak=lambda s, v, r: clip)
        self.assertEqual(len(spans), 3)
        for (a0, a1), (b0, b1) in zip(spans, spans[1:]):
            self.assertLess(b0 - a1, .3)  # no waiting for the picture
        self.assertAlmostEqual(dur, spans[-1][1] + 1.2, places=1)
        self.assertGreaterEqual(len(sig) / sr, dur - .01)
