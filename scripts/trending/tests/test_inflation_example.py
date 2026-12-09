import json
import sys
import unittest
from pathlib import Path

EX = Path(__file__).resolve().parents[1] / 'examples' / 'inflation'
sys.path.insert(0, str(EX))
import author  # noqa: E402


class InflationExample(unittest.TestCase):
    def test_editions_have_matching_beats(self):
        en = json.loads((EX / 'summary-en.json').read_text(encoding='utf-8'))
        vi = json.loads((EX / 'summary-vi.json').read_text(encoding='utf-8'))
        self.assertEqual(len(en['beats']), len(vi['beats']))
        self.assertEqual([b['pause_after_ms'] for b in en['beats']], [b['pause_after_ms'] for b in vi['beats']])
        self.assertEqual(vi['language'], 'vi')
        self.assertEqual(vi['sources'], en['sources'])

    def test_every_scene_builds_in_both_languages_with_budget(self):
        for lang, fmts in (('en', ('youtube', 'tiktok')), ('vi', ('tiktok',))):
            author.set_language(lang)
            for fmt in fmts:
                for i in range(len(author.TITLES)):
                    author.scene(i, fmt)  # raises on a missing vi label or a blown tween budget
        author.set_language('en')


if __name__ == '__main__':
    unittest.main()
