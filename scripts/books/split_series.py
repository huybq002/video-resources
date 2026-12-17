#!/usr/bin/env python3
"""Reuse one measured continuous narration for a reviewed, explicitly authored episode list."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import shutil
from assemble_editions import assemble


def split(source,edition,root):
    continuous=json.loads((source/'summary.json').read_text())
    timeline=json.loads((source/'timeline.json').read_text())
    series=json.loads((edition/'series.json').read_text())
    offset=0;chapters=[]
    for part in series['parts']:
        summary=json.loads((edition/part['summary']).read_text());count=len(summary['beats'])
        if [b['narration'] for b in summary['beats']] != [b['narration'] for b in continuous['beats'][offset:offset+count]]:
            raise ValueError('Episodes must match the continuous narration exactly')
        project=root/f'tiktok-{part["part"]:02d}'/'project'
        assemble([(source,i) for i in range(offset,offset+count)],summary,project)
        duration=json.loads((project/'timeline.json').read_text())['durationMs']/1000
        if not 30 <= duration <= 180:
            raise ValueError(f'Part {part["part"]}: {duration:.2f}s; revise episode boundaries before rendering')
        if (source/'voice.json').exists():shutil.copy2(source/'voice.json',project/'voice.json')
        chapters.append({'startMs':timeline['cues'][offset]['startMs'],'title':summary['series']['title']})
        part['duration_seconds']=duration;part['status']='voiced';offset+=count
    if offset!=len(continuous['beats']):raise ValueError('Series does not cover all narration beats')
    (root/'chapters.json').write_text(json.dumps(chapters,ensure_ascii=False,indent=2)+'\n')
    (edition/'series.json').write_text(json.dumps(series,ensure_ascii=False,indent=2)+'\n')
    print('All measured narration cues covered once:',offset)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,required=True);p.add_argument('--edition',type=Path,required=True);p.add_argument('--root',type=Path,required=True)
    a=p.parse_args();split(a.source,a.edition,a.root)
