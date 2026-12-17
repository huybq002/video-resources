import json, sys, tempfile, unittest, wave
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bee'))
import bee_pack


class BeeTest(unittest.TestCase):
    def test_builds_from_script_and_timing(self):
        root = Path(__file__).resolve().parents[1] / 'bee' / 'examples' / 'tra-gop-0'
        script = json.loads((root / 'script.json').read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            lines, t = [], .35
            for i, _ in enumerate(script['beats']):
                lines.append({'beat': i, 'start': t, 'speech': 4.0, 'end': t + 4.2}); t += 4.2
            with wave.open(str(d / 'v.wav'), 'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000); w.writeframes(np.zeros(16000, '<i2').tobytes())
            g = d / 'g.js'; g.write_text('//')
            r = bee_pack.build(script, {'duration': t, 'lines': lines}, d / 'v.wav', d / 'o', g)
            self.assertGreater(r['sfx'], 20)
            html = (d / 'o' / 'index.html').read_text(encoding='utf-8')
            for needle in ('12.000.000đ', '10.800.000đ', 'CHÊNH 1.200.000đ'):
                self.assertIn(needle, html)
        self.assertEqual(12 * 1_000_000, 12_000_000)
        self.assertEqual(12_000_000 - 12_000_000 * 90 // 100, 1_200_000)
        self.assertEqual(12_000_000 * 90 // 100, 10_800_000)


if __name__ == '__main__':
    unittest.main()
