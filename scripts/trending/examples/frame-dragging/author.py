"""Frame-dragging demo (VI ~30s). Numbers: Everitt et al. 2011 arXiv:1105.3456; ergosphere: Kerr geometry (Wikipedia Ergosphere)."""
import json
from pathlib import Path
HERE=Path(__file__).parent
SOURCES=['https://arxiv.org/abs/1105.3456','https://arxiv.org/abs/1603.09674','https://en.wikipedia.org/wiki/Ergosphere','https://en.wikipedia.org/wiki/Frame-dragging']
TEXT=[
('Một hố đen đang quay không chỉ bẻ cong không gian. Nó còn xoắn cả không-thời gian quanh mình, kéo mọi thứ lại gần quay theo.',),
('Hiện tượng đó gọi là kéo theo hệ quy chiếu. Năm 1918, Lense và Thirring tính ra rằng vật thể quay làm lệch quỹ đạo lân cận theo chiều quay.',),
('Càng gần hố đen, sức kéo càng mạnh. Trong vùng ergosphere, không gì đứng yên nổi, kể cả ánh sáng cũng buộc phải quay cùng.',),
('Ngay Trái Đất cũng kéo, nhưng rất yếu. Gravity Probe B đo được khoảng ba mươi bảy phần nghìn giây cung mỗi năm, khớp dự đoán trong sai số.',)]
HEAD=['Hố đen quay xoắn không-thời gian','Lense–Thirring: quỹ đạo bị kéo lệch','Ergosphere: không gì đứng yên','Trái Đất kéo rất yếu: Gravity Probe B']
def main():
 d={'genre':'explainer','content_id':'frame-dragging-demo-2026-12-14','language':'vi','title':'Kéo theo hệ quy chiếu — bản demo','caption':'AI narration. Original schematic diagrams, not telescope imagery.','sources':SOURCES,'video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,'voice':'Hải Đăng','voice_profile':'science','retention':{'version':1,'tail_ms':1200,'hook_payoff':'Rotation drags spacetime; strongest in the ergosphere, measurable weakly at Earth.','resolution':'Earth drags weakly; Gravity Probe B measured -37.2+-7.2 mas/yr against a -39.2 prediction.'},'beats':[{'narration':t[0],'pause_after_ms':300} for t in TEXT]}
 (HERE/'summary-vi.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
