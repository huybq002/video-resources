#!/usr/bin/env python3
"""Build explicitly SILENT browser-test projects for the original directing example.

This is not TTS, not speech alignment, not a production render. For real speech,
prepare the example summaries with video.py prepare and use their measured timeline.
"""
import argparse
import json
from pathlib import Path
import wave
from compose import compose


def build(out,gsap):
    examples=Path(__file__).parent/'examples/call-back'
    for lang in ('vi','en'):
        for fmt in ('youtube','tiktok'):
            root=out/lang/fmt;root.mkdir(parents=True,exist_ok=True)
            summary=json.loads((examples/f'summary-{lang}.json').read_text())
            summary['video_format']=fmt
            plan=json.loads((examples/f'plan-{lang}.json').read_text())
            timing={'durationMs':34000,'narrationEndMs':32000,'endingHoldMs':2000,
                    'cues':[{'startMs':i*8000,'endMs':(i+1)*8000,'index':i} for i in range(4)],
                    'test_fixture':'Synthetic pacing, NOT measured speech'}
            for name,value in [('summary.json',summary),('timeline.json',timing),('input-plan.json',plan)]:
                (root/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
            with wave.open(str(root/'voiceover.wav'),'wb') as f:
                f.setnchannels(1);f.setsampwidth(2);f.setframerate(8000);f.writeframes(b'\0\0'*8000*34)
            compose(root/'summary.json',root,root/'input-plan.json',gsap)
            (root/'SILENT-TEST-FIXTURE.txt').write_text('Synthetic silence and timing for visual review only. No narration, production approval or market-trend claim. Do not publish.')
    (out/'README.md').write_text('# Silent directing demonstration\n\nOriginal fictional script, vi/en, native landscape/portrait. Synthetic timing and silence; not a completed narrated production. See scripts/trending/README.md for real narration preparation.\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=Path('outputs/trending-direction-demo'))
    p.add_argument('--gsap',type=Path,required=True)
    p.add_argument('--synthetic-timing',action='store_true',required=True,help='Explicitly acknowledge this is a silent visual fixture')
    a=p.parse_args();build(a.out,a.gsap)
