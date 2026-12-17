# Nâng cấp tool dựng cảnh và kiểm chứng bằng Pharaoh v2 — 2026-12-03

Chủ video từ chối Pharaoh v1 vì hình, lời kể và âm thanh lặp. Bản v1 ở `outputs/pharaoh/` vẫn được giữ làm bằng chứng lỗi; báo cáo kỹ thuật cũ không còn là sự chấp thuận nội dung. Lần này sửa compiler và quy trình dùng lại cho các chủ đề khác, đồng thời dựng lại sáu phiên bản để kiểm chứng thực tế. Không commit, đăng video hoặc thay lịch chạy.

## Tool đã thay đổi

- `scripts/trending/scene_graph.py`: từng cảnh có hình học SVG nguyên bản theo đúng tỷ lệ, gồm hậu cảnh, hành động và tiền cảnh; chữ có lớp riêng. Bắt buộc trạng thái trước/sau khác nhau và liên kết đúng câu kể tại chỗ. Hash từng lớp nguồn để phát hiện tài nguyên bị thay sau kiểm tra. Đổi nhãn không được tính thành bối cảnh mới.
- `stagecraft.py`: các primitive dựng hình, 11 không gian khởi đầu và mặt đỡ có tọa độ tác giả chỉ định. Có thể mở rộng bằng hình học mới; không tự suy ra một câu chuyện từ danh sách preset. Pharaoh dùng các hành động riêng: xúc cát, đưa đèn vào cửa mộ, ép/in báo, mở hồ sơ, phân nhóm nghiên cứu, hít bào tử, cơ chế phòng vệ, so sánh chứng cứ.
- `compose.py`, `motion.py`: chuyển động vật thể, trục quay dụng cụ tại cổ tay, camera có điểm nhìn và lý do; chữ giải thích không bị kéo theo camera. Sửa lỗi tua ngược làm camera lệch khi SVG có tọa độ âm bằng nội suy thuộc tính transform.
- `editorial_audit.py`: so hình học thực của hậu cảnh/hành động, bỏ qua tên, chữ và đổi màu đơn giản; cảnh báo nền chiếm quá nửa thời lượng hoặc hành động dùng quá hai lần. Có so sánh với project khác bằng `--compare-project`. Đây là cảnh báo biên tập, không phải chứng nhận sáng tạo. Đã thử với Bermuda/Voynich, nhưng hình cũ là SVG phẳng, không tách được action: tool ghi rõ không so sánh được, không báo “không trùng”.
- `review_audio.py`: nhận dạng chính audio, đối chiếu các cụm tám token bị lặp ngoài kịch bản; chặn receipt thiếu/quá ít nhận dạng hoặc lỗi hash. Đã bắt được câu đọc lặp của v1 khoảng giây 31–41 trong MP4. Bản mới dùng lời kể mới, sau đó giữ nguyên WAV qua các lần sửa hình.
- `scripts/books/video.py`: tác phẩm mới có `scene_contract=1` phải có kiểm tra lời đọc còn hiệu lực; render đọc báo cáo HyperFrames thực và chặn cảnh báo layout/contrast/lint ngay cả khi lệnh trả mã 0. Các edition cũ giữ contract cũ.
- Prompt daily/manual, criteria, README và known-issues được cập nhật. Kịch bản/shot plan vẫn phải được tác giả thiết kế riêng và người làm rà lại hình xuất cuối.

## Vòng loại bản chưa đạt

1. Bản nháp bị layout/contrast warning nhưng renderer báo thành công: sửa bố cục native portrait, bảng chữ và nền tương phản; thêm regression test cho gate.
2. Browser reverse-seek làm đường hô hấp lệch vị trí: sửa compiler camera; kiểm lại toàn bộ các shot.
3. Đã xem đủ 13 bảng hình của master Việt đầu tiên rồi **loại**: tay chưa chạm đèn, lọ/hồ sơ lơ lửng trên bàn, câu hỏi bị tiền cảnh che, lọ gần trùng màu nền. Sửa tay, mặt đỡ, thứ tự/vị trí hình và viền lọ; lưu video cùng rejection tại `outputs/pharaoh-v2/rejected-encoded-contact/`.
4. Đã xem đủ tám bảng portrait Việt rồi **loại**: nhãn nhóm biểu đồ nằm trên mép tờ giấy. Sửa nền biểu đồ theo tọa độ nhãn, render lại part 1 Việt; part 1 Anh dùng sửa này trước khi xuất. Bản bị loại tại `rejected-portrait-chart/`.

## Kết quả đã chạy

Lệnh test: `python -m unittest discover -s scripts/trending/tests -v` (**65 qua**) và `python -m unittest discover -s scripts/books/tests -p test_video.py -v` (**16 qua**). Log tại `outputs/pharaoh-v2/{tool-tests,video-tests}.log`.

Browser chạy trên cả sáu project thực: kiểm pixel tua ngược ở mọi shot, trục quay tại năm mốc của mỗi chuyển động có pivot, và tiếp xúc với mặt đỡ tại mốc được khai báo. Sai số pivot lớn nhất khoảng **0,000029 px**; khe mặt đỡ lớn nhất **0,783 px**, dưới ngưỡng 2 px. Cả bốn edition có contact đều phát hiện phép thử đối chứng cố ý nâng vật 20 px. Hai part 1 không khai báo contact mặt bàn; không gán kết quả đó cho chúng.

Mỗi master có 26 shot với 26 hình học action riêng, 11 tên không gian và 15 hình học background. Nền dùng lâu nhất khoảng 20,95% Việt/20,61% Anh. Các lần quay lại kho hồ sơ hoặc đường hô hấp phục vụ chuỗi lập luận; số lượng không tự chứng minh chất lượng nghệ thuật.

| Bản cuối | Giây | Mẫu hình đã xem | Cảnh báo thời gian đọc |
|---|---:|---:|---:|
| VI 16:9 | 204,660 | 149 | 0 |
| VI 9:16 phần 1 | 124,110 | 89 | 1 |
| VI 9:16 phần 2 | 81,820 | 70 | 1 |
| EN 16:9 | 166,460 | 149 | 0 |
| EN 9:16 phần 1 | 100,518 | 89 | 4 |
| EN 9:16 phần 2 | 67,212 | 70 | 0 |

Đã xem **616 mẫu theo thứ tự thời gian**, tương ứng 605 hash ảnh khác nhau trong từng edition, trên 54 bảng hình. Bảng hình gộp những JPEG trùng byte nhưng giữ ánh xạ mọi chỉ số mẫu. Các quan sát riêng từng edition gắn hash MP4 và hash toàn bộ bảng hình tại `project/review/editorial-observations.json`. Không lấy bản đã loại để ký nhận cho bản cuối.

`scripts/trending/examples/pharaoh-revision/verify.py` đã chạy độc lập và qua cả sáu: nguồn khoa học/nhạc, hash WAV giữ từ đầu v2, native 1920×1080/1080×1920 30fps, exact-PCM các đoạn dọc, hướng cảnh/ảnh trích/browser receipt, payload hình không đổi khi thay piano, mix/delivery và giải mã toàn bộ audio/video. Không phát hiện frozen/black; không còn layout/contrast/lint warning. Các craft warning trong bảng vẫn giữ, không hạ ngưỡng.

ASR đã chạy trên WAV chuẩn bị của cả sáu và trên MP4 master cuối của hai ngôn ngữ; không phát hiện cụm tám token lặp ngoài kịch bản. VI dùng Đức Trí, EN dùng Emma, một người kể mỗi ngôn ngữ; nhạc piano nguyên bản theo năm đoạn nội dung với credit Salamander Grand Piano.

## File giao và giới hạn

- `outputs/pharaoh-v2/verification.json`: kết quả độc lập, hash code/media và giới hạn.
- `outputs/pharaoh-v2/Pharaoh_V2_VI_EN_6_videos.zip`: **125.949.757 byte**, sáu MP4, hai thumbnail, hai mô tả, credit và README. CRC và SHA256 từng entry đều qua; manifest tại `zip-manifest.json`. SHA256 ZIP: `d392f1a8c39755d0190a2017601275a587db8224536aa1805c2e4c6f268846f5`.

Hình vẫn là hoạt hình 2D đơn giản; các đoạn hồ sơ có phần dựa vào chữ. Mô hình y sinh chỉ là sơ đồ, không phải mô phỏng lâm sàng hay phục dựng lịch sử. Nghiên cứu nhỏ về nhóm người phương Tây không chứng minh hai nhóm bằng nhau; nguy cơ Aspergillus không xác nhận nguyên nhân tử vong năm 1923 hoặc tuổi bào tử. Không có kết quả thị trường/retention mới.

Đây là kiểm tra mẫu hình và kỹ thuật; chưa xem/nghe liên tục, chưa duyệt giọng/nhạc bằng tai. ASR có thể bỏ sót lỗi, không xác nhận phát âm, cảm xúc hay đầy đủ từng từ. Các công cụ mới giúp phát hiện lỗi và buộc tác giả tạo cảnh riêng; không bảo đảm mọi video tương lai tự động hay hoặc hoàn hảo.
