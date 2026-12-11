#!/usr/bin/env python3
"""QA gate for a generated scene script. Builds both formats, opens them in headless Chromium, seeks the timeline and checks what a viewer would see.

    python3 scripts/trending/scenegen/qa.py --spec SPEC.json --gsap gsap.min.js --out DIR
Prints a JSON report {ok, problems[], sheet}; exit 1 when a problem is found. The problems are written for the author (Claude) to fix and re-run:
  - spec checks: object kinds/anims known, every id exists, beats strictly increasing and inside the duration, an event at least every 1.2 s
  - picture checks (per format, every 0.5 s): text outside the canvas, text over text, items outside the stage
  - contact sheet: one frame per beat (sheet.png) for the human review flag in the manifest
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import scenegen_pack as G

CHECK = r"""
(async()=>{
const {chromium}=require('playwright');
const [url,w,h,dur]=process.argv.slice(2);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto(url);await p.waitForTimeout(300);
const out=[];
for(let t=0.2;t<+dur;t+=0.5){
 const r=await p.evaluate((t)=>{window.__timelines.trending.time(t,false);
  const vis=[...document.querySelectorAll('text')].filter(e=>{let n=e,o=1;while(n&&n.tagName!=='svg'){o*=parseFloat(getComputedStyle(n).opacity||1);n=n.parentNode}return o>.6&&e.textContent.trim()});
  const items=[...document.querySelectorAll('g[data-n]')].filter(e=>parseFloat(getComputedStyle(e).opacity)>.6).map(e=>{const r=e.getBoundingClientRect();return {n:e.dataset.n,x0:r.left,y0:r.top,x1:r.right,y1:r.bottom}});
  return {txt:vis.map(e=>{const r=e.getBoundingClientRect();return {t:e.textContent.trim().slice(0,28),x0:r.left,y0:r.top,x1:r.right,y1:r.bottom}}),items}},t);
 out.push({t,r});}
console.log(JSON.stringify(out));await b.close();})().catch(e=>{console.error(e);process.exit(1)});
"""


def spec_problems(spec):
    bad, beats = [], spec.get('beats') or []
    dur = float(spec.get('duration', 0))
    if not 20 <= dur <= 75:
        bad.append(f'duration {dur} must be 20-75 s')
    last, ids = -1, set()
    for i, b in enumerate(beats):
        if not (b['at'] > last and b['at'] < dur - 1):
            bad.append(f'beat {i}: at={b["at"]} must increase and stay inside the duration'); break
        last = b['at']
        if not b.get('caption'):
            bad.append(f'beat {i}: caption missing')
        if len(b.get('caption', '')) > 46:
            bad.append(f'beat {i}: caption longer than 46 characters')
        for it in b.get('items', []):
            if it.get('kind') not in G.KINDS:
                bad.append(f'beat {i}: unknown kind {it.get("kind")!r}')
            if not (0 <= it.get('x', -1) <= 1080 and 0 <= it.get('y', -1) <= 1080):
                bad.append(f'beat {i}: item {it.get("id") or it.get("kind")} x,y must be inside the 1080x1080 stage')
            if it.get('id'):
                ids.add(it['id'])
            for a in it.get('anim', []):
                if a.get('do') not in G.DOS:
                    bad.append(f'beat {i}: unknown anim {a.get("do")!r}')
        for a in b.get('anims', []):
            if a.get('do') not in G.DOS or a.get('target') not in ids:
                bad.append(f'beat {i}: anim {a.get("do")!r} on unknown target {a.get("target")!r}')
    return bad


def run(spec, gsap, out):
    out.mkdir(parents=True, exist_ok=True)
    problems = spec_problems(spec)
    if problems:
        return {'ok': False, 'problems': problems}
    (out / 'qa-worker.cjs').write_text(CHECK)
    for fmt in ('portrait', 'landscape'):
        try:
            G.build(out / fmt, gsap, fmt, None, spec)
        except Exception as e:
            return {'ok': False, 'problems': [f'{fmt}: build failed: {e}']}
        ev = json.loads((out / fmt / 'events.json').read_text())
        gaps = [(a, b - a) for a, b in zip([0] + ev, ev + [spec['duration']]) if b - a > 1.2]
        if gaps:
            problems.append('no new event for too long (add an item or anim at least every 1.2 s): ' + ', '.join(f'{g:.1f} s after t={a:.1f}' for a, g in gaps[:6]))
            break
        W, H = (1080, 1920) if fmt == 'portrait' else (1920, 1080)
        r = subprocess.run(['node', str(out / 'qa-worker.cjs'), f"file://{out / fmt / 'index.html'}", str(W), str(H), str(spec['duration'])],
                           capture_output=True, text=True, cwd=str(HERE))
        if r.returncode:
            return {'ok': False, 'problems': [f'{fmt}: browser check failed: {r.stderr[-300:]}']}
        seen = set()
        for frame in json.loads(r.stdout):
            tx = frame['r']['txt']
            its = frame['r']['items']
            for i, a in enumerate(its):
                for c in its[i + 1:]:
                    ox, oy = min(a['x1'], c['x1']) - max(a['x0'], c['x0']), min(a['y1'], c['y1']) - max(a['y0'], c['y0'])
                    if ox > 0 and oy > 0:
                        small = min((a['x1'] - a['x0']) * (a['y1'] - a['y0']), (c['x1'] - c['x0']) * (c['y1'] - c['y0']))
                        key = ('ov',) + tuple(sorted((a['n'], c['n'])))
                        if ox * oy > .35 * small and key not in seen:
                            seen.add(key); problems.append(f'{fmt} t={frame["t"]:.1f}: objects "{a["n"]}" and "{c["n"]}" overlap; move one or end its life')
            for a in tx:
                if a['x0'] < -2 or a['y0'] < -2 or a['x1'] > W + 2 or a['y1'] > H + 2:
                    key = ('out', a['t'])
                    if key not in seen:
                        seen.add(key); problems.append(f'{fmt} t={frame["t"]:.1f}: text "{a["t"]}" runs outside the canvas (x {a["x0"]:.0f}..{a["x1"]:.0f}, y {a["y0"]:.0f}..{a["y1"]:.0f} of {W}x{H})')
            for i, a in enumerate(tx):
                for c in tx[i + 1:]:
                    ox, oy = min(a['x1'], c['x1']) - max(a['x0'], c['x0']), min(a['y1'], c['y1']) - max(a['y0'], c['y0'])
                    if ox > 8 and oy > 8:
                        key = tuple(sorted((a['t'], c['t'])))
                        if key not in seen:
                            seen.add(key); problems.append(f'{fmt} t={frame["t"]:.1f}: text "{a["t"]}" overlaps "{c["t"]}"')
    return {'ok': not problems, 'problems': problems[:12]}


def sheet(spec, gsap, out):
    """one frame per beat (portrait + landscape) as sheet.png, for the human review flag"""
    shots = []
    for fmt in ('portrait', 'landscape'):
        site = out / fmt
        W, H = (1080, 1920) if fmt == 'portrait' else (1920, 1080)
        ends = [b['at'] for b in spec['beats'][1:]] + [spec['duration']]
        for i, b in enumerate(spec['beats']):
            t = b['at'] + min(2.4, (ends[i] - b['at']) * .8)
            png = out / f'{fmt}-{i}.png'
            code = (f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});"
                    f"await p.goto('file://{site}/index.html');await p.waitForTimeout(300);await p.evaluate(()=>{{window.__timelines.trending.time({t:.2f},false)}});"
                    f"await p.screenshot({{path:'{png}'}});await b.close()}})()")
            subprocess.run(['node', '-e', code], check=True, cwd=str(HERE))
            shots.append((fmt, png))
    for fmt in ('portrait', 'landscape'):
        files = [str(p) for f, p in shots if f == fmt]
        cols = min(len(files), 5 if fmt == 'portrait' else 3)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *sum([['-i', f] for f in files], []), '-filter_complex',
                        ''.join(f'[{i}:v]scale={216 if fmt == "portrait" else 480}:-1[s{i}];' for i in range(len(files)))
                        + ''.join(f'[s{i}]' for i in range(len(files))) + f'xstack=inputs={len(files)}:layout=' + '|'.join(
                            f'{(i % cols) * (216 if fmt == "portrait" else 480)}_{(i // cols) * (384 if fmt == "portrait" else 270)}' for i in range(len(files))),
                        '-frames:v', '1', str(out / f'sheet-{fmt}.png')], check=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--spec', type=Path, required=True); ap.add_argument('--gsap', type=Path, required=True); ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--sheet', action='store_true')
    a = ap.parse_args()
    spec = json.loads(a.spec.read_text(encoding='utf-8'))
    rep = run(spec, a.gsap, a.out)
    if rep['ok'] and a.sheet:
        sheet(spec, a.gsap, a.out)
        rep['sheet'] = [str(a.out / 'sheet-portrait.png'), str(a.out / 'sheet-landscape.png')]
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    sys.exit(0 if rep['ok'] else 1)
