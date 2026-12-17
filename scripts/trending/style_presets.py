"""Authored look presets distilled from three reference styles (research 2026-12-17).

Source: doorlessai/explainer-video @ 87e202f (MIT), styles vox-halftone,
kurzgesagt-cosmos, fern-3d-crime-room. Only palettes, type rules and shot grammar
are taken; no pixels, code or channel assets are reused and the upstream Three.js
runtime is NOT a dependency. Presets are starting points for an authored plan, not
automatic styling or artistic approval. See
tiktok/references/vox-kurzgesagt-fern-study-2026-12-17.md for fit and limits.
"""
import re

HEX = re.compile(r'^#[0-9a-fA-F]{6}$')

PRESETS = {
    'editorial-map': {
        'inspired_by': 'Vox (vox-halftone)',
        'fits': ['geography', 'urban', 'economics', 'infrastructure', 'phenomena'],
        'palette': {'water': '#183953', 'paper': '#E9DBBE', 'sea_ink': '#8FB4B4', 'plum': '#231425',
                    'highlight': '#FFDB26', 'ink': '#131313', 'white': '#FFFDF7'},
        'protected': ['#FFDB26'],
        'type': {'place': 'Georgia italic', 'annotation': 'bold Helvetica Neue/Arial',
                 'tag': 'rounded black chip for place names only'},
        'grammar': [
            'Scale-hop: one idea followed across 4-5 scales (region, city, block, object, global).',
            'Solid yellow only on the current point of attention; keyword strip leads the word by a few frames.',
            'Thin leader lines from label to locator; arcs for influence must say they imply no volume.',
            'Real imagery first: terrain/satellite/NASA/Wikimedia with credits; schematic parts labelled.',
        ],
        'mode': 'physical-or-diagram',
    },
    'flat-vector-cosmos': {
        'inspired_by': 'Kurzgesagt (kurzgesagt-cosmos)',
        'fits': ['space-science', 'optics', 'biology', 'abstract mechanism with a character'],
        'palette': {'sky': '#78EBF9', 'water': '#56FFE8', 'foam': '#F2FFFA', 'hull': '#12547A',
                    'lab': '#153E32', 'screen': '#3D1662', 'magenta': '#ED278F', 'coral': '#FF5770',
                    'gold': '#FFD349', 'indigo': '#364085', 'lavender': '#C692C6', 'peach': '#FFBC84'},
        'protected': [],
        'type': {'label': '800-weight geometric sans, two short labels per film, lifted in and cleared before the cut'},
        'grammar': [
            'Every light object touches a dark neighbour; rounded Bezier forms, angular facets only on crystals.',
            'Soft radial light only for real emitters (sun, screen, crystal); no uniform black outline.',
            'Each frame filled edge to edge; hold the wide view through the last frame.',
            'Qualitative diagrams (band order legible at phone size) are labelled as exaggerated.',
        ],
        'mode': 'diagram',
        'caution': 'Physical day/night/light continuity (color_direction.context) still applies to outdoor scenes. '
                   'Do not copy the channel characters; invent original cast.',
    },
    'reconstruction-plan': {
        'inspired_by': 'Fern (fern-3d-crime-room)',
        'fits': ['reconstruction of a timed route', 'fictional mystery', 'engineering walk-through'],
        'palette': {'night': '#0A1420', 'steel': '#90A4AF', 'cyan': '#72E6FF', 'amber': '#FFAA42',
                    'crimson': '#FF3752', 'paper': '#F4F4EC'},
        'protected': ['#FF3752'],
        'type': {'clock': 'scene time h:m:s:frames', 'ruler': 'metric ruler tied to the moving subject'},
        'grammar': [
            'Three timestamps compared (first step, event, final state) with measured distance.',
            'Cool steel base; amber for the desk/evidence, cyan for camera sweep, crimson only for the event.',
            'Close on a top-down plan that restates the route with the same camera projection.',
            'Portrait: stack title above the room, keep the ruler on its own row below captions.',
        ],
        'mode': 'physical',
        'caution': 'Project policy: fiction only, invented names, no real people/cases (data/platform-policy.md). '
                   'Real-case true crime is out of scope.',
    },
}


def get(name):
    if name not in PRESETS:
        raise KeyError('Unknown preset %s; choose from %s' % (name, ', '.join(PRESETS)))
    return PRESETS[name]


def suggest(topic_kind):
    """Presets whose `fits` mention topic_kind (case-insensitive substring). Advice only."""
    key = topic_kind.strip().lower()
    return [n for n, p in PRESETS.items() if any(key in f.lower() or f.lower() in key for f in p['fits'])]


def validate():
    for name, p in PRESETS.items():
        for c in list(p['palette'].values()) + p['protected']:
            if not HEX.fullmatch(c):
                raise ValueError('%s: bad hex %s' % (name, c))
        if not set(p['protected']) <= set(p['palette'].values()):
            raise ValueError('%s: protected color not in palette' % name)
        for key in ('inspired_by', 'fits', 'grammar', 'mode'):
            if not p.get(key):
                raise ValueError('%s: missing %s' % (name, key))
    return True


def color_direction_roles(name, reason, time, light_source, sky_colors=()):
    """Skeleton color_direction plan (version 1) carrying this preset's protected colors.

    Role maps stay empty on purpose: the author supplies exact per-layer correspondences.
    """
    p = get(name)
    mode = 'diagram' if p['mode'] == 'diagram' else 'physical'
    return {'version': 1, 'name': name, 'reason': reason,
            'continuity': 'Preset %s palette tokens; author per-layer maps.' % name,
            'context': {'mode': mode, 'time': time, 'light_source': light_source, 'sky_colors': list(sky_colors)},
            'protected': list(p['protected']), 'roles': {}}


if __name__ == '__main__':
    validate()
    print('ok', ', '.join(PRESETS))
