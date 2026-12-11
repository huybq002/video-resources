import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import voice_en


class VoiceRuleTest(unittest.TestCase):
    def test_rule_picks_by_content(self):
        v, p, _ = voice_en.pick_voice('Inflation eats your savings; returns and risk matter')
        self.assertEqual(p, 'explainer'); self.assertEqual(v, 'en-US-AndrewNeural')
        v, p, _ = voice_en.pick_voice('Two people, a car loan, a monthly payment, a house deposit')
        self.assertEqual(p, 'story'); self.assertEqual(v, 'en-US-GuyNeural')

    def test_default_and_request(self):
        self.assertEqual(voice_en.pick_voice('hello there')[1], 'explainer')
        self.assertEqual(voice_en.pick_voice('hello', 'en-US-AvaNeural')[0], 'en-US-AvaNeural')
        with self.assertRaises(SystemExit):
            voice_en.pick_voice('hello', 'en-US-NotListedNeural')


if __name__ == '__main__':
    unittest.main()
