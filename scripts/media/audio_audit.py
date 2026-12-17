"""Objective audio audit of a finished edition: loudness, voice/music balance, spectral balance, stereo width, and
how much happens in the sound at each scene change (SFX/music events within +-0.6 s of a transition).
Measures only; it does not claim the sound is good. Usage: audio_audit.py PROJECT_DIR [out.json]"""
import sys,json,subprocess,re
from pathlib import Path
import numpy as np,soundfile as sf
def lufs(path):
    r=subprocess.run(['ffmpeg','-nostats','-i',str(path),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    g=lambda k:float(re.findall(k+r':\s+(-?[\d.]+)',r)[-1])
    return {'integrated_lufs':g('I'),'lra':g('LRA'),'true_peak_dbtp':float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])}
def bands(x,sr):
    m=x.mean(1) if x.ndim>1 else x;S=np.abs(np.fft.rfft(m*np.hanning(len(m))))**2;f=np.fft.rfftfreq(len(m),1/sr)
    edges=[(20,120,'sub/bass'),(120,500,'low-mid'),(500,2000,'mid'),(2000,6000,'presence'),(6000,16000,'air')];tot=S.sum()+1e-12
    return {n:round(float(10*np.log10(S[(f>=a)&(f<b)].sum()/tot+1e-12)),1) for a,b,n in edges}
def activity(x,sr,t,w=.6):
    """RMS in a window around t relative to the 3 s before it, in dB: >0 means the sound 'reacts' at the cut"""
    m=x.mean(1) if x.ndim>1 else x
    r=lambda a,b:np.sqrt(np.mean(m[int(max(a,0)*sr):int(max(b,a+.01)*sr)]**2)+1e-12)
    return round(float(20*np.log10(r(t-w,t+w)/r(t-3.6,t-.6))),1)
def main(p,out=None):
    p=Path(p);v,sr=sf.read(p/'voiceover.wav',dtype='float32');res={'project':str(p)}
    res['final_mix']=lufs(p/'output.mp4')
    sc=p/'score.wav'
    if sc.exists():
        s,_=sf.read(sc,dtype='float32');res['score_bands_db_rel']=bands(s,sr)
        sx=p/'sfx.wav'
        if sx.exists():
            fx,_=sf.read(sx,dtype='float32');n=min(len(fx),len(s));bed=s[:n]+fx[:n]
        else:bed=s
        L,R=s[:,0],s[:,1];res['score_stereo_correlation']=round(float(np.corrcoef(L,R)[0,1]),3)
        res['score_crest_db']=round(float(20*np.log10(np.max(np.abs(s))/np.sqrt(np.mean(s**2)))),1)
        props=p/'remotion-props.json'
        if props.exists():
            pr=json.loads(props.read_text());bs=pr['beats'][1:];res['bed_reaction_at_cuts_db']=[activity(bed,sr,b['startMs']/1000) for b in bs]
    mx=p/'mix.json'
    if mx.exists():j=json.loads(mx.read_text());res['music_below_voice_db']=round(j.get('music_below_voice_db',0),1);res['sfx_events']=len(j.get('sfx',[]))
    if out:Path(out).write_text(json.dumps(res,ensure_ascii=False,indent=2));
    print(json.dumps(res,ensure_ascii=False,indent=2))
if __name__=='__main__':main(*sys.argv[1:3])
