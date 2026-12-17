"""Compiler and geometry gates for the ink chart helpers; not editorial approval."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import charts
from whiteboard import WhiteboardStage, CORAL, BLUE, GREEN
from scene_graph import materialize
from motion import compile_motion, validate


def kitchen_sink(fmt):
    s = WhiteboardStage(fmt, 'Every chart helper')
    L = charts.layout(s)
    bar_info = charts.bars(s, 'b', L['x'], L['y'], L['w'] * .5, L['h'] * .7,
                           [('a', 8, CORAL, '+8'), ('b', 3, BLUE, '+3'), ('c', -2, GREEN, '-2')], .02, .4, 'Uneven changes.')
    charts.line_chart(s, 'l', L['x'] + L['w'] * .55, L['y'], L['w'] * .45, L['h'] * .7,
                      [{'label': 'p', 'points': [(0, 100), (10, 134)], 'color': CORAL},
                       {'label': 'w', 'points': [(0, 100), (10, 122)], 'color': BLUE}],
                      .2, .7, 'Prices outrun wages.', 0, 10, 90, 140, x_ticks=[(0, 'now'), (10, '10y')], x_label='years')
    charts.coins(s, 'c', L['x'], L['y'] + L['h'] * .8, 10, .5, .7, 'Ten coins.', groups=2)
    charts.goods(s, 'g', 'loaf', L['x'] + L['w'] * .4, L['y'] + L['h'] * .8, 10, .5, .8, 'Ten loaves.', ghost=2, size=40)
    charts.goods(s, 'm', 'carton', L['x'], L['y'] + L['h'] * .95, 3, .5, .8, 'Three cartons.', size=40)
    charts.goods(s, 'ap', 'apple', L['x'] + L['w'] * .3, L['y'] + L['h'] * .95, 3, .5, .8, 'Three apples.', size=40)
    charts.price_tag(s, 't', L['x'] + L['w'] * .9, L['y'] + L['h'] * .95, '103 coins', .6, .8, 'Price tag.')
    charts.arrow(s, 'a', L['x'] + L['w'] * .5, L['y'] + L['h'] * .5, L['x'] + L['w'] * .7, L['y'] + L['h'] * .3, .6, .8, 'Arrow.')
    charts.balance(s, 's', s.w * .2, s.h * .85 - 130, 260, .5, .9, 'Tips.', tilt_to=7, left_text='x', right_text='y')
    charts.note(s, 'n', s.w * .5, s.h * .9, 'A note', .8, .95, 'Note.')
    return s, bar_info


class ChartHelperTests(unittest.TestCase):
    def test_every_helper_compiles_in_both_ratios_within_the_tween_budget(self):
        for fmt in ('youtube', 'tiktok'):
            with self.subTest(fmt=fmt), tempfile.TemporaryDirectory() as tmp:
                s, _ = kitchen_sink(fmt)
                self.assertLessEqual(charts.tween_budget(s), charts.MAX_TWEENS)
                validate(s.motions)
                graph = s.write(tmp, 'x', 'Empty page', 'Charts drawn', 'Synthetic sentence.')
                svg, _ = materialize(graph, tmp, s.w, s.h, 's0')
                compile_motion(s.motions, 's0', 0, 6, [svg])
                for target in ('b-bar0', 'l-s0', 'c-0', 'g-ghost', 's-beam', 'a'):
                    self.assertIn(f'class="{target}"', svg)

    def test_bars_grow_from_the_zero_line_and_negative_labels_clear_the_category_names(self):
        s, info = kitchen_sink('youtube')
        zero = info['zero_y']
        up, mid, down = info['bars']
        self.assertLess(up['top'], mid['top'])
        self.assertLess(mid['top'], zero)
        self.assertAlmostEqual(up['bottom'], zero, places=2)
        self.assertAlmostEqual(down['top'], zero, places=2)
        self.assertGreater(down['bottom'], zero)
        # The '-2' label hangs 38px under its bar; category names must start below it, not on top of it.
        self.assertGreaterEqual(info['category_y'], down['bottom'] + 38 + 40)
        grow = [m for m in s.motions if m['target'] == '.b-bar2'][0]
        self.assertEqual(grow['pivot'][1], round(zero, 2))
        self.assertEqual((grow['from']['scaleY'], grow['to']['scaleY']), (0, 1))

    def test_layout_stays_clear_of_the_heading_and_bottom_caption(self):
        for fmt, caption_bottom in (('youtube', 70), ('tiktok', 220)):
            s = WhiteboardStage(fmt, 'Layout')
            box = charts.layout(s)
            self.assertGreater(box['y'], s.h * .25)
            self.assertLess(box['y'] + box['h'] + 70, s.h - caption_bottom - 100)

    def test_picture_fills_the_frame_but_not_the_caption(self):
        for fmt, min_fill_w in (('youtube', .8), ('tiktok', .88)):
            s = WhiteboardStage(fmt, 'Fill')
            box, real = charts.layout(s), charts.real_box(s)
            self.assertGreaterEqual(real['w'], s.w * min_fill_w)
            self.assertAlmostEqual(box['w'] * box['k'], real['w'])
            charts.fit(s)
            self.assertIn(f'scale({box["k"]})', s.action)
            self.assertLess(real['y'] + real['h'], s.h * (.76 if fmt == 'youtube' else .72) + 1)

    def test_ambient_motion_continues_after_reveal_within_budget(self):
        s = WhiteboardStage('tiktok', 'Alive')
        charts.coins(s, 'c', 100, 400, 10, .05, .3, 'Coins appear.')
        charts.arrow(s, 'a', 100, 800, 400, 800, .3, .5, 'Arrow.')
        before = len(s.motions)
        charts.ambient(s, 8.0)
        idle = s.motions[before:]
        self.assertGreater(len(idle), 4)
        self.assertLessEqual(len(s.motions), charts.MAX_TWEENS)
        self.assertGreaterEqual(min(m['start'] for m in idle), .3)
        self.assertGreater(max(m['end'] for m in idle), .9)
        with self.assertRaises(ValueError):
            charts.ambient(s, 0)

    def test_ghost_goods_are_a_separate_faint_group(self):
        s = WhiteboardStage('youtube', 'Ghosts')
        charts.goods(s, 'g', 'loaf', 100, 400, 10, .1, .6, 'Money now buys fewer loaves.', ghost=3)
        self.assertEqual(s.action.count('class="g"'), 1)
        self.assertEqual(s.action.count('class="g-ghost"'), 1)
        self.assertEqual(s.action.count('stroke-dasharray="9 9"'), 3)

    def test_bad_input_fails_loudly(self):
        s = WhiteboardStage('youtube', 'Errors')
        x, y, w, h = 100, 300, 800, 400
        bad = [
            lambda: charts.bars(s, 'e1', x, y, w, h, [], .1, .5, 'r'),
            lambda: charts.bars(s, 'e2', x, y, w, h, [('a', i, CORAL) for i in range(9)], .1, .5, 'r'),
            lambda: charts.bars(s, 'e3', x, y, w, h, [('a', float('nan'), CORAL)], .1, .5, 'r'),
            lambda: charts.bars(s, 'e4', x, y, w, h, [('a', 5, CORAL)], .1, .5, 'r', vmin=5, vmax=5),
            lambda: charts.line_chart(s, 'e5', x, y, w, h, [{'points': [(0, 1), (5, 99)]}], .1, .5, 'r', 0, 5, 0, 10),
            lambda: charts.line_chart(s, 'e6', x, y, w, h, [{'points': [(0, 1)]}], .1, .5, 'r', 0, 5, 0, 10),
            lambda: charts.arrow(s, 'e7', 0, 0, 5, 5, .1, .5, 'r'),
            lambda: charts.goods(s, 'e8', 'car', x, y, 3, .1, .5, 'r'),
            lambda: charts.goods(s, 'e9', 'loaf', x, y, 3, .1, .5, 'r', ghost=3),
            lambda: charts.coins(s, 'e10', x, y, 0, .1, .5, 'r'),
            lambda: charts.balance(s, 'e11', x, y, 200, .1, .5, 'r', tilt_to=30),
            lambda: charts.coins(s, 'e12', x, y, 3, .6, .5, 'r'),
        ]
        for i, call in enumerate(bad):
            with self.subTest(case=i):
                with self.assertRaises(ValueError):
                    call()

    def test_names_must_be_unique_and_the_budget_is_enforced(self):
        s = WhiteboardStage('youtube', 'Names')
        charts.coins(s, 'same', 100, 300, 3, .1, .5, 'First.')
        with self.assertRaises(ValueError):
            charts.coins(s, 'same', 100, 500, 3, .1, .5, 'Second.')
        for i in range(41):
            s.move(f'x{i}', {'opacity': 0}, {'opacity': 1}, .1, .5, why='Padding.')
        with self.assertRaisesRegex(ValueError, 'tweens'):
            charts.tween_budget(s)


if __name__ == '__main__':
    unittest.main()
