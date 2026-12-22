"""Why is the night sky dark? Olbers' paradox (VI + EN). Sources/limits: outputs/olbers/research/source-ledger.md.
Facts: Wikipedia Olbers' paradox (history, shell argument, finite age + redshift), Age of the universe (13.8 Gyr, Planck 2018), Cosmic microwave background (3000 K, 379,000 yr, 2.725 K)."""
import json,sys
from pathlib import Path
SOURCES=['https://en.wikipedia.org/wiki/Olbers%27_paradox','https://en.wikipedia.org/wiki/Age_of_the_universe','https://en.wikipedia.org/wiki/Cosmic_microwave_background','https://en.wikipedia.org/wiki/Observable_universe','https://en.wikipedia.org/wiki/Expansion_of_the_universe']
VI=[
'Vì sao bầu trời ban đêm tối? Nghe có vẻ ngớ ngẩn, nhưng nếu vũ trụ vô tận và tồn tại mãi mãi, đêm đáng lẽ phải sáng rực như bề mặt một ngôi sao.',
'Hãy tưởng tượng một vũ trụ tĩnh, đồng đều, có vô hạn ngôi sao. Nhìn theo bất kỳ hướng nào, tầm mắt của bạn cuối cùng cũng chạm vào bề mặt của một ngôi sao. Cả bầu trời sẽ chói như Mặt Trời.',
'Có thể tính bằng các lớp vỏ cầu. Lớp vỏ ở xa gấp đôi chứa nhiều sao gấp bốn lần, nhưng mỗi ngôi sao mờ đi bốn lần. Vậy mỗi lớp vỏ đóng góp cùng một lượng ánh sáng. Thêm vô hạn lớp, ta được ánh sáng vô hạn.',
'Câu hỏi này rất cũ. Năm 1610, Kepler đã đặt ra nó. Thế kỷ mười tám, Halley và de Chéseaux phát triển nó. Năm 1823, Heinrich Olbers mô tả nó, và tên ông gắn với nghịch lý, dù không phải người đầu tiên. Năm 1848, Edgar Allan Poe, trong tiểu luận Eureka, đoán rằng ánh sáng từ rất xa có thể chưa kịp đến nơi.',
'Năm 1858, Mädler công bố lời giải đầu tiên: vũ trụ có tuổi hữu hạn. Năm 1901, Kelvin đưa ra một lập luận toán học đầy đủ. Vũ trụ khoảng mười ba phẩy tám tỷ tuổi, nên ta chỉ thấy các ngôi sao đủ gần để ánh sáng kịp bay tới. Số sao nhìn thấy là hữu hạn, nên bầu trời không bao giờ vô hạn sáng.',
'Còn một lý do nữa. Ánh sáng cổ nhất xuất phát khi vũ trụ khoảng ba trăm bảy mươi chín nghìn năm tuổi, và nóng cỡ ba nghìn kelvin, như bề mặt một ngôi sao lạnh. Nhưng không gian giãn nở, kéo dài bước sóng của nó. Ngày nay, ánh sáng ấy chỉ còn hai phẩy bảy ba kelvin, là vi sóng với bước sóng cỡ milimét. Mắt người không thấy được.',
'Vậy lời giải đầy đủ gồm tuổi hữu hạn và sự dịch chuyển đỏ. Ngay cả khi vũ trụ tĩnh và có đủ sao, nó sẽ nóng dần lên, và sau khoảng mười lũy thừa hai mươi ba năm, sẽ đạt nhiệt độ bề mặt của một ngôi sao. Vũ trụ thật của chúng ta không như vậy.',
'Bóng tối ban đêm không phải là sự trống rỗng. Nó là bằng chứng rằng vũ trụ có một khởi đầu, và đang giãn nở. Lần tới ngước nhìn bầu trời đêm, hãy nhớ: khoảng tối giữa các vì sao chính là một dữ liệu vũ trụ học.']
EN=[
'Why is the night sky dark? It sounds silly, but if the universe were endless and had existed forever, night should blaze like the surface of a star.',
'Picture a static, uniform universe with infinitely many stars. Look in any direction, and your line of sight must eventually end on the surface of a star. The whole sky would be as bright as the Sun.',
'You can see it with shells. A shell twice as far away holds four times as many stars, but each star is four times dimmer. So every shell adds the same amount of light. Add infinitely many shells, and the light is infinite.',
'The question is old. Kepler posed it in 1610. In the eighteenth century Halley and de Chéseaux developed it. In 1823 Heinrich Olbers described it, and his name stuck, though he was far from the first. In 1848, Edgar Allan Poe, in his essay Eureka, guessed that light from very far away might not have reached us yet.',
'In 1858, Mädler published the first solution: the universe has a finite age. In 1901, Kelvin gave a full mathematical argument. The universe is about thirteen point eight billion years old, so we only see stars close enough for their light to have arrived. The number of visible stars is finite, so the sky is never infinitely bright.',
'There is a second reason. The oldest light left when the universe was about three hundred seventy-nine thousand years old, and about three thousand kelvin, like the surface of a cool star. But space expands, stretching its wavelength. Today that light is only two point seven three kelvin: microwaves, with wavelengths around a millimeter. Human eyes cannot see it.',
'So the full answer combines a finite age and redshift. Even a static universe with plenty of stars would heat up, and after about ten to the twenty-three years it would reach the surface temperature of a star. Our real universe is not like that.',
'The dark night is not emptiness. It is evidence that the universe had a beginning, and that it is expanding. Next time you look up at the night sky, remember: the darkness between the stars is itself cosmological data.']
def summary(lang):
 T=VI if lang=='vi' else EN
 d={'genre':'explainer','content_id':f'olbers-dark-night-2026-12-16-{lang}','language':lang,'title':'Vì sao bầu trời đêm tối? Nghịch lý Olbers' if lang=='vi' else "Why is the night sky dark? Olbers' paradox",
 'caption':'AI narration. Original schematic diagrams, not astronomical imagery.','sources':SOURCES,'research_ledger':'outputs/olbers/research/source-ledger.md','video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,
 'retention':{'version':1,'tail_ms':1200,'hook_payoff':'An endless eternal universe would blaze; the dark night proves a beginning.','resolution':'Finite age plus redshift: 13.8 Gyr and 379,000-year light now at 2.73 K.'},
 'beats':[{'narration':t,'pause_after_ms':350} for t in T]}
 if lang=='vi':d['voice']='Hải Đăng';d['voice_profile']='cosmic';d['narration_tempo']=1.05
 else:d['voice']='en-US-AndrewMultilingualNeural'
 return d
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for l in('vi','en'):(out/f'summary-{l}.json').write_text(json.dumps(summary(l),ensure_ascii=False,indent=2)+'\n')
 print({l:sum(len(t.split()) for t in (VI if l=='vi' else EN)) for l in('vi','en')})
