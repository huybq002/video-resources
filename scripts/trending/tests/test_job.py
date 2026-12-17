import copy, json, pathlib, sys, unittest
from pathlib import Path
J = Path(__file__).resolve().parents[1] / 'job'
sys.path.insert(0, str(J))
import specs, plan, themes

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
        f = next(p for p in sorted((ROOT / 'specs' / 'trending').glob('*/bee.json')) if 'script' in json.loads(p.read_text(encoding='utf-8')))
        s = json.loads(f.read_text(encoding='utf-8'))
        bad = copy.deepcopy(s); bad['script']['beats'][1]['scene'] = 'nope'
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        bad = copy.deepcopy(s); del bad['idea']['evidence']
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        bad = copy.deepcopy(s); bad['language'] = 'en'
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        bad = copy.deepcopy(s); bad['script']['beats'][-1]['scene'] = 'phone_tag'
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], bad))
        g = next(x for x in (json.loads(p.read_text(encoding='utf-8')) for p in sorted((ROOT / 'specs' / 'trending').glob('*/nolledge.json'))) if 'cues' in x)
        bad = copy.deepcopy(g); bad['cues'][-1]['at'] = 46
        self.assertTrue(specs.validate('nolledge', CFG['types']['nolledge'], bad))
        bad = copy.deepcopy(g); bad['cues'][2]['at'] = 1
        self.assertTrue(specs.validate('nolledge', CFG['types']['nolledge'], bad))


class PlanTest(unittest.TestCase):
    def test_pick_skips_used_and_real_cases(self):
        c = [{'id': 'a', 'title': 'Bitcoin crash', 'views': 9e5}, {'id': 'b', 'title': 'Saving habit', 'views': 8e5}, {'id': 'c', 'title': 'Other', 'views': 7e5}]
        self.assertEqual(plan.pick(c, set())['id'], 'b')
        self.assertEqual(plan.pick(c, {'b'})['id'], 'c')
        self.assertIsNone(plan.pick(c, {'b', 'c'}))


if __name__ == '__main__':
    unittest.main()


class ThemeTest(unittest.TestCase):
    def test_classify_and_cooldown(self):
        import themes
        self.assertEqual(themes.classify('Trả góp 0% có thật là 0%?'), 'installment')
        self.assertEqual(themes.classify('Lạm phát là gì'), 'inflation')
        self.assertIsNone(themes.classify('Something unrelated'))
        b = themes.blocked('2026-12-20')
        self.assertIn('inflation', b); self.assertNotIn('inflation', themes.blocked('2027-02-01'))

    def test_pick_avoids_cooling_and_taken_themes(self):
        c = [{'id': 'a', 'title': 'Lạm phát là gì', 'views': 900000, 'outlier': 9}, {'id': 'b', 'title': 'Trả góp 0%', 'views': 90000, 'outlier': 5},
             {'id': 'c', 'title': 'Cách lập ngân sách 50/30/20', 'views': 50000, 'outlier': 2}]
        self.assertEqual(plan.pick(c, set(), {'inflation': 'x'}, set())['id'], 'b')
        self.assertEqual(plan.pick(c, set(), {'inflation': 'x', 'installment': 'x'}, set())['id'], 'c')
        self.assertIsNone(plan.pick(c, set(), {'inflation': 'x', 'installment': 'x', 'budget-habit': 'x'}, set()))


class SceneGenTest(unittest.TestCase):
    def test_example_spec_passes_dsl_checks_and_unknowns_fail(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import qa
        s = json.loads((ROOT / 'scripts/trending/scenegen/examples/coffee-vs-invest.json').read_text())
        self.assertEqual(qa.spec_problems(s), [])
        bad = copy.deepcopy(s); bad['beats'][0]['items'][0]['kind'] = 'dragon'
        self.assertTrue(qa.spec_problems(bad))
        bad = copy.deepcopy(s); bad['beats'][1]['anims'] = [{'target': 'nobody', 't': 1, 'do': 'pop'}]
        self.assertTrue(qa.spec_problems(bad))
        bad = copy.deepcopy(s); bad['beats'][2]['caption'] = 'X' * 60
        self.assertTrue(qa.spec_problems(bad))

    def test_all_new_object_kinds_draw(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import scenegen_pack as G
        for pal in G.PAL:
            G.P = G.PAL[pal]
            for k in sorted(G.KINDS):
                it = {'kind': k, 'text': 'x', 'items': ['a', 'b'], 'parts': [['a', 1, 'red'], ['b', 2, 'blue']], 'left': 'L', 'right': 'R'}
                self.assertIn('<', G.draw(it), k)

    def test_vietnamese_specs_valid(self):
        for t in ('bee', 'taichinh'):
            s = json.loads((ROOT / f'specs/trending/2026-12-12/{t}.json').read_text(encoding='utf-8'))
            self.assertEqual(specs.validate(t, CFG['types'][t], s), [], t)

    def test_each_type_has_its_own_look(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import scenegen_pack as G
        pals = {tid: c['palette'] for tid, c in CFG['types'].items()}
        self.assertEqual(len(set(pals.values())), 4)
        for tid, pal in pals.items():
            self.assertIn(pal, G.LOOKS)
            s = json.loads((ROOT / f'specs/trending/2026-12-12/{tid}.json').read_text(encoding='utf-8'))
            self.assertEqual(specs.validate(tid, CFG['types'][tid], s), [], tid)
            bad = copy.deepcopy(s); bad['scenegen']['palette'] = 'cream'
            self.assertTrue(specs.validate(tid, CFG['types'][tid], bad), tid)

    def test_mc_examples_illustrate_every_noun(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import qa
        for f in sorted((ROOT / 'scripts/trending/scenegen/examples').glob('mc-*.json')):
            self.assertEqual(qa.noun_problems(json.loads(f.read_text(encoding='utf-8'))['beats']), [], f.name)
        self.assertTrue(qa.noun_problems([{'say': 'He bought a coffee.', 'items': []}]))

    def test_sound_profiles_render_and_nolledge_bed_unchanged(self):
        import numpy as np
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import sound as SN
        ev = [(i * .7, 'pop') for i in range(12)] + [(2.0, 'whoosh'), (3.0, 'coin'), (4.1, 'coin')]
        for pr in ('nol', 'dio', 'bee', 'taichinh'):
            x = SN.mix(9, None, ev, pr)
            self.assertEqual(len(x), 9 * 44100, pr)
            self.assertTrue(np.isfinite(x).all() and float(np.abs(x).max()) > .05, pr)
        self.assertNotIn('form', SN.PROFILES['nol'])            # the approved nolledge bed is not phrased/changed
        for pr in ('dio', 'bee', 'taichinh'):
            self.assertTrue(SN.PROFILES[pr]['form'], pr)

    def test_plan_is_enforced(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import director as plan, scenegen_pack as G
        sg = json.loads((ROOT / 'specs/trending/2026-12-18/bee.json').read_text(encoding='utf-8'))['scenegen']
        self.assertEqual(plan.problems(sg, [], 'vi'), [])
        bad = copy.deepcopy(sg); del bad['plan']
        self.assertTrue(any('plan missing' in p for p in plan.problems(bad, [], 'vi')))
        bad = copy.deepcopy(sg); bad['plan']['scenes'][0]['beats'] = [0, 1]
        self.assertTrue(any('every beat' in p for p in plan.problems(bad, [], 'vi')))
        bad = copy.deepcopy(sg); bad['plan']['props'].append({'id': 'ghost', 'kind': 'car', 'purpose': 'not drawn anywhere'})
        self.assertTrue(any('never drawn' in p for p in plan.problems(bad, [], 'vi')))
        bad = copy.deepcopy(sg); bad['plan']['analysis']['twist'] = 'short'
        self.assertTrue(any('twist' in p for p in plan.problems(bad, [], 'vi')))
        clone = copy.deepcopy(sg); clone['beats'][0]['say'] = 'Khác lời nhưng cùng hình.'
        self.assertTrue(any('same composition' in p for p in plan.problems(sg, [('earlier', clone)], 'vi')))
        self.assertTrue(plan.noun_problems([{'say': 'Hôm nay An mua một chiếc xe.', 'items': []}], 'vi'))
        self.assertEqual(plan.noun_problems([{'say': 'Số liệu chỉ là ví dụ.', 'items': []}], 'vi'), [])    # "ví dụ" = example, not wallet
        self.assertIn('<rect', G.draw({'kind': 'shapes', 'shapes': [{'t': 'rect', 'x': 0, 'y': -10, 'w': 10, 'h': 10}]}))

    def test_figure_not_in_every_beat(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import qa
        s = json.loads((ROOT / 'specs/trending/2026-12-12/bee.json').read_text(encoding='utf-8'))['scenegen']
        self.assertEqual(qa.spec_problems(s), [])
        bad = copy.deepcopy(s); bad['beats'][0]['items'][0]['life'] = 'all'
        self.assertTrue(any('whole video' in p for p in qa.spec_problems(bad)))
        t = json.loads((ROOT / 'specs/trending/2026-12-12/taichinh.json').read_text(encoding='utf-8'))['scenegen']
        bad = copy.deepcopy(t); bad['beats'][0]['items'].append({'id': 'f', 'kind': 'figure', 'x': 300, 'y': 900, 'life': 'all'})
        self.assertTrue(any('whole video' in p for p in qa.spec_problems(bad)))
        n = json.loads((ROOT / 'specs/trending/2026-12-12/nolledge.json').read_text(encoding='utf-8'))['scenegen']
        self.assertEqual(qa.spec_problems(n), [])
        bad = copy.deepcopy(n)
        for b in bad['beats']:
            b['anims'] = [a for a in b.get('anims', []) if a['do'] not in ('move', 'fade')]
        self.assertTrue(any('stands in place' in p for p in qa.spec_problems(bad)))

    def test_silent_moneyinmono_needs_no_voice_and_vi_outro(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import qa, scenegen_pack as G
        s = json.loads((ROOT / 'specs/trending/2026-12-17/moneyinmono.json').read_text(encoding='utf-8'))
        sg = s['scenegen']
        self.assertTrue(sg['silent'])
        self.assertEqual(specs.validate('moneyinmono', CFG['types']['moneyinmono'], s), [])
        self.assertEqual(qa.spec_problems(sg), [])
        self.assertFalse(any(b.get('say') or b.get('caption') for b in sg['beats']))
        spans, dur = G.nominal(sg); self.assertTrue(55 <= dur <= 75)
        loud = copy.deepcopy(sg); loud['silent'] = False
        self.assertTrue(qa.spec_problems(loud))               # a voiced spec without `say` is refused
        b = json.loads((ROOT / 'specs/trending/2026-12-12/bee.json').read_text(encoding='utf-8'))
        self.assertEqual(specs.validate('bee', CFG['types']['bee'], b), [])
        b['scenegen']['beats'][-1]['say'] = 'Theo dõi Huy Ba Bit để học thêm nhiều điều hay.'
        self.assertTrue(specs.validate('bee', CFG['types']['bee'], b))

    def test_scenegen_beats_need_say_and_enough_beats(self):
        sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
        import qa, scenegen_pack as G
        s = json.loads((ROOT / 'specs/trending/2026-12-12/moneyinmono.json').read_text(encoding='utf-8'))
        self.assertEqual(specs.validate('moneyinmono', CFG['types']['moneyinmono'], s), [])
        self.assertEqual(qa.spec_problems(s['scenegen']), [])
        bad = copy.deepcopy(s['scenegen']); bad['beats'] = bad['beats'][:3]
        self.assertTrue(qa.spec_problems(bad))
        bad = copy.deepcopy(s['scenegen']); bad['beats'][0]['say'] = 'word ' * 40
        self.assertTrue(qa.spec_problems(bad))
        spans, dur = G.nominal(s['scenegen']); self.assertEqual(len(spans), len(s['scenegen']['beats'])); self.assertTrue(20 <= dur <= 90)


class ReviewTest(unittest.TestCase):
    def test_facts_gate_recomputes_numbers(self):
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scenegen'))
        import review
        ok = {'facts': [{'claim': 'a', 'expr': '6*365*10', 'value': 21900}, {'claim': 'b', 'expr': '72/4', 'value': 18}, {'claim': 'c', 'expr': '1e4*1.04**5', 'value': 12167}]}
        self.assertEqual(review.facts_problems(ok), [])
        ok['facts'][1]['value'] = 19
        self.assertEqual(len(review.facts_problems(ok)), 1)
        self.assertEqual(len(review.facts_problems({})), 1)
        ok['facts'][0]['expr'] = '__import__("os")'
        self.assertTrue(any('claim' in x or 'a:' in x for x in review.facts_problems(ok)))

    def test_publish_review_flags_missing_package_and_disclaimer(self):
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scenegen'))
        import review
        d = json.load(open(pathlib.Path(__file__).resolve().parents[3] / 'specs/trending/2026-12-23/taichinh.json'))
        rows = {r[0]: r[1] for r in review.review(d)}
        self.assertEqual(rows['S6'], 'PASS')
        self.assertEqual(rows['S5'], 'PASS')
        d['publish'] = {}
        d['scenegen']['beats'][-1]['say'] = 'Cảm ơn bạn.'
        for b in d['scenegen']['beats']:
            b['say'] = b['say'].replace('lời khuyên tài chính', '').replace('không phải', '')
        rows = {r[0]: r[1] for r in review.review(d)}
        self.assertEqual((rows['S6'], rows['S5'], rows['S3']), ('FAIL', 'FAIL', 'FAIL'))
