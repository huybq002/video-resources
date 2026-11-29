import copy
from datetime import datetime, timezone, timedelta
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import batch
import video


class BatchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        now = datetime.now(timezone.utc).isoformat()
        self.plan = {'version': 1, 'selected_at': now,
                     'book': {'id': 'book-one', 'reason': 'Useful idea'},
                     'trending': {'id': 'rainbows', 'topic': 'phenomena-explained',
                                  'reason': 'Observed interest',
                                  'evidence': [{'url': f'https://example.org/{i}', 'observed_at': now,
                                                'signal': 'Observed demand, not a fabricated count'} for i in range(2)]},
                     'editions': []}
        for lane in batch.LANES:
            for language in batch.LANGUAGES:
                summary = {'content_id': self.plan[lane]['id'], 'language': language,
                           'genre': 'book-summary' if lane == 'book' else 'explainer',
                           'title': 'Title', 'author': 'Author', 'caption': 'Disclosure',
                           'sources': ['https://example.org/source'],
                           'retention': {'version': 1, 'tail_ms': 2000},
                           'beats': [{'narration': f'Original sentence {i}.'} for i in range(4)]}
                self.plan['editions'].append({'lane': lane, 'language': language, 'summary': summary})
        self.path = self.root / 'plan.json'
        self.save()

    def save(self):
        self.path.write_text(json.dumps(self.plan))

    def test_stages_eight_editions_and_reuses_only_narration(self):
        for lane in batch.LANES:
            for language in batch.LANGUAGES:
                batch.stage(self.path, self.root, lane, language)
        self.assertEqual(len(list(self.root.glob('*/*/*/summary.json'))), 8)
        source = self.root / 'book/en/tiktok/project'
        source.mkdir()
        for name in ('voiceover.wav', 'timeline.json', 'voice.json', 'script.txt', 'index.html'):
            (source / name).write_text('exact original')
        batch.reuse_narration(self.root, 'book', 'en')
        target = self.root / 'book/en/youtube/project'
        self.assertEqual((source / 'voiceover.wav').read_bytes(), (target / 'voiceover.wav').read_bytes())
        self.assertFalse((target / 'index.html').exists())
        self.assertEqual(video.load_summary(target / 'summary.json')['video_format'], 'youtube')

    def test_rejects_missing_or_duplicate_localized_script(self):
        self.plan['editions'][-1] = copy.deepcopy(self.plan['editions'][0])
        self.save()
        with self.assertRaisesRegex(ValueError, 'Exactly four'):
            batch.load_plan(self.path)

    def test_rejects_stale_trend_evidence(self):
        self.plan['trending']['evidence'][0]['observed_at'] = (datetime.now(timezone.utc) - timedelta(days=31)).isoformat()
        self.save()
        with self.assertRaisesRegex(ValueError, 'within 30 days'):
            batch.load_plan(self.path)

    def test_rejects_unrequested_trending_pillar(self):
        self.plan['trending']['topic'] = 'celebrity-news'
        self.save()
        with self.assertRaisesRegex(ValueError, 'Trending topic'):
            batch.load_plan(self.path)

    def test_rejects_different_subject_per_language(self):
        self.plan['editions'][-1]['summary']['content_id'] = 'different-subject'
        self.save()
        with self.assertRaisesRegex(ValueError, 'content_id'):
            batch.load_plan(self.path)

    def test_explainer_requires_sources_and_supported_language(self):
        data = self.plan['editions'][-1]['summary']
        data['sources'] = []
        path = self.root / 'summary.json'
        batch.write_json(path, data)
        with self.assertRaisesRegex(ValueError, 'Source'):
            video.load_summary(path)
        data['sources'] = ['https://example.org/source']
        data['language'] = 'fr'
        batch.write_json(path, data)
        with self.assertRaisesRegex(ValueError, 'language'):
            video.load_summary(path)

    def test_english_uses_edge_without_loading_vietnamese_model(self):
        with patch('code2video.tts.EdgeTTSAdapter') as edge, patch('code2video.tts.VieNeuAdapter') as vieneu:
            adapter, selection = video.narration_adapter({'language': 'en'})
            self.assertEqual(adapter, edge.return_value)
            self.assertEqual(selection['engine'], 'edge-tts')
            self.assertEqual(edge.call_args.kwargs['language'], 'en')
            vieneu.assert_not_called()
            with self.assertRaisesRegex(ValueError, 'en-'):
                video.narration_adapter({'language': 'en'}, 'vietnamese-voice')

    def test_batch_verification_rejects_script_changed_after_planning(self):
        batch.stage(self.path, self.root, 'book', 'vi')
        project = self.root / 'book/vi/tiktok/project'
        project.mkdir()
        summary = json.loads((project.parent / 'summary.json').read_text())
        summary['beats'][0]['narration'] = 'Unapproved replacement'
        batch.write_json(project / 'summary.json', summary)
        with self.assertRaisesRegex(ValueError, 'differs from selected'):
            batch.check(self.root, self.path, 'book', 'vi')


if __name__ == '__main__':
    unittest.main()
