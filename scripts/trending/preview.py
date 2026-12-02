#!/usr/bin/env python3
"""Draw a silent visual gallery for review, NOT a prepared/narrated production video."""
import argparse
import html
import json
from pathlib import Path
from compose import draw, STYLE
from visuals import EMOTIONS


def preview(out):
    out.mkdir(parents=True,exist_ok=True)
    cast={'hero_color':'#c48147','listener_color':'#6b879b'}
    examples=[('wide','warm','curious','phone','room'),('medium','night','worried','think','room'),
              ('close-up','day','shock','open','room'),('reverse','day','resolved','point','street'),
              ('insert','night','neutral','rest','room'),('diagram','day','neutral','rest','lab'),
              ('wide','day','joy','point','lab')]
    records=[]
    for fmt,(w,h) in [('youtube',(1920,1080)),('tiktok',(1080,1920))]:
        folder=out/fmt;folder.mkdir(exist_ok=True)
        for i,(frame,light,emotion,pose,location) in enumerate(examples):
            shot={'framing':frame,'light':light,'emotion':emotion,'pose':pose,'set':location,
                  'labels':['Tín hiệu','Lựa chọn','Kết quả']}
            svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{draw(shot,w,h,cast)}</svg>'
            (folder/f'{i+1:02}.svg').write_text(svg)
            records.append({'file':f'{fmt}/{i+1:02}.svg','framing':frame,'light':light,'emotion':emotion})
        # All facial states use the exact same identity and head scale.
        from visuals import character
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080"><rect width="1920" height="1080" fill="#eadfc9"/>'
        for i,mood in enumerate(EMOTIONS):
            x=(i%4)*480;y=(i//4)*540
            svg+=f'<svg x="{x}" y="{y}" width="480" height="450" viewBox="-150 -610 300 280">'+character(0,0,1.0,cast['hero_color'],mood,'rest')+'</svg>'
            svg+=f'<text x="{x+240}" y="{y+500}" font-family="sans-serif" font-size="26" text-anchor="middle">{html.escape(mood)}</text>'
        # Isolated heads make expression comparison readable without body overlap.
        (out/'expressions.svg').write_text(svg+'</svg>')
    (out/'preview.json').write_text(json.dumps({'style_id':STYLE,'status':'Silent illustration preview only; no narration or production render','images':records},indent=2))
    (out/'README.md').write_text('# Visual review only\n\nOriginal code-drawn illustrations. No voice, final video, or audience-retention claim.\n')
    print(out)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,default=Path('outputs/trending-style-preview'));a=p.parse_args();preview(a.out)
