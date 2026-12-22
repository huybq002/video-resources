import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shorts_zones as z


class Zones(unittest.TestCase):
    def test_clear(self):
        self.assertEqual(z.check({'face': (200, 400, 500, 600)}), [])

    def test_each_zone(self):
        self.assertEqual(z.check({'t': (100, 50, 200, 100)}), [('t', 'top-bar')])
        self.assertEqual(z.check({'r': (950, 1000, 100, 100)}), [('r', 'right-icons')])
        self.assertEqual(z.check({'b': (100, 1650, 800, 80)}), [('b', 'bottom-info')])

    def test_touching_edge_is_not_overlap(self):
        self.assertEqual(z.check({'e': (0, 130, 1080, 400)}), [])

    def test_bad_rect(self):
        with self.assertRaises(ValueError):
            z.check({'x': (0, 0, 0, 10)})


if __name__ == '__main__':
    unittest.main()
