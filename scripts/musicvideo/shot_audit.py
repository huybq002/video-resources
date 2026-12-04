"""Compare actual pictures, excluding lyric/title bands; IDs cannot hide repeats.

Source preflight and encoded audit use the same comparison. This only finds very
similar pictures, not semantic repetition. Editorial review remains mandatory.
"""
import hashlib,json
from pathlib import Path
import numpy as np
from PIL import Image

def fingerprint(image):
    image=image.convert('RGB');w,h=image.size
    # Fixed exclusion, same for all editions: title top and narration bottom.
    return np.asarray(image.crop((0,h*.16,w,h*.77)).resize((96,64)),dtype=np.float32)/255

def compare(a,b):
    delta=np.abs(a-b)
    return {'mae':float(delta.mean()),'changed_fraction':float((delta.max(axis=2)>.08).mean())}

def audit(shots, images):
    if not shots or len(shots)!=len(images):raise ValueError('one image per nonempty shot list required')
    arrays=[fingerprint(im) for im in images];findings=[]
    for i,shot in enumerate(shots):
        if shot['end']<=shot['start']:raise ValueError('invalid shot interval')
        if i and abs(shots[i-1]['end']-shot['start'])>1e-6:raise ValueError('shot gap or overlap')
        for j in range(i):
            d=compare(arrays[j],arrays[i])
            if d['mae']<.018 and d['changed_fraction']<.18:
                findings.append({'earlier':j,'later':i,'start':shot['start'],'end':shot['end'],**d})
    return {'version':1,'scope':'picture-only near duplicates; not semantic/artistic approval','thresholds':{'mae_below':.018,'changed_fraction_below':.18},'shots':len(shots),'findings':findings,'passed':not findings}

def write_receipt(path, result, *, sources, videos=()):
    def record(p):
        p=Path(p)
        with p.open('rb') as f:d=hashlib.file_digest(f,'sha256').hexdigest()
        return {'file':str(p),'sha256':d}
    result={**result,'sources':[record(p) for p in sources],'videos':[record(p) for p in videos]}
    Path(path).write_text(json.dumps(result,indent=2)+'\n')
    return result
