# Nhà giả kim — phần 1, bản 4

Giữ nguyên kịch bản và toàn bộ voiceover VieNeu đã được duyệt ở bản 2. SHA256 WAV: 56fd069faf72b61dd52b6f78ab75da996980fbaf74406d0348aceaa2a0c3500b.

Nhân vật thêm chớp mắt, nghiêng đầu theo tình huống, gật đầu phản hồi và cử chỉ tay. Camera tiến gần hành động hơn. Đã xem snapshots và contact sheets của video render.

- `nha-gia-kim-phan-1-v4-mp3.mp4`: H.264 1080×1920, MP3 mono 48 kHz; track âm thanh được copy trực tiếp từ file MP3 người dùng xác nhận nghe được. Hash payload MP3 trước/sau ghép trùng nhau.
- `nha-gia-kim-phan-1-v4-opus.webm`: VP9 1080×1920, Opus mono 48 kHz; bản thay thế để thử trình phát.
- Cả hai dài khoảng 152.8 giây, giải mã âm thanh thành công, âm lượng trung bình -19.7 dBFS, đỉnh -0.4 dBFS.
- HyperFrames check/render và 9 unit tests đạt. Director pass: không khung hình đứng từ 2 giây, không khung đen; không báo lỗi.

MP4 AAC trước đó có lời đọc khi trích và giải mã, nhưng người dùng không nghe được khi tải về. Chưa xác định nguyên nhân phát lại; đổi codec là phương án thử tương thích, chưa phải xác nhận nguyên nhân. So sánh PCM nguyên file MP3/MP4 khác nhau do thông tin gapless/container; hash dữ liệu MP3 nén trùng khớp, không tái mã hóa track MP3.

Chi tiết thông số bản giao: delivery-check.json. Không tạo lại TTS, không commit/push.
