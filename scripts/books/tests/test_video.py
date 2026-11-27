import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('book_video', Path(__file__).parents[1] / 'video.py')
video = importlib.util.module_from_spec(spec)
spec.loader.exec_module(video)


class BookVideoTests(unittest.TestCase):
    def test_series_part_out_of_range_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'summary.json'
            data = dict(title='Book', author='Author', caption='Caption',
                        sources=['https://example.org/book'],
                        beats=[{'narration': 'A sentence.'}] * 4,
                        series=dict(id='book', title='Part', part=4, total=3))
            path.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'part <= total'):
                video.load_summary(path)

    def test_authored_first_part_loads(self):
        summary = video.load_summary(Path(__file__).resolve().parents[3] /
                                     'books/examples/nha-gia-kim/part-01.json')
        self.assertEqual(summary['series']['part'], 1)
        self.assertEqual(summary['series']['total'], 3)

    def test_missing_sources_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'summary.json'
            path.write_text(json.dumps(dict(title='Book', author='Author', caption='Caption', beats=[])))
            with self.assertRaisesRegex(ValueError, 'Source'):
                video.load_summary(path)

    def check_html(self, width=1080, height=1920, duration=60, audio='voiceover.wav'):
        with tempfile.TemporaryDirectory() as d:
            project = Path(d)
            (project / 'index.html').write_text(
                f'<div data-composition-id="main" data-width="{width}" data-height="{height}" '
                f'data-duration="{duration}"><audio id="voice" src="{audio}"></audio></div>')
            video.check_composition(project, 60)

    def test_native_portrait_accepted(self):
        self.check_html()

    def test_landscape_rejected(self):
        with self.assertRaisesRegex(ValueError, '1080x1920'):
            self.check_html(1920, 1080)

    def test_truncated_composition_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duration'):
            self.check_html(duration=30)

    def test_alternate_audio_rejected(self):
        with self.assertRaisesRegex(ValueError, 'VieNeu'):
            self.check_html(audio='other.mp3')


if __name__ == '__main__':
    unittest.main()
