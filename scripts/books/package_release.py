#!/usr/bin/env python3
"""Package checked local videos, subtitles, artwork and posting text for manual upload."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import zipfile


def stamp(ms):
    h,rem=divmod(round(ms),3600000);m,rem=divmod(rem,60000);s,rem=divmod(rem,1000)
    return f'{h:02d}:{m:02d}:{s:02d},{rem:03d}'


def subtitles(timeline):
    lines=[];count=1
    for cue in timeline['cues']:
        words=cue['text'].split();chunks=[' '.join(words[i:i+9]) for i in range(0,len(words),9)]
        for i,text in enumerate(chunks):
            a=cue['startMs']+(cue['endMs']-cue['startMs'])*i/len(chunks)
            b=cue['startMs']+(cue['endMs']-cue['startMs'])*(i+1)/len(chunks)
            lines.append(f'{count}\n{stamp(a)} --> {stamp(b)}\n{text}\n');count+=1
    return '\n'.join(lines)


def package(root):
    output=root/'ready-to-post';output.mkdir(exist_ok=True)
    records=[]
    jobs=[(root/f'nha-gia-kim/tiktok-{n:02d}/project',f'nha-gia-kim-tiktok-{n:02d}') for n in range(1,5)]
    jobs += [(root/'nha-gia-kim/youtube/project','nha-gia-kim-youtube'),(root/'san-sale/project','san-sale-story')]
    for project,name in jobs:
        verified=json.loads((project/'verified.json').read_text())
        # Decodes and verifies hashes/codecs/durations on the files actually being packaged.
        from delivery import delivery
        delivery(project,check_only=True)
        data=json.loads((project/'summary.json').read_text());timeline=json.loads((project/'timeline.json').read_text())
        shutil.copy2(project/'output-mp3.mp4',output/f'{name}.mp4')
        alternative=output/'alternatives';alternative.mkdir(exist_ok=True)
        shutil.copy2(project/'output.mp4',alternative/f'{name}-aac.mp4')
        shutil.copy2(project/'output-opus.webm',alternative/f'{name}-opus.webm')
        (output/f'{name}.srt').write_text(subtitles(timeline),encoding='utf-8')
        (output/f'{name}-caption.txt').write_text(data['caption']+'\n',encoding='utf-8')
        records.append({'file':f'{name}.mp4','duration_seconds':verified['duration'],
                        'width':verified['width'],'height':verified['height'],'genre':verified['genre'],
                        'title':data['title'],'music':json.loads((project/'mix.json').read_text())})
    chapters=json.loads((root/'nha-gia-kim/youtube/chapters.json').read_text())
    chaptertext='\n'.join(f'{c["startMs"]//60000:02d}:{c["startMs"]//1000%60:02d} {c["title"]}' for c in chapters)
    description='''NHÀ GIẢ KIM: KHO BÁU Ở ĐÂU? | Tóm tắt trọn câu chuyện và bình luận

Từ chàng chăn cừu Santiago ở Andalusia, qua tiệm pha lê, sa mạc và tình yêu với Fatima,
đến chuyến đi cùng nhà giả kim và bí mật ở điểm khởi đầu. Bản tóm tắt bao quát toàn bộ
hành trình bằng lời mới, có bình luận; có tiết lộ đoạn kết. Đây không phải sách nói.

Tác phẩm: Nhà giả kim (The Alchemist) — Paulo Coelho.
Kịch bản tóm tắt, minh họa và nhạc nền nguyên bản. Giọng đọc AI: VieNeu.

MỐC CHƯƠNG
'''+chaptertext+'''

THAM KHẢO
https://www.harpercollins.co.uk/products/the-alchemist-paulo-coelho
https://www.readinggroupguides.com/reviews/the-alchemist/guide
https://en.wikipedia.org/wiki/The_Alchemist_(novel)

#NhaGiaKim #PauloCoelho #TomTatSach
'''
    (output/'youtube-title-description.txt').write_text(description,encoding='utf-8')
    # Original thumbnail uses our own generated scene; no book cover or reference-video asset.
    from PIL import Image,ImageDraw,ImageFont
    source=root/'nha-gia-kim/youtube/project/output.mp4';frame=output/'thumbnail-source.jpg'
    subprocess.run(['ffmpeg','-y','-v','error','-ss','480','-i',str(source),'-frames:v','1',str(frame)],check=True)
    im=Image.open(frame).convert('RGB');canvas=Image.new('RGB',(1280,720),'#102a37')
    art=im.crop((0,0,1080,1080)).resize((720,720));canvas.paste(art,(0,0));draw=ImageDraw.Draw(canvas)
    font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    draw.text((750,110),'NHÀ GIẢ KIM',font=ImageFont.truetype(font,49),fill='#e7c98c')
    draw.text((750,245),'KHO BÁU\nỞ ĐÂU?',font=ImageFont.truetype(font,78),fill='#fff0d0',spacing=20)
    draw.text((750,570),'TRỌN HÀNH TRÌNH',font=ImageFont.truetype(font,29),fill='#c2d1bf')
    canvas.save(output/'youtube-thumbnail.jpg',quality=94);frame.unlink()
    (output/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    (output/'HUONG-DAN.md').write_text('''# Bộ video sẵn để xem duyệt và đăng thủ công

- Nhà giả kim: đăng 4 file nha-gia-kim-tiktok-01 đến 04 theo thứ tự. Đây là tóm tắt trọn
  hành trình bằng lời mới, không phải toàn văn hay sách nói.
- YouTube: nha-gia-kim-youtube.mp4, video ngang 1920×1080; dùng thumbnail và nội dung
  youtube-title-description.txt có sẵn mốc chương.
- Kể chuyện: san-sale-story.mp4, hài tình huống hư cấu dạng dọc.
- Caption của từng file nằm cạnh video. Thông tin giọng AI nằm trong caption, không trên hình.
- Mỗi video có nhạc nền nguyên bản, tự hạ theo lời đọc. Các file chính dùng H.264 + MP3
  chứa cả lời và nhạc. alternatives/ có MP4/AAC và WebM/Opus cùng bản phối để thử trình phát.
- Các file SRT chứa toàn bộ lời đọc; thời gian chia cụm được ước tính trong cue đo từ audio.
  Video kể chuyện hiển thị cụm ý ngắn đã biên tập để đọc thoải mái, không chép toàn bộ lời.
- Chưa tải lên mạng xã hội. Kiểm tra hình, tiếng và chọn nhãn AI của nền tảng khi đăng.
''',encoding='utf-8')
    archive=root/'video-pack.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_STORED) as z:
        for path in sorted(output.rglob('*')):
            if path.is_file():z.write(path,path.relative_to(output))
    print('Ready:',output,'archive:',archive)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True);a=p.parse_args();package(a.root)
