#!/usr/bin/env python3
"""Render the 3D coin-tower clip: build counts.txt, call the C++ renderer per frame, add the text layer with PIL,
pipe raw frames to ffmpeg. 9:16, 30 fps, silent.

  python3 render3d.py OUTDIR [--width 720] [--spp 2] [--frames N]

The numbers come from the same formulas as specs/trending/2026-12-27/moneyinmono.json `facts` ($6 a day for 10 years,
7% a year, deposits at the end of each month), so the picture can not drift away from the fact-check."""
import argparse, io, subprocess, sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FPS, INTRO, RUN, OUTRO = 30, .8, 10., 3.8
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def balance(year):
    """value after `year` (float) years of $6/day deposited monthly at 7% a year, end-of-month deposits"""
    m = int(year * 12 + 1e-9)
    b = 0.
    for _ in range(m):
        b = b * (1 + .07 / 12) + 6 * 365 / 12
    frac = year * 12 - m
    return b * (1 + frac * .07 / 12) + frac * 6 * 365 / 12 if frac > 1e-9 else b


def state(t):
    y = max(0., min(1., (t - INTRO) / RUN)) * 10
    spent = 2190 * y
    grown = balance(y)
    tilt = 0.
    tt = t - (INTRO + RUN)
    if tt > 0:
        tilt = 9 * min(1, tt / 1.2) ** 2
    return y, spent, grown, tilt


def text(d, xy, s, size, fill, anchor='mm', stroke=0, font=None):
    f = ImageFont.truetype(FONT, size)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(15, 20, 40))


def pill(d, cx, cy, s, size, fill, tc=(255, 255, 255)):
    f = ImageFont.truetype(FONT, size)
    w = d.textlength(s, font=f) + 70
    d.rounded_rectangle([cx - w / 2, cy - size * .9, cx + w / 2, cy + size * .9], radius=size * .9, fill=fill, outline=(20, 30, 70), width=5)
    d.text((cx, cy), s, font=f, fill=tc, anchor='mm')


def layer(t, W, H, total):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y, spent, grown, tilt = state(t)
    end = t - (INTRO + RUN)
    pill(d, 540, 390, f'YEAR {int(y + 1e-6)}', 62, (255, 255, 255), (28, 43, 90))
    if t < 2.6:
        a = max(0., min(1., (2.6 - t) / .5))
        l2 = Image.new('RGBA', im.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(l2)
        text(d2, (540, 480), '$6 A DAY. TWO WAYS TO USE IT.', 46, (255, 255, 255, int(255 * a)), stroke=5)
        im = Image.alpha_composite(im, l2); d = ImageDraw.Draw(im)
    pill(d, 290, 1330, 'MAX: COFFEE', 40, (229, 72, 59))
    pill(d, 790, 1330, 'ZOE: INVESTS', 40, (31, 193, 107))
    text(d, (290, 1420), f'SPENT ${spent:,.0f}', 50, (255, 190, 160), stroke=5)
    text(d, (790, 1420), f'GROWN ${grown:,.0f}', 50, (150, 255, 190), stroke=5)
    if end > .3:      # end card: three lines come in one after another, then the growth badge, so the outro never sits still
        l2 = Image.new('RGBA', im.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(l2)
        for at, yy, s, sz, c in ((.3, 485, 'SAME $6 A DAY. SAME 10 YEARS.', 44, (255, 255, 255)), (1.3, 545, 'WHAT IS YOUR $6 A DAY DOING?', 44, (255, 214, 90)), (2.1, 600, 'EXAMPLE NUMBERS. NOT FINANCIAL ADVICE.', 32, (210, 220, 245))):
            a = max(0., min(1., (end - at) / .35))
            if a > 0:
                text(d2, (540, yy + int((1 - a) * 18)), s, sz, c + (int(255 * a),), stroke=5)
        im = Image.alpha_composite(im, l2); d = ImageDraw.Draw(im)
        if end > 2.7:
            pill(d, 540, 1530, '+$9,688 FROM GROWTH', 38, (31, 193, 107))
    text(d, (540, 1850), 'EXAMPLE NUMBERS. 7% A YEAR ASSUMED. NOT FINANCIAL ADVICE.', 26, (150, 165, 205))
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('--width', type=int, default=720); ap.add_argument('--spp', type=int, default=2); ap.add_argument('--frames', type=int)
    a = ap.parse_args()
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    W = a.width; H = W * 16 // 9
    total = INTRO + RUN + OUTRO
    n = a.frames or int(total * FPS)
    exe = out / 'towers'
    subprocess.run(['c++', '-std=c++20', '-O3', '-pthread', str(HERE / 'towers.cpp'), '-o', str(exe)], check=True)
    import math
    with open(out / 'counts.txt', 'w') as f:
        for i in range(n):
            t = i / FPS
            y, spent, grown, tilt = state(t)
            orbit = 14 * math.sin(t / total * math.pi * 1.6 - .6)
            lc, rc = spent / 1000, grown / 1000
            tt = t - (INTRO + RUN)
            if tt > 0:          # the last part-coin lands, so nothing hovers while the clip rests
                k = min(1., tt / .8)
                lc, rc = lc + (math.ceil(lc) - lc) * k, rc + (math.ceil(rc) - rc) * k
            f.write(f'{lc:.4f} {rc:.4f} {tilt:.3f} {orbit:.3f}\n')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                            '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'medium', '-movflags', '+faststart', str(out / 'coins3d-9x16.mp4')], stdin=subprocess.PIPE)
    for i in range(n):
        ppm = subprocess.run([str(exe), str(i), str(W), str(H), str(a.spp)], cwd=out, capture_output=True, check=True).stdout
        fr = Image.open(io.BytesIO(ppm)).convert('RGBA').resize((1080, 1920), Image.LANCZOS)
        fr = Image.alpha_composite(fr, layer(i / FPS, W, H, total)).convert('RGB')
        enc.stdin.write(fr.tobytes())
        if i % 30 == 0:
            print('frame', i, '/', n, flush=True)
    enc.stdin.close(); enc.wait()
    print('done', out / 'coins3d-9x16.mp4')


if __name__ == '__main__':
    main()
