"""Frame-dragging VI/EN picture via Remotion (React). Reads the prepared project's timeline, writes remotion-props.json,
renders a silent MP4 and muxes the approved narration. Music is applied afterwards by frame_dragging_music.py.
Remotion is an owner-requested renderer for motion/transitions (2026-12-14); this path does not pass through the
HyperFrames `video.py render` gate, so run director_pass and the checks listed in scripts/remotion/README.md."""
import sys,json,subprocess,re,shutil,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
REMO=ROOT/'scripts/remotion'
BROWSER=next(iter(sorted(Path('/opt/pw-browsers').glob('chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell'))),None)
LABELS={'en':{'hookTitle':'Standing still is impossible','hookSub':'The ship is swept around the black hole','dragLabel':'Spacetime around the black hole is dragged along',
 'nodeTitle':'Lense–Thirring (1918): orbits dragged','nodeMarker':'orbit node line','nodeNote':'The body starts spinning → the node line drifts with it (exaggerated)',
 'ergoTitle':'Ergosphere: nothing stays still','ergoName':'ergosphere','ergoStill':'outside: can hold position','ergoInside':'Inside: everything, even light, is dragged around','ergoFar':'Far from the hole, the drag fades',
 'probeTitle':'Earth drags very weakly: Gravity Probe B','probeStar':'guide star IM Pegasi','probeGyro':'gyroscope direction','probePred':'predicted −39.2','probeMeas':'measured','probeUnit':'milliarcseconds per year (magnitude)','probeErr':'error ≈ 19%','decimal':'.'},
'vi':{'hookTitle':'Đứng yên là điều không thể','hookSub':'Tàu bị cuốn quay quanh hố đen','dragLabel':'Không-thời gian quanh hố đen bị kéo xoay theo',
 'nodeTitle':'Lense–Thirring (1918): quỹ đạo bị kéo lệch','nodeMarker':'đường nút quỹ đạo','nodeNote':'Vật bắt đầu quay → đường nút trôi theo chiều quay (đã phóng đại)',
 'ergoTitle':'Ergosphere: không gì đứng yên','ergoName':'ergosphere','ergoStill':'ở ngoài: giữ được vị trí','ergoInside':'Bên trong: mọi vật và cả ánh sáng bị cuốn quay theo','ergoFar':'Xa hố đen, sức kéo yếu dần',
 'probeTitle':'Trái Đất kéo cực yếu: Gravity Probe B','probeStar':'sao dẫn đường IM Pegasi','probeGyro':'hướng con quay','probePred':'dự đoán −39,2','probeMeas':'đo được','probeUnit':'mili-giây cung mỗi năm (độ lớn)','probeErr':'sai số ≈ 19%','decimal':','}}
def phrases(timeline,maxwords=9):
    """Split each sentence into near-equal chunks (never a 1-2 word orphan) so captions read as phrases."""
    import math
    out=[]
    for cue in timeline['cues']:
        sent=[];groups=[]
        for w in cue['words']:
            sent.append(w)
            if w['text'].rstrip().endswith(('.','!','?',';')):groups.append(sent);sent=[]
        if sent:groups.append(sent)
        for g in groups:
            k=max(1,math.ceil(len(g)/maxwords));size=math.ceil(len(g)/k)
            for i in range(0,len(g),size):
                c=g[i:i+size];out.append({'text':' '.join(x['text'] for x in c),'startMs':c[0]['startMs'],'endMs':c[-1]['endMs']})
    return out
def build(project,lang='vi',fmt='youtube'):
    project=Path(project);t=json.loads((project/'timeline.json').read_text())
    w,h=(1920,1080) if fmt=='youtube' else (1080,1920)
    cues=t['cues'];beats=[{'startMs':c['startMs'],'endMs':(cues[i+1]['startMs'] if i+1<len(cues) else t['durationMs'])} for i,c in enumerate(cues)]
    beats[0]['startMs']=0
    trans=[{'kind':'slide-left','frames':14,'reason':'Hook to explanation: the viewer is carried from the thrown ship to the named effect.'},
           {'kind':'fade','frames':18,'reason':'From orbit precession to the black-hole region where the same dragging becomes strongest.'},
           {'kind':'slide-up','frames':16,'reason':'Scale change from a black hole to the weak effect around Earth.'}]
    props={'width':w,'height':h,'fps':30,'durationMs':t['durationMs'],'beats':beats,'phrases':phrases(t),'labels':LABELS[lang],'transitions':trans}
    pp=project/'remotion-props.json';pp.write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n');return pp,props
def render(project,lang='vi',fmt='youtube',frames=None):
    project=Path(project).resolve();pp,props=build(project,lang,fmt);silent=project/'picture-remotion.mp4'
    env={**os.environ,'NODE_EXTRA_CA_CERTS':'/root/.ccr/ca-bundle.crt'}
    cmd=['npx','remotion','render','src/index.ts','Explainer',str(silent),f'--props={Path(pp).resolve()}','--codec=h264','--crf=18','--concurrency=4','--log=warn']
    if BROWSER:cmd+=[f'--browser-executable={BROWSER}']
    if frames:cmd+=[f'--frames={frames}']
    subprocess.run(cmd,cwd=REMO,check=True,env=env)
    out=project/'output.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(silent),'-i',str(project/'voiceover.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-shortest','-movflags','+faststart',str(out)],check=True)
    print('RENDERED',out)
def still(project,frame,out,lang='vi',fmt='youtube'):
    pp,props=build(project,lang,fmt);env={**os.environ,'NODE_EXTRA_CA_CERTS':'/root/.ccr/ca-bundle.crt'}
    cmd=['npx','remotion','still','src/index.ts','Explainer',str(out),f'--props={Path(pp).resolve()}',f'--frame={frame}','--log=error']
    if BROWSER:cmd+=[f'--browser-executable={BROWSER}']
    subprocess.run(cmd,cwd=REMO,check=True,env=env)
if __name__=='__main__':
    a=sys.argv
    if a[1]=='still':still(a[2],int(a[3]),a[4])
    else:render(a[1])
