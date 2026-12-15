#!/usr/bin/env python3
"""Step 3: make the videos. 4 types x 2 formats (9:16 and 16:9) from specs/trending/DATE/<type>.json.

    python3 scripts/trending/job/render.py --date DATE --out outputs/trending/DATE [--wait] [--types a,b] [--seconds N] [--fps 30]

--wait sleeps until `delay_minutes` (data/trending-types.json) after the last task update (data/trending/last_update.json).
Per type: voice (content rule picks the voice) -> pack build -> render 9:16 -> gate -> 16:9 -> manifest.json.
16:9: nolledge is built natively wide; the other packs are portrait scenes, so their 16:9 is the portrait video centred on a
blurred copy of itself (flagged `landscape: pillarbox` in the manifest until native wide layouts exist).
"""
import argparse, datetime as dt, json, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT / 'scripts' / 'trending'))
import specs as S

PY = sys.executable
GSAP = None


def sh(*cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode:
        raise RuntimeError(f'{Path(str(cmd[1])).name if len(cmd) > 1 else cmd[0]} failed:\n{r.stdout[-800:]}\n{r.stderr[-1500:]}')
    return r.stdout


def wait_for_delay(cfg):
    f = ROOT / 'data' / 'trending' / 'last_update.json'
    if not f.exists():
        return 0
    last = dt.datetime.fromisoformat(json.loads(f.read_text())['at'])
    due = last + dt.timedelta(minutes=cfg['delay_minutes'])
    secs = (due - dt.datetime.now(dt.timezone.utc)).total_seconds()
    if secs > 0:
        print(f'waiting {secs / 60:.1f} min (task queue last updated {last:%H:%M}Z, delay {cfg["delay_minutes"]} min)', flush=True)
        time.sleep(secs)
    return max(secs, 0)


def video(site, audio, out, args):
    cmd = [PY, ROOT / 'scripts/trending/examples/inflation/render.py', '--site', site, '--audio', audio, '--out', out, '--fps', args.fps]
    if args.seconds:
        cmd += ['--seconds', args.seconds]
    sh(*cmd)


def pillarbox(src, dst):
    """1920x1080: the portrait video centred at full height over a blurred, enlarged copy of itself"""
    sh('ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex',
       '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:4,eq=brightness=-.08[b];[0:v]scale=-2:1080[f];[b][f]overlay=(W-w)/2:0[v]',
       '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', dst)


def gate(mp4):
    r = subprocess.run([PY, ROOT / 'scripts/refs/gate.py', str(mp4)], capture_output=True, text=True)
    return {'pass': r.returncode == 0, 'report': r.stdout.strip().splitlines()[-6:]}


def enabled_formats():
    """data/trending-types.json `formats`: which aspect ratios the job makes (16:9 is switched off for now)"""
    return S.load_config().get('formats', ['9x16', '16x9'])


def build_scenegen(tid, tcfg, spec, work, args, res, voice_dir):
    """idea-specific generated scenes (scenegen DSL): both formats native, flagged for a human look"""
    import voice_en
    sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'scenegen'))
    import qa, scenegen_pack as G
    sg = spec['scenegen']
    rep = qa.run(sg, GSAP, work / 'qa')
    if not rep['ok']:
        raise ValueError('scene QA: ' + '; '.join(rep['problems']))
    narr = None
    if sg.get('silent'):                  # moneyinmono: no voice at all; beats last their own `d` seconds, a music bed + a sound for every event carry the video
        spans, dur = G.nominal(sg)
        res['voice'] = None; res['silent'] = True
    else:
        texts = [b['say'] for b in sg['beats']]
        text = ' '.join(texts)
        if tcfg['language'] == 'en':
            voice, profile, _ = voice_en.pick_voice(text); speak = None
        else:
            sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'bee'))
            import voice as vv
            voice = vv.pick_auto({'title': spec['idea']['title'], 'beats': [{'narration': text}]}, tcfg['pack']); profile = 'vi'; speak = voice_en.tts_vi
        sig, spans, dur = voice_en.sequence(texts, voice, speak)      # narration first; the picture follows it
        voice_en.write(voice_dir / 'narration.wav', sig)
        voiced = sum(e - s for s, e in spans) / dur
        res['voice'] = {'name': voice, 'profile': profile, 'voiced_fraction': round(voiced, 2), 'duration': dur}
        narr = voice_dir / 'narration.wav'
    res['engine'] = 'scenegen'; res['needs_review'] = True
    timing = (spans, dur)
    on = enabled_formats()
    fmts = [(k, f) for k, f in (('9x16', 'portrait'), ('16x9', 'landscape')) if k in sg.get('formats', ['9x16', '16x9']) and k in on]
    for k, fmt in fmts:
        site = work / f'site-{k}'
        G.build(site, GSAP, fmt, narr, sg, timing)
        mp4 = work.parent.parent / f'{tid}-{k}.mp4'
        video(site, site / 'sfx.wav', mp4, args)
        res['videos'][k] = {'file': mp4.name, 'gate': gate(mp4), 'layout': 'native'}
    qa.sheet(sg, GSAP, work / 'qa', timing)
    for k, fmt in fmts:
        shutil.copyfile(work / 'qa' / f'sheet-{fmt}.png', work.parent.parent / f'{tid}-{k}-sheet.png')
    return res


def build_type(tid, tcfg, spec, work, args):
    pack = tcfg['pack']
    work.mkdir(parents=True, exist_ok=True)
    res = {'type': tid, 'pack': pack, 'idea': spec['idea']['title'], 'videos': {}}
    voice_dir = work / 'voice'
    voice_dir.mkdir(exist_ok=True)
    if spec.get('engine') == 'scenegen':
        return build_scenegen(tid, tcfg, spec, work, args, res, voice_dir)
    if pack in S.TIMELINE:
        import voice_en
        cues = {'duration': S.TIMELINE[pack], 'cues': spec['cues']}
        text = ' '.join(c['text'] for c in spec['cues'])
        if tcfg['language'] == 'en':
            voice, profile, _ = voice_en.pick_voice(text)
            speak = None
        else:
            sys.path.insert(0, str(ROOT / 'scripts' / 'trending' / 'bee'))
            import voice as vv
            voice = vv.pick_auto({'title': spec['idea']['title'], 'beats': [{'narration': text}]}, pack); profile = 'vi'
            speak = voice_en.tts_vi
        sig, lines = voice_en.render(spec['cues'], S.TIMELINE[pack], voice, speak)
        voice_en.write(voice_dir / 'narration.wav', sig)
        res['voice'] = {'name': voice, 'profile': profile, 'overflow': [l['text'] for l in lines if not l['fits']]}
        (work / 'params.json').write_text(json.dumps(spec['params'], ensure_ascii=False))
        formats = {k: v for k, v in {'9x16': 'portrait', '16x9': 'landscape'}.items() if k in enabled_formats()} if pack == 'nolledge' else {'9x16': 'portrait'}
        sites = {}
        for k, fmt in formats.items():
            site = work / f'site-{k}'
            if pack == 'nolledge':
                sh(PY, ROOT / 'scripts/trending/nolledge/nolledge_pack.py', '--out', site, '--gsap', GSAP, '--format', fmt, '--theme', 'light',
                   '--voice-wav', voice_dir / 'narration.wav', '--spec', work / 'params.json')
            else:
                sh(PY, ROOT / 'scripts/trending/diorama/diorama_pack.py', '--out', site, '--gsap', GSAP, '--voice-wav', voice_dir / 'narration.wav', '--spec', work / 'params.json')
            sites[k] = site
    else:
        (work / 'script.json').write_text(json.dumps(spec['script'], ensure_ascii=False))
        sh(PY, ROOT / 'scripts/trending/bee/voice.py', '--script', work / 'script.json', '--pack', pack, '--out', voice_dir)
        t = json.loads((voice_dir / 'timing.json').read_text())
        res['voice'] = {'name': t.get('voice')}
        site = work / 'site-9x16'
        mod = ROOT / 'scripts/trending' / pack / f'{pack}_pack.py'
        sh(PY, mod, '--script', work / 'script.json', '--timing', voice_dir / 'timing.json', '--voice-wav', voice_dir / 'narration.wav', '--out', site, '--gsap', GSAP)
        sites = {'9x16': site}
    out_dir = work.parent.parent
    for k, site in sites.items():
        audio = site / ('sfx.wav' if (site / 'sfx.wav').exists() else 'mix.wav')
        mp4 = out_dir / f'{tid}-{k}.mp4'
        video(site, audio, mp4, args)
        res['videos'][k] = {'file': mp4.name, 'gate': gate(mp4), 'layout': 'native'}
    if '16x9' not in res['videos'] and '16x9' in enabled_formats():
        mp4 = out_dir / f'{tid}-16x9.mp4'
        pillarbox(out_dir / f'{tid}-9x16.mp4', mp4)
        res['videos']['16x9'] = {'file': mp4.name, 'gate': None, 'layout': 'pillarbox'}
    return res


def fetch_gsap(out):
    dst = out / 'gsap.min.js'
    if not dst.exists():
        out.mkdir(parents=True, exist_ok=True)
        tmp = out / 'npm-gsap'
        tmp.mkdir(exist_ok=True)
        subprocess.run(['npm', 'pack', 'gsap@3', '--silent'], cwd=tmp, check=True, capture_output=True)
        tgz = next(tmp.glob('gsap-*.tgz'))
        subprocess.run(['tar', '-xzf', tgz, '-C', tmp, 'package/dist/gsap.min.js'], check=True)
        shutil.copyfile(tmp / 'package' / 'dist' / 'gsap.min.js', dst)
        shutil.rmtree(tmp)
    return dst


def main():
    global GSAP
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--date', required=True); ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--wait', action='store_true'); ap.add_argument('--types'); ap.add_argument('--seconds', type=float); ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--gsap', type=Path, help='gsap.min.js (default: fetched once from the npm registry)')
    args = ap.parse_args()
    GSAP = args.gsap or fetch_gsap(args.out)
    cfg = S.load_config()
    if args.wait:
        wait_for_delay(cfg)
    args.out.mkdir(parents=True, exist_ok=True)
    wanted = args.types.split(',') if args.types else list(cfg['types'])
    manifest = {'date': args.date, 'started': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'types': {}}
    for tid in wanted:
        f = ROOT / 'specs' / 'trending' / args.date / f'{tid}.json'
        try:
            spec = json.loads(f.read_text(encoding='utf-8'))
            bad = S.validate(tid, cfg['types'][tid], spec, args.date, cfg)
            if bad:
                raise ValueError('invalid spec: ' + '; '.join(bad))
            manifest['types'][tid] = build_type(tid, cfg['types'][tid], spec, args.out / 'work' / tid, args)
            print(f'{tid}: ok', flush=True)
        except Exception as e:   # one type failing must not stop the other three
            manifest['types'][tid] = {'error': str(e)[:2000]}
            print(f'{tid}: FAILED {str(e)[:300]}', file=sys.stderr, flush=True)
    (args.out / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    ok = sum(1 for v in manifest['types'].values() if 'error' not in v)
    print(f'{ok}/{len(wanted)} types rendered; manifest: {args.out / "manifest.json"}')
    sys.exit(0 if ok == len(wanted) else 1)


if __name__ == '__main__':
    main()
