# Giữ chân người xem: nguyên tắc và cách kiểm chứng

Nghiên cứu ngày 2026-11-28, nguồn gốc:

- YouTube Help, **Measure key moments for audience retention**:
  https://support.google.com/youtube/answer/9314415?hl=en
  Intro đo phần trăm còn xem sau 30 giây. YouTube khuyên khớp mở đầu với tiêu đề/
  thumbnail, thử cách mở khác và đưa nội dung hấp dẫn lên sớm. Dips có thể là đoạn
  người xem bỏ qua/rời đi; spikes có thể là xem lại/chia sẻ **hoặc nội dung khó hiểu**.
  Không suy diễn rằng mọi spike đều là thành công.
- TikTok for Business, **Creative Codes**, phần Structure/Hook:
  https://ads.tiktok.com/business/library/TikTok_CreativeCodes_May2023.pdf
  Nhấn mạnh các giây đầu, cấu trúc hook/body/close và suspense/surprise/emotion.
  Đây là hướng dẫn **quảng cáo**; áp dụng sang truyện/tóm tắt sách là giả thuyết
  biên tập, không phải cam kết tăng retention của video organic. Không lấy phần
  trăm hiệu quả quảng cáo làm kết quả cho kênh này.
- VieNeu: https://docs.vieneu.io/llms.txt và SDK local v3turbo đang cài.
  Cloud và local là sản phẩm khác nhau. Tham số style của v3turbo bị bỏ qua;
  sắc thái đến từ giọng tham chiếu. Không giả vờ có emotion tag theo từng câu.

## Quy tắc sản xuất mới

Một cue giọng đọc có thể kéo dài 10–20 giây; **không tương đương một shot**.
Viết shot list trước khi render: khoảng thời gian, nhân vật/vật thể, hành động,
asset và lý do chuyển cảnh. Góc crop/zoom/chớp mắt không tự nó là B-roll hay
hành động mới. Dùng cảnh vật chứng → phản ứng → quyết định → hậu quả. B-roll phải
cho người xem hiểu điều gì đó mà lời kể đang nói: tin nhắn, vật kỷ niệm, dấu chân,
đồng hồ, điều khoản, đường về nhà. Tránh footage phong cảnh không liên quan.

Mốc 3 giây cho visual hook và trần 7 giây/shot là **mặc định biên tập của dự án**,
không phải quy định nền tảng hoặc công thức chắc thắng. Cho phép emotional hold
đến 11 giây nếu ghi hold_reason và kiểm tra diễn xuất. Không cắt đều máy móc:
đoạn phát hiện có thể nhanh hơn; lời thú nhận và phản ứng cần thời gian thở.

Truyện: mở một câu hỏi/cái giá cụ thể; nhân vật muốn gì, mất gì; mỗi khúc tăng
căng thẳng phải thêm thông tin hoặc buộc lựa chọn. Twist trả lời câu hỏi mở đầu,
không chỉ tạo thêm bí ẩn. Sau twist phải có hành động giải quyết và kết quả thấy
được trên hình. Chốt câu cuối, hạ nhạc, giữ hình ít nhất 1,2 giây sau lời cuối.
Có thể giữ dư vị, nhưng không dùng cliffhanger thay cho cái kết đã hứa.

Giọng: viết voice_direction và voice_profile theo nội dung. Khi không bị khóa
bởi lựa chọn cụ thể, tool chọn trong catalogue local và ghi lý do. Đọc nội dung
căng thẳng tiết chế; không cố gào liên tục. Dùng câu ngắn, dấu câu và pause_after_ms
0–1500 ở ranh giới beat để tạo nhịp nghỉ thực trong WAV. Không tăng tốc giọng.
Hướng dẫn sắc thái là ý đồ đạo diễn, chưa phải đánh giá nghe hay bảo đảm diễn xuất.

## Riêng video sách (giữ phong cách hình và lời đã duyệt)

- TikTok mở bằng một nghịch lý/xung đột của đúng phần đang kể, thay lời chào/
  liệt kê tác giả dài. Phần nào cũng có một diễn biến và một kết quả riêng.
- YouTube đưa câu hỏi trung tâm/điểm hấp dẫn của hành trình vào 30 giây đầu;
  sau đó đi theo nhân quả, tránh kể một dãy sự kiện có cùng nhịp.
- Đổi minh họa trong cùng cue: toàn cảnh địa điểm → chi tiết có ý nghĩa →
  phản ứng nhân vật. Giữ bản đồ nơi chốn và nhân vật nhất quán. Một cú cận không
  thay thế việc vẽ đủ ngoại cảnh hay cho nhân vật làm đúng hành động.
- Mở câu hỏi nhỏ, trả lời khi đến đoạn sách tương ứng. Không bịa biến cố/
  lời thoại, không thêm giật gân sai sách, không treo mãi các câu hỏi chưa trả lời.
- Ở chỗ suy tư, giữ nhịp thở và hình có diễn biến tinh tế. Không hy sinh cảm xúc
  chỉ để đạt một số lượng cut. Chapters trên YouTube giúp tìm lại nội dung,
  không phải bằng chứng tự động cải thiện retention.

## Tool và đo lường

summary.retention={version:1,tail_ms:2000,...}; truyện có resolution/hook_payoff.
prepare thêm pause và đuôi hình vào WAV, cập nhật cue/word/scene time theo mẫu
thực, không kéo giãn giọng. render/verify kiểm edit-plan.json qua retention.py:
phủ hết timeline, hook, B-roll, shot quá dài, lặp liền nhau, cái kết và post-roll.
Kiểm cấu trúc không chứng minh bản vẽ có diễn xuất tốt; vẫn xem snapshot theo
shot, đầu/giữa/cuối tương tác và nghe duyệt bằng trình phát của người dùng.
Timing cut/caption trong cue hiện là ước tính, không phải forced alignment.

Sau khi đăng thủ công: ghi format, độ dài, hook và ngày đo; đọc đường cong
retention, thời gian xem trung bình, tỷ lệ xem hết và nguồn traffic. Với YouTube
đánh dấu đoạn tụt/spike để xem lại ngữ cảnh. So sánh video tương đương độ dài/
chủ đề/nguồn người xem. Thử một yếu tố mỗi lần (hook hoặc nhịp dựng), không kết
luận nhân quả từ vài lượt xem hay gọi hai lần đăng organic là A/B ngẫu nhiên.
Hiện chưa có số liệu đăng của bản sửa, nên chưa thể khẳng định retention tăng.

Helper xem lại: `python scripts/books/review_edits.py --project <project>` trích
một ảnh giữa **mỗi shot thực** trong edit-plan, thêm ba ảnh đoạn kết và ghi hash
MP4/shot list. Xem contact sheet và các ảnh kết; với động tác quan trọng xem thêm
đầu/chạm/kết thúc. Trích được ảnh không tự động có nghĩa hình đã được duyệt.

Cập nhật 2026-11-29: chủ kênh yêu cầu **caption ở bottom**. Dùng caption_layout.py,
không chuyển lên giữa hình vì vùng social-safe bảo thủ của renderer. Caption có
ngoại lệ riêng; các chữ khác vẫn kiểm layout. Xem nghiên cứu video YouTube cụ thể,
mốc quan sát và giới hạn ở [youtube-storytelling-2026-11-29.md](youtube-storytelling-2026-11-29.md).
