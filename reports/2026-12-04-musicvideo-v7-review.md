# Finding My Own Beat — v7 / 2026-12-04

Chủ MV tiếp tục bác bỏ cảnh lặp ở v6. Kiểm tra ảnh thực thay vì tên cảnh tìm được 61 cặp gần trùng trong bản nguồn v6. Đây là số cặp so ảnh, không phải 61 lỗi nội dung độc lập.

V7 thay bố cục lặp bằng các đối tượng/cảnh riêng: ghế chờ sau kính mưa, mặt đường đọng nước, mép ô, tín hiệu giao thông, trang giấy rời, thư, cửa sổ quán, nút dây buộc cột, cận đèn, luống cây, dụng cụ trên bàn gỗ, đất/chồi cây, bàn hoa quả và cuộc gặp cộng đồng. Vòng preflight đầu v7 bắt thêm cặp 0/7 và 3/15; đã thay hai cảnh trước khi xuất đầy đủ. Preview còn cho thấy dụng cụ thiếu mặt đỡ rõ; đã sửa mặt bàn trước render.

Cải tiến đã đưa vào công cụ dùng chung: drawing.py, characters.py (tạo hình mềm, chỉ đứng/ngồi/giữ ô; action ngoài phạm vi bị chặn), scene_camera (đổi camera đồng thời với điểm đỡ), shot_audit.py (bỏ vùng chữ khi so hình), studio.py (preflight + ảnh MP4, ràng buộc SHA256), review_loop.py (nhận project/source và kiểm tra receipt), README và prompt create-reviewed-video.md. Sáu kiểm thử hồi quy đã chạy đạt, gồm đổi tên cảnh/lyric không giấu được ảnh lặp, hỗ trợ camera, action không hỗ trợ, nguồn bị đổi và timeline hở.

Đã xuất hai MP4 native 1920×1080 / 1080×1920, 24 fps, 4.338 frame, 180,75 giây. Đã decode toàn bộ audio/video; PCM của nhạc trong hai MP4 trùng nguồn MP3. Không tái tổng hợp giọng hoặc sửa bài hát. Preflight và kiểm tra midpoint từ MP4 đều đạt, không có cặp gần trùng theo cùng ngưỡng MAE <0,018 và phần ảnh thay đổi <0,18; không nới ngưỡng để đạt.

Đã xem 20 contact sheet chứa 566 mẫu ảnh giải mã từ hai MP4 theo thứ tự thời gian; xem bổ sung ảnh lớn cảnh 26 ngang, 29 dọc, 35 dọc. Hình người giữ các tư thế có điểm đỡ, không dựng lại các động tác đi/cúi/trồng/trao đồ đã bị bác bỏ. Nhân vật phụ hiện ở quán, dưới ô và bàn gặp gỡ. Đây là MV minh họa chuyển động hạn chế, không phải diễn xuất tự nhiên đầy đủ.

Các motif vẫn có chủ ý quay lại: ảnh kỷ niệm ở ánh sáng lạnh/ấm; sổ kế hoạch chưa hoàn thiện rồi hoàn thiện; khu vườn ban ngày rồi lên đèn. Đổi ánh sáng/góc ảnh chưa chứng minh ý tưởng mới. Bộ kiểm tra chỉ phát hiện ảnh gần trùng, không chứng nhận không còn lặp về ngữ nghĩa. Một số hình mang tính liên tưởng thay vì minh họa đúng từng chữ, như cửa sổ quán ở câu Walking on this street. Bộ phát hiện đứng hình vẫn ghi nhận các đoạn ít chuyển động, dài nhất khoảng 5,46 giây; không tuyên bố zero freeze.

R03/R04 còn mở: lời ASR và timing chưa được xác nhận, đặc biệt Watch me make it up và bridge khoảng 139–147 giây; chưa nghe-xem liên tục cả bài. Công cụ không có khả năng nghe trực tiếp trong phiên này. Không tự đánh dấu vòng lặp hoàn tất hoặc phê duyệt nghệ thuật. Video là bản sửa để xem lại; ảnh mẫu, kiểm tra kỹ thuật và zero cặp gần trùng không thay thế việc duyệt MV liên tục.

Không commit, đăng video hoặc thay lịch tự động. Nhạc do người dùng cung cấp; hình nguyên bản vẽ bằng code với hỗ trợ AI. Không xác minh quyền sở hữu nhạc hay tự gán tác giả.
