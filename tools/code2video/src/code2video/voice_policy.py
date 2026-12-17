"""Project owner voice exclusions, applied before loading a synthesis engine."""
import json
from pathlib import Path
import unicodedata


def normalized(name):
    return ''.join(c for c in unicodedata.normalize('NFD',name.casefold().replace('đ','d')) if not unicodedata.combining(c))


def require_allowed(voice):
    policy=Path(__file__).resolve().parents[4]/'tiktok/voices.json'
    data=json.loads(policy.read_text(encoding='utf-8'))
    if not voice:
        if data.get('allowed_voices'):
            raise ValueError('Choose a voice from the owner allowlist before local synthesis.')
        return
    for entry in data.get('blacklist',[]):
        if normalized(voice) in {normalized(n) for n in [entry['voice'],*entry.get('aliases',[])]}:
            raise ValueError(f'Voice {voice!r} is blacklisted by owner policy.')
    allowed={normalized(n) for n in data.get('allowed_voices',[])}
    aliases={normalized(k):normalized(v) for k,v in data.get('allowed_aliases',{}).items()}
    canonical=aliases.get(normalized(voice),normalized(voice))
    if allowed and canonical not in allowed:
        raise ValueError(f'Voice {voice!r} is outside the owner allowlist.')
