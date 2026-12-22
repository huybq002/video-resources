"""Sound-design engine for the Remotion explainers: original synthesized score + transition/scene SFX + a mastered mix.

Why it exists (see outputs/olbers/analysis): the first scores were a sub-bass drone ~17 dB under the voice, almost mono,
with nothing above 2 kHz and no sound at scene changes. This module adds
  * a tempo-locked score (pad, bass, plucked arpeggio with echo, soft pulse and hats) whose layers follow a per-beat intensity curve,
  * synthesized SFX (whoosh, riser, impact, tick, chime, shimmer, reverse swell) fired on every transition and on named scene events,
  * a stereo room reverb on music and SFX, voice-keyed ducking (music ducks more than SFX), and EBU R128 loudness mastering to -16 LUFS.
Everything is additive synthesis / filtered noise made here; no samples, no external service. It measures but never claims the
sound is good: a person must still listen.
"""
import json,math,subprocess,shutil,sys
from pathlib import Path
import numpy as np,soundfile as sf
from scipy import signal
SR=48000
NOTE={'Db':1,'Eb':3,'Gb':6,'Ab':8,'Bb':10,'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def hz(name):  # 'A3' -> 220.0
    n=name[:-1];o=int(name[-1]);return 440.0*2**((NOTE[n]+12*(o+1)-69)/12)
def _rng(seed):return np.random.default_rng(seed)
def fade(x,a=.005,b=.02):
    n=len(x);i=int(a*SR);o=int(b*SR);e=np.ones(n,np.float32);i=min(i,n//2);o=min(o,n//2)
    if i:e[:i]=np.linspace(0,1,i)
    if o:e[-o:]=np.linspace(1,0,o)
    return x*e
def pan(mono,p):
    a=(p+1)*math.pi/4;return np.stack([mono*math.cos(a),mono*math.sin(a)],1).astype(np.float32)
def bp_sweep(x,f0,f1,q=1.2,curve=1.0):
    """noise through a band-pass whose centre moves f0->f1 (exponential, shaped by curve)"""
    n=len(x);out=np.zeros(n,np.float32);zi=np.zeros(2);blk=256
    for a in range(0,n,blk):
        u=(a/n)**curve;fc=f0*(f1/f0)**u;w=2*math.pi*min(fc,SR*.45)/SR;al=math.sin(w)/(2*q);b0=al;b1=0;b2=-al;a0=1+al;a1=-2*math.cos(w);a2=1-al
        b=np.array([b0,b1,b2])/a0;aa=np.array([1,a1/a0,a2/a0]);y,zi=signal.lfilter(b,aa,x[a:a+blk],zi=zi);out[a:a+blk]=y
    return out
def reverb(x,rt60=1.8,wet=.25,predelay=.012,seed=3,hp=250,lp=7000):
    """stereo room: exponentially decaying decorrelated noise impulse response"""
    r=_rng(seed);n=int(rt60*SR);t=np.arange(n)/SR;irs=[]
    for c in range(2):
        ir=r.standard_normal(n)*np.exp(-6.9*t/rt60);ir[:int(predelay*SR)+c*37]=0
        ir=signal.sosfilt(signal.butter(2,[hp,lp],'band',fs=SR,output='sos'),ir);irs.append(ir/np.sqrt(np.sum(ir**2)))
    mono=x.mean(1) if x.ndim>1 else x
    w=np.stack([signal.fftconvolve(mono,irs[0])[:len(mono)],signal.fftconvolve(mono,irs[1])[:len(mono)]],1).astype(np.float32)
    base=x if x.ndim>1 else np.stack([x,x],1);return base*(1-wet*.5)+w*wet*1.6
# ---------------------------------------------------------------- SFX
def sfx_whoosh(dur=.6,up=False,bright=1.0,seed=1,p0=-.7,p1=.7):
    n=int(dur*SR);x=_rng(seed).standard_normal(n).astype(np.float32)
    f0,f1=(500,6500*bright) if up else (6500*bright,450)
    y=bp_sweep(x,f0,f1,q=.9);u=np.linspace(0,1,n);env=np.sin(np.pi*u)**1.6*(1 if not up else (.35+.65*u))
    y=y*env;y/=np.max(np.abs(y))+1e-9;pn=np.linspace(p0,p1,n);a=(pn+1)*math.pi/4
    return np.stack([y*np.cos(a),y*np.sin(a)],1).astype(np.float32)*.8
def sfx_riser(dur=1.6,seed=2,f0=300,f1=3200):
    n=int(dur*SR);t=np.arange(n)/SR;u=t/dur;x=_rng(seed).standard_normal(n).astype(np.float32)
    nz=bp_sweep(x,f0,f1,q=1.6,curve=1.6)*u**2.2
    fr=f0*(f1/f0)**u;tone=np.sin(2*math.pi*np.cumsum(fr)/SR)*u**2.5*.25+np.sin(2*math.pi*np.cumsum(fr*1.5)/SR)*u**3*.12
    y=nz/np.max(np.abs(nz)+1e-9)*.8+tone;y=fade(y,.01,.03);return np.stack([y,np.roll(y,int(.004*SR))],1).astype(np.float32)*.6
def sfx_impact(dur=1.6,f=62,seed=3,weight=1.0):
    n=int(dur*SR);t=np.arange(n)/SR;fr=f*(1+1.6*np.exp(-t*14));body=np.sin(2*math.pi*np.cumsum(fr)/SR)*np.exp(-t*3.2)
    nz=_rng(seed).standard_normal(n).astype(np.float32);nz=signal.sosfilt(signal.butter(3,2200,'low',fs=SR,output='sos'),nz)*np.exp(-t*18)*.5
    click=signal.sosfilt(signal.butter(2,[1500,8000],'band',fs=SR,output='sos'),_rng(seed+1).standard_normal(n))*np.exp(-t*60)*.25
    y=(body*.9+nz+click)*weight;y=np.tanh(y*1.4)/1.4;return np.stack([y,y],1).astype(np.float32)*.9
def sfx_tick(f=2400,dur=.09,p=0.0):
    n=int(dur*SR);t=np.arange(n)/SR;y=(np.sin(2*math.pi*f*t)+.4*np.sin(2*math.pi*f*2.01*t))*np.exp(-t*70);return pan(fade(y,.0005,.01),p)*.5
def sfx_chime(f=880,dur=2.0,p=0.0,amp=.5):
    n=int(dur*SR);t=np.arange(n)/SR;y=(np.sin(2*math.pi*f*t)+.35*np.sin(2*math.pi*f*2.756*t)+.2*np.sin(2*math.pi*f*5.4*t)+.5*np.sin(2*math.pi*f*.5*t))*np.exp(-t*2.1)*np.minimum(t/.004,1)
    return pan(y,p)*amp
def sfx_shimmer(dur=1.8,f0=2000,seed=5,rising=True):
    n=int(dur*SR);t=np.arange(n)/SR;r=_rng(seed);y=np.zeros(n,np.float32);u=t/dur
    for k in range(26):
        at=r.uniform(0,dur*.85);f=f0*2**(r.uniform(0,2.0)+(u[int(at*SR)] if rising else 0));d=r.uniform(.25,.7);i=int(at*SR);m=min(int(d*SR),n-i)
        tt=np.arange(m)/SR;y[i:i+m]+=np.sin(2*math.pi*f*tt)*np.exp(-tt*9)*r.uniform(.05,.12)
    return np.stack([y,np.roll(y,int(.011*SR))],1)
def sfx_reverse_swell(dur=1.2,f=440,seed=7):
    n=int(dur*SR);t=np.arange(n)/SR;y=(np.sin(2*math.pi*f*t)+.5*np.sin(2*math.pi*f*1.5*t)+_rng(seed).standard_normal(n)*.05)*(t/dur)**3
    return pan(fade(y,.002,.012),0)*.35
def sfx_blip(f=1200,dur=.18,p=0.0):
    n=int(dur*SR);t=np.arange(n)/SR;fr=f*(1+.6*np.exp(-t*40));y=np.sin(2*math.pi*np.cumsum(fr)/SR)*np.exp(-t*22);return pan(y,p)*.45
SFX={'tick':sfx_tick,'chime':sfx_chime,'shimmer':sfx_shimmer,'blip':sfx_blip,'impact':sfx_impact,'riser':sfx_riser,'whoosh':sfx_whoosh,'swell':sfx_reverse_swell}
# ---------------------------------------------------------------- score
def _saw(f,t,br):
    y=np.zeros_like(t)
    for h in range(1,10):
        if f*h>SR*.42:break
        y+=np.sin(2*math.pi*f*h*t)/h*math.exp(-h/br)
    return y
def render_score(dur,beats_s,intensity,bpm=84,chords=None,key_major_end=True,seed=11,root_oct=2):
    """beats_s: start second of each story beat; intensity: 0..1 per beat (interpolated smoothly across each boundary)."""
    n=int(dur*SR);t=np.arange(n)/SR;r=_rng(seed);spb=60/bpm
    xs=[0]+[b+.0 for b in beats_s[1:]]+[dur];ys=[intensity[0]]+list(intensity)+[intensity[-1]]
    mids=[(xs[i]+xs[i+1])/2 for i in range(len(xs)-1)];I=np.clip(np.interp(t,[0]+mids+[dur],[intensity[0]]+list(intensity)+[intensity[-1]]),0,1).astype(np.float32)
    I=signal.sosfiltfilt(signal.butter(1,.5,'low',fs=SR,output='sos'),I).astype(np.float32)
    chords=chords or [['A2','E3','A3','C4','E4'],['F2','C3','F3','A3','C4'],['C3','G3','C4','E4','G4'],['G2','D3','G3','B3','D4']]
    bar=4*spb;seg=2*bar;pad=np.zeros((n,2),np.float32);bass=np.zeros(n,np.float32);arp=np.zeros((n,2),np.float32);perc=np.zeros((n,2),np.float32)
    nseg=int(dur//seg)+2
    for s in range(nseg):
        a=s*seg;ch=chords[s%len(chords)];i0=int(a*SR)
        if i0>=n:break
        m=min(int((seg+.9)*SR),n-i0);tt=np.arange(m)/SR;env=np.minimum(tt/.9,1)*np.minimum((seg+.9-tt)/.9,1)
        br=3.0+5.0*float(I[min(i0+m//2,n-1)])
        for k,nn in enumerate(ch[1:]):
            f=hz(nn)
            for dt,pn in ((.997,-.5),(1.003,.5)):
                v=_saw(f*dt,tt,br)*env*.07;pad[i0:i0+m]+=pan(v,pn+(k-1.5)*.1)
        fb=hz(ch[0]);bb=(np.sin(2*math.pi*fb*tt)+.25*np.sin(2*math.pi*fb*2*tt))*env;bass[i0:i0+m]+=bb*.15
        # plucked arpeggio, 8th notes, pattern up-down over chord tones
        notes=[hz(x) for x in ch[1:]];pat=[0,1,2,3,2,1,3,2]
        step=spb/2;cnt=int(seg/step)
        for j in range(cnt):
            at=a+j*step;ii=int(at*SR)
            if ii>=n:break
            inten=float(I[ii]);
            if inten<.12:continue
            f=notes[pat[j%8]]*(2 if j%16>=8 and inten>.6 else 1);d=min(int(1.2*SR),n-ii);u=np.arange(d)/SR
            y=(np.sin(2*math.pi*f*u)+.9*np.sin(2*math.pi*2*f*u)*np.exp(-u*4)+.6*np.sin(2*math.pi*3*f*u)*np.exp(-u*6)+.4*np.sin(2*math.pi*5*f*u)*np.exp(-u*9))*np.exp(-u*4.5)*np.minimum(u/.003,1)
            arp[ii:ii+d]+=pan(y,math.sin(j*1.3)*.6)*(.13+.17*inten)
    # pulse: soft kick on beat 1 & 3 above intensity .5, off-beat hats above .4
    nb=int(dur/spb)+1
    for b in range(nb):
        at=b*spb;ii=int(at*SR)
        if ii>=n:break
        inten=float(I[ii])
        if inten>.5 and b%4 in (0,2):
            d=min(int(.45*SR),n-ii);u=np.arange(d)/SR;fr=52*(1+2.2*np.exp(-u*30));k=np.sin(2*math.pi*np.cumsum(fr)/SR)*np.exp(-u*9);perc[ii:ii+d]+=pan(k,0)*(.35*(inten-.3))
        if inten>.4:
            ii2=int((at+spb/2)*SR);d=min(int(.06*SR),n-ii2)
            if d>0:
                u=np.arange(d)/SR;h=signal.sosfilt(signal.butter(3,7000,'high',fs=SR,output='sos'),r.standard_normal(d))*np.exp(-u*80);perc[ii2:ii2+d]+=pan(h,(.3 if b%2 else -.3))*.14*inten
    # echo on arp (3/8 note ping-pong)
    dl=int(spb*.75*SR);e=arp.copy()
    for rep,g in ((1,.45),(2,.2),(3,.09)):
        sh=dl*rep;e[sh:,0]+=arp[:-sh,1]*g;e[sh:,1]+=arp[:-sh,0]*g
    arp=e
    music=pad*(.55+.6*I[:,None])+arp*(I[:,None]>.0)+perc
    music[:,0]+=bass*(.4+.6*I);music[:,1]+=bass*(.4+.6*I)
    music=reverb(music,rt60=2.2,wet=.22,seed=5)
    return music.astype(np.float32),I
# ---------------------------------------------------------------- mix
def _place(buf,sig,at):
    i=int(at*SR)
    if i<0:sig=sig[-i:];i=0
    k=min(len(sig),len(buf)-i)
    if k>0:buf[i:i+k]+=sig[:k]
def transition_sfx(kind,dur_s,seed):
    """returns list of (offset_from_boundary_s, signal) so the visual midpoint lands on the sound's energy peak"""
    d=max(.45,dur_s*1.1);L=[]
    if kind=='slide-left':L.append((-d*.55,sfx_whoosh(d,False,1.0,seed,-.8,.8)))
    elif kind=='slide-up':L.append((-d*.6,sfx_whoosh(d,True,1.0,seed,0,0)))
    elif kind=='wipe':L.append((-d*.55,sfx_whoosh(d,True,.8,seed,.8,-.8)))
    else:L.append((-d*.9,sfx_reverse_swell(d*1.2,330+seed*20)))
    L.append((-.02,sfx_impact(1.4,56+seed%3*4,seed,.55)));return L
def build(project,beats,transitions,events=(),intensity=None,bpm=84,chords=None,style='sound-design-v1',impact_on=None,riser_before=(),seed=11,target_lufs=-16.0,music_db=-11.0,sfx_db=-2.5):
    """project: Path with voiceover.wav, output.mp4. beats: [{'startMs','endMs'}]; transitions: [{'kind','frames'}] (frames @30fps)
    events: [{'t':sec,'sfx':name,'args':{...},'gain':db}] scene-level sounds."""
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'trending'/'episodes'));sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'books'))
    from bermuda_piano import digest,video_payload
    project=Path(project);v,vsr=sf.read(project/'voiceover.wav',dtype='float32')
    if v.ndim>1:v=v.mean(1)
    if vsr!=SR:v=signal.resample_poly(v,SR,vsr).astype(np.float32)
    dur=len(v)/SR;starts=[b['startMs']/1000 for b in beats];N=len(beats)
    intensity=intensity or [.45]*N
    music,I=render_score(dur,starts,intensity,bpm,chords,seed=seed)
    nv=len(v)
    if len(music)<nv:music=np.pad(music,((0,nv-len(music)),(0,0)));I=np.pad(I,(0,nv-len(I)),mode='edge')
    music=music[:nv];I=I[:nv]
    sfxb=np.zeros((len(v),2),np.float32);log=[]
    for i,tr in enumerate(transitions):
        bt=starts[i+1];d=tr.get('frames',16)/30
        for off,sg in transition_sfx(tr['kind'],d,i+1):
            w=.18 if tr['kind'] in('fade',) else .25
            if sg is not None:_place(sfxb,reverb(sg,1.1,w,seed=i+7) if len(sg)<SR*3 else sg,bt+off);log.append({'t':round(bt+off,2),'kind':tr['kind'],'len':round(len(sg)/SR,2)})
        if i in riser_before:_place(sfxb,sfx_riser(1.5,i+20)*1.0,bt-1.55);log.append({'t':round(bt-1.55,2),'kind':'riser'})
    for e in events:
        fn=SFX[e['sfx']];sg=fn(**e.get('args',{}));g=10**(e.get('gain',0)/20);_place(sfxb,reverb(sg,1.0,.15,seed=3)*g if e['sfx'] in('chime','shimmer') else sg*g,e['t']);log.append({'t':round(e['t'],2),'kind':e['sfx']})
    # voice-keyed ducking: music ducks hard, SFX lightly
    hop=int(.02*SR);pts=[];gm=[];gs=[];g1=1.;g2=1.
    for a in range(0,len(v),hop):
        talk=float(np.sqrt(np.mean(v[a:a+hop]**2)))>.008
        tm=.55 if talk else 1.;ts=.8 if talk else 1.
        g1+=(tm-g1)*(.35 if tm<g1 else .02);g2+=(ts-g2)*(.4 if ts<g2 else .03);pts.append(a+hop/2);gm.append(g1);gs.append(g2)
    em=np.interp(np.arange(len(v)),pts,gm).astype(np.float32);es=np.interp(np.arange(len(v)),pts,gs).astype(np.float32)
    vr=float(np.sqrt(np.mean(v[np.abs(v)>.008]**2)));mr=float(np.sqrt(np.mean(music**2)))+1e-9;sr_=float(np.sqrt(np.mean(sfxb**2)))+1e-9
    music*=vr*10**(music_db/20)/mr
    peak_sfx=float(np.percentile(np.abs(sfxb),99.9))+1e-9;sfxb*=vr*10**(sfx_db/20)*3.0/ peak_sfx/3.0
    tt=np.arange(len(v))/SR;mf=np.minimum(np.clip(tt/1.2,0,1),np.clip((dur-tt)/2.5,0,1))[:,None]
    vox=np.stack([v,v],1);
    # gentle voice presence: HPF 70 Hz + 2 dB shelf-ish boost via parallel band 2-5 kHz
    vox=signal.sosfilt(signal.butter(2,70,'high',fs=SR,output='sos'),vox,axis=0)
    pres=signal.sosfilt(signal.butter(2,[2000,5000],'band',fs=SR,output='sos'),vox,axis=0)*.25;vox=vox+pres
    bed=music*mf*em[:,None];fx=sfxb*es[:,None];mix=vox+bed+fx
    for n_,x in (('score.wav',music*mf),('sfx.wav',sfxb)):sf.write(project/n_,x,SR,subtype='PCM_16')
    raw=project/'mix-raw.wav';sf.write(raw,mix*.5,SR,subtype='PCM_24')
    # two-pass loudnorm
    f1=f'highpass=f=35,acompressor=threshold=-20dB:ratio=2:attack=20:release=220:makeup=1.5,loudnorm=I={target_lufs}:TP=-1.5:LRA=9:print_format=json'
    r=subprocess.run(['ffmpeg','-nostats','-i',str(raw),'-af',f1,'-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    f2=(f'highpass=f=35,acompressor=threshold=-20dB:ratio=2:attack=20:release=220:makeup=1.5,loudnorm=I={target_lufs}:TP=-1.5:LRA=9:'
        f"measured_I={j['input_i']}:measured_LRA={j['input_lra']}:measured_TP={j['input_tp']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    mw=project/'mix.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',str(raw),'-af',f2,'-ar',str(SR),'-c:a','pcm_s16le',str(mw)],check=True);raw.unlink()
    video=project/'output.mp4';pic=video_payload(video);before=digest(project/'voiceover.wav')
    bak=project/'review'/'before-sound-design';bak.mkdir(parents=True,exist_ok=True)
    if not (bak/'output.mp4').exists():shutil.copyfile(video,bak/'output.mp4')
    tmp=project/'output-sd.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(video),'-i',str(mw),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000','-ac','2','-movflags','+faststart',str(tmp)],check=True)
    assert video_payload(tmp)==pic,'picture changed';assert digest(project/'voiceover.wav')==before,'voice changed'
    tmp.replace(video)
    rec={'style':style,'bpm':bpm,'intensity':intensity,'sfx':log,'target_lufs':target_lufs,'loudnorm_pass1':j,'voice_sha256':before,'video_sha256':digest(video),
         'picture_stream_unchanged':True,'music_db_vs_voice_rms':music_db,'sfx_db_vs_voice_rms':sfx_db,'provenance':'additive synthesis and filtered noise written for this repo; no samples or external services',
         'limits':'Measured only. Not listened to by the author; a person must audition before publishing.'}
    (project/'mix.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');print('SOUND DESIGNED',project,'sfx',len(log),'lufs-in',j['input_i'],flush=True)
