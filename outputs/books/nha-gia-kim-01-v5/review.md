# Nhà giả kim — phần 1, bản 5

Đã render bằng scripts/books/video.py render sau khi cập nhật tool trong repo; không dùng script xuất tạm.

Ngoại cảnh mới nằm trong scripts/books/exterior.py, được scenic.py gọi trực tiếp. Kế hoạch visuals.json ghi vị trí và các lớp không gian. Phế tích có gạch nứt, bậc đá, cỏ và tấm lót ngủ; quảng trường/chợ có cửa vòm, cửa chớp, mái hiên, quầy, chum và lát đường; chợ vãn đóng quầy; đồng cỏ thêm cây, tường đá và nông trại; sân tiệm có kính bày hàng, mái che, lan can và tầm nhìn thị trấn; sa mạc thêm vân cát, dấu chân, trại và đồ tiếp tế. Đây là minh họa diễn giải nguyên bản, không phải tái dựng địa điểm có chứng cứ lịch sử.

Đã xem snapshots và cả hai contact sheets từ video cuối. Giữ nguyên toàn bộ voiceover.wav, timeline.json và summary.json của bản 4 (so sánh SHA256 đạt). Không tạo lại TTS.

13 kiểm thử đạt; HyperFrames check/render đạt. Director pass: không vấn đề, 0 khung đứng kéo dài, 0 khung đen. Video 1080×1920, 30 fps, dài khoảng 152.8 giây.

video.py tự gọi delivery.py sau render/verify. Xuất output.mp4, voiceover.mp3, output-mp3.mp4 và output-opus.webm; delivery.json ghi codec, thời lượng, âm lượng và hash. Đã chạy lại delivery.py --check độc lập thành công. Track MP3 trong MP4 khớp payload MP3 riêng. Workflow kiểm tra manifest trước khi lưu artifact. Codec thay thế vẫn cần người dùng thử trên trình phát; chưa xác định nguyên nhân MP4 trước im tiếng trên máy người dùng.

Đã cập nhật prompt job, README, AGENTS và known-issues. Chưa commit/push, chưa chạy GitHub Actions từ xa.
