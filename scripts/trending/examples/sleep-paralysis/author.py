"""Original bilingual narration; no invented patient or prevalence figures."""
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
SOURCES=[
 'https://www.nhs.uk/conditions/sleep-paralysis/',
 'https://medlineplus.gov/ency/article/000801.htm',
 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4958367/',
 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8116464/',
 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6208952/',
]
TEXT=[
('Bạn đã tỉnh. Vì sao bàn tay vẫn không nhúc nhích?',
 'You are awake. Why will your hand not move?'),
('Hãy hình dung bạn nhận ra căn phòng quen thuộc, nghe được tiếng đồng hồ, rồi cố quay người. Bạn biết mình muốn cử động. Nhưng cánh tay vẫn nằm yên trên chăn.',
 'Imagine recognizing your bedroom and hearing the clock. You try to turn over. You know you want to move, but your arm remains still on the blanket.'),
('Một số người còn cảm thấy ngực bị đè nặng, hoặc có ai đứng cạnh giường. Trải nghiệm có thể rất đáng sợ. Tuy nhiên, cảm giác có một người ở đó không chứng minh căn phòng thật sự có người.',
 'Some people also feel pressure on their chest, or a presence beside the bed. The experience can be frightening. Feeling someone is there does not establish that someone actually is.'),
('Hiện tượng này gọi là bóng đè. Nó có thể xảy ra lúc vừa thức dậy, hoặc khi đang chìm vào giấc ngủ. Không phải lần nào cũng có bóng đen, và không phải ai cũng có ảo giác.',
 'This is sleep paralysis. It can occur while waking up or while falling asleep. A shadow figure is not required, and hallucinations do not occur in every episode.'),
('Để hiểu nó, đừng hình dung toàn bộ bộ não bật lên cùng một lúc. Giấc ngủ có nhiều trạng thái, và các thành phần của ngủ với thức đôi khi có thể chồng lấn trong một thời gian ngắn.',
 'To understand it, do not picture the entire brain switching on at once. Sleep has several states, and features of sleep and wakefulness can briefly overlap.'),
('Trong đêm, chúng ta đi qua giấc ngủ không REM và giấc ngủ REM nhiều lần. REM là giai đoạn có chuyển động mắt nhanh, thường gắn với những giấc mơ sống động. Nó không đồng nghĩa với ngủ sâu.',
 'Across the night, we cycle through non-REM and REM sleep. REM involves rapid eye movements and is commonly associated with vivid dreaming. REM is not another name for deep sleep.'),
('Trong REM, trương lực của nhiều cơ vận động chủ ý giảm mạnh. Hệ thần kinh duy trì sự ức chế này, thay vì để cơ thể thực hiện mọi động tác đang diễn ra trong giấc mơ.',
 'During REM, the tone of many voluntary muscles is strongly reduced. The nervous system maintains this inhibition, rather than allowing the body to perform every movement occurring in a dream.'),
('Vì thế, mơ thấy mình chạy không nhất thiết khiến đôi chân chạy theo. Nhưng đây là lời giải thích đơn giản về một cơ chế phức tạp, không phải cơ thể bị tắt hoàn toàn.',
 'Dreaming that you are running therefore need not send your legs running. This is a simplified account of a complex mechanism. It does not mean the whole body has switched off.'),
('Khi bóng đè xảy ra, ý thức về xung quanh đã xuất hiện trong khi trạng thái giảm trương lực cơ của REM vẫn còn. Hai quá trình không chuyển trạng thái cùng một nhịp.',
 'In sleep paralysis, awareness of the surroundings is present while REM-related muscle atonia persists. These features have not completed their transition together.'),
('Bạn cố nhấc tay, nhưng ý muốn ấy chưa trở thành cử động như mong đợi. Hình minh họa dùng một cổng đóng để giải thích sự ức chế; trong cơ thể không có một chiếc khóa thật.',
 'You try to lift your hand, but the intention does not produce the movement you expect. Our diagram uses a closed gate to illustrate inhibition. There is no literal lock inside the body.'),
('Cơ hoành vẫn hoạt động để duy trì hô hấp, dù những cơ hỗ trợ hô hấp có thể bị ảnh hưởng. Cảm giác khó thở hoặc nặng ngực có thể xuất hiện; nó không có nghĩa một vật thể đang ngồi lên ngực bạn.',
 'The diaphragm continues working for breathing, although accessory respiratory muscles can be affected. Breathlessness or chest pressure may be felt. That sensation does not mean an object is sitting on your chest.'),
('Các cơn thường ngắn, từ vài giây đến vài phút, rồi khả năng cử động trở lại. Thời gian cảm nhận có thể dài hơn điều bạn mong đợi, nhất là khi đang sợ.',
 'Episodes are usually brief, lasting seconds to minutes before movement returns. Even a short interval can feel distressingly long when you are frightened.'),
('Mấu chốt là sự chồng lấn giữa ý thức đang thức và trạng thái cơ của REM. Đó là cách khoa học giải thích vì sao bạn có thể nhận ra căn phòng nhưng tạm thời chưa cử động được.',
 'The key is an overlap between waking awareness and REM muscle atonia. That explains how you can recognize the room while temporarily being unable to move.'),
('Vậy bóng người cạnh giường đến từ đâu?',
 'Then where does the figure beside the bed come from?'),
('Trong bóng đè, trải nghiệm giống giấc mơ có thể tồn tại cùng cảm giác đang tỉnh. Một người có thể thấy hình ảnh, nghe âm thanh, cảm nhận bị chạm, hoặc chỉ thấy chắc chắn rằng có ai đó trong phòng.',
 'During sleep paralysis, dream-like experiences can coexist with awareness. A person may see images, hear sounds, feel touch, or simply sense with conviction that someone else is in the room.'),
('Ở đây, bóng người trong hình là lớp minh họa cho cảm nhận chủ quan. Nó không phải một vị khách mà máy quay đã ghi được. Trải nghiệm rất thật với người đang trải qua, còn nguyên nhân cần được giải thích riêng.',
 'The figure shown here represents a subjective perception. It is not a visitor recorded by a camera. An experience can feel real while its cause still requires a separate explanation.'),
('Một số mô hình nghiên cứu đề xuất vai trò của những mạng lưới xử lý đe dọa và cảm xúc, trong đó có hạch hạnh nhân. Nhưng chưa thể kết luận vùng não này hoạt động mạnh và trực tiếp tạo ra mọi bóng đen.',
 'Some research models propose a role for networks involved in threat and emotion, including the amygdala. That does not establish that heightened activity in this one region directly creates every shadow figure.'),
('Cơ chế chính xác của các ảo giác vẫn đang được nghiên cứu. Nhiều hệ thống cảm giác, nhận thức về cơ thể và cảm xúc có thể tương tác. Một vùng sáng lên trên sơ đồ không phải bằng chứng chụp não của một cơn bóng đè.',
 'The exact mechanisms of these hallucinations remain under investigation. Sensation, body perception, and emotion may interact. A highlighted diagram is not a brain scan proving what happened during an episode.'),
('Bóng đè cũng khác với việc chỉ mơ thấy ác mộng. Điểm đặc trưng là cảm giác đã tỉnh nhưng không thể cử động ở ranh giới ngủ và thức. Không nên tự gán cùng một tên cho mọi trải nghiệm đáng sợ về đêm.',
 'Sleep paralysis also differs from simply having a nightmare. Its defining feature is awareness with an inability to move at the sleep-wake boundary. Not every frightening nighttime experience belongs to the same condition.'),
('Thiếu ngủ và lịch ngủ thất thường có liên quan đến bóng đè. Mối liên hệ ấy không có nghĩa bất kỳ người thức khuya nào cũng sẽ gặp, hay chỉ một yếu tố có thể giải thích mọi trường hợp.',
 'Insufficient sleep and irregular sleep schedules are associated with sleep paralysis. This does not mean everyone who stays up late will experience it, or that one factor explains every case.'),
('Một hướng thực tế là bảo vệ nhịp ngủ. NHS khuyên người lớn thường xuyên ngủ đủ từ bảy đến chín giờ, với giờ đi ngủ và thức dậy tương đối ổn định.',
 'A practical starting point is protecting a regular sleep routine. The NHS recommends regularly getting seven to nine hours of sleep and keeping reasonably consistent bedtime and waking hours.'),
('Nằm ngửa có thể làm bóng đè dễ xảy ra hơn. Đổi tư thế có thể hữu ích với một số người, nhưng không phải mẹo bảo đảm chấm dứt mọi cơn. Hiểu cơ chế cũng không thay thế đánh giá y tế khi cần.',
 'Sleeping on your back may make episodes more likely. Changing position may help some people, but it is not a guaranteed cure. Understanding the mechanism does not replace medical assessment when needed.'),
('Nếu các cơn lặp lại khiến bạn sợ đi ngủ, mất ngủ hoặc mệt mỏi ban ngày, hãy trao đổi với nhân viên y tế. Mục tiêu là tìm hiểu ảnh hưởng lên giấc ngủ và những vấn đề có thể đi kèm.',
 'If repeated episodes make you afraid to sleep, disrupt your rest, or leave you tired during the day, speak with a healthcare professional. The aim is to assess their impact and possible associated problems.'),
('Bóng đè đôi khi đi cùng chứng ngủ rũ, nhưng một cơn bóng đè không tự nó chẩn đoán bệnh này. Những triệu chứng khác và việc đánh giá của chuyên gia mới giúp phân biệt.',
 'Sleep paralysis can occur with narcolepsy, but an episode by itself does not diagnose that condition. Other symptoms and professional assessment help distinguish the possibilities.'),
('Trở lại căn phòng ban đầu. Cảm giác có bóng người tan đi, bàn tay cử động trở lại. Hình minh họa này diễn tả một cơn kết thúc; không phải một cách điều trị hay bằng chứng về người ở trong phòng.',
 'Return to the opening bedroom. The perceived figure fades and movement returns to the hand. This illustration shows an episode ending, not a treatment or evidence that a visitor was present.'),
('Điều đáng sợ nhất đôi khi là không hiểu chuyện gì đang xảy ra. Bóng đè cho thấy cảm giác tỉnh táo, vận động và trải nghiệm giấc mơ không phải lúc nào cũng đổi trạng thái cùng lúc.',
 'Sometimes the most frightening part is not understanding what is happening. Sleep paralysis shows that awareness, movement, and dream-like experience do not always change state together.'),
]

def main():
 for lang,col in [('vi',0),('en',1)]:
  base={'genre':'explainer','content_id':'sleep-paralysis-rem-overlap-2026-12-02','language':lang,
        'title':'Bóng đè: đã tỉnh, vì sao chưa cử động được?' if lang=='vi' else 'Sleep Paralysis: Awake, So Why Can You Not Move?',
        'caption':'Giải thích có nguồn y khoa; không thay thế chẩn đoán. Phòng ngủ và trải nghiệm chủ quan là minh họa gốc, không phải ca bệnh hay ảnh chụp não. Có giọng kể AI.' if lang=='vi' else 'Sourced sleep science, not a diagnosis. Original illustrative bedroom and subjective experiences, not a patient recording or brain scan. AI narration.',
        'sources':SOURCES,'video_format':'youtube','visual_style':'layered-cutout-explainer-v1',
        'voice':'Hải Đăng' if lang=='vi' else 'en-US-EmmaNeural','voice_profile':'explanatory',
        'retention':{'version':1,'tail_ms':1800,'hook_payoff':'Explain REM muscle atonia overlapping waking awareness; distinguish perceived presence from an observed intruder.',
                     'resolution':'The opening hand regains movement; hallucination models are bounded by evidence and repeated distress has a clinical next step.',
                     'voice_direction':'One calm explanatory storyteller, no horror performance or shouted dialogue. Natural pace and measured punctuation.'},
        'beats':[{'narration':pair[col],'pause_after_ms':240 if i in (0,12,13,23,25) else 140} for i,pair in enumerate(TEXT)]}
  (HERE/f'summary-{lang}.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n')
  for part,(a,b) in enumerate(((0,13),(13,26)),1):
   short={**base,'video_format':'tiktok','title':base['title']+f' — {part}/2','beats':base['beats'][a:b]}
   short['retention']={**base['retention'],'resolution':'Identify waking awareness overlapping REM atonia and answer why the hand cannot move.' if part==1 else base['retention']['resolution']}
   (HERE/f'short-{part}-{lang}.json').write_text(json.dumps(short,ensure_ascii=False,indent=2)+'\n')
 research=ROOT/'outputs/sleep-paralysis/research'
 specs=[('nhs.txt',SOURCES[0],'Official patient guidance, reviewed 2026-09-09. Symptoms, sleep routines and when to seek assessment.'),
        ('medline.txt',SOURCES[1],'NIH/NLM medical encyclopedia. REM transition, transient immobility, seconds-to-minutes episodes, associations; not a diagnosis.'),
        ('review.txt',SOURCES[2],'Sharpless 2016 full clinical review. REM atonia, preserved awareness, hallucinations not required, differential diagnosis.'),
        ('rem-review.txt',SOURCES[3],'Stefani and Högl 2021 full review. REM-wake dissociation, diaphragm/accessory-muscle distinction, sensations, sleep-related factors.'),
        ('hallucination-hypothesis.txt',SOURCES[4],'Jalal 2018 full theoretical account. Multiple brain systems and proposed neuropharmacology; not direct proof of universal amygdala causation.')]
 items=[]
 for file,url,scope in specs:
  content=(research/file).read_bytes();items.append({'cached_file':file,'url':url,'sha256':hashlib.sha256(content).hexdigest(),'scope':scope})
 (research/'source-ledger.json').write_text(json.dumps({'access_date':'2026-12-02','sources':items,'access_failures':['web search tool HTTP 404; primary pages retrieved directly','NINDS sleep overview HTTP 403; not cited'],'limits':['No current market-demand claim.','No images or passages copied from reference articles; original diagrams only.','Amygdala involvement is a proposed explanation, not an established single cause.']},ensure_ascii=False,indent=2)+'\n')
 print('Authored 26 bilingual beats and four exact-range portrait scripts.')

if __name__=='__main__':main()
