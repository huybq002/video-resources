"""30-40 s curiosity-gap Shorts teaser for the accelerating-universe video (VI + EN). See AGENTS.md Shorts rule."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import author as A
VI=[
'Vũ trụ lẽ ra phải giãn nở chậm dần. Hấp dẫn kéo mọi thứ lại gần nhau mà. Nhưng năm 1998, các nhà thiên văn tìm thấy điều ngược lại.',
'Họ đo những vụ nổ sao ở rất xa, loại có độ sáng gần như giống nhau. Và chúng mờ hơn dự kiến. Hai nhóm độc lập cùng thấy điều đó.',
'Mờ hơn nghĩa là xa hơn. Xa hơn khoảng mười đến mười lăm phần trăm so với một vũ trụ không có năng lượng tối. Có điều gì đó đang kéo vũ trụ giãn ra nhanh dần.',
'Theo các ước tính hiện nay, thứ đó chiếm khoảng sáu mươi tám phần trăm vũ trụ. Và đến nay, chưa ai biết nó thực sự là gì.',
'Chỉ một vụ nổ sao xa xôi đã tiết lộ điều đó. Xem video đầy đủ để biết bằng cách nào.']
EN=[
'The universe should be slowing down. Gravity pulls everything together, right? But in 1998, astronomers found the exact opposite.',
'They measured exploding stars, very far away, the kind with almost identical brightness. And those stars were fainter than expected. Two independent teams saw it.',
'Fainter means farther. About ten to fifteen percent farther than a universe without dark energy. Something is pushing the universe apart faster and faster.',
'By current estimates, that something makes up about sixty-eight percent of the universe. And to this day, nobody knows what it really is.',
'One distant exploding star gave it away. Watch the full video to see how.']
def summary(lang):
 d=A.summary(lang);T=VI if lang=='vi' else EN
 d['content_id']=d['content_id'].replace('accelerating-universe','accelerating-universe-teaser')
 d['title']=('[Short] '+d['title'])
 d['retention']={'version':1,'tail_ms':1200,'hook_payoff':'Universe speeds up instead of slowing: curiosity gap to the long video.','resolution':'Points viewer to the full video.'}
 d['beats']=[{'narration':t,'pause_after_ms':200} for t in T]
 if lang=='vi':d['narration_tempo']=1.0
 return d
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for l in('vi','en'):(out/f'summary-{l}.json').write_text(json.dumps(summary(l),ensure_ascii=False,indent=2)+'\n')
 print({l:sum(len(t.split()) for t in (VI if l=='vi' else EN)) for l in('vi','en')})
