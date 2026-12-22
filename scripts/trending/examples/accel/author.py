"""The accelerating universe and dark energy (VI + EN). Sources/limits: outputs/accel/research/source-ledger.md."""
import json,sys
from pathlib import Path
SOURCES=['https://arxiv.org/abs/astro-ph/9805201','https://arxiv.org/abs/astro-ph/9812133','https://en.wikipedia.org/wiki/Accelerating_expansion_of_the_universe','https://en.wikipedia.org/wiki/Dark_energy','https://en.wikipedia.org/wiki/Type_Ia_supernova','https://en.wikipedia.org/wiki/Supernova_Cosmology_Project']
VI=[
'Năm 1998, hai nhóm nhà thiên văn muốn đo xem vũ trụ giãn nở chậm lại nhanh đến mức nào. Họ tìm thấy điều ngược lại: nó đang giãn nở nhanh dần.',
'Năm 1929, Edwin Hubble cho thấy vũ trụ đang giãn nở, không đứng yên. Hấp dẫn kéo mọi thứ lại gần nhau, nên người ta mong sự giãn nở sẽ chậm dần, giống quả bóng ném lên cao.',
'Để đo, họ dùng siêu tân tinh loại Ia. Đó là vụ nổ của một sao lùn trắng khi khối lượng vượt khoảng một phẩy bốn bốn lần Mặt Trời. Độ sáng cực đại của chúng khá nhất quán, nên đóng vai trò nến chuẩn: càng mờ, càng xa.',
'Hai nhóm độc lập, Supernova Cosmology Project và High-Z Supernova Search Team, đo hàng chục siêu tân tinh ở rất xa. Kết quả: chúng mờ hơn dự kiến. Trong nghiên cứu của nhóm High-Z, chúng ở xa hơn từ mười đến mười lăm phần trăm so với một vũ trụ mật độ thấp không có hằng số vũ trụ.',
'Cách giải thích phù hợp với dữ liệu là sự giãn nở đang tăng tốc. Phân tích của nhóm High-Z ưu tiên mô hình vũ trụ giãn nở mãi mãi, và loại bỏ một vũ trụ chỉ có vật chất thường ở mức bảy đến tám xích-ma. Nhóm Supernova Cosmology Project tìm ra xác suất chín mươi chín phần trăm rằng hằng số vũ trụ lớn hơn không.',
'Thứ gây ra gia tốc được gọi là năng lượng tối. Mô hình đơn giản nhất là hằng số vũ trụ, ký hiệu lambda, do Einstein đưa ra từ trước. Theo các ước tính hiện nay, năng lượng tối chiếm khoảng sáu mươi tám phần trăm tổng khối lượng và năng lượng của vũ trụ, vật chất tối hai mươi bảy phần trăm, vật chất thường chỉ năm phần trăm.',
'Năm 2011, Saul Perlmutter, Brian Schmidt và Adam Riess nhận giải Nobel Vật lý cho phát hiện này. Nhưng chúng ta vẫn chưa biết năng lượng tối thực sự là gì. Hằng số vũ trụ chỉ là mô hình đơn giản nhất phù hợp với dữ liệu.',
'Vậy phần lớn vũ trụ là thứ ta chưa gọi được tên. Và nó đang kéo vũ trụ giãn ra nhanh hơn từng ngày. Ánh sáng từ một vụ nổ sao xa xôi đã cho ta biết điều đó.']
EN=[
'In 1998, two teams of astronomers set out to measure how quickly the expansion of the universe was slowing down. They found the opposite: it is speeding up.',
'In 1929, Edwin Hubble showed that the universe is expanding, not standing still. Gravity pulls everything together, so people expected the expansion to slow, like a ball thrown upward.',
'To measure it, they used Type Ia supernovae. These are the explosions of white dwarfs that pass about one point four four times the mass of the Sun. Their peak brightness is fairly consistent, so they work as standard candles: the dimmer, the farther.',
'Two independent teams, the Supernova Cosmology Project and the High-Z Supernova Search Team, measured dozens of very distant supernovae. The result: they were fainter than expected. In the High-Z team\'s study, they were ten to fifteen percent farther than in a low-density universe with no cosmological constant.',
'The explanation that fits is accelerating expansion. The High-Z analysis favored a universe that expands forever, and ruled out a universe of ordinary matter alone at the seven to eight sigma level. The Supernova Cosmology Project found a ninety-nine percent probability that the cosmological constant is greater than zero.',
'Whatever drives the acceleration is called dark energy. The simplest model is the cosmological constant, lambda, which Einstein introduced long before. By current estimates, dark energy makes up about sixty-eight percent of the universe\'s total mass and energy, dark matter twenty-seven percent, and ordinary matter only five percent.',
'In 2011, Saul Perlmutter, Brian Schmidt and Adam Riess received the Nobel Prize in Physics for the discovery. But we still do not know what dark energy really is. The cosmological constant is just the simplest model that fits the data.',
'So most of the universe is something we cannot yet name. And it is pulling the universe apart faster every day. Light from an exploding star, very far away, told us so.']
def summary(lang):
 T=VI if lang=='vi' else EN
 d={'genre':'explainer','content_id':f'accelerating-universe-2026-12-16-{lang}','language':lang,'title':'Vũ trụ giãn nở nhanh dần: năng lượng tối' if lang=='vi' else 'The accelerating universe and dark energy',
 'caption':'AI narration. Original schematic diagrams, not real data.','sources':SOURCES,'research_ledger':'outputs/accel/research/source-ledger.md','video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,
 'retention':{'version':1,'tail_ms':1200,'hook_payoff':'Expansion is speeding up; distant supernovae revealed dark energy.','resolution':'68% dark energy, 27% dark matter, 5% ordinary matter; Nobel 2011.'},
 'beats':[{'narration':t,'pause_after_ms':350} for t in T]}
 if lang=='vi':d['voice']='Hải Đăng';d['voice_profile']='cosmic';d['narration_tempo']=1.05
 else:d['voice']='en-US-AndrewMultilingualNeural'
 return d
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for l in('vi','en'):(out/f'summary-{l}.json').write_text(json.dumps(summary(l),ensure_ascii=False,indent=2)+'\n')
 print({l:sum(len(t.split()) for t in (VI if l=='vi' else EN)) for l in('vi','en')})
