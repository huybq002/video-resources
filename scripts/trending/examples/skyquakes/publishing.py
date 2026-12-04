import json,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path('outputs/skyquakes');pub=root/'publishing';pub.mkdir(exist_ok=True)
sources=json.loads((root/'research/source-ledger.json').read_text())['sources']
for lang in ('vi','en'):
 im=Image.new('RGB',(1280,720),'#102b3d');d=ImageDraw.Draw(im)
 for k in range(38):
  x=(k*211+57)%1280;y=(k*97+33)%360;d.ellipse((x,y,x+3,y+3),fill='#9ebcbf')
 d.ellipse((120,82,217,179),fill='#aec8c3')
 d.polygon([(0,535),(125,490),(285,545),(430,480),(590,535),(1280,520),(1280,720),(0,720)],fill='#284d59')
 for x,y,w,h in [(15,525,130,195),(157,560,138,160),(330,540,174,180)]:
  d.rectangle((x,y,x+w,y+h),fill='#355e68');d.polygon([(x-12,y),(x+w/2,y-78),(x+w+12,y)],fill='#1d3c4c')
  for xx in (x+25,x+w-50):d.rounded_rectangle((xx,y+35,xx+30,y+85),radius=3,fill='#edc179')
 # An unlocated travelling pressure pulse, original schematic rather than footage.
 for r in (105,180,255):d.arc((170-r,430-r,170+r,430+r),235,335,fill='#82d4cd',width=5)
 d.line((290,484,290,566),fill='#f1c97f',width=7)
 font=lambda n:ImageFont.truetype('DejaVuSans-Bold.ttf',n)
 rows=['TIẾNG KÈN','TỪ ĐÂU?'] if lang=='vi' else ['AN EMPTY SKY.','A LOUD BOOM.']
 for j,t in enumerate(rows):
  n=66 if lang=='vi' else 58
  d.text((560,125+j*95),t,font=font(n),fill='#f2e7cd')
 subs=['Nguồn phát hay','đường truyền?'] if lang=='vi' else ['The source—or','the sound’s path?']
 for j,t in enumerate(subs):d.text((568,360+j*66),t,font=font(43),fill='#85d7cf')
 d.rounded_rectangle((566,555,1190,625),radius=13,fill='#254b5c')
 d.text((592,568),'SKYQUAKES · KHOA HỌC' if lang=='vi' else 'SKYQUAKES · SCIENCE',font=font(32),fill='#e5c58d')
 im.save(root/f'thumbnail-{lang}.png')
 timeline=json.loads((root/lang/'youtube/project/timeline.json').read_text())
 def stamp(i):
  sec=int(timeline['cues'][i]['startMs']/1000);return f'{sec//60:02d}:{sec%60:02d}'
 if lang=='vi':
  text=f'''Tiếng kèn trên trời: lần theo một âm thanh vô hình

Một tiếng nổ vang lên, cửa kính rung, nhưng bầu trời không có gì. Điều gì thực sự có thể giải thích skyquakes?
Video tách nguồn phát khỏi đường truyền: nghịch nhiệt khí quyển, máy bay siêu thanh, thiên thể nổ trên cao, hạ âm từ sóng biển và một số động đất nhỏ, nông.

{stamp(0)} Bầu trời trống, tiếng nổ từ đâu?
{stamp(3)} Nguồn phát khác đường truyền
{stamp(6)} Nghịch nhiệt bẻ cong đường âm
{stamp(12)} Máy bay và thiên thể
{stamp(18)} Biển và lòng đất
{stamp(25)} Lần theo bằng chứng
{stamp(30)} Kết luận: điều tra từng sự kiện

Giới hạn khoa học: nghịch nhiệt không tự tạo ra âm. Microbaroms là hạ âm thường không nghe trực tiếp được; không phải bằng chứng giải thích mọi clip tiếng kèn. Một số tiếng nổ lịch sử vẫn chưa có nguồn xác định. Các nguồn dưới đây xác nhận cơ chế hoặc trường hợp đã nghiên cứu, không chẩn đoán một sự kiện mới.
Hình người, bối cảnh, đường truyền và dạng sóng là minh họa nguyên bản, không phải nhân chứng, tư liệu hiện trường, mô phỏng định lượng hay số liệu đo. Âm trầm mở đầu tự tổng hợp ở vùng nghe được, không phải bản ghi skyquake thật hoặc phát lại hạ âm gốc.
Một giọng kể Việt: Hải Đăng, VieNeu local v3turbo. Có dùng AI cho lời kể và hỗ trợ sản xuất.
'''
 else:
  text=f'''Skyquakes: Following an Invisible Sound

A boom rolls over the rooftops, yet the sky looks empty. What can actually explain a skyquake?
We separate the sound source from its propagation: temperature inversions, supersonic flight, atmospheric airbursts, ocean microbaroms, and some small, shallow earthquakes.

{stamp(0)} An empty sky, an unexplained boom
{stamp(3)} Source versus propagation
{stamp(6)} How an inversion bends sound
{stamp(12)} Aircraft and airbursts
{stamp(18)} Ocean and ground
{stamp(25)} Follow the evidence
{stamp(30)} Investigate each event

Scientific limits: an inversion does not create sound. Ocean microbaroms are generally inaudible infrasound, not proof for a particular viral trumpet clip. Some historical booms remain unidentified. These sources establish mechanisms or studied cases; they do not identify a new event from a sound alone.
People, settings, paths and traces are original schematic illustrations, not witnesses, archival recordings, quantitative simulations or measurements. The opening rumble is a quiet synthesized audible illustration, not authentic skyquake audio or unaltered infrasonic playback.
One English narrator: Emma, Edge TTS. AI narration and AI-assisted production.
'''
 text+='\nSources / Nguồn (accessed 2026-12-03):\n'
 for s in sources:text+=f"{s['title'].strip()}\n{s['url']}\n"
 text+='\nUSGS deposited abstracts were consulted; this is not a claim of reading the full papers. The pigeon-navigation conclusion in the 2013 abstract is not presented; only its ocean wave-interaction source context is used.\n\nPiano: original five-section composition using Salamander Grand Piano by Alexander Holm, CC BY 3.0.\nhttps://creativecommons.org/licenses/by/3.0/\nhttps://github.com/Tonejs/audio/tree/master/salamander\nSamples decoded, resampled and arranged with original timing, dynamics, envelopes and room reflections.\n\n#Skyquakes #Science #AtmosphericAcoustics\n'
 (pub/f'description-{lang}.txt').write_text(text)
(root/'CREDITS.txt').write_text('''SKYQUAKES: FOLLOWING AN INVISIBLE SOUND
Original bilingual scripts, original schematic geometry and original audible demonstration authored for this commissioned episode. No competitor footage or sound recordings reused; no actual witness, historical footage or measured trace is depicted.
VI narrator: Hải Đăng, VieNeu local v3turbo. EN narrator: en-US-EmmaNeural, Edge TTS. AI narration, no historical voice impersonation.
Original five-section piano composition using Salamander Grand Piano by Alexander Holm, CC BY 3.0.
https://creativecommons.org/licenses/by/3.0/
Sample host: https://github.com/Tonejs/audio/tree/master/salamander
Changes: samples decoded and nearby notes resampled, new melody, harmony, timing, dynamics, envelopes and short room reflections. No existing song reused.
The opening 82 Hz audible synthesized example with 164/246 Hz harmonics is not field audio or actual infrasonic playback.
Scientific references: Daniel Russell/Penn State; NASA; USGS publisher-deposited research abstracts. URLs and limits in the accompanying descriptions and research/source-ledger.json.
''')
