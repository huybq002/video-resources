"""Frame-dragging full edition (VI + EN, ~95 s). Every claim is traced in outputs/frame-dragging/research/source-ledger.md.
Numbers: Everitt et al. 2011 arXiv:1105.3456 (GP-B); Ciufolini et al. 2016 arXiv:1603.09674 (LAGEOS/LARES); Cui, Zhang, Chen 1998 astro-ph/9710352;
Cui et al. 2023 arXiv:2310.09015 (M87 jet precession); Penrose process / Blandford-Znajek / Kerr / Ergosphere via Wikipedia (secondary)."""
import json,sys
from pathlib import Path
SOURCES=['https://arxiv.org/abs/1105.3456','https://arxiv.org/abs/1603.09674','https://arxiv.org/abs/astro-ph/9710352','https://arxiv.org/abs/2310.09015','https://en.wikipedia.org/wiki/Penrose_process','https://en.wikipedia.org/wiki/Blandford%E2%80%93Znajek_process','https://en.wikipedia.org/wiki/Ergosphere','https://en.wikipedia.org/wiki/Frame-dragging']
VI=[
'Có một nơi, đứng yên là điều không thể. Ngay cạnh một hố đen đang quay, chính không-thời gian bị kéo xoay theo.',
'Hiện tượng ấy gọi là kéo theo hệ quy chiếu. Theo thuyết tương đối rộng, vật đang quay còn kéo không-thời gian xoay theo. Năm 1918, Lense và Thirring tính ra rằng một vật đang quay làm quỹ đạo gần nó lệch dần theo chiều quay.',
'Năm 1963, Roy Kerr tìm ra nghiệm chính xác cho hố đen đang quay. Quanh chân trời sự kiện của nó có một vùng gọi là ergosphere. Trong vùng này, không động cơ nào giữ bạn đứng yên so với các ngôi sao xa, và ánh sáng cũng buộc phải quay cùng. Nhưng vùng này nằm ngoài chân trời sự kiện, nên vẫn thoát ra được.',
'Năm 1969, Roger Penrose chỉ ra một khả năng: một vật lao vào ergosphere rồi tách làm hai. Một mảnh rơi vào hố đen với năng lượng âm, mảnh còn lại bay ra với nhiều năng lượng hơn lúc đầu. Phần dư lấy từ chính chuyển động quay của hố đen. Trong trường hợp lý tưởng nhất, mảnh bay ra có thể lời tối đa khoảng hai mươi phẩy bảy phần trăm khối lượng của vật.',
'Năm 1977, Blandford và Znajek đề xuất một cơ chế khác: từ trường quanh hố đen quay rút năng lượng quay của nó để phóng ra các tia phản lực. Năm 2023, một nhóm thiên văn báo cáo tia phản lực của thiên hà M87 lắc theo chu kỳ khoảng mười một năm, và gợi ý rằng hố đen quay đang kéo theo đĩa vật chất nghiêng quanh nó.',
'Trái Đất cũng kéo, nhưng cực yếu. Vệ tinh Gravity Probe B, phóng năm 2004, mang bốn con quay trên quỹ đạo cực cao sáu trăm bốn mươi hai ki-lô-mét, luôn nhắm vào ngôi sao IM Pegasi. Hướng con quay trôi khoảng ba mươi bảy phần nghìn giây cung mỗi năm, so với dự đoán ba mươi chín, sai số khoảng mười chín phần trăm. Các phép đo bằng vệ tinh LAGEOS và LARES cũng khớp với lý thuyết, trong sai số khoảng năm phần trăm.',
'Không-thời gian không chỉ cong. Nó còn bị cuốn xoay, và quanh một hố đen đang quay, mọi thứ đều phải quay theo.']
EN=[
'There is a place where standing still is impossible. Right beside a spinning black hole, spacetime itself is dragged around.',
'This is called frame dragging. According to general relativity, a spinning body also drags spacetime around with it. In 1918, Lense and Thirring calculated that a spinning body drags nearby orbits along in its direction of rotation.',
'In 1963, Roy Kerr found the exact solution for a spinning black hole. Around its event horizon lies a region called the ergosphere. Inside it, no engine can hold you still relative to the distant stars, and even light is forced to circle with it. But it lies outside the event horizon, so escape is possible.',
'In 1969, Roger Penrose pointed out that an object could dive into the ergosphere and split in two. One piece falls into the black hole with negative energy, and the other flies out with more energy than the object started with. The surplus is taken from the black hole\'s own rotation. In the best case, the escaping piece can gain at most about twenty point seven percent of the object\'s mass.',
'In 1977, Blandford and Znajek proposed another mechanism: magnetic fields around a spinning black hole tap its rotation to launch powerful jets. In 2023, astronomers reported that the jet of the galaxy M87 wobbles with a period of about eleven years, and suggested that a spinning black hole is dragging a tilted disk of matter around it.',
'Earth drags too, but extremely weakly. The Gravity Probe B satellite, launched in 2004, carried four gyroscopes in a polar orbit six hundred forty-two kilometers high, always pointed at the star IM Pegasi. The gyroscopes drifted about thirty-seven milliarcseconds a year, against a prediction of thirty-nine, an error of about nineteen percent. Measurements with the LAGEOS and LARES satellites also agree with the theory, within about five percent.',
'Spacetime does not only curve. It is also swept around, and near a spinning black hole, everything must turn with it.']
def summary(lang):
 T=VI if lang=='vi' else EN
 d={'genre':'explainer','content_id':f'frame-dragging-full-2026-12-15-{lang}','language':lang,'title':'Kéo theo hệ quy chiếu: hố đen quay xoắn không-thời gian' if lang=='vi' else 'Frame dragging: how a spinning black hole twists spacetime',
 'caption':'AI narration. Original schematic diagrams, not telescope imagery.','sources':SOURCES,'research_ledger':'outputs/frame-dragging/research/source-ledger.md','video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,
 'retention':{'version':1,'tail_ms':1200,'hook_payoff':'Rotation drags spacetime; strongest in the ergosphere, where energy can be extracted and jets launched.','resolution':'Even Earth drags weakly: Gravity Probe B -37.2+-7.2 mas/yr vs -39.2 predicted.'},
 'beats':[{'narration':t,'pause_after_ms':350} for t in T]}
 if lang=='vi':d['voice']='Hải Đăng';d['voice_profile']='cosmic'
 return d
if __name__=='__main__':
 out=Path(sys.argv[1])
 for l in('vi','en'):(out/f'summary-{l}.json').write_text(json.dumps(summary(l),ensure_ascii=False,indent=2)+'\n')
