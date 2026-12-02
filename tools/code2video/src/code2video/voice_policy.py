"""Project owner voice exclusions, applied before loading a synthesis engine."""
import json
from pathlib import Path
import unicodedata


def normalized(name):
    return ''.join(c for c in unicodedata.normalize('NFD',name.casefold().replace('đ','d')) if not unicodedata.combining(c))


def require_allowed(voice):
    if not voice:return
    policy=Path(__file__).resolve().parents[4]/'tiktok/voices.json'
    data=json.loads(policy.read_text(encoding='utf-8'))
    for entry in data.get('blacklist',[]):
        if normalized(voice) in {normalized(n) for n in [entry['voice'],*entry.get('aliases',[])]}:
            raise ValueError(f'Voice {voice!r} is blacklisted by owner policy.')
