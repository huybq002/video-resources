import json, sys, tempfile, unittest, wave
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bee'))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'taichinh'))
import taichinh_pack


class TaichinhTest(unittest.TestCase):
    def test_builds_all_scenes(self):
        root = Path(__file__).resolve().parents[1] / 'taichinh' / 'examples' / 'xang-giam-to-pho'
        script = json.loads((root / 'script.json').read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            lines, t = [], .35
            for i, _ in enumerate(script['beats']):
                lines.append({'beat': i, 'start': t, 'speech': 4.0, 'end': t + 4.2}); t += 4.2
            with wave.open(str(d / 'v.wav'), 'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000); w.writeframes(np.zeros(16000, '<i2').tobytes())
            g = d / 'g.js'; g.write_text('//')
            r = taichinh_pack.build(script, {'duration': t, 'lines': lines}, d / 'v.wav', d / 'o', g)
            self.assertGreater(r['sfx'], 10)
            html = (d / 'o' / 'index.html').read_text(encoding='utf-8')
            for needle in ('384đ', 'AI ĐÚNG?', 'THEO DÕI'):
                self.assertIn(needle, html)
        self.assertEqual(round(60000 * .08 * .08), 384)

    def test_wrap2(self):
        a, b = taichinh_pack.wrap2('Xăng giảm, giá tô phở không giảm')
        self.assertLessEqual(len(a), 30)
        self.assertEqual((a + ' ' + b).strip(), 'Xăng giảm, giá tô phở không giảm')


if __name__ == '__main__':
    unittest.main()
