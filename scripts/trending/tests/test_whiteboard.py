"""Compiler regression gates for paper scenes; not editorial approval."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from whiteboard import WhiteboardStage,caption_css
from scene_graph import materialize
from motion import compile_motion,validate
from direction import verify_project
from test_compose import fixture
import compose


class PaperInkTests(unittest.TestCase):
    def test_ink_requires_real_unfilled_normalized_paths_in_every_phase(self):
        with tempfile.TemporaryDirectory() as tmp:
            s=WhiteboardStage('youtube','Original test')
            s.stroke('line','M100 100L400 200',.1,.4,'Show the causal connection.')
            graph=s.write(tmp,'test','Unconnected','Connected','Synthetic test sentence.')
            svg,_=materialize(graph,tmp,1920,1080,'s0')
            compile_motion(s.motions,'s0',0,5,[svg])
            for broken in (svg.replace('pathLength="1000"','pathLength="10"'),
                           svg.replace('fill="none"','fill="#252423"'),
                           svg.replace('class="line"','class="missing"')):
                with self.assertRaises(ValueError):compile_motion(s.motions,'s0',0,5,[svg,broken])
            for offset in (-1,1001,float('nan')):
                bad=copy.deepcopy(s.motions);bad[0]['from']['strokeDashoffset']=offset
                with self.assertRaises(ValueError):validate(bad)

    def test_paper_scene_composes_native_with_real_receipt_and_unchanged_audio(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);gsap=root/'gsap.js';gsap.write_text('// Synthetic unit test only')
            for fmt in ('youtube','tiktok'):
                project=root/fmt;project.mkdir();summary,timing,plan=fixture()
                summary['video_format']=fmt;plan['captions']={'theme':'paper-ink'}
                plan['direction']['sets']['room']['kind']='custom'
                for i,beat in enumerate(plan['editions'][fmt]):
                    s=WhiteboardStage(fmt,'Synthetic paper scene')
                    s.person('reader',s.w*.4,s.h*.7,hair='bob')
                    s.stroke('arrow','M100 200L400 200',.3,.6,'Show this fictional next action.')
                    graph=s.write(project,f'paper-{i}','Before','After',summary['beats'][i]['narration'])
                    for shot in beat:shot.update(scene_graph=graph,motion=s.motions,framing='insert')
                for name,value in [('summary.json',summary),('timeline.json',timing),('plan.json',plan)]:
                    (project/name).write_text(json.dumps(value))
                audio=b'Synthetic test bytes, not production audio';(project/'voiceover.wav').write_bytes(audio)
                compose.compose(project/'summary.json',project,project/'plan.json',gsap)
                verify_project(project)
                self.assertEqual((project/'voiceover.wav').read_bytes(),audio)
                doc=(project/'index.html').read_text()
                self.assertIn('color:#252423;background:none',doc)
                self.assertIn('data-caption-placement="bottom"',doc)
                # Existing source-integrity gate also binds the new ink artwork.
                asset=project/graph['layers'][1]['svg_asset'];asset.write_text(asset.read_text().replace('#ce5146','#abcdef'))
                with self.assertRaisesRegex(ValueError,'changed'):verify_project(project)

    def test_rejects_unsupported_caption_theme_and_ambiguous_target(self):
        with self.assertRaises(ValueError):caption_css('bright-night')
        s=WhiteboardStage('youtube','Fixture');s.stroke('unique','M0 0L1 1',0,.5,'A test line.')
        with self.assertRaises(ValueError):s.stroke('unique','M0 0L1 1',.5,1,'A duplicate target.')
        with self.assertRaises(ValueError):s.person('reader',100,500,pose='walk')


if __name__=='__main__':unittest.main()
