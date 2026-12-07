"""Source-qualified publishing metadata and original thumbnail; no upload."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path('outputs/time-compression-v2');pub=root/'publishing';pub.mkdir(exist_ok=True)
sources=json.loads((root/'research/source-ledger.json').read_text())['sources']
for lang in ('vi','en'):
 im=Image.new('RGB',(1280,720),'#f1e8d6');d=ImageDraw.Draw(im);font=lambda n:ImageFont.truetype('DejaVuSans-Bold.ttf',n)
 d.ellipse((65,145,415,495),fill='#e3d5bc',outline='#343b43',width=10);d.line((240,320,240,195),fill='#343b43',width=12);d.line((240,320,325,345),fill='#b85d45',width=12);d.ellipse((229,309,251,331),fill='#343b43')
 for k in range(5):
  xx=110+k*68;yy=510-k*18;d.rounded_rectangle((xx,yy,xx+80,yy+110),radius=8,fill='#fff7e7',outline='#343b43',width=3);d.rectangle((xx,yy,xx+80,yy+23),fill='#426e5f');d.text((xx+22,yy+36),str(k+1),font=font(35),fill='#343b43')
 rows=['CÀNG LỚN,','NĂM CÀNG NGẮN?'] if lang=='vi' else ['WHY DO YEARS','FEEL FASTER?']
 for k,t in enumerate(rows):d.text((475,150+85*k),t,font=font(48 if lang=='vi' else 51),fill='#343b43')
 subs=['Đang sống và nhớ lại','là hai câu hỏi khác nhau.'] if lang=='vi' else ['Living through time','and looking back.']
 for k,t in enumerate(subs):d.text((480,380+55*k),t,font=font(33),fill='#426e5f')
 d.rounded_rectangle((478,540,1195,610),radius=12,fill='#b85d45');d.text((504,554),'TÂM LÝ · KHOA HỌC' if lang=='vi' else 'MEMORY · SUBJECTIVE TIME',font=font(31),fill='#fff5df')
 im.save(root/f'thumbnail-{lang}.png')
 t=json.loads((root/lang/'youtube/project/timeline.json').read_text())
 def stamp(i):
  sec=int(t['cues'][i]['startMs']/1000);return f'{sec//60:02d}:{sec%60:02d}'
 title='Vì sao càng lớn, thời gian càng trôi nhanh?' if lang=='vi' else 'Why Do the Years Feel Faster as We Grow Older?'
 text=title+'\n\n'
 text+=('Một ngày chờ đợi có thể dài, nhưng một tháng nhìn lại lại ngắn. Câu chuyện minh họa của Linh dẫn vào sự chú ý, ranh giới sự kiện, hồi tưởng và bằng chứng về tuổi tác.\n\n' if lang=='vi' else 'A waiting day can drag, while a remembered month seems short. Linh’s illustrative story introduces attention, event boundaries, remembering and evidence about age.\n\n')
 for i,vi,en in [(0,'Một ngày dài, một năm ngắn','A long day, a short year'),(2,'Đang sống và nhìn lại','Experiencing versus remembering'),(6,'Những ranh giới trong ký ức','Boundaries in remembered events'),(15,'Tuổi tác có phải nút tăng tốc?','Is age an accelerator?'),(18,'Nghiên cứu 120 người và giới hạn','The 120-person study and its limits'),(23,'Những chi tiết riêng trong ngày quen','Distinct details in familiar days'),(28,'Câu trả lời và kết thúc','The answer and ending')]:text+=stamp(i)+' '+(vi if lang=='vi' else en)+'\n'
 text+=('\nGiới hạn: cảm nhận thời gian đang trôi, ước lượng khoảng thời gian và hồi tưởng mười năm là các phép đánh giá khác nhau. Thí nghiệm video về ranh giới sự kiện không chứng minh nguyên nhân của mọi thay đổi theo tuổi. Nghiên cứu 120 người là tương quan; không tìm thấy liên hệ giữa số ký ức tự truyện được kể lại và tốc độ cảm nhận của thập kỷ. Ví dụ thay đổi nhỏ, chú ý và ghi chép không được quảng bá là can thiệp đã chứng minh, điều trị hay kéo dài tuổi thọ.\nCâu chuyện Linh và sơ đồ là minh họa nguyên bản; nhân vật dùng Open Peeps của Pablo Stanley (CC0), https://www.openpeeps.com/ ; không phải người tham gia thật, dữ liệu não bộ hay tái hiện thí nghiệm định lượng.\nVI: Thanh Bình, VieNeu local v3turbo. Một người kể, giọng AI, AI hỗ trợ sản xuất.\n' if lang=='vi' else '\nLimits: experienced passage, estimated duration, and retrospective decade passage are distinct judgments. Event-video experiments do not establish all age-related causes. The 120-person age study is correlational and did not link autobiographical memory count with perceived decade speed. Small changes, attention and journaling are illustrative examples, not a proven time-slowing intervention, treatment or life extension.\nThe story and diagrams are original illustrations; characters use Pablo Stanley’s Open Peeps (CC0), https://www.openpeeps.com/ , not actual study participants, brain measurements or quantitative reconstructions.\nEN: Emma, Edge TTS. One AI narrator; AI-assisted production.\n')
 text+='\nPrimary sources / Nguồn gốc (accessed 2026-12-04):\n'
 for item in sources:text+=item['title']+'\n'+item['url']+'\n'
 text+='\nPiano: original five-section composition using Salamander Grand Piano by Alexander Holm, CC BY 3.0.\nhttps://creativecommons.org/licenses/by/3.0/\nhttps://github.com/Tonejs/audio/tree/master/salamander\nInstrument samples decoded/resampled; original melody, harmony, timing, dynamics, envelopes and room reflections.\n\n#TimePerception #Memory #Psychology\n'
 (pub/f'description-{lang}.txt').write_text(text)
(root/'CREDITS.txt').write_text('''TIME COMPRESSION / SỰ NÉN THỜI GIAN
Original bilingual illustrative Linh story, original sets/diagrams and five-section piano composition. Character illustrations: Open Peeps by Pablo Stanley, CC0-1.0; https://www.openpeeps.com/ ; https://creativecommons.org/publicdomain/zero/1.0/ . Original head/face/body components combined and canvas cropped; no application source code reused. Source hashes and pinned mirror commit are recorded in licensed-people manifest. No competitor footage, music or script reused.
VI: Thanh Bình, local VieNeu v3turbo. EN: Emma, Edge TTS. One AI narrator per language. No clinical advice, participant impersonation, or promised emotional TTS acting.
Scientific sources: publisher full-text pages from Memory & Cognition, Psychonomic Bulletin & Review, and PLOS ONE; scope/URLs in accompanying descriptions and research/source-ledger.json.
Piano instrument: Salamander Grand Piano by Alexander Holm, CC BY 3.0.
https://creativecommons.org/licenses/by/3.0/
Sample host: https://github.com/Tonejs/audio/tree/master/salamander
Changes: samples decoded and nearby pitches resampled; original notes, arrangement, timing, dynamics, envelopes and short room reflections. No existing song reused.
''')
