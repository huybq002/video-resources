#!/usr/bin/env python3
"""Package arbitrary checked book/story projects from a local release manifest."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import zipfile
from delivery import delivery
from package_release import subtitles


def package(spec_path):
    spec=json.loads(spec_path.read_text());output=Path(spec['output']);output.mkdir(parents=True,exist_ok=True)
    records=[]
    for item in spec['videos']:
        name=item['name']
        if not re.fullmatch(r'[a-z0-9-]+',name):raise ValueError('Use a simple portable release filename')
        p=Path(item['project']);delivery(p,check_only=True)
        verified=json.loads((p/'verified.json').read_text());summary=json.loads((p/'summary.json').read_text());mix=json.loads((p/'mix.json').read_text())
        if mix['music_bed_rms_db']>mix['voice_rms_db']-8:raise ValueError('Background music is too loud relative to narration')
        shutil.copy2(p/'output-mp3.mp4',output/f'{name}.mp4')
        (output/f'{name}.srt').write_text(subtitles(json.loads((p/'timeline.json').read_text())),encoding='utf-8')
        (output/f'{name}-caption.txt').write_text(summary['caption']+'\n',encoding='utf-8')
        alternatives=output/'alternatives';alternatives.mkdir(exist_ok=True)
        shutil.copy2(p/'output.mp4',alternatives/f'{name}-aac.mp4');shutil.copy2(p/'output-opus.webm',alternatives/f'{name}-opus.webm')
        voice=json.loads((p/'voice.json').read_text()) if (p/'voice.json').exists() else {'engine':'VieNeu','voice':'Not recorded'}
        records.append({'file':f'{name}.mp4','title':summary['title'],**verified,'voice':voice,'mix':mix})
        if item.get('chapters'):
            chapters=json.loads(Path(item['chapters']).read_text())
            text=summary['title']+' — Kể lại trọn hành trình và bình luận\n\n'+summary['caption']
            text+='\n\nTác phẩm: '+summary['title']+' — '+summary.get('author','')+'.\n\nMỐC CHƯƠNG\n'
            text+='\n'.join(f'{c["startMs"]//60000:02d}:{c["startMs"]//1000%60:02d} {c["title"]}' for c in chapters)
            text+='\n\nTHAM KHẢO\n'+'\n'.join(summary.get('sources',[]))+'\n'
            (output/f'{name}-description.txt').write_text(text,encoding='utf-8')
        if item.get('thumbnail'):
            from PIL import Image,ImageDraw,ImageFont
            thumb=item['thumbnail'];frame=output/'thumbnail-source.jpg'
            subprocess.run(['ffmpeg','-y','-v','error','-ss',str(thumb['seconds']),'-i',str(p/'output.mp4'),'-frames:v','1',str(frame)],check=True)
            im=Image.open(frame).convert('RGB');art=im.crop((0,0,1080,1080)).resize((720,720));canvas=Image.new('RGB',(1280,720),'#172b44');canvas.paste(art,(0,0));d=ImageDraw.Draw(canvas)
            font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
            for title,y,size,color in [(thumb['title'],100,47,'#edca8f'),(thumb['hook'],255,59,'#fff0d3'),('TRỌN HÀNH TRÌNH',590,28,'#b6d1c7')]:
                d.multiline_text((750,y),title,font=ImageFont.truetype(font,size),fill=color,spacing=15)
            canvas.save(output/f'{name}-thumbnail.jpg',quality=94);frame.unlink()
    (output/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (output/'HUONG-DAN.md').write_text('''# Video để đăng thủ công

Đăng các phần TikTok theo số thứ tự. Bản YouTube ngang có nội dung mô tả, mốc chương
và thumbnail đi kèm. Truyện hài giả tưởng là video riêng. Tất cả video có giọng VieNeu
và nhạc nền nguyên bản tự hạ theo lời đọc. File chính dùng H.264/MP3; alternatives/
có MP4/AAC và WebM/Opus cùng bản phối nếu cần thử trình phát khác.

Phần sách là kể lại và bình luận bằng lời mới, có tiết lộ đoạn kết, không phải sách nói
toàn văn. SRT chứa toàn bộ lời; thời gian cụm từ được ước tính trong cue audio thực.
Caption và thông tin AI nằm trong file đăng bài, không chèn nhãn tool lên hình.
Chưa đăng lên nền tảng; hãy xem/nghe duyệt trước khi đăng.
''',encoding='utf-8')
    # Separate compact video-only archive for the owner's Google Drive workflow.
    archive=Path(spec['archive'])
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_STORED) as z:
        for record in records:z.write(output/record['file'],Path(spec['folder'])/record['file'])
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:raise ValueError('ZIP integrity failed')
    extras=archive.with_name(archive.stem+'-publishing.zip')
    with zipfile.ZipFile(extras,'w',compression=zipfile.ZIP_STORED) as z:
        for p in sorted(output.rglob('*')):
            if p.is_file():z.write(p,p.relative_to(output))
    print('Packaged',len(records),'videos:',archive,'publishing pack:',extras)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--spec',type=Path,required=True);a=p.parse_args();package(a.spec)
