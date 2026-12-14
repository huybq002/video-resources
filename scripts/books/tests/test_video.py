import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('book_video', Path(__file__).parents[1] / 'video.py')
video = importlib.util.module_from_spec(spec)
spec.loader.exec_module(video)


class BookVideoTests(unittest.TestCase):
    def test_scenic_preflight_blocks_warnings_even_when_renderer_reports_ok(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);report=root/'check.json'
            for category in ('lint','layout','contrast'):
                report.write_text(json.dumps({'ok':True,category:{'warningCount':1}}))
                with self.assertRaisesRegex(ValueError,category+' warnings'):
                    video.check_scene_preflight('Report: '+str(report),root)
            report.write_text(json.dumps({'ok':True,'layout':{'warningCount':0},'craft':{'warningCount':2}}))
            video.check_scene_preflight('Report: '+str(report),root)
    def test_scenic_preflight_requires_actual_report(self):
        with self.assertRaisesRegex(ValueError,'structured'):
            video.check_scene_preflight('Renderer completed successfully',Path('.'))

    def story(self):
        return json.loads((Path(__file__).resolve().parents[3] / 'tiktok/examples/san-sale.json').read_text())

    def load_data(self, data, expected_genre=None):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'summary.json'
            path.write_text(json.dumps(data))
            return video.load_summary(path, expected_genre)

    def test_original_story_needs_no_book_author_or_fake_source(self):
        story = self.load_data(self.story(), 'storytelling')
        self.assertEqual(story['category'], 'situational-comedy')

    def test_requested_genre_cannot_be_replaced_with_book(self):
        with self.assertRaisesRegex(ValueError, 'Expected genre book-summary'):
            self.load_data(self.story(), 'book-summary')

    def test_unknown_genre_rejected(self):
        data = self.story()
        data['genre'] = 'unknown'
        with self.assertRaisesRegex(ValueError, 'Unknown genre'):
            self.load_data(data)

    def test_story_requires_twist_and_shot_direction(self):
        data = self.story()
        data['beats'][-1]['stage'] = 'setup'
        with self.assertRaisesRegex(ValueError, 'final twist'):
            self.load_data(data)
        data = self.story()
        del data['beats'][0]['shot']
        with self.assertRaisesRegex(ValueError, 'shot place/action/emotion'):
            self.load_data(data)

    def test_story_requires_fiction_marker(self):
        data = self.story()
        data['fiction'] = False
        with self.assertRaisesRegex(ValueError, 'fiction=true'):
            self.load_data(data)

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
        self.assertEqual(summary['series']['total'], 4)

    def test_youtube_accepts_complete_arc_without_weakening_tiktok_limit(self):
        root = Path(__file__).resolve().parents[3]
        data = json.loads((root / 'books/examples/nha-gia-kim/part-01.json').read_text())
        data['beats'] = data['beats'] * 3
        with self.assertRaisesRegex(ValueError, '4–16'):
            self.load_data(data)
        data['video_format'] = 'youtube'
        self.assertEqual(len(self.load_data(data)['beats']), 48)

    def test_youtube_composition_requires_native_landscape(self):
        with tempfile.TemporaryDirectory() as d:
            project = Path(d)
            (project / 'index.html').write_text('<div data-composition-id="book" data-width="1920" data-height="1080" data-duration="600"><audio id="voice" src="voiceover.wav"></audio></div>')
            video.check_composition(project, 600, 'youtube')
            with self.assertRaisesRegex(ValueError, '1080x1920'):
                video.check_composition(project, 600)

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
