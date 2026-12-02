#!/usr/bin/env python3
"""Generate real local VieNeu auditions from an authored, topic-grouped plan."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import subprocess
import zipfile

import numpy as np
import soundfile as sf

from voices import recommend


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True)


def loudness(path):
    result = run(['ffmpeg', '-hide_banner', '-i', str(path), '-af',
                  'loudnorm=I=-19:TP=-2:LRA=11:print_format=json', '-f', 'null', '-'])
    return json.loads(result.stderr[result.stderr.rfind('{'):])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    plan = json.loads(args.plan.read_text())
    args.out.mkdir(parents=True, exist_ok=True)
    # Resolve every name and enforce owner blacklist before loading the model.
    for topic in plan['topics']:
        assert topic['text'].strip() and len(topic['voices']) == 4
        for voice in topic['voices']:
            recommend({}, explicit=voice['name'])
    from code2video.tts import VieNeuAdapter
    tts = VieNeuAdapter(voice=plan['topics'][0]['voices'][0]['name'])
    records = []
    for topic in plan['topics']:
        target = args.out / topic['id']
        target.mkdir(exist_ok=True)
        (target / 'script.txt').write_text(topic['text'] + '\n')
        for i, voice in enumerate(topic['voices']):
            selection = recommend({}, explicit=voice['name'])
            stem = f"{chr(65+i)}-{voice['slug']}"
            raw = target / (stem + '-raw.wav')
            mp3 = target / (stem + '.mp3')
            print('SYNTHESIZING', topic['id'], voice['name'], flush=True)
            tts.voice = selection['voice']
            audio = tts.synthesize(topic['text'])
            assert audio.size and np.isfinite(audio).all(), 'Invalid synthesized PCM'
            assert float(np.max(np.abs(audio))) > 0.001, 'Silent synthesized PCM'
            sf.write(raw, audio, tts.sample_rate, subtype='PCM_24')
            measured = loudness(raw)
            settings = ':'.join([
                'loudnorm=I=-19:TP=-2:LRA=11',
                f"measured_I={measured['input_i']}",
                f"measured_TP={measured['input_tp']}",
                f"measured_LRA={measured['input_lra']}",
                f"measured_thresh={measured['input_thresh']}",
                f"offset={measured['target_offset']}", 'linear=true'])
            run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-af', settings,
                 '-ar', str(tts.sample_rate), '-c:a', 'libmp3lame', '-b:a', '192k', str(mp3)])
            run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(mp3), '-f', 'null', '-'])
            info = json.loads(run(['ffprobe', '-v', 'error', '-show_format', '-show_streams',
                                   '-of', 'json', str(mp3)]).stdout)
            encoded = loudness(mp3)
            duration = float(info['format']['duration'])
            assert abs(duration-len(audio)/tts.sample_rate) < .15, 'Unexpected duration change'
            assert abs(float(encoded['input_i']) + 19) < 1, 'Inconsistent audition loudness'
            assert float(encoded['input_tp']) < -.5, 'Encoded true peak too high'
            record = {'topic': topic['id'], 'label': chr(65+i), 'voice': selection['voice'],
                      'description': selection['catalog_description'],
                      'text_sha256': hashlib.sha256(topic['text'].encode()).hexdigest(),
                      'raw_wav': str(raw.relative_to(args.out)), 'raw_sha256': sha(raw),
                      'mp3': str(mp3.relative_to(args.out)), 'mp3_sha256': sha(mp3),
                      'duration_seconds': duration, 'sample_rate': tts.sample_rate,
                      'integrated_lufs': float(encoded['input_i']),
                      'true_peak_dbtp': float(encoded['input_tp']), 'full_decode': 'passed'}
            records.append(record)
            (args.out / 'progress.json').write_text(json.dumps(records, ensure_ascii=False, indent=2)+'\n')
            print('VERIFIED', topic['id'], voice['name'], round(duration, 2), 's', flush=True)

    sections = []
    for topic in plan['topics']:
        cards = []
        for record in [r for r in records if r['topic'] == topic['id']]:
            cards.append(f'''<article><h3>{record['label']}. {html.escape(record['voice'])}</h3>
<p>{html.escape(record['description'])} · {record['duration_seconds']:.1f} giây</p>
<audio controls preload="none" src="{record['mp3']}"></audio>
<p><a href="{record['mp3']}" download>Tải MP3</a></p>
<label>Đánh giá của bạn <input data-rating="{topic['id']}-{record['label']}" placeholder="Rõ chữ, cảm xúc, phù hợp chủ đề…"></label></article>''')
        sections.append(f'''<section id="{topic['id']}"><h2>{html.escape(topic['title'])}</h2>
<blockquote>{html.escape(topic['text'])}</blockquote><div class="grid">{''.join(cards)}</div></section>''')
    page = '''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Nghe thử giọng kể theo chủ đề</title><style>
body{max-width:1100px;margin:32px auto;padding:0 20px;font:17px/1.6 system-ui;background:#f4f1ea;color:#202f3a}
h1,h2,h3{line-height:1.25}section{margin:44px 0}blockquote{margin:20px 0;padding:20px;border-left:4px solid #357a80;background:white}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}article{background:white;border:1px solid #d5dcdf;border-radius:12px;padding:20px}
audio,input{width:100%;box-sizing:border-box}input{margin-top:8px;padding:12px;border:1px solid #9aaab2;border-radius:6px}a{color:#126470}nav{display:flex;gap:24px;flex-wrap:wrap}
</style><h1>Nghe thử giọng kể theo chủ đề</h1>
<p>12 mẫu giọng, không nhạc nền. Mỗi chủ đề giữ cùng lời văn và được cân âm lượng.
Hãy nghe bằng cùng thiết bị, cùng mức âm lượng để so sánh. Ghi chú tự lưu trên trình duyệt nếu được hỗ trợ.</p>
<nav><a href="#tam-ly">Tâm lý hành vi</a><a href="#khoa-hoc">Khoa học</a><a href="#bi-an">Giải mã bí ẩn</a></nav>'''+''.join(sections)+'''
<script>
document.querySelectorAll('audio').forEach(a=>a.addEventListener('play',()=>document.querySelectorAll('audio').forEach(b=>{if(a!==b)b.pause()})));
document.querySelectorAll('input[data-rating]').forEach(e=>{const k='vieneu-audition-'+e.dataset.rating;try{e.value=localStorage.getItem(k)||''}catch(_){}e.addEventListener('input',()=>{try{localStorage.setItem(k,e.value)}catch(_){}})});
</script></html>'''
    (args.out / 'index.html').write_text(page)
    manifest = {'engine': 'VieNeu local v3turbo', 'status': 'real-synthesis-and-technical-verification-complete',
                'background_music': False, 'speed_adjustment': False, 'loudness_target_lufs': -19,
                'plan_sha256': sha(args.plan), 'samples': records,
                'limits': ['Owner listening assessment pending; no acoustic suitability approval is inferred.',
                           'v3turbo style controls are ignored; delivery comes from reference voice and punctuation.']}
    (args.out / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    (args.out / 'README.txt').write_text('Giải nén rồi mở index.html để nghe 12 mẫu theo chủ đề.\n'
        'Có thể mở MP3 riêng nếu trình duyệt không phát tệp local.\n'
        'Mỗi chủ đề dùng cùng văn bản; không nhạc, không đổi tốc độ; âm lượng mục tiêu -19 LUFS.\n'
        'Mẫu được kiểm tra giải mã/mức âm, chưa được chủ dự án duyệt nghe.\n')
    archive = args.out / 'VieNeu_12_mau_theo_chu_de.zip'
    files = ['index.html', 'README.txt', 'manifest.json']
    files += [r['mp3'] for r in records]
    files += [t['id']+'/script.txt' for t in plan['topics']]
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_STORED) as z:
        for name in files:
            z.write(args.out/name, name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for name in files:
            assert hashlib.sha256(z.read(name)).hexdigest() == sha(args.out/name)
    (args.out / 'archive.json').write_text(json.dumps({'file': archive.name, 'sha256': sha(archive),
        'bytes': archive.stat().st_size, 'entries': len(files), 'crc_and_sha256': 'passed'}, indent=2)+'\n')
    print('COMPLETE', len(records), 'samples;', archive, flush=True)


if __name__ == '__main__':
    main()
