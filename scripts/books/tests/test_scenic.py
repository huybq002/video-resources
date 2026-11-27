import json
from pathlib import Path
import sys
import unittest
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scenic import scene, actions

ROOT = Path(__file__).resolve().parents[3]


class ScenicTests(unittest.TestCase):
    def test_authored_scenes_are_valid_svg_with_unique_ids(self):
        plan = json.loads((ROOT / 'books/examples/nha-gia-kim/visuals.json').read_text())
        drawings = ''.join(scene(beat, f'scene-{i}') for i, beat in enumerate(plan['beats']))
        tree = ElementTree.fromstring('<svg>'+drawings+'</svg>')
        ids = [node.attrib['id'] for node in tree.iter() if 'id' in node.attrib]
        self.assertEqual(len(ids), len(set(ids)))

    def test_story_and_scene_plan_have_matching_coverage(self):
        source = ROOT / 'books/examples/nha-gia-kim'
        plan = json.loads((source / 'visuals.json').read_text())['beats']
        story = json.loads((source / 'part-01.json').read_text())['beats']
        self.assertEqual(len(plan), len(story))
        for i, beat in enumerate(plan):
            self.assertTrue(beat['action'])
            self.assertTrue(actions(beat, f'#scene{i}', i * 10, 10))

    def test_all_completed_parts_have_valid_scenes_and_matching_plans(self):
        source = ROOT / 'books/examples/nha-gia-kim'
        for n in (2, 3, 4):
            story = json.loads((source / f'part-{n:02d}.json').read_text())
            plan = json.loads((source / f'visuals-{n:02d}.json').read_text())['beats']
            self.assertEqual(len(story['beats']), len(plan))
            for i, beat in enumerate(plan):
                ElementTree.fromstring('<svg>'+scene(beat, f'p{n}s{i}')+'</svg>')
                self.assertTrue(actions(beat, f'#p{n}s{i}', 0, 10))


if __name__ == '__main__':
    unittest.main()
