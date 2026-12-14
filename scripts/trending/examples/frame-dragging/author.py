"""Frame-dragging demo (VI ~30s). Numbers: Everitt et al. 2011 arXiv:1105.3456; ergosphere: Kerr geometry (Wikipedia Ergosphere)."""
import json
from pathlib import Path
HERE=Path(__file__).parent
SOURCES=['https://arxiv.org/abs/1105.3456','https://arxiv.org/abs/1603.09674','https://en.wikipedia.org/wiki/Ergosphere','https://en.wikipedia.org/wiki/Frame-dragging']
TEXT=[
('Có một nơi, đứng yên là điều không thể. Ngay cạnh một hố đen đang quay, chính không-thời gian bị kéo xoay theo.',),
('Hiện tượng ấy gọi là kéo theo hệ quy chiếu. Năm 1918, Lense và Thirring tính ra rằng một vật đang quay làm quỹ đạo gần nó lệch dần theo chiều quay.',),
('Càng gần hố đen, sức kéo càng mạnh. Trong vùng ergosphere, không động cơ nào giữ bạn đứng yên so với các ngôi sao xa, và ánh sáng cũng buộc phải quay cùng.',),
('Trái Đất cũng kéo, nhưng cực yếu. Vệ tinh Gravity Probe B đo hướng con quay trôi khoảng ba mươi bảy phần nghìn giây cung mỗi năm, so với dự đoán ba mươi chín, sai số khoảng mười chín phần trăm.',)]
HEAD=['Đứng yên là điều không thể','Lense–Thirring: quỹ đạo bị kéo lệch','Ergosphere: không gì đứng yên','Trái Đất kéo cực yếu: Gravity Probe B']
def main():
 d={'genre':'explainer','content_id':'frame-dragging-demo-2026-12-14','language':'vi','title':'Kéo theo hệ quy chiếu — bản demo','caption':'AI narration. Original schematic diagrams, not telescope imagery.','sources':SOURCES,'research_ledger':'outputs/frame-dragging/research/source-ledger.md','video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,'voice':'Hải Đăng','voice_profile':'cosmic','retention':{'version':1,'tail_ms':1200,'hook_payoff':'Rotation drags spacetime; strongest in the ergosphere, measurable weakly at Earth.','resolution':'Earth drags weakly; Gravity Probe B measured -37.2+-7.2 mas/yr against a -39.2 prediction.'},'beats':[{'narration':t[0],'pause_after_ms':300} for t in TEXT]}
 (HERE/'summary-vi.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
