# Nhà giả kim — phần 1, sửa hình ảnh

Đầu ra: nha-gia-kim-phan-1-hinh-moi.mp4 — 1080×1920, 30 fps, 152,74 giây,
HyperFrames, H.264/AAC. File giao người dùng đã remux faststart.

Kịch bản và audio được giữ nguyên theo yêu cầu. SHA-256 của kịch bản và
voiceover.wav trùng với bản v2; bằng chứng trong original-hashes.txt.
Không chạy lại TTS, không thêm nhạc hoặc đổi nội dung lời đọc.

Thay biểu tượng bằng 16 cảnh được đạo diễn bằng visuals.json và scenic.py:
phế tích, cây sung, đàn cừu, giấc mơ kim tự tháp, phòng giải mộng, quảng trường,
chợ có quầy hàng/đám đông, tiệm pha lê có nhiều lớp kệ/cửa sổ/chậu cây/quầy,
trà và hơi nước, sổ ghi chép/tiền, hành lý và đoàn lữ hành giữa cồn cát.
Santiago giữ màu áo/mũ/túi nhất quán. Có biểu cảm buồn ở đoạn mất tiền.
Chuyển động gồm đưa đá, lau pha lê, kẻ lừa mang túi tiền rời đi, rót trà,
hơi trà, lá/cờ theo gió, bụi trong ánh cửa sổ và camera tiến nhẹ vào cảnh.

Đã xem ảnh dựng ban đầu và các thời điểm trước/giữa/sau hành động. Sửa vị trí
nhân vật bị ảnh hưởng bởi transform, vị trí kệ, quầy đỡ cốc và đạo cụ sát tay.
Đã xem cả hai director contact sheet trích từ MP4 cuối.
Ảnh so-sanh-truoc-sau.jpg so sánh các frame thật tại 5, 60 và 98 giây.

HyperFrames check pass; verify xác nhận kích thước, độ dài và track audio.
Director pass: 0 frozen, 0 black, không báo dead air; mức âm lượng cửa sổ
-24,1 đến -17,7 dB. 9 test helper/SVG/coverage pass; py_compile và diff check pass.

Đây là hoạt họa vector cách điệu với cử động đơn giản, không phải mô phỏng
chuyển động thực đầy đủ. Phụ đề tiếp tục chia cụm theo timing câu như bản đã duyệt.
Không commit/push hoặc đăng mạng xã hội.
