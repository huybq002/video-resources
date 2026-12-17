import json
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from prince_scenes import scene


class PrinceScenesTests(unittest.TestCase):
    def test_entire_authored_arc_is_valid_svg_with_unique_gradient_ids(self):
        root=Path(__file__).resolve().parents[3]
        plans=json.loads((root/'books/examples/hoang-tu-be/visuals-youtube.json').read_text())['beats']
        self.assertEqual(len(plans),36)
        ids=[]
        for i,plan in enumerate(plans):
            xml=ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">'+scene(plan,f'beat{i}')+'</svg>')
            ids.extend(e.attrib['id'] for e in xml.iter() if 'id' in e.attrib)
        self.assertEqual(len(ids),len(set(ids)))

    def test_unknown_book_set_never_silently_becomes_stock_desert(self):
        with self.assertRaises(ValueError):scene({'set':'prince_missing'},'test')
