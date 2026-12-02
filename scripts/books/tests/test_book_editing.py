"""A long narration cue can cut its picture without losing audio coverage."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from compose import compose
from retention import check_project
from video import check_composition

class BookEditingTests(unittest.TestCase):
    def test_scenic_cutaways_cover_long_cues_with_original_book_dimensions(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            summary={'title':'Test','author':'Author','genre':'book-summary','retention':{'version':1},
                     'beats':[{'narration':'A complete original narration.'} for _ in range(4)]}
            (p/'summary.json').write_text(json.dumps(summary))
            timing={'durationMs':32000,'cues':[{'startMs':i*8000,'endMs':(i+1)*8000,'text':'Complete narration.'} for i in range(4)]}
            (p/'timeline.json').write_text(json.dumps(timing))
            visuals={'beats':[{'shots':[
                {'set':'prince_plane','action':f'Plane damaged in scene {i}','subject':'Pilot','role':'hook' if i==0 else 'action','weight':3},
                {'set':'prince_drawing','action':f'Draw the remembered picture {i}','subject':'Drawing','role':'b-roll','weight':5}]} for i in range(4)]}
            (p/'visuals.json').write_text(json.dumps(visuals))
            # Download transport is irrelevant to the cut/voice timing contract.
            with patch('compose.urllib.request.urlretrieve'):
                compose(p/'summary.json',p,p/'visuals.json')
            check_composition(p,32)
            report=check_project(p)
            self.assertEqual(report['shots'],8);self.assertEqual(report['longest_shot_seconds'],5)
            self.assertEqual(json.loads((p/'timeline.json').read_text()),timing)
