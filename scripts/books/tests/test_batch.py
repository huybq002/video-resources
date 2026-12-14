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


    def series(self):
        edition = self.plan['editions'][-1]
        edition['edition_mode'] = 'longform-with-shorts'
        master = edition['summary']
        master['video_format'] = 'youtube'
        master['visual_style'] = 'layered-cutout-explainer-v1'
        master['beats'] = [{'narration': f'Original sentence {i}.'} for i in range(8)]
        edition['shorts'] = []
        for a, b in [(0, 4), (4, 8)]:
            summary = copy.deepcopy(master)
            summary['video_format'] = 'tiktok'
            summary['beats'] = summary['beats'][a:b]
            edition['shorts'].append({'start_beat': a, 'end_beat': b, 'summary': summary})
        self.save()
        return edition

    def test_stages_long_master_and_multiple_short_parts(self):
        self.series()
        batch.stage(self.path, self.root, 'trending', 'en')
        self.assertTrue((self.root / 'trending/en/youtube/summary.json').exists())
        self.assertEqual(len(list(self.root.glob('trending/en/shorts/*/summary.json'))), 2)
        self.assertFalse((self.root / 'trending/en/tiktok/summary.json').exists())

    def test_master_duration_follows_content_without_eight_minute_padding(self):
        edition = self.series()
        batch.stage(self.path, self.root, 'trending', 'en')
        project = self.root / 'trending/en/youtube/project'
        project.mkdir()
        batch.write_json(project / 'summary.json', edition['summary'])
        batch.write_json(project / 'voice.json', {'engine': 'edge-tts'})
        for duration in (207500, 900000):
            batch.write_json(project / 'timeline.json', {'language': 'en', 'durationMs': duration})
            with patch.object(batch, 'verify', side_effect=RuntimeError('reached picture verification')):
                with self.assertRaisesRegex(RuntimeError, 'reached picture verification'):
                    batch.check(self.root, self.path, 'trending', 'en')
        for duration in (0, 29999, float('inf'), float('nan'), True):
            batch.write_json(project / 'timeline.json', {'language': 'en', 'durationMs': duration})
            with self.assertRaisesRegex(ValueError, 'Batch narration'):
                batch.check(self.root, self.path, 'trending', 'en')

    def test_series_cannot_drop_directing_requirements(self):
        edition=self.series()
        edition['summary'].pop('visual_style')
        self.save()
        with self.assertRaisesRegex(ValueError,'visual_style'):
            batch.load_plan(self.path)
        edition['summary']['visual_style']='layered-cutout-explainer-v1'
        edition['shorts'][0]['summary'].pop('visual_style')
        self.save()
        with self.assertRaisesRegex(ValueError,'visual_style'):
            batch.load_plan(self.path)

    def test_series_rejects_gap_and_rewritten_narration(self):
        edition = self.series()
        edition['shorts'][1]['start_beat'] = 5
        self.save()
        with self.assertRaisesRegex(ValueError, 'contiguous'):
            batch.load_plan(self.path)
        edition['shorts'][1]['start_beat'] = 4
        edition['shorts'][1]['summary']['beats'][0]['narration'] = 'Rewritten excerpt'
        self.save()
        with self.assertRaisesRegex(ValueError, 'exact master excerpt'):
            batch.load_plan(self.path)

    def test_split_reuses_measured_pcm_and_detects_changed_audio(self):
        import numpy as np
        import soundfile as sf
        edition = self.series()
        batch.stage(self.path, self.root, 'trending', 'en')
        master = self.root / 'trending/en/youtube/project'
        master.mkdir()
        batch.write_json(master / 'summary.json', edition['summary'])
        batch.write_json(master / 'voice.json', {'engine': 'edge-tts', 'language': 'en'})
        sr = 1000
        audio = (np.sin(np.arange(64000) * .3) * 12000).astype('int16')
        sf.write(master / 'voiceover.wav', audio, sr, subtype='PCM_16')
        cues = [{'index': i+1, 'text': b['narration'], 'startMs': i*8000,
                 'endMs': (i+1)*8000, 'words': []} for i,b in enumerate(edition['summary']['beats'])]
        batch.write_json(master / 'timeline.json', {'language': 'en', 'durationMs': 64000, 'cues': cues})
        batch.split_narration(self.path, self.root, 'trending', 'en')
        project = self.root / 'trending/en/shorts/part-01/project'
        self.assertEqual(json.loads((project/'timeline.json').read_text())['language'], 'en')
        batch.check_excerpt(master, project, edition['shorts'][0])
        modified, rate = sf.read(project / 'voiceover.wav', dtype='int16')
        modified[100] += 1
        sf.write(project / 'voiceover.wav', modified, rate, subtype='PCM_16')
        with self.assertRaisesRegex(ValueError, 'exact PCM'):
            batch.check_excerpt(master, project, edition['shorts'][0])


if __name__ == '__main__':
    unittest.main()
