"""Render the authored preview to MP4: seek the paused GSAP timeline frame by frame in headless Chromium,
pipe the frames to ffmpeg in parallel segments, then join them and mux narration.wav.

    python3 scripts/trending/examples/inflation/render.py --site outputs/inflation-vi/tiktok --audio outputs/inflation-vi/voice/narration.wav --out outputs/inflation-vi/inflation-vi.mp4

Needs Playwright (node) and ffmpeg. Seek with timeline.time(t, false); timeline.seek() crashes headless Chromium.
"""
import argparse
import json
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WORKER = r"""
const {chromium}=require('playwright');const {spawn}=require('child_process');
const [site,out,from,to,fps,w,h]=process.argv.slice(2);
(async()=>{
const b=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});
const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file://'+site+'/index.html');await p.waitForTimeout(600);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
for(let f=+from;f<+to;f++){
 await p.evaluate(t=>{const tl=window.__timelines.trending;tl.pause();tl.time(t,false)},f/+fps);
 const buf=await p.screenshot({type:'jpeg',quality:94});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--site', type=Path, required=True, help='folder with index.html and proof.json from author.py')
    ap.add_argument('--audio', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--seconds', type=float, help='render only the first N seconds (check)')
    args = ap.parse_args()
    site = args.site.resolve()
    proof = json.loads((site / 'proof.json').read_text(encoding='utf-8'))
    total = round((args.seconds or proof['duration']) * args.fps)
    tmp = Path(tempfile.mkdtemp(prefix='inflation-render-'))
    (tmp / 'worker.cjs').write_text(WORKER)
    step = -(-total // args.workers)
    ranges = [(i * step, min(total, (i + 1) * step)) for i in range(args.workers) if i * step < total]

    def run(item):
        n, (a, b) = item
        seg = tmp / f'seg{n}.mp4'
        subprocess.run(['node', str(tmp / 'worker.cjs'), str(site), str(seg), str(a), str(b), str(args.fps), str(proof['width']), str(proof['height'])], check=True)
        return seg
    with ThreadPoolExecutor(len(ranges)) as pool:
        segs = list(pool.map(run, enumerate(ranges)))
    (tmp / 'list.txt').write_text(''.join(f"file '{s}'\n" for s in segs))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(tmp / 'list.txt'), '-i', str(args.audio),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(args.out)], check=True)
    print(json.dumps({'out': str(args.out), 'frames': total, 'fps': args.fps}))


if __name__ == '__main__':
    main()
