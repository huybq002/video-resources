"""Original, beat-free ambient revision after owner rejected the Casimir piano.

Slow harmonic swells, no piano samples, melody, drums or ticking. Preserve all
encoded pictures and narration. The owner still judges musical suitability.
"""
import json, sys
from pathlib import Path
import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bermuda_piano import mix, digest

STYLE = 'ambient-science-casimir-v2'


def compose(master):
    voice, sr = sf.read(master/'voiceover.wav', dtype='float32')
    cues = json.loads((master/'timeline.json').read_text())['cues']
    music = np.zeros((len(voice), 2), np.float32)
    events, sections = [], []
    # Stable open intervals avoid the earlier arpeggio's foreground melody.
    designs = [
        (0, 3, 'quiet curiosity', [146.8324, 220.0, 293.6648], .85),
        (3, 6, 'boundary and energy', [146.8324, 220.0, 329.6276], .72),
        (6, 9, 'scaling and measurement', [146.8324, 220.0, 293.6648], .62),
        (9, 12, 'limits and resolution', [146.8324, 220.0, 293.6648], .53),
    ]
    for first, last, intent, frequencies, gain in designs:
        begin = max(0, cues[first]['startMs']/1000-2.5)
        end = min(len(voice)/sr, cues[last]['startMs']/1000+2.5 if last<len(cues)
                  else len(voice)/sr)
        a, b = round(begin*sr), round(end*sr)
        t = np.arange(b-a, dtype=np.float64)/sr
        duration = (b-a)/sr
        attack = np.sin(np.minimum(t/5., 1)*np.pi/2)**2
        release = np.sin(np.minimum((duration-t)/5., 1)*np.pi/2)**2
        envelope = attack*release*gain
        # Harmonic, softly evolving tones; no tremolo/beat-frequency stereo detune.
        for i, frequency in enumerate(frequencies):
            phase = 2*np.pi*frequency*t + i*.7
            tone = (np.sin(phase) + .12*np.sin(2*phase) + .025*np.sin(3*phase))
            tone *= envelope * [.65, .30, .16][i]
            pan = [-.16, .16, 0][i]
            music[a:b, 0] += (tone*np.sqrt((1-pan)/2)).astype(np.float32)
            music[a:b, 1] += (tone*np.sqrt((1+pan)/2)).astype(np.float32)
            events.append({'seconds': begin, 'end_s': end, 'frequency_hz': frequency,
                           'attack_s': 5, 'release_s': 5, 'kind': 'sustained-harmonic-swell'})
        sections.append({'first_beat': first, 'end_beat': last, 'start_s': begin,
                         'end_s': end, 'intent': intent, 'bpm': None})
    rms = np.sqrt(np.mean(music**2))
    music *= np.sqrt(np.mean(voice**2))*.12/max(float(rms), 1e-8)
    return music, sr, {
        'style': STYLE,
        'composition': 'Original slow harmonic ambient bed; no melody, pulse or percussion',
        'instrument_attribution': 'Original additive synthesis in casimir_ambient.py; no external recording or instrument samples.',
        'sections': sections, 'events': events,
        'owner_revision': 'Piano v1 rejected as unsuitable; replaced by subdued beat-free science ambience.',
        'musical_suitability': 'Requires owner listening; numerical checks are not listening approval.',
    }


def apply(root):
    for lang in ('vi', 'en'):
        master = root/lang/'youtube/project'
        music, sr, metadata = compose(master)
        mix(master, music, sr, metadata)
        cues = json.loads((master/'timeline.json').read_text())['cues']
        for number, (first, last) in enumerate(((0, 6), (6, 12)), 1):
            project = root/lang/f'shorts/part-{number:02d}/project'
            voice, vsr = sf.read(project/'voiceover.wav'); assert vsr == sr
            a = round(cues[first]['startMs']*sr/1000)
            b = round(cues[last-1]['endMs']*sr/1000)
            excerpt = np.zeros((len(voice), 2), np.float32)
            n = min(b-a, len(voice)); excerpt[:n] = music[a:a+n]
            mix(project, excerpt, sr, {**metadata,
                'source_score_sha256': digest(master/'score.wav'),
                'source_beat_range': [first, last],
                'music_excerpt': 'Exact master bed excerpt with local fades and silent end hold.'})


if __name__ == '__main__':
    apply(Path('outputs/casimir').resolve())
