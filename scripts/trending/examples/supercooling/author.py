"""Original two-chapter science narration with an explicit energy-budget ending."""
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
CONTENT_ID='supercooling-nucleation-and-heat-2026-12-02'
SOURCES=[
 'https://van.physics.illinois.edu/ask/listing/1618',
 'https://van.physics.illinois.edu/ask/listing/307315',
 'https://openstax.org/books/university-physics-volume-2/pages/1-5-phase-changes',
 'https://arxiv.org/abs/1609.05271',
]
RANGES=((0,16),(16,32))
TEXT=[
 ('Vì sao gõ nhẹ, nước bỗng hóa băng?',
  'Why can a gentle tap turn liquid water icy?'),
 ('Hãy hình dung một chai nước vừa lấy khỏi ngăn đá. Nước vẫn trong và còn chảy. Nhưng sau một cú chạm, những nhánh băng xuất hiện, rồi lan qua chai như một làn sương trắng.',
  'Picture a bottle just taken from a freezer. Its water is clear and still flows. After a disturbance, branches of ice appear and spread through the bottle like a white cloud.'),
 ('Điều kỳ lạ không phải cú gõ có phép thuật. Câu hỏi đầu tiên là: vì sao nước đã lạnh dưới không độ mà trước đó vẫn chưa đóng băng?',
  'The tap is not magic. The first question is why water colder than zero degrees Celsius had remained liquid in the first place.'),
 ('Đây là hiện tượng nước siêu lạnh: nước vẫn ở thể lỏng dưới nhiệt độ đông đặc cân bằng. Trong câu chuyện này, ta xét nước gần tinh khiết ở áp suất khí quyển thông thường.',
  'This is supercooling: water remaining liquid below its equilibrium freezing temperature. Here we are considering nearly pure water at ordinary atmospheric pressure.'),
 ('Nó không phải hiệu ứng Mpemba ngược. Mpemba thường nói đến việc mẫu ban đầu nóng hơn có thể nguội nhanh hơn trong những điều kiện nhất định. Bản ngược nói về quá trình làm nóng, không phải gõ chai để tạo băng.',
  'This is not the inverse Mpemba effect. The Mpemba effect concerns an initially hotter system cooling faster under particular conditions. Its inverse concerns anomalous heating, rather than tapping a bottle to start crystallization.'),
 ('Không độ là mốc cân bằng giữa băng và nước, chứ không phải công tắc bắt mọi phân tử lập tức xếp hàng. Dưới mốc ấy, băng có thể là trạng thái thuận lợi hơn mà nước vẫn tạm mắc lại ở thể lỏng.',
  'Zero degrees is an equilibrium boundary, not a switch ordering every molecule into place. Below it, ice can be the more favorable state while the water temporarily remains trapped as a liquid.'),
 ('Ở thể lỏng, các phân tử vẫn chuyển động và liên tục đổi láng giềng. Những cụm có trật tự có thể thoáng xuất hiện, rồi tan mất. Lạnh không có nghĩa chúng đã tạo được một tinh thể bền.',
  'In a liquid, molecules keep moving and changing neighbors. Briefly ordered clusters can appear and disappear. Being cold does not mean a stable ice crystal has already formed.'),
 ('Để bắt đầu, cần một mầm băng đủ bền để tiếp tục lớn lên. Tạo mầm là bước khó vượt qua; một cụm quá nhỏ có thể biến mất trước khi trở thành điểm khởi đầu cho tinh thể.',
  'Freezing needs an ice nucleus stable enough to keep growing. Nucleation is a barrier to getting started. A cluster that is too small can disappear before it becomes the beginning of a crystal.'),
 ('Một khi mầm ấy tồn tại, những phân tử xung quanh có thể gia nhập cấu trúc băng đã có. Giống như bắt đầu một hàng gạch khó hơn nối tiếp một hàng đã đặt đúng, dù phân tử không thật sự là những viên gạch.',
  'Once that nucleus exists, nearby molecules can join an existing ice structure. Starting a row is harder than extending one already laid out. That is an analogy, rather than a literal picture of molecular bricks.'),
 ('Bụi nhỏ và một số bề mặt có thể giúp băng bắt đầu hình thành. Chai sạch, ít hạt lơ lửng và thành chai ít khuyết tật có thể làm bước khởi đầu ấy khó hơn, giúp trạng thái siêu lạnh tồn tại lâu hơn.',
  'Small particles and some surfaces can help ice get started. A clean bottle with few suspended particles and fewer surface imperfections can make that first step harder, allowing supercooling to persist.'),
 ('Nhưng đừng hiểu là nước tinh khiết không bao giờ đông. Cũng không phải mọi chất hòa tan đều là hạt tạo mầm. Tạp chất dạng hạt, bề mặt và chất hòa tan không có cùng vai trò.',
  'Pure water can still freeze. Nor is every dissolved substance a nucleating particle. Suspended particles, container surfaces, and dissolved substances do not all play the same role.'),
 ('Khi chai bị rung hoặc chạm nhẹ, sự nhiễu động có thể giúp khởi phát tạo mầm. Chi tiết còn phụ thuộc chai, bề mặt và những gì có trong nước. Không có quy luật cứ gõ đủ mạnh là mọi chai đều đông.',
  'A disturbance can help initiate nucleation. The details depend on the container, its surfaces, and what is in the water. There is no rule that hitting harder will make every bottle freeze.'),
 ('Một cách minh họa cơ chế rõ hơn là cho nước siêu lạnh tiếp xúc một tinh thể băng có sẵn. Khi đó, ta đưa vào một điểm khởi đầu trực tiếp, thay vì tưởng cú gõ tự tạo ra cái lạnh.',
  'A clearer illustration is supercooled water contacting an existing ice crystal. This provides a direct starting point. The important change is the available nucleus, rather than cold somehow created by the tap.'),
 ('Từ điểm ấy, mạng tinh thể có thể phát triển nhanh. Những nhánh băng lan vào vùng nước còn lỏng; băng đã hình thành lại tạo chỗ cho phần tiếp theo phát triển. Không phải mọi phân tử đồng loạt đổi trạng thái trong một khoảnh khắc.',
  'From that starting point, the crystal network can grow rapidly. Branches extend into liquid water, and existing ice offers a structure for further growth. Every molecule does not change state simultaneously.'),
 ('Vì thế, màn hóa băng có hai điều kiện khác nhau: nước đã đủ lạnh từ trước, và quá trình tạo tinh thể vừa được khởi động. Cú chạm có thể kích hoạt bước thứ hai, nhưng không thay thế bước làm lạnh.',
  'The transformation therefore has two separate requirements: the water was already cold, and crystal growth has now started. A disturbance can trigger the second step. It does not replace the earlier cooling.'),
 ('Đó là lời giải cho cú gõ: trạng thái lỏng siêu lạnh đã sẵn sàng chuyển pha, chỉ còn thiếu một khởi đầu thuận lợi. Nhưng làn trắng chạy hết chai vẫn chưa chứng minh toàn bộ nước đã thành băng cứng.',
  'That explains the tap: a supercooled liquid was ready to change phase once a suitable start became available. But a white front crossing the bottle does not prove that every drop has become solid ice.'),
 ('Vì sao đóng băng lại làm nước ấm lên?',
  'Why does freezing make the remaining water warmer?'),
 ('Trong chai nước siêu lạnh vừa kết tinh, phần trắng đục có thể là các tinh thể băng nằm xen với nước lỏng. Nhìn giống một khối đã đông, nhưng bên trong có thể vẫn là hỗn hợp đá nhão.',
  'In a supercooled bottle that has just crystallized, the cloudy region can contain ice crystals mixed with liquid. It may look completely frozen while actually being a slush of ice and water.'),
 ('Khi nước chuyển thành băng, nó giải phóng nhiệt ẩn đông đặc. Hãy nhớ chiều này: băng tan cần hấp thụ năng lượng; nước đông lại giải phóng năng lượng. Hình thành băng không phải tự sản xuất thêm cái lạnh.',
  'Freezing releases latent heat. Remember the direction: melting ice absorbs energy, while freezing water releases energy. Making ice does not manufacture more cold.'),
 ('Trong giai đoạn kết tinh nhanh, lượng nhiệt vừa giải phóng làm phần nước còn lại ấm lên. Bởi vậy, nước đang siêu lạnh có thể tăng nhiệt về gần không độ trong lúc một phần của nó trở thành băng.',
  'During rapid crystallization, the released heat warms the remaining water. Supercooled water can therefore rise toward zero degrees Celsius while part of it is turning into ice.'),
 ('Khi hỗn hợp trở về gần nhiệt độ cân bằng, sự đông thêm bị hạn chế nếu nhiệt chưa được đưa ra ngoài. Băng và nước lỏng có thể cùng tồn tại. Mặt trước kết tinh đi rất nhanh, nhưng nhiệt vẫn cần đường thoát.',
  'Once the mixture approaches its equilibrium temperature, further freezing is limited unless heat can escape. Ice and liquid can coexist. A crystallization front can move quickly, but heat still needs a way out.'),
 ('Thử một phép tính lý tưởng. Với một ki lô gam nước ban đầu ở âm năm độ, cần khoảng hai mươi mốt ki lô jun để tăng lên không độ. Đông đặc hoàn toàn một ki lô gam nước giải phóng khoảng ba trăm ba mươi ba ki lô jun.',
  'Consider an idealized calculation. Warming one kilogram of water from minus five to zero degrees requires about twenty-one kilojoules. Freezing an entire kilogram releases about three hundred and thirty-three kilojoules.'),
 ('Chỉ cần khoảng sáu phần trăm khối lượng đông lại đã đủ cung cấp lượng nhiệt làm ấm ấy. Đây là ước tính bỏ qua chai và trao đổi nhiệt với môi trường, không phải kết quả đo của chai đang minh họa.',
  'Freezing only about six percent of the mass can supply that warming energy. This estimate ignores the container and heat exchange with the surroundings. It is a model calculation, not a measurement of this illustrated bottle.'),
 ('Muốn phần nước còn lại tiếp tục đông, môi trường phải lấy thêm nhiệt đi. Đó là công việc của ngăn đá khi quá trình làm lạnh tiếp tục, không phải công việc của một cú gõ thứ hai.',
  'For the remaining water to freeze, the surroundings must remove more heat. That is what continued cooling in a freezer can do. A second tap cannot perform that energy transfer.'),
 ('Điều này cũng giải thích vì sao có chai làm được, có chai không. Nước chưa xuống dưới mốc đông đặc thì không ở trạng thái siêu lạnh; chai đã có mầm từ sớm có thể đông ngay trong ngăn đá.',
  'This also explains why bottles behave differently. Water that has not cooled below its freezing point is not supercooled. A bottle containing an effective nucleus may already start freezing inside the freezer.'),
 ('Nhãn nước tinh khiết không bảo đảm thành công. Số hạt, bề mặt chai, lịch sử làm lạnh và mức siêu lạnh đều có thể khác. Vì vậy không nên biến một thời gian để tủ hay một cú gõ thành công thức đúng cho mọi chai.',
  'A purified-water label is not a guarantee. Particles, container surfaces, cooling history, and degree of supercooling can differ. One freezer time or one successful tap is not a universal recipe.'),
 ('Cũng đừng dùng độ trắng để đo phần trăm băng. Những tinh thể phân bố khắp chai làm tán xạ ánh sáng, khiến cả vùng trông đục. Băng xuất hiện ở khắp nơi không có nghĩa ở khắp nơi chỉ còn băng.',
  'Whiteness is not a measurement of the ice fraction. Crystals distributed through the bottle scatter light and make a broad region cloudy. Ice being present throughout does not mean that only ice remains throughout.'),
 ('Tốc độ mặt trước lan đi và thời gian đông cứng hoàn toàn là hai đại lượng khác nhau. Hình trong video chỉ minh họa trình tự; muốn biết một chai cụ thể đã đông bao nhiêu cần quan sát hoặc đo phù hợp.',
  'A crystal front crossing the bottle is not complete solidification. This is an illustration; the actual ice fraction requires measurement.'),
 ('Bây giờ nối ba mắt xích lại: ngăn đá đưa nước xuống dưới mốc cân bằng; một mầm bền khởi đầu cho tinh thể; rồi nhiệt ẩn giải phóng quyết định quá trình có thể tiếp tục đến đâu.',
  'Now connect the three steps: the freezer cools water below equilibrium; a stable nucleus starts crystal growth; and the release of latent heat limits how far freezing can proceed without further cooling.'),
 ('Vậy tại sao chai đang lỏng lại đổi trắng sau một cú chạm? Vì cái lạnh đã được tạo ra từ trước, còn cú chạm có thể giúp mở đường cho kết tinh. Nó không xóa đi năng lượng và không đóng băng toàn bộ chỉ bằng lực gõ.',
  'So why can a liquid bottle turn cloudy after a tap? The cooling happened earlier, and the disturbance can open a route to crystallization. It does not erase energy or turn the whole bottle solid through impact alone.'),
 ('Điều thú vị nằm ở hai câu hỏi mà ta thường gộp làm một: băng có phải trạng thái thuận lợi, và băng đã có cơ hội bắt đầu hay chưa? Nhiệt độ trả lời một phần; tạo mầm quyết định bước khởi đầu.',
  'The surprise comes from two questions we often confuse: is ice the favorable state, and has ice had a chance to get started? Temperature supplies part of the answer. Nucleation controls the beginning.'),
 ('Một cú gõ có thể mở đầu màn hóa băng. Nhưng để chai thực sự đông cứng, nhiệt vẫn phải được đưa ra ngoài. Thứ trông như phép thuật là sự gặp nhau của tạo mầm, phát triển tinh thể và bảo toàn năng lượng.',
  'A tap can begin the icy transformation. For the bottle to become fully solid, heat must still leave. What looks like magic is nucleation, crystal growth, and conservation of energy working together.'),
]

def main():
 assert len(TEXT)==32
 for lang,col in [('vi',0),('en',1)]:
  base={'genre':'explainer','content_id':CONTENT_ID,'language':lang,
   'title':'Nước siêu lạnh: một cú gõ, cả chai đã thành băng?' if lang=='vi' else 'Supercooled Water: Did One Tap Really Freeze the Whole Bottle?',
   'caption':'Giải thích vật lý bằng minh họa gốc. Không phải Mpemba ngược; chuyển trắng không đồng nghĩa đông cứng hoàn toàn. Số liệu tính toán là mô hình lý tưởng, không phép đo. Có giọng kể AI.' if lang=='vi' else 'Original physics illustrations. Supercooling is not the inverse Mpemba effect. Cloudiness does not establish complete freezing. Calculated values are idealized, not experimental measurements. AI narration.',
   'sources':SOURCES,'video_format':'youtube','visual_style':'layered-cutout-explainer-v1',
   'voice':'Hải Đăng' if lang=='vi' else 'en-US-EmmaNeural','voice_profile':'explanatory',
   'retention':{'version':1,'tail_ms':1800,
    'hook_payoff':'Explain the apparent tap-triggered transformation and distinguish rapid crystal spread from complete solidification.',
    'resolution':'Cold permits a metastable liquid, nucleation starts growth, latent heat warms the mixture; complete freezing requires further heat removal.',
    'voice_direction':'One curious, clear science storyteller; natural pace, no character exchanges or sensational shouting.'},
   'beats':[{'narration':pair[col],'pause_after_ms':280 if i in (0,15,16,23,28,31) else 160} for i,pair in enumerate(TEXT)]}
  (HERE/f'summary-{lang}.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n')
  for part,(a,b) in enumerate(RANGES,1):
   short={**base,'video_format':'tiktok','title':('Vì sao gõ chai, nước hóa băng?' if part==1 else 'Đóng băng làm nước ấm lên?') if lang=='vi' else ('Why Does a Tap Start Ice?' if part==1 else 'Why Does Freezing Warm Water?'),'beats':base['beats'][a:b]}
   short['retention']={**base['retention'],'hook_payoff':('Explain why a disturbance can start crystal growth in already-supercooled water.' if part==1 else 'Explain why rapidly crystallized water is often slush and complete freezing needs heat removal.'),'resolution':('A sufficiently cold liquid remains metastable until effective nucleation; a growing white front does not prove complete freezing.' if part==1 else base['retention']['resolution'])}
   (HERE/f'short-{part}-{lang}.json').write_text(json.dumps(short,ensure_ascii=False,indent=2)+'\n')
 print('Authored 32 bilingual beats; each portrait chapter answers its own question.')

if __name__=='__main__':main()
