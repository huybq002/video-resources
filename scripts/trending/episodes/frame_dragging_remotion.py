"""Frame-dragging VI/EN picture via Remotion (React). Reads the prepared project's timeline, writes remotion-props.json,
renders a silent MP4 and muxes the approved narration. Music is applied afterwards by frame_dragging_music.py.
Remotion is an owner-requested renderer for motion/transitions (2026-12-14); this path does not pass through the
HyperFrames `video.py render` gate, so run director_pass and the checks listed in scripts/remotion/README.md."""
import sys,json,subprocess,re,shutil,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
REMO=ROOT/'scripts/remotion'
FPS=int(os.environ.get('FD_FPS','60'))
BROWSER=next(iter(sorted(Path('/opt/pw-browsers').glob('chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell'))),None)
LABELS={'en':{'hookTitle':'Standing still is impossible','hookSub':'The ship is swept around the black hole','dragLabel':'Spacetime around the black hole is dragged along',
 'nodeTitle':'Lense–Thirring (1918): orbits dragged','nodeMarker':'orbit node line','nodeNote':'The body starts spinning → the node line drifts with it (exaggerated)',
 'ergoTitle':'Ergosphere: nothing stays still','ergoName':'ergosphere','ergoStill':'outside: can hold position','ergoInside':'Inside: everything, even light, is dragged around','ergoFar':'Far from the hole, the drag fades',
 'probeTitle':'Earth drags very weakly: Gravity Probe B','probeStar':'guide star IM Pegasi','probeGyro':'gyroscope direction','probePred':'predicted −39.2','probeMeas':'measured','probeUnit':'milliarcseconds per year (magnitude)','probeErr':'error ≈ 19%','decimal':'.','penTitle':'Penrose process (1969)','penIn':'① An object dives into the ergosphere','penFall':'② One piece falls in with negative energy','penOut':'③ The other flies out with more energy than it started with','penCap':'Best case: up to ≈ 20.7% of its mass (theory)','jetTitle':'Blandford–Znajek (1977): jets','jetBZ':'Magnetic fields tap the hole\'s rotation','jetM87':'M87 jet: position wobbles with a ≈ 11-year period','gpbSpec':'4 gyroscopes · 642 km polar orbit · 2004–2005','lageos':'LAGEOS / LARES: agree with theory within ≈ 5%','outroTitle':'Everything turns with it'},
'vi':{'hookTitle':'Đứng yên là điều không thể','hookSub':'Tàu bị cuốn quay quanh hố đen','dragLabel':'Không-thời gian quanh hố đen bị kéo xoay theo',
 'nodeTitle':'Lense–Thirring (1918): quỹ đạo bị kéo lệch','nodeMarker':'đường nút quỹ đạo','nodeNote':'Vật bắt đầu quay → đường nút trôi theo chiều quay (đã phóng đại)',
 'ergoTitle':'Ergosphere: không gì đứng yên','ergoName':'ergosphere','ergoStill':'ở ngoài: giữ được vị trí','ergoInside':'Bên trong: mọi vật và cả ánh sáng bị cuốn quay theo','ergoFar':'Xa hố đen, sức kéo yếu dần',
 'probeTitle':'Trái Đất kéo cực yếu: Gravity Probe B','probeStar':'sao dẫn đường IM Pegasi','probeGyro':'hướng con quay','probePred':'dự đoán −39,2','probeMeas':'đo được','probeUnit':'mili-giây cung mỗi năm (độ lớn)','probeErr':'sai số ≈ 19%','decimal':',','penTitle':'Quá trình Penrose (1969)','penIn':'① Vật lao vào ergosphere','penFall':'② Một mảnh rơi vào với năng lượng âm','penOut':'③ Mảnh kia bay ra với nhiều năng lượng hơn lúc đầu','penCap':'Lý tưởng nhất: tối đa ≈ 20,7% khối lượng (lý thuyết)','jetTitle':'Blandford–Znajek (1977): tia phản lực','jetBZ':'Từ trường rút năng lượng quay của hố đen','jetM87':'Tia của M87: vị trí lắc theo chu kỳ ≈ 11 năm','gpbSpec':'4 con quay · quỹ đạo cực 642 km · 2004–2005','lageos':'LAGEOS / LARES: khớp lý thuyết trong ≈ 5%','outroTitle':'Mọi thứ đều quay theo'}}
CFG={}  # episodes may set labels={'vi':{},'en':{}}, trans=[...], sceneSet='sun'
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
           {'kind':'wipe','frames':16,'reason':'Same ergosphere, new question: what can be done inside it (energy extraction).'},
           {'kind':'slide-left','frames':14,'reason':'From energy extraction in theory to its astrophysical consequence: jets.'},
           {'kind':'slide-up','frames':16,'reason':'Scale change from a supermassive black hole to the weak effect around Earth.'},
           {'kind':'fade','frames':20,'reason':'Return to the black hole for the closing image.'}][:max(0,len(beats)-1)]
    if CFG.get('trans'):trans=CFG['trans'][:max(0,len(beats)-1)]
    props={'width':w,'height':h,'fps':FPS,'durationMs':t['durationMs'],'beats':beats,'phrases':phrases(t),'labels':(CFG.get('labels') or LABELS)[lang],'transitions':trans}
    if CFG.get('sceneSet'):props['sceneSet']=CFG['sceneSet']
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
