import json, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'nolledge'))
import nolledge_pack as author


class NolledgeTest(unittest.TestCase):
    def test_builds_and_numbers_match_inflation(self):
        with tempfile.TemporaryDirectory() as d:
            g = Path(d) / 'g.js'; g.write_text('//')
            r = author.build(Path(d) / 'o', g, 'portrait', 'light')
            html = (Path(d) / 'o' / 'index.html').read_text()
            self.assertIn('$744', html)  # 1000 / 1.03**10, rounded
            self.assertEqual(round(1000 / 1.03 ** 10), 744)
            self.assertGreater(r['sfx'], 30)
            self.assertEqual(json.loads((Path(d) / 'o' / 'proof.json').read_text())['height'], 1920)


if __name__ == '__main__':
    unittest.main()
