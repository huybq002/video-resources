"""Bell test picture via Remotion (scene set 'bell')."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import frame_dragging_remotion as base
VI={'decimal':',','hookTitle':'Hai hạt, không tín hiệu, vẫn ăn khớp','hookDist':'cách nhau 1,3 km','hookNoSig':'không có tín hiệu nào đi giữa chúng',
 'pairTitle':'Một cặp hạt vướng víu','pairA':'kết quả đo, từng bên','pairSame':'đặt hai danh sách cạnh nhau: trùng khớp','pairRand':'mỗi bên riêng lẻ: ngẫu nhiên 50/50',
 'glTitle':'Giả thuyết cũ: hiện thực luận cục bộ','glA':'hộp A','glB':'hộp B','glPre':'đáp án có sẵn từ lúc xuất phát','glRule':'không ảnh hưởng nào nhanh hơn ánh sáng',
 'bellWho':'John Bell biến tranh luận thành phép thử','bellLocal':'Cục bộ + hiện thực luận|tương quan ≤ giới hạn','bellQM':'Cơ học lượng tử|vi phạm giới hạn đó','bellTest':'Chỉ cần đo để biết ai đúng',
 'chTitle':'Bất đẳng thức CHSH','chLocal':'giới hạn cục bộ','chQuantum':'giới hạn lượng tử',
 'hsTitle':'Từ lý thuyết đến thí nghiệm','t1y':'1972','t1':'Clauser:|phép thử đầu tiên','t2y':'1982','t2':'Aspect:|cải tiến rõ rệt','t3y':'2022','t3':'Nobel Vật lý:|Clauser, Aspect, Zeilinger','t4y':'Trước 2015','t4':'Vẫn còn kẽ hở|(cần thêm giả định)',
 'dlTitle':'Delft 2015: đóng các kẽ hở cùng lúc','dlDist':'1,3 km, spin electron','dlTrials':'lần thử','dlBound':'giới hạn 2','dlP':'p = 0,039: xác suất mô hình cục bộ cho kết quả như vậy',
 'ouTitle':'Thế giới không cục bộ như ta tưởng','ouNo':'nhưng không gửi được tin nhắn nhanh hơn ánh sáng','ouApp':'→ truyền thông an toàn lượng tử, chứng nhận số ngẫu nhiên'}
EN={'decimal':'.','hookTitle':'Two particles, no signal, still in step','hookDist':'1.3 km apart','hookNoSig':'no signal passes between them',
 'pairTitle':'An entangled pair','pairA':'measurement results, each side','pairSame':'put the two lists side by side: they match','pairRand':'each side alone: random 50/50',
 'glTitle':'The old idea: local realism','glA':'box A','glB':'box B','glPre':'answers fixed from the start','glRule':'no influence faster than light',
 'bellWho':'John Bell turns the debate into a test','bellLocal':'Local + realist|correlations ≤ a limit','bellQM':'Quantum mechanics|violates that limit','bellTest':'Just measure to find out who is right',
 'chTitle':'The CHSH inequality','chLocal':'local limit','chQuantum':'quantum limit',
 'hsTitle':'From theory to experiment','t1y':'1972','t1':'Clauser:|first test','t2y':'1982','t2':'Aspect:|major improvement','t3y':'2022','t3':'Nobel Prize in Physics:|Clauser, Aspect, Zeilinger','t4y':'Before 2015','t4':'Loopholes remain|(extra assumptions)',
 'dlTitle':'Delft 2015: closing the loopholes at once','dlDist':'1.3 km, electron spins','dlTrials':'trials','dlBound':'bound 2','dlP':'p = 0.039: chance a local model gives a result this large',
 'ouTitle':'The universe is not as local as we thought','ouNo':'but no message travels faster than light','ouApp':'→ quantum-secure communication, certified randomness'}
TR=[{'kind':'slide-left','frames':14,'reason':'From the puzzle to the entangled pair.'},
    {'kind':'fade','frames':18,'reason':'From the pair to Einstein\'s explanation.'},
    {'kind':'wipe','frames':16,'reason':'From the explanation to Bell\'s test of it.'},
    {'kind':'slide-left','frames':14,'reason':'From Bell\'s idea to the CHSH number.'},
    {'kind':'fade','frames':18,'reason':'From the number to the experiments.'},
    {'kind':'slide-up','frames':16,'reason':'From the history to the loophole-free result.'},
    {'kind':'fade','frames':20,'reason':'Return to the pair for the close.'}]
base.CFG.update(labels={'vi':VI,'en':EN},trans=TR,sceneSet='bell')
render=base.render;still=base.still;build=base.build
if __name__=='__main__':
    a=sys.argv
    if a[1]=='still':still(a[2],int(a[3]),a[4])
    else:render(a[1],a[2] if len(a)>2 else 'vi',a[3] if len(a)>3 else 'youtube')
