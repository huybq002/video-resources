"""Offline fixtures: no fabricated fixture metrics are used as market research."""
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import market


class MarketTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'market.json'
        now = datetime.now(timezone.utc)
        self.report = {'version': 1, 'researched_at': now.isoformat(), 'videos': [],
                       'candidates': [], 'selected': {'book': 'book-0', 'trending': 'trending-0'}}
        for channel, language in [('fixture-vi', 'vi'), ('fixture-en', 'en')]:
            for i, views in enumerate([100, 100, 100, 1000]):
                self.report['videos'].append({'channel': channel, 'language': language,
                    'title': f'Why this fixture works {i}', 'views': views,
                    'url': f'https://www.youtube.com/watch?v={channel}{i}', 'duration': 90,
                    'published_at': (now-timedelta(days=i+1)).isoformat(), 'observed_at': now.isoformat()})
        for lane, count in [('book', 2), ('trending', 3)]:
            for i in range(count):
                self.report['candidates'].append({'id': f'{lane}-{i}', 'lane': lane,
                    'title': 'Fixture candidate', 'reason': 'Offline test only',
                    'topic': 'behavioral-psychology' if i == 1 else 'phenomena-explained',
                    'queries': {'vi': ['truy vấn thử'], 'en': ['test query']},
                    'source_urls': ['https://example.org/fixture-source'],
                    'video_urls': [self.report['videos'][3]['url'], self.report['videos'][7]['url']],
                    'resource_brief': {'claims': [{'claim': 'Fixture claim', 'source_url': 'https://example.org/fixture-source'}],
                        'visual_ideas': ['Draw an original diagram'],
                        'assets': [{'id': 'diagram', 'description': 'Original diagram', 'provenance': 'original'}]}})
        self.save()

    def save(self):
        market.save(self.path, self.report)

    def test_runs_real_pinned_swipe_tool_and_prepares_selected_briefs(self):
        market.rank(self.path)
        result = json.loads((self.path.parent/'outliers.json').read_text())
        self.assertEqual(len(result['outliers']), 2)
        self.assertEqual(result['outliers'][0]['multiple'], 10.0)
        brief = json.loads((self.path.parent/'tasks/trending.json').read_text())
        self.assertEqual(brief['id'], 'trending-0')

    def test_rejects_thin_channel_sample(self):
        self.report['videos'] = self.report['videos'][:3]
        self.save()
        with self.assertRaisesRegex(ValueError, 'four videos'):
            market.validate_report(self.path)

    def test_rejects_duplicate_video_distorting_median(self):
        self.report['videos'].append(self.report['videos'][0])
        self.save()
        with self.assertRaisesRegex(ValueError, 'Duplicate video'):
            market.validate_report(self.path)

    def test_rejects_stale_research(self):
        self.report['researched_at'] = (datetime.now(timezone.utc)-timedelta(days=3)).isoformat()
        self.save()
        with self.assertRaisesRegex(ValueError, 'stale'):
            market.validate_report(self.path)

    def test_rejects_unsupported_claim(self):
        self.report['candidates'][0]['resource_brief']['claims'][0]['source_url'] = 'https://example.org/uncited'
        self.save()
        with self.assertRaisesRegex(ValueError, 'factual claim'):
            market.validate_report(self.path)

    def test_rejects_licensed_asset_without_license(self):
        asset = self.report['candidates'][0]['resource_brief']['assets'][0]
        asset.update(provenance='licensed', source_url='https://example.org/image')
        self.save()
        with self.assertRaisesRegex(ValueError, 'actual license'):
            market.validate_report(self.path)

    def test_plan_cannot_replace_selected_topic_or_changed_report(self):
        market.rank(self.path)
        plan_path = self.path.parent/'plan.json'
        plan = {'research_sha256': market.digest(self.path), 'book': {'id': 'book-0'},
                'trending': {'id': 'trending-0', 'topic': 'phenomena-explained'}}
        market.save(plan_path, plan)
        market.verify_plan(self.path, plan_path)
        plan['trending']['id'] = 'trending-1'
        market.save(plan_path, plan)
        with self.assertRaisesRegex(ValueError, 'subject must match'):
            market.verify_plan(self.path, plan_path)
        plan['trending']['id'] = 'trending-0'
        market.save(plan_path, plan)
        self.report['candidates'][0]['reason'] = 'Modified after validation'
        self.save()
        with self.assertRaisesRegex(ValueError, 'report hash'):
            market.verify_plan(self.path, plan_path)

    def test_rejects_selected_trend_with_only_old_evidence(self):
        for video in self.report['videos']:
            video['published_at'] = (datetime.now(timezone.utc)-timedelta(days=60)).isoformat()
        self.save()
        with self.assertRaisesRegex(ValueError, 'two recent'):
            market.validate_report(self.path)


if __name__ == '__main__':
    unittest.main()
