# Nhà giả kim — phần 1, bản 6

Đã cập nhật scripts/books/compose.py để bỏ toàn bộ footer (gồm Giọng AI VieNeu và nhãn tóm tắt/spoiler), khẩu hiệu chung, bộ đếm beat và thanh tiến trình. Tên sách/tác giả chuyển lên đầu, giữ số phần, bối cảnh/tiêu đề cảnh và phụ đề lời đọc. Disclosure AI/spoiler vẫn nằm trong caption của summary.json. Prompt job, books/README.md và AGENTS.md đã cập nhật yêu cầu này.

Giữ nguyên voiceover.wav, timeline.json và summary.json bản 5; kiểm tra SHA256 trùng khớp. Không tạo lại TTS. Đã compose/render đầy đủ bằng tool trong repo; HyperFrames và director pass đạt, không khung đứng kéo dài hoặc khung đen. Delivery tự xuất MP3, MP4/MP3 và WebM/Opus; đầy đủ báo cáo kiểm tra trong project/delivery.json. Đã xem snapshots và contact sheet video render. Chưa commit/push.
