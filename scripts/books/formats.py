"""Native output formats shared by authoring, render verification and delivery."""
FORMATS = {
    'tiktok': {'size': (1080, 1920), 'max_seconds': 180, 'max_beats': 16},
    'youtube': {'size': (1920, 1080), 'max_seconds': 1200, 'max_beats': 96},
}


def output_format(data):
    name = data.get('video_format', 'tiktok')
    if name not in FORMATS:
        raise ValueError(f'Unknown video format: {name}')
    return FORMATS[name]
