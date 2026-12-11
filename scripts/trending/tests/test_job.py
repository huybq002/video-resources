import copy, json, sys, unittest
from pathlib import Path
J = Path(__file__).resolve().parents[1] / 'job'
sys.path.insert(0, str(J))
import specs, plan

ROOT = Path(__file__).resolve().parents[3]
CFG = specs.load_config()


class SpecTest(unittest.TestCase):
    def test_committed_demo_specs_valid(self):
        for f in sorted((ROOT / 'specs' / 'trending').glob('*/*.json')):
            s = json.loads(f.read_text(encoding='utf-8'))
            self.assertEqual(specs.validate(s['type'], CFG['types'][s['type']], s), [], f.name)

    def test_four_types_two_formats_ten_minutes(self):
        self.assertEqual(sorted(CFG['types']), ['bee', 'moneyinmono', 'nolledge', 'taichinh'])
        self.assertEqual(CFG['delay_minutes'], 10)
        self.assertEqual({t['pack'] for t in CFG['types'].values()}, {'diorama', 'nolledge', 'bee', 'taichinh'})

    def test_rejects_bad_specs(self):
        f = next((ROOT / 'specs' / 'trending').glob('*/bee.json'))
        s = json.loads(f.read_text(encoding='utf-8'))
        bad = copy.deepcopy(s); bad['script']['beats'][1]['scene'] = 'nope'
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        bad = copy.deepcopy(s); del bad['idea']['evidence']
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        bad = copy.deepcopy(s); bad['language'] = 'en'
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        bad = copy.deepcopy(s); bad['script']['beats'][-1]['scene'] = 'phone_tag'
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        g = json.loads(next((ROOT / 'specs' / 'trending').glob('*/nolledge.json')).read_text(encoding='utf-8'))
        bad = copy.deepcopy(g); bad['cues'][-1]['at'] = 46
        self.assertTrue(specs.validate('nolledge', CFG['types']['nolledge'], bad))
        bad = copy.deepcopy(g); bad['cues'][2]['at'] = 1
        self.assertTrue(specs.validate('nolledge', CFG['types']['nolledge'], bad))


class PlanTest(unittest.TestCase):
    def test_pick_skips_used_and_real_cases(self):
        c = [{'id': 'a', 'title': 'Bitcoin crash'}, {'id': 'b', 'title': 'Saving habit'}, {'id': 'c', 'title': 'Other'}]
        self.assertEqual(plan.pick(c, set())['id'], 'b')
        self.assertEqual(plan.pick(c, {'b'})['id'], 'c')
        self.assertIsNone(plan.pick(c, {'b', 'c'}))


if __name__ == '__main__':
    unittest.main()
