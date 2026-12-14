#!/usr/bin/env python3
"""Content-aware voice recommendations limited to the selected VieNeu engine's real catalogue."""
import argparse
import importlib.util
import json
from pathlib import Path
import unicodedata
import urllib.request

ROOT=Path(__file__).resolve().parents[2]
DOCS='https://docs.vieneu.io/llms.txt'
CLOUD_URL='https://api.vieneu.io/api/v1/voices?engine=v4'


def normalise(value):
    return ''.join(c for c in unicodedata.normalize('NFD',value.casefold().replace('đ','d')) if not unicodedata.combining(c))


def local_catalog():
    spec=importlib.util.find_spec('vieneu')
    if spec is None:raise RuntimeError('VieNeu is not installed')
    p=Path(spec.origin).parent/'assets/voices_v3_turbo.json'
    data=json.loads(p.read_text(encoding='utf-8'))
    return [{'id':name,'name':name,'engine':'v3turbo',
             **{key:value.get(key,'') for key in ('description','gender','region','style')},
             'aliases':value.get('aliases',[])} for name,value in data['presets'].items()]


def cloud_catalog():
    # Read-only public catalogue; this does not enable or bill cloud synthesis.
    with urllib.request.urlopen(CLOUD_URL,timeout=30) as response:data=json.load(response)
    voices=data['voices']
    if not isinstance(voices,list) or any(v.get('engine')!='v4' or not isinstance(v.get('id'),str) for v in voices):
        raise ValueError('Unexpected VieNeu Cloud v4 catalogue')
    return voices


def resolve(requested,catalog):
    exact=[v for v in catalog if requested==v['id'] or requested in v.get('aliases',[])]
    matches=exact or [v for v in catalog if normalise(requested) in [normalise(n) for n in [v['id'],*v.get('aliases',[])]]]
    if len(matches)==1:return matches[0]
    raise ValueError(f'Voice {requested!r} is not uniquely available in VieNeu v3turbo. Cloud v4 IDs are a separate catalogue; no voice was substituted.')


def recommend(data,explicit=None,catalog=None):
    catalog=local_catalog() if catalog is None else catalog
    if any(v.get('engine','v3turbo')!='v3turbo' for v in catalog):
        raise ValueError('Local synthesis requires a v3turbo catalogue; Cloud v4 IDs cannot be used here')
    policy=json.loads((ROOT/'tiktok/voices.json').read_text(encoding='utf-8'))
    blocked={normalise(n) for item in policy.get('blacklist',[]) for n in [item['voice'],*item.get('aliases',[])]}
    permitted={normalise(n) for n in policy.get('allowed_voices',[])}
    def blacklisted(v):
        return any(normalise(n) in blocked for n in [v['id'],*v.get('aliases',[])])
    def allowed(v):
        return not blacklisted(v) and (not permitted or normalise(v['id']) in permitted)
    requested=explicit or data.get('voice')
    if requested:
        chosen=resolve(requested,catalog)
        if blacklisted(chosen):raise ValueError(f'Voice {chosen["id"]!r} is blacklisted by owner policy; choose another voice.')
        if not allowed(chosen):raise ValueError(f'Voice {chosen["id"]!r} is outside the owner allowlist; choose an approved voice.')
        return {'engine':'VieNeu','mode':'v3turbo','voice':chosen['id'],
                'selection':'explicit-cli' if explicit else 'explicit-summary','requested_voice':requested,
                'reason':'Owner/authored voice choice takes priority over content matching.',
                'catalog_description':chosen.get('description',''),'docs':DOCS}
    profile=data.get('voice_profile');matched=[]
    if profile and profile not in policy['profiles']:raise ValueError(f'Unknown voice_profile: {profile}')
    if profile:reason='Authored voice_profile.'
    elif data.get('genre')=='book-summary':
        profile='narrative';reason='Owner book narration preference: Đức Trí or Ngọc Linh.'
    elif data.get('genre')=='storytelling' and data.get('category')=='situational-comedy':
        profile='comic';reason='Original situational-comedy script with escalation and a twist.'
    else:
        text=normalise(' '.join([data.get('title',''),*[b['narration'] for b in data.get('beats',[])]]))
        scores={}
        for key,value in policy['profiles'].items():
            terms=[term for term in value.get('keywords',[]) if normalise(term) in text]
            scores[key]=len(terms)
        best=max(scores,key=scores.get)
        if scores[best]>0:
            profile=best;matched=[term for term in policy['profiles'][best]['keywords'] if normalise(term) in text]
            reason='Script themes matched an editorial voice profile; tone is an inference from the text.'
        elif data.get('genre')=='storytelling':
            profile='narrative';reason='Owner story narration preference: Đức Trí or Ngọc Linh.'
        elif data.get('genre')=='explainer':
            profile='explanatory';reason='Explanatory narration without stronger topic cues.'
        else:profile='neutral';reason='No strong tone cues; select within the owner-approved voice pool.'
    preferences=data.get('voice_preferences',{})
    candidates=[v for v in catalog if allowed(v)]
    for key in ('gender','region'):
        wanted=preferences.get(key)
        if wanted:
            candidates=[v for v in candidates if normalise(v.get(key,''))==normalise(wanted)]
    if not candidates:raise ValueError('No installed voice satisfies the requested gender/region preferences')
    spec=policy['profiles'][profile];rank={name:len(spec['candidates'])-i for i,name in enumerate(spec['candidates'])}
    def suitability(v):
        # Candidate ordering is an editorial recommendation; styles/descriptions come from the SDK.
        return (rank.get(v['id'],0)*10 + (3 if v.get('style') in spec.get('styles',[]) else 0))
    chosen=max(candidates,key=suitability)
    return {'engine':'VieNeu','mode':'v3turbo','voice':chosen['id'],'selection':'content-profile',
            'profile':profile,'reason':reason,'matched_keywords':matched,
            'catalog_description':chosen.get('description',''),
            'basis':'SDK catalogue metadata plus editorial ranking; not an acoustic tone measurement.',
            'docs':DOCS}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    c=sub.add_parser('catalog');c.add_argument('--backend',choices=['local','cloud'],default='local')
    s=sub.add_parser('select');s.add_argument('--summary',type=Path,required=True);s.add_argument('--voice')
    a=p.parse_args()
    if a.command=='catalog':result=cloud_catalog() if a.backend=='cloud' else local_catalog()
    else:result=recommend(json.loads(a.summary.read_text(encoding='utf-8')),a.voice)
    print(json.dumps(result,ensure_ascii=False,indent=2))
