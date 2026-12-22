"""Export and check playback alternatives from approved narration, without another render."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from formats import output_format


def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audio_payload(path):
    return run(['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:a:0',
                '-c:a', 'copy', '-f', 'hash', '-hash', 'sha256', '-']).strip()


def inspect(path, duration, video_codec=None, audio_codec=None, dimensions=(1080, 1920)):
    info = json.loads(run(['ffprobe', '-v', 'error', '-show_streams',
                           '-show_format', '-of', 'json', str(path)]))
    streams = info['streams']
    audio = [s for s in streams if s['codec_type'] == 'audio']
    if len(audio) != 1 or (audio_codec and audio[0]['codec_name'] != audio_codec):
        raise ValueError(f'{path}: unexpected or missing audio')
    if video_codec:
        video = next(s for s in streams if s['codec_type'] == 'video')
        if (video['codec_name'], video['width'], video['height']) != (video_codec, *dimensions):
            raise ValueError(f'{path}: expected native {dimensions} {video_codec}')
    if abs(float(info['format']['duration']) - duration) > .25:
        raise ValueError(f'{path}: incomplete duration')
    # Decode the whole audio stream, not just its metadata.
    decoded = subprocess.run(['ffmpeg', '-v', 'info', '-xerror', '-i', str(path),
                              '-vn', '-af', 'volumedetect', '-f', 'null', '-'],
                             capture_output=True, text=True, check=True)
    mean = re.search(r'mean_volume:\s*(-?[\d.]+|-inf) dB', decoded.stderr)
    if not mean or float(mean[1]) < -60:
        raise ValueError(f'{path}: silent audio')
    return {'sha256': digest(path), 'duration': float(info['format']['duration']),
            'audio_codec': audio[0]['codec_name'], 'mean_volume_db': float(mean[1])}


def delivery(project, check_only=False):
    report_path = project / 'delivery.json'
    if check_only:
        previous = json.loads(report_path.read_text())
    else:
        report_path.unlink(missing_ok=True)
    duration = json.loads((project / 'timeline.json').read_text())['durationMs'] / 1000
    summary_path = project / 'summary.json'
    fmt = output_format(json.loads(summary_path.read_text()) if summary_path.exists() else {})
    if not 30 <= duration <= fmt['max_seconds']:
        raise ValueError(f'Expected 30–{fmt["max_seconds"]} seconds of narration')
    voice = project / 'voiceover.wav'
    mixed = project / 'mix.wav'
    soundtrack = mixed if mixed.exists() else voice
    mp3 = project / ('soundtrack.mp3' if mixed.exists() else 'voiceover.mp3')
    video = project / 'output.mp4'
    source = {'voice_sha256': digest(voice), 'video_sha256': digest(video)}
    if mixed.exists():
        source['mix_sha256'] = digest(mixed)
    if check_only and previous['source'] != source:
        raise ValueError('Delivery is stale: narration or picture changed; export again')
    if not check_only:
        run(['ffmpeg', '-y', '-v', 'error', '-i', str(voice), '-c:a', 'libmp3lame',
             '-b:a', '192k', str(project / 'voiceover.mp3')])
        if mixed.exists():
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(mixed), '-c:a', 'libmp3lame',
                 '-b:a', '192k', str(mp3)])
        run(['ffmpeg', '-y', '-v', 'error', '-i', str(video), '-i', str(mp3),
             '-map', '0:v:0', '-map', '1:a:0', '-c', 'copy', '-disposition:a:0', 'default',
             '-movflags', '+faststart', str(project / 'output-mp3.mp4')])
        run(['ffmpeg', '-y', '-v', 'error', '-i', str(video), '-i', str(soundtrack),
             '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'libvpx-vp9', '-deadline', 'realtime',
             '-cpu-used', '8', '-row-mt', '1', '-threads', '4', '-crf', '34', '-b:v', '0',
             '-c:a', 'libopus', '-b:a', '128k', str(project / 'output-opus.webm')])
    files = {}
    for name, vc, ac in [('output.mp4', 'h264', None), ('voiceover.mp3', None, 'mp3'),
                         ('output-mp3.mp4', 'h264', 'mp3'), ('output-opus.webm', 'vp9', 'opus')]:
        files[name] = inspect(project / name, duration, vc, ac, fmt['size'])
        if check_only and files[name]['sha256'] != previous['files'][name]['sha256']:
            raise ValueError(f'{name}: delivery file changed; export again')
    if mixed.exists():
        files[mp3.name] = inspect(mp3, duration, audio_codec='mp3')
        if check_only and files[mp3.name]['sha256'] != previous['files'][mp3.name]['sha256']:
            raise ValueError('Mixed MP3 changed; export again')
    if audio_payload(mp3) != audio_payload(project / 'output-mp3.mp4'):
        raise ValueError('MP4 does not preserve the exported MP3 soundtrack')
    report = {'source': source, 'files': files, 'mp3_payload_identical': True,
              'note': 'Decoded audio checked; playback compatibility still depends on the player.'}
    if not check_only:
        report_path.write_text(json.dumps(report, indent=2))
    print('Delivery checked: original MP4, MP3, MP4/MP3 and WebM/Opus')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--check', action='store_true', help='Check existing exports without encoding')
    args = parser.parse_args()
    delivery(args.project, args.check)
