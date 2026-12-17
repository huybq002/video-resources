# Sửa và kiểm tra video thông báo – sự chú ý, 2026-12-01

Bản cũ bị loại vì hình xuất phát từ một phòng và chuỗi tư thế chung, thay vì hành động
cụ thể của câu chuyện. Việc chạy qua lint/render trước đó không chứng minh chất lượng
đạo diễn. Nhật ký lỗi và từng vòng sửa: [director-rejection](2026-12-01-director-rejection.md).

Đã dựng lại 28 cảnh cho mỗi bản: tay dò dòng → điện thoại báo nhưng không được chạm →
mất vị trí đọc → câu hỏi chưa được trả lời → giải thích cơ chế/phạm vi bằng chứng →
tắt thông báo không thiết yếu nhưng giữ liên hệ khẩn → nhận ra xao nhãng → quay lại dòng.
Nhân vật ngồi nghiêng, bàn/ghế và điểm tiếp xúc bút được vẽ riêng; cảnh thao tác có
trạng thái trước, tiếp xúc và sau. Màu tài liệu, suy nghĩ, thiết bị và bằng chứng có
vai trò nhất quán. Hai tỷ lệ có bố cục riêng. Giữ nguyên narration vi/en đã duyệt.

Các vòng native đầu vẫn thất bại vì cảnh đứng hình; đã giữ log, sửa hành động thật rồi
render lại. English portrait cần thêm hai vòng sửa khoảng nghỉ ở cảnh nhận ra xao nhãng,
sau đó thêm một vòng đưa hai nhãn vào vùng an toàn của nền tảng. Không nới bộ phát hiện.
Bản vi ngang đã qua kiểm tra ở v3 được giữ nguyên file trong bộ v5.

Kết quả kiểm tra độc lập trên đúng file cuối:

| Bản | Kích thước | Thời lượng | Ảnh hành động | Đứng hình / đen | Cảnh báo layout / craft |
|---|---|---|---|---|---|
| vi / youtube | 1920×1080 | 100.252s | 148 | 0 / 0 | 0 / 35 |
| vi / tiktok | 1080×1920 | 100.252s | 153 | 0 / 0 | 0 / 51 |
| en / youtube | 1920×1080 | 122.404s | 152 | 0 / 0 | 0 / 0 |
| en / tiktok | 1080×1920 | 122.404s | 152 | 0 / 0 | 0 / 1 |

Cả bốn video được FFmpeg giải mã toàn bộ không báo lỗi, kiểm tra nguồn/receipt/ảnh trích
khớp hash, kiểm tra delivery qua; WAV nguồn giống bản trước và giống nhau giữa hai tỷ lệ.
Có MP4, MP3, MP4/MP3 và WebM/Opus. 24 regression tests qua; git diff --check qua.
Đã xem toàn bộ sheet cảnh và chuỗi ảnh hành động của cả bốn bản; đây là xem ảnh trích
có thứ tự, không phải khẳng định đã nghe hoặc xem liên tục video ở tốc độ thực.

Minh bạch: craft warnings là line_unread (thời gian đọc phụ đề); vi ngang 35, vi dọc 51,
en ngang 0, en dọc 1. Một phụ đề en dọc 3 từ chỉ hiện khoảng 1 giây. Không đổi tốc độ
lời dẫn để xóa cảnh báo. Timing trong cue vẫn ước lượng, chưa forced alignment.
Diễn xuất vẫn đổi giữa các hình tư thế, chưa mềm như hoạt hình khung xương; nhiều cảnh
còn mang tính sơ đồ và nền phẳng. Không tự chấm “hoàn hảo”, không có dữ liệu retention.
Nội dung khoa học giữ phạm vi indexed abstract của nguồn cũ; chưa đọc full paper và
không khẳng định đây là chủ đề đang trending hiện tại.

Đã cập nhật compiler hỗ trợ chuyển động SVG có lý do, audit lặp cảnh không tự phê duyệt,
lấy mẫu đúng trước/giữa/sau/điểm tiếp xúc và quy trình xem–loại–sửa trong prompt/criteria.
Minh họa riêng này không được biến thành mẫu áp cho mọi chủ đề sau.

Tài nguyên cuối: outputs/behavior-checking-v5/{vi,en}/{youtube,tiktok}/project/output.mp4.
Bằng chứng máy: outputs/behavior-checking-v5/verification.json và independent-verification.log;
final-chain.exit=0. Hash từng video, cảnh báo, số ảnh trích có trong verification.json.
review/before-after-silent.mp4 là so sánh im lặng 34 giây, ba đoạn chọn của vi ngang cũ/mới;
không phải toàn bộ video hay bản kiểm chứng âm thanh. Chưa commit/push hoặc đăng mạng.
