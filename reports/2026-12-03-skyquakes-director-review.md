# Skyquakes — bản dựng và kiểm tra thực tế, 2026-12-03

Đã tạo sáu MP4 tại `outputs/skyquakes/`: hai master ngang và hai phần dọc mỗi ngôn ngữ. Một người kể chuyện: Hải Đăng / VieNeu local v3turbo cho VI, Emma / Edge TTS cho EN. Nhạc piano nguyên bản, tiết chế, chia năm phần theo nội dung. Đây là video đặt hàng theo ý tưởng của chủ dự án; không có tuyên bố chủ đề đang trending dựa trên số liệu thị trường.

| Bản | Thời lượng | Shot | Mẫu hình MP4 đã mở xem | Cảnh báo đọc nhanh còn lại |
|---|---:|---:|---:|---:|
| VI master 1920×1080 | 204.310 s | 32 | 202 | 68 |
| VI phần 1, 1080×1920 | 109.230 s | 18 | 119 | 53 |
| VI phần 2, 1080×1920 | 96.330 s | 15 | 83 | 47 |
| EN master 1920×1080 | 252.566 s | 33 | 205 | 0 |
| EN phần 1, 1080×1920 | 137.334 s | 19 | 122 | 2 |
| EN phần 2, 1080×1920 | 116.482 s | 15 | 83 | 0 |

Tất cả 30 fps. Phần dọc dùng đoạn lời kể PCM chính xác theo beat `[0,18)` và `[18,32)`, cộng khoảng giữ kết đã đo. Hình được bố trí riêng theo tỷ lệ, không crop master ngang. Nhạc các phần lấy khoảng tương ứng từ bản nhạc master rồi thêm fade riêng; không tuyên bố nhạc có PCM giống master ở mép fade.

## Biên tập khoa học và cấu trúc

Đã truy cập HTTPS và đọc tám nguồn sơ cấp, lưu HTML, văn bản trích xuất, phạm vi hỗ trợ và SHA256 trong `outputs/skyquakes/research/source-ledger.json`. Công cụ web trả lỗi 404 nên dùng tải HTTPS trực tiếp. Các bài USGS được đọc ở mức abstract do nhà xuất bản lưu, không tuyên bố đã đọc toàn văn.

- [Penn State / Daniel Russell: khúc xạ âm](https://www.acs.psu.edu/drussell/Demos/refract/refract.html): không khí ấm truyền âm nhanh hơn; cấu trúc nghịch nhiệt có thể bẻ đường truyền về mặt đất. Nghịch nhiệt không tự tạo tiếng nổ.
- [NASA: bay siêu thanh](https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-supersonic-flight/) và [nghiên cứu Chelyabinsk](https://www.nasa.gov/news-release/nasa-and-international-researchers-obtain-crucial-data-from-meteoroid-impact/): cơ chế sóng xung kích và ví dụ có đối chiếu camera/hiện trường.
- [USGS: microbaroms](https://pubs.usgs.gov/publication/70035994): nguồn hạ âm biển và truyền xa. Không đánh đồng hạ âm thường không nghe được với tiếng trầm nghe được trong clip.
- [USGS: động đất Spokane](https://pubs.usgs.gov/publication/70177855): liên hệ tiếng nổ với một số động đất nhỏ, nông được nghiên cứu; không quy mọi tiếng trầm cho địa chấn.
- [USGS: kết hợp dữ liệu địa chấn–âm thanh](https://pubs.usgs.gov/publication/70249249) và [tiếng nổ lịch sử chưa định nguồn](https://pubs.usgs.gov/publication/70048204): cần dấu vết cùng sự kiện; chưa rõ không phải bằng chứng siêu nhiên.
- [USGS: bối cảnh tương tác sóng biển](https://pubs.usgs.gov/publication/70188863): chỉ sử dụng bối cảnh nguồn sóng; không đưa suy luận định hướng chim bồ câu của bài vào lời kể.

Đã bác cách viết “một lời giải cho mọi tiếng kèn”, “nghịch nhiệt tạo âm”, và “microbaroms chứng minh nguồn của clip lan truyền”. Thay danh sách giả thuyết bằng mạch: trải nghiệm giả định → nguồn và đường truyền → cơ chế/ví dụ → giới hạn bằng chứng → cách kiểm tra một sự kiện. Hai phần dọc đều có kết luận; master quay lại cửa kính đầu phim bằng câu hỏi về bản ghi có thể lần theo nguồn.

Không có bản ghi skyquake thực, footage lịch sử, dạng sóng đo, mô hình thời tiết địa phương hay tính toán ray tracing. Nhân vật là người quan sát minh họa. Âm trầm mở đầu tự tổng hợp ở 82 Hz và các họa âm nghe được, có nhãn minh họa; không giả làm hạ âm thực địa.

## Các lần bác bản dựng và sửa

1. Trước render: sửa nhãn đè phụ đề/vùng an toàn, tăng cỡ ghi chú 27→30 px; gắn cone vào nhóm máy bay đang di chuyển; bỏ đường sóng thứ hai không rõ nghĩa; chuyển nhãn thiên thể lên trên lớp khí quyển. Đèn chuyển động quanh giá đỡ tường cố định. Hạt khí dao động qua lại quanh vị trí, không trôi một chiều theo sóng.
2. Master VI đầu tiên bị bác vì **chín khoảng gần tĩnh**, 2.03–3.57 s, dù có chuyển động vật nhỏ. MP4, log, kiểm tra và lý do giữ tại `outputs/skyquakes/rejected/v1/vi-youtube/`. Thêm chuyển máy có mục đích ở beat 3/11/17/21/30, không hạ ngưỡng detector. Sửa viewport vượt giới hạn trước render lại.
3. Lượt hai qua kiểm kỹ thuật nhưng bị bác khi xem hình MP4 dọc: người quan sát/nguồn cảng/máy thu như lơ lửng do dùng tọa độ mặt đất bản ngang. Người nghe ở cảnh sonic boom cũng thiếu bờ đất đỡ. Bản lỗi và hai board giữ tại `rejected/v2/vi-part01/`. Vẽ lại bờ dọc, thêm bán đảo nối bờ, đặt máy thu và người cuối phim trên mặt đất/đường thực; nâng mặt đất bản ngang khỏi phụ đề. Nhãn thứ tự máy thu dọc được nâng và thêm đường chỉ. Xem mười ảnh browser ở hai tỷ lệ trước xuất lại, sau đó xem lại hình MP4 cuối.

Đã xem hai board/sheet từ Pharaoh v2 và Bermuda để so sánh phạm vi cụ thể, lưu hash và nhận xét tại `recent-comparison.json`. Skyquakes không dùng lại cảnh lăng mộ, khai quật, bản đồ/la bàn/tàu/methane. Vẫn dùng họ hình 2D, font và các primitive chung; không tuyên bố mọi chi tiết mới hoàn toàn. Audit hình học ghi 18 nền ở VI master, 19 ở EN master, phần lớn nhất khoảng 19% thời lượng; các số này không tự chứng minh sáng tạo.

## Kiểm tra đã chạy

- 65 kiểm thử được chọn đã đạt trong virtualenv phù hợp; lần dùng Python hệ thống trước đó lỗi thiếu `soundfile`, log thất bại vẫn giữ. Compile Python và kiểm whitespace đã đạt. Không dùng kiểm thử để chấm điểm nghệ thuật.
- Preflight browser thực cho sáu bản: không còn cảnh báo lint/layout/contrast. Cảnh báo craft còn lại đều là `line_unread`, giữ nguyên ngưỡng.
- Browser scene graph kiểm reverse-seek cho sáu bản; pivot đèn ở master/phần 1 mỗi ngôn ngữ có sai số tối đa khoảng 0.000023 px. Không khai báo contact trong các scene graph này, nên không tuyên bố đã chạy negative control tiếp xúc cho tập này. Tư thế đặt chân/bờ được kiểm bằng hình.
- ASR thật, không đưa script làm prompt: sáu WAV bằng Whisper base, thêm VI master bằng small; hai MP4 master cuối bằng small VI/base EN. Không phát hiện lặp ngoài script dài từ tám token. ASR còn nhận sai nhiều từ Việt/tên riêng; không xác nhận phát âm tuyệt đối.
- Đã mở xem **814 mẫu hình MP4 cuối trên 70 board**, gồm trạng thái đầu/giữa/cuối, các pha chuyển động và chuyển cảnh. `review/editorial-observations.json` từng bản gắn đúng hash MP4 và board. Mẫu hình nhiều không thay cho xem/nghe liên tục.
- `examples/skyquakes/verify.py` chạy độc lập đã đạt cả sáu: nguồn/nhạc/voice hash, lời kể giữ nguyên, PCM phần dọc, direction/review, native dimensions 30 fps, payload hình không đổi sau trộn nhạc, delivery và giải mã toàn bộ audio/video bằng FFmpeg.
- Không phát hiện khoảng đen/đóng băng ở sáu bản cuối. Piano thấp hơn lời kể theo RMS khoảng 19.13–20.13 dB, kiểm peak không clip theo giới hạn. Đây là đo kỹ thuật, không phải nghe duyệt.

Bằng chứng máy đọc: `outputs/skyquakes/verification.json`, `final-verification.log`, `unit-tests.log`, `preflight-supervisor.log`, `browser-mechanics.log` và receipt trong từng project.

## Bàn giao và giới hạn

ZIP `outputs/skyquakes/Skyquakes_VI_EN_6_videos.zip`: **147,382,163 byte**, 12 tệp gồm sáu MP4, hai thumbnail, hai mô tả có nguồn/chapter, credit và README. Đã kiểm CRC và SHA256 từng entry, đồng thời khớp MP4 với kết quả verify. SHA256 ZIP: `8e4ffdacec6d699a8d6b0870a101decaa0b01f39cd66652d8f6d2bc9c005f304`. Danh sách hash tại `zip-manifest.json`.

Hình vẫn là minh họa 2D giản lược, nhiều đoạn giải thích bằng sơ đồ; cử chỉ nhân vật đơn giản. Dissolve ngắn có chồng nhãn trong pha trộn. Các cảnh báo tốc độ đọc Việt còn nhiều, không được xóa hoặc đổi ngưỡng; timing chữ trong cue vẫn ước tính. Chưa nghe duyệt bằng tai, chưa xem liên tục toàn bộ video, chưa chứng minh mọi từ TTS đều đúng hay giọng/nhạc đã đạt cảm xúc. Không có điểm tự chấm “hoàn hảo”, kết quả retention, đăng video, sửa lịch chạy hoặc commit trong công việc này.
