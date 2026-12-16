"""Bell's theorem and the loophole-free test (VI + EN). Sources/limits: outputs/bell/research/source-ledger.md."""
import json,sys
from pathlib import Path
SOURCES=['https://arxiv.org/abs/1508.05949','https://en.wikipedia.org/wiki/Bell%27s_theorem','https://en.wikipedia.org/wiki/Bell_test','https://en.wikipedia.org/wiki/Quantum_entanglement','https://en.wikipedia.org/wiki/CHSH_inequality']
VI=[
'Hai hạt cách nhau một ki-lô-mét rưỡi, và kết quả đo của chúng vẫn ăn khớp một cách kỳ lạ. Không có tín hiệu nào đi giữa chúng. Vậy chuyện gì đang xảy ra?',
'Hãy tạo ra một cặp hạt vướng víu và gửi mỗi hạt đi một hướng. Đo riêng từng hạt, ta chỉ thấy kết quả ngẫu nhiên, như tung đồng xu. Nhưng khi đặt hai danh sách kết quả cạnh nhau, chúng tương quan với nhau.',
'Einstein và các đồng nghiệp cho rằng có một lời giải thích đơn giản: mỗi hạt mang sẵn câu trả lời từ lúc xuất phát, như hai chiếc găng tay được bỏ vào hai hộp. Đó là thuyết biến số ẩn, hay hiện thực luận cục bộ: tính chất có sẵn, và không có ảnh hưởng nào nhanh hơn ánh sáng.',
'Năm 1964, John Bell đã biến cuộc tranh luận triết học thành một phép thử. Ông chứng minh rằng mọi lý thuyết cục bộ và hiện thực luận phải cho các tương quan thỏa một bất đẳng thức. Còn cơ học lượng tử dự đoán rằng bất đẳng thức đó bị vi phạm.',
'Dạng thường dùng là bất đẳng thức CHSH. Với hiện thực luận cục bộ, một đại lượng S không thể vượt quá hai. Cơ học lượng tử cho phép S lên tới hai nhân căn hai, khoảng hai phẩy tám ba. Chỉ cần đo S, ta biết thế giới theo cách nào.',
'Năm 1972, John Clauser thực hiện phép thử đầu tiên. Năm 1982, Alain Aspect cải tiến nó rõ rệt. Năm 2022, Clauser, Aspect và Anton Zeilinger nhận giải Nobel Vật lý. Nhưng mọi thí nghiệm trước năm 2015 vẫn cần thêm những giả định, gọi là kẽ hở.',
'Năm 2015, nhóm ở Delft đóng các kẽ hở cùng lúc. Họ dùng spin của hai electron đặt cách nhau một phẩy ba ki-lô-mét, chọn hướng đo ngẫu nhiên và rất nhanh. Qua hai trăm bốn mươi lăm lần thử, họ đo được S bằng hai phẩy bốn hai, cộng trừ không phẩy hai. Xác suất để một mô hình cục bộ cho kết quả như vậy chỉ là bốn phần trăm.',
'Kết quả loại bỏ nhiều lớp lý thuyết cục bộ hiện thực luận. Nhưng vướng víu không gửi được tin nhắn nhanh hơn ánh sáng, vì kết quả mỗi bên vẫn ngẫu nhiên. Nó mở đường cho truyền thông an toàn lượng tử, và chứng nhận số ngẫu nhiên. Vũ trụ không cục bộ như ta tưởng.']
EN=[
'Two particles, a kilometer and a half apart, and their measurement results still match in a strange way. No signal travels between them. So what is going on?',
'Make an entangled pair and send each particle in a different direction. Measure each one alone and the results look random, like coin flips. But put the two lists side by side and they are correlated.',
'Einstein and his colleagues thought there was a simple explanation: each particle carries its answer from the start, like two gloves placed in two boxes. That is hidden variables, or local realism: properties are pre-set, and nothing influences anything faster than light.',
'In 1964, John Bell turned a philosophical argument into an experiment. He proved that any theory that is local and realist must produce correlations that obey an inequality. Quantum mechanics predicts that this inequality is violated.',
'The usual form is the CHSH inequality. Under local realism, a quantity called S cannot exceed two. Quantum mechanics allows S up to two times the square root of two, about two point eight three. Just measure S, and you learn which way the world works.',
'In 1972, John Clauser ran the first test. In 1982, Alain Aspect improved it greatly. In 2022, Clauser, Aspect and Anton Zeilinger shared the Nobel Prize in Physics. But every experiment before 2015 still needed extra assumptions, called loopholes.',
'In 2015, a team at Delft closed the loopholes at the same time. They used the spins of two electrons placed one point three kilometers apart, with fast random choices of measurement. Over two hundred forty-five trials they measured S equal to two point four two, plus or minus zero point two. The probability that a local model gives a result this large is only about four percent.',
'The result rules out large classes of local realist theories. But entanglement cannot send a message faster than light, because each side still sees random results. It opens the way to quantum-secure communication and certified randomness. The universe is not as local as we thought.']
def summary(lang):
 T=VI if lang=='vi' else EN
 d={'genre':'explainer','content_id':f'bell-test-2026-12-16-{lang}','language':lang,'title':'Vướng víu lượng tử và định lý Bell' if lang=='vi' else "Quantum entanglement and Bell's theorem",
 'caption':'AI narration. Original schematic diagrams.','sources':SOURCES,'research_ledger':'outputs/bell/research/source-ledger.md','video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,
 'retention':{'version':1,'tail_ms':1200,'hook_payoff':'Distant particles correlate without signals; Bell tests show the world is not local realist.','resolution':'S = 2.42 ± 0.20 over 245 trials at 1.3 km.'},
 'beats':[{'narration':t,'pause_after_ms':350} for t in T]}
 if lang=='vi':d['voice']='Thanh Bình';d['voice_profile']='cosmic';d['narration_tempo']=1.05
 else:d['voice']='en-US-AndrewMultilingualNeural'
 return d
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for l in('vi','en'):(out/f'summary-{l}.json').write_text(json.dumps(summary(l),ensure_ascii=False,indent=2)+'\n')
 print({l:sum(len(t.split()) for t in (VI if l=='vi' else EN)) for l in('vi','en')})
