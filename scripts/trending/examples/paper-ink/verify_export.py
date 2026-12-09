"""Decode and sample the silent fixture exports. Does not approve artistic quality."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops,ImageStat


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(root,ffmpeg,ffprobe):
    records=[]
    for fmt,ratio,w,h in [('youtube','16x9',1920,1080),('tiktok','9x16',1080,1920)]:
        folder=root/fmt;video=root/f'paper-ink-{ratio}-silent.mp4'
        source=json.loads((folder/'frames-source.json').read_text());checks=json.loads((folder/'review/checks.json').read_text())
        if source['html_sha256']!=sha(folder/'index.html') or checks['html_sha256']!=source['html_sha256'] or checks['render_fps']!=12:
            raise ValueError('Missing/stale completed browser render receipt')
        frames=sorted((folder/'frames').glob('*.png'))
        if len(frames)!=288 or any(q.name!=f'{i:05d}.png' for i,q in enumerate(frames)):
            raise ValueError('Incomplete native source frames')
        probe=json.loads(subprocess.check_output([ffprobe,'-v','error','-show_streams','-show_format','-of','json',str(video)]))
        streams=probe['streams']
        if len(streams)!=1 or streams[0]['codec_type']!='video' or (streams[0]['width'],streams[0]['height'])!=(w,h) or streams[0]['nb_frames']!='288' or abs(float(probe['format']['duration'])-24)>.02:
            raise ValueError('Wrong silent native video properties')
        subprocess.run([ffmpeg,'-v','error','-xerror','-i',str(video),'-f','null','-'],check=True)
        review=folder/'encoded-review';review.mkdir(exist_ok=True)
        subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-y','-i',str(video),'-vf','fps=2',str(review/'%03d.png')],check=True)
        samples=sorted(review.glob('[0-9][0-9][0-9].png'))
        if len(samples)!=48:raise ValueError('Incomplete actual MP4 review coverage')
        boards=[];tw=270 if fmt=='tiktok' else 480;th=round(tw*h/w)
        for begin in range(0,len(samples),16):
            board=Image.new('RGB',(tw*4,(th+28)*4),'#d8d1c5');draw=ImageDraw.Draw(board)
            for j,q in enumerate(samples[begin:begin+16]):
                with Image.open(q) as im:tile=im.convert('RGB').resize((tw,th))
                x=(j%4)*tw;y=(j//4)*(th+28);board.paste(tile,(x,y+28));draw.text((x+8,y+5),f'{.25+(begin+j)*.5:.2f}s',fill='#252423')
            name=f'board-{begin//16+1}.jpg';board.save(review/name,quality=92);boards.append(str((review/name).relative_to(root)))
        comparisons=[]
        for i in range(4):
            t=i*6+3.5;dst=review/f'compare-{i}.png'
            subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-y','-ss',str(t),'-i',str(video),'-frames:v','1',str(dst)],check=True)
            with Image.open(dst) as actual,Image.open(folder/'frames'/f'{int(t*12):05d}.png') as expected:
                error=sum(ImageStat.Stat(ImageChops.difference(actual.convert('RGB'),expected.convert('RGB'))).mean)/3
            if error>4:raise ValueError(f'Encoded video differs from current source picture: {error}')
            comparisons.append({'seconds':t,'mean_rgb_error_0_255':error})
        records.append({'format':fmt,'video':video.name,'sha256':sha(video),'width':w,'height':h,'duration':24,'frames':288,'audio_streams':0,
                        'full_decode':'passed','source_picture_comparisons':comparisons,'encoded_review_samples':48,'boards':boards,
                        'html_sha256':source['html_sha256'],'review_status':'extracted-for-human-review-not-artistic-approval'})
    (root/'export-checks.json').write_text(json.dumps(records,indent=2)+'\n')
    print(json.dumps([{'video':r['video'],'full_decode':r['full_decode'],'samples':r['encoded_review_samples']} for r in records]))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('root',type=Path);p.add_argument('--ffmpeg',required=True);p.add_argument('--ffprobe',required=True)
    a=p.parse_args();verify(a.root,a.ffmpeg,a.ffprobe)
