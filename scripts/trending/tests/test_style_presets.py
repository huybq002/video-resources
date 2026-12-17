import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import style_presets as sp
import color_direction as cd


class StylePresets(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(sp.validate())

    def test_suggest(self):
        self.assertIn('editorial-map', sp.suggest('urban'))
        self.assertIn('flat-vector-cosmos', sp.suggest('space-science'))
        self.assertEqual(sp.suggest('cooking'), [])

    def test_unknown(self):
        with self.assertRaises(KeyError):
            sp.get('nope')

    def test_color_direction_skeleton_validates(self):
        plan = sp.color_direction_roles('editorial-map', 'map plate', 'day', 'overcast daylight', ['#cfd8dc'])
        self.assertTrue(cd.validate(plan))
        night = sp.color_direction_roles('reconstruction-plan', 'vault', 'night', 'single lamp', ['#0A1420'])
        self.assertTrue(cd.validate(night))


if __name__ == '__main__':
    unittest.main()
