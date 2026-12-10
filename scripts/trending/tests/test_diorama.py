import json, tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'diorama'))
import diorama_pack as author


class DioramaTest(unittest.TestCase):
    def test_builds_with_event_every_second(self):
        with tempfile.TemporaryDirectory() as d:
            gs = Path(d) / 'g.js'; gs.write_text('//')
            r = author.build(Path(d) / 'o', gs)
            self.assertEqual(r['coin_events'], 2 * author.MONTHS)
            # a coin lands every DT/2 seconds on average: far denser than 1 event/s
            self.assertGreater(r['coin_events'] / r['duration'], 1.0)
            self.assertTrue((Path(d) / 'o' / 'sfx.wav').exists())
            self.assertEqual(json.loads((Path(d) / 'o' / 'proof.json').read_text())['width'], 1080)


if __name__ == '__main__':
    unittest.main()
