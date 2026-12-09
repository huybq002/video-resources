"""Original commissioned light-travel-time explainer; no current-trend claim."""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
SOURCES=['https://science.nasa.gov/exoplanets/what-is-a-light-year/',
 'https://science.nasa.gov/sun/facts/',
 'https://esawebb.org/news/weic2209/',
 'https://esawebb.org/images/weic2209a/',
 'https://arxiv.org/pdf/astro-ph/0609593']
TEXT=[
('Ảnh vũ trụ này được chụp ngày nay, nhưng không cho thấy mọi thiên hà như chúng đang tồn tại ngay lúc này. Có ánh sáng đã lên đường hàng tỷ năm trước. Vì sao nhìn xa lại thành nhìn về quá khứ?',
 'This picture was taken in our time, but it does not show every galaxy as it exists right now. Some of its light began travelling billions of years ago. Why does looking farther mean looking into the past?'),
('Hãy bắt đầu gần nhà. Ánh sáng từ bề mặt Mặt Trời cần khoảng tám phút hai mươi giây để tới Trái Đất. Tín hiệu ta nhận lúc này đã rời Mặt Trời trước đó, chứ không truyền đến tức thì.',
 'Start close to home. Light from the Sun’s surface takes about eight minutes and twenty seconds to reach Earth. The signal arriving now left the Sun earlier. It was not transmitted instantaneously.'),
('Trong chân không, ánh sáng đi khoảng ba trăm nghìn kilômét mỗi giây. Một năm ánh sáng là quãng đường nó đi trong một năm, không phải đơn vị thời gian. Khoảng cách càng lớn, việc chờ tín hiệu càng lâu.',
 'In a vacuum, light travels about three hundred thousand kilometres per second. A light-year is the distance it travels in one year, not a unit of time. Greater separation means a longer wait for the signal.'),
('Trong ví dụ giản lược, một ngôi sao cách ta bốn năm ánh sáng gửi ra một chớp sáng. Bốn năm sau ta mới nhận được chớp ấy. Những gì ngôi sao làm tiếp chưa thể nằm trong tín hiệu đang tới.',
 'In a simplified example, a star four light-years away sends out a flash. We receive that flash four years later. Whatever the star did next cannot yet be part of the signal arriving from that flash.'),
('Kính thiên văn không làm ánh sáng đi nhanh hơn. Nó gom thêm ánh sáng yếu để ta phân biệt những vật thể xa và mờ. Gương lớn hơn giúp đọc bức thư rõ hơn, không khiến bức thư đến sớm hơn.',
 'A telescope does not make light travel faster. It collects more faint light so we can distinguish distant objects. A larger mirror helps us read the letter more clearly. It does not make the letter arrive earlier.'),
('Bởi vậy, nếu ánh sáng đã đi mười tỷ năm, hình ta nhận là thông tin từ thời điểm phát sáng ấy. Đây là một ví dụ về thời gian nhìn ngược, không phải chuyến du hành đưa người quan sát về quá khứ.',
 'So if light has travelled for ten billion years, the image carries information from when that light was emitted. This is lookback time. It is not a journey that transports the observer into the past.'),
('Nhưng làm sao biết ánh sáng xa xôi đã đi bao lâu? Các nhà thiên văn phân tích phổ, tìm những mẫu vạch quen thuộc và đo độ dịch của chúng. Không thể chỉ nhìn một chấm đỏ rồi kết luận nó cổ xưa.',
 'But how do astronomers work out how long distant light has travelled? They analyse spectra, identify familiar patterns of lines and measure their shift. A red dot alone does not tell us that a galaxy is ancient.'),
('Trong vũ trụ giãn nở, bước sóng của ánh sáng truyền qua không gian có thể bị kéo dài. Tín hiệu ban đầu ở vùng tử ngoại hoặc khả kiến có thể tới kính dưới dạng hồng ngoại. Đó là một lý do Webb quan sát ở hồng ngoại.',
 'As the universe expands, the wavelength of light travelling through space can stretch. Light emitted in the ultraviolet or visible range can reach a telescope as infrared. That is one reason Webb observes in infrared.'),
('Kết hợp độ dịch đỏ với mô hình lịch sử giãn nở, ta suy ra thời gian ánh sáng đã đi. Khoảng cách hiện nay không đơn giản bằng thời gian ấy nhân tốc độ ánh sáng, vì không gian đã giãn nở trong suốt hành trình.',
 'Combining redshift with a model of expansion history gives a lookback time. The present-day distance is not simply that time multiplied by the speed of light. Space expanded during the journey.'),
('Trong ảnh trường sâu đầu tiên của Webb, cụm SMACS không bảy hai ba hiện ra như khoảng bốn phẩy sáu tỷ năm trước. Còn có sao gần và thiên hà nằm xa hơn. Một ảnh chứa nhiều khoảng cách, nhiều thời điểm phát sáng.',
 'In Webb’s first deep field, the cluster SMACS zero seven two three appears as it was about four point six billion years ago. There are also nearby stars and more distant galaxies. One image contains many distances and many emission times.'),
('Nhờ so sánh các quần thể thiên hà ở những thời kỳ khác nhau, ta nghiên cứu chúng hình thành và thay đổi ra sao. Đây không phải phim tua nhanh theo dõi cùng một thiên hà qua hàng tỷ năm. Chúng là các mẫu quan sát khác nhau.',
 'Comparing populations of galaxies at different epochs helps us study how galaxies form and change. This is not a time-lapse following the same galaxy across billions of years. These are different observed samples.'),
('Nhìn sâu là nhận những thông điệp cũ đang tới ở hiện tại. Muốn biết một thiên hà xa đang thế nào, ta phải chờ ánh sáng mới hơn đến nơi. Kính thiên văn mở một kho lưu trữ bằng ánh sáng, chứ không mở màn hình trực tiếp của toàn vũ trụ.',
 'Looking deep means receiving old messages in the present. To learn a distant galaxy’s later state, we must wait for newer light to arrive. A telescope opens an archive made of light, not a live screen showing the whole universe.')]
HEAD=[('Một ảnh, nhiều thời điểm','One image, many times'),('Nắng đến muộn hơn','Sunlight arrives later'),('Năm ánh sáng là khoảng cách','A light-year is a distance'),('Phát trước · nhận sau','Emit first · receive later'),('Gom sáng, không tăng tốc','More light, not more speed'),('Thông tin từ lúc phát sáng','Information from emission'),('Đọc dấu vết trong phổ','Read the spectrum'),('Không gian giãn · sóng dài ra','Space expands · waves stretch'),('Thời gian khác khoảng cách','Time is not present distance'),('Nhiều lớp quá khứ cùng ảnh','Layers of the past in one image'),('So sánh các quần thể','Compare different populations'),('Nhận quá khứ ở hiện tại','Receive the past in the present')]
SOURCE_MAP=[2,0,0,0,2,4,2,2,4,2,3,0]
RANGES=((0,6),(6,12))
def main():
 for lang,c in [('vi',0),('en',1)]:
  summary={'genre':'explainer','content_id':'lookback-time-2026-12-08','language':lang,
   'title':('Vì sao kính thiên văn nhìn xa cũng là nhìn về quá khứ?' if not c else 'Why Looking Deep Into Space Means Looking Back in Time'),
   'caption':'Original sourced light-travel-time explainer. Licensed Webb observation and original illustrative diagrams. AI narration.',
   'sources':SOURCES,'video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,
   'voice':'Hải Đăng' if not c else 'en-US-EmmaNeural','voice_profile':'science',
   'retention':{'version':1,'tail_ms':1700,
    'hook_payoff':'The received image carries the emission epoch because light travels at finite speed.',
    'resolution':'We receive past light now; present distance requires cosmic expansion and one deep field samples many epochs.',
    'voice_direction':'One calm curious narrator; clear pauses around emission versus reception and time versus distance; no horror delivery.'},
   'beats':[{'narration':t[c],'pause_after_ms':420 if i in (0,3,5,8,11) else 280} for i,t in enumerate(TEXT)]}
  (HERE/f'summary-{lang}.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
  for part,(a,b) in enumerate(RANGES,1):
   short={**summary,'video_format':'tiktok','beats':summary['beats'][a:b],'title':HEAD[a][c]}
   (HERE/f'short-{part}-{lang}.json').write_text(json.dumps(short,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
