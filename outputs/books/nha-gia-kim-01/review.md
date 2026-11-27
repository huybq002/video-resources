# Nhà giả kim — bản thử phần 1/3

Đã tạo video thật bằng HyperFrames 0.9.102, giọng VieNeu 3.8.5 v3turbo.
File: project/output.mp4 — 1080×1920, 30 fps, H.264/AAC, 49,8 giây, khoảng 6,7 MB.
Giọng đọc gốc: project/voiceover.wav. Không dùng giọng dịch vụ khác hoặc tăng tốc audio.

Phần 1 kể lựa chọn ra đi của Santiago, việc bị lừa và làm lại ở cửa hàng pha lê.
Phần 2 (sa mạc) và phần 3 (đích đến và ý nghĩa hành trình) chỉ mới có dàn ý
trong series.json; chưa tạo audio hoặc video cho hai phần đó.

Nguồn đã đọc được: https://www.harpercollins.co.uk/products/the-alchemist-paulo-coelho
Trang nhà xuất bản xác nhận tác giả, Santiago là chàng chăn cừu ở Andalucia và
hành trình theo đuổi giấc mơ. Các chi tiết diễn biến là diễn giải nguyên tác bằng
lời mới; không trích nguyên văn và không dùng bìa sách gốc. Các trang tác giả và
nhà xuất bản Mỹ thử truy cập bị lỗi/chặn, không được coi là đã xác minh từ đó.

Kiểm tra: HyperFrames check pass (0 lỗi; 11 cảnh báo về cấu trúc/timeline,
không phải lỗi chặn render). ffprobe xác nhận kích thước, codec và audio.
Director pass: 0 frozen, 0 black, không báo dead air; âm lượng cửa sổ khoảng
-21,1 đến -18,9 dB. Xem project/verified.json và project/review/director_pass.json.

Đã xem contact sheet của composition và ảnh trích từ MP4 cuối:
project/review/director_sheet_1.jpg. Chữ và minh họa không bị cắt, thứ tự cảnh
khớp ý chính, nhãn phần 1/3 và ghi chú giọng AI xuất hiện. Nền xanh đậm, cát
vàng, minh họa sách, lựa chọn, túi tiền, pha lê và la bàn; chuyển động nhẹ.

Giới hạn: đây là minh họa đồ họa tối giản, chưa phải hoạt cảnh nhân vật đầy đủ.
Timing từng câu được đo từ VieNeu; các cụm phụ đề trong câu chia theo ước lượng,
chưa căn từng từ. Đã thử nhận dạng tiếng Việt bằng Whisper base để rà nội dung,
nhưng ASR sai nhiều từ/tên riêng nên không dùng bản nhận dạng làm phụ đề.
Chưa nghe kiểm duyệt audio bằng tai; người dùng cần nghe thử, nhất là tên riêng.

Mã nguồn: books/examples/nha-gia-kim/part-01.json và scripts/books/compose.py.
7 bài kiểm tra helper pass. Chưa commit/push, chưa đăng mạng xã hội.
