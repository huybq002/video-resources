# Rà soát đạo diễn: sau chia tay, còn duyên có quay lại?

Ngày 2026-12-01. Nội dung được chủ dự án chọn, không có tuyên bố đây là xu hướng đã được xác minh. Đây là câu chuyện hư cấu nguyên bản về Nhi và An, kết hợp hai kết quả nghiên cứu có giới hạn. Thời lượng theo lời đọc thực tế; không kéo dài đủ tám phút bằng những cảnh lặp.

## Cách trả lời câu hỏi

Phim phân biệt nỗi nhớ, sự thay đổi trong cách nhìn bản thân và quyết định quay lại của hai người. “Còn duyên” là cách gọi một cơ hội, không phải lời đảm bảo tái hợp. Cuộc hẹn không tự biến thành một lời hứa; kết thúc cho hai người quyền tiếp tục tìm hiểu và quyền từ chối.

Đã đọc trực tiếp tiêu đề/tóm tắt do nhà xuất bản gửi lên Crossref, lưu tại `scripts/trending/examples/after-breakup/research.json`. Chưa đọc toàn văn:

- [Slotter và cộng sự, 2010](https://doi.org/10.1177/0146167209352250): ba nghiên cứu về thay đổi nội dung/độ rõ của khái niệm bản thân sau chia tay và liên hệ với đau buồn. Không dùng để dự báo chuyện riêng của một cặp đôi.
- [Monk và cộng sự, 2018](https://doi.org/10.1111/fare.12336): dữ liệu 545 người cho thấy mối liên hệ giữa chu kỳ chia tay–tái hợp và căng thẳng tâm lý. Không suy ra quan hệ nhân quả hoặc kết luận mọi cuộc tái hợp đều thất bại.

Các sự kiện Nhi/An, cách họ trò chuyện và lựa chọn cuối là sáng tác, không phải kết luận thực nghiệm hay hướng dẫn điều trị.

## Những bản tôi đã loại và sửa

| Lỗi quan sát được | Vì sao không đạt | Sửa thực tế |
|---|---|---|
| Audit cuối: Nhi thú nhận và xin dừng cùng dùng cử chỉ chạm ngực | Đổi ý nghĩa lời kể chưa tạo được động tác khác | Giữ cử chỉ nhận lỗi; xin dừng dùng ra hiệu ngắn, tay về đùi, nhìn xuống rồi nhìn lại An; xuất lại bốn bản liên quan |
| Các nhân vật cùng nâng/hạ tay như cùng một diễn viên | Thiếu người nghe và phản ứng có nguyên nhân | Mỗi người có phạm vi SVG và đường diễn riêng; phản ứng trì hoãn, ánh nhìn và chủ đích theo cảnh |
| Mưa rơi trong vùng trú; mái thấp ngang đầu | Bối cảnh phản lại lời kể | Che mưa ở vùng khô và đưa mái lên trên đầu |
| Khăn nằm trên bàn trước khi được giới thiệu trong túi | Lộ tình tiết trước và đứt liên tục đạo cụ | Giới thiệu trong túi, mang đến quán, giữ giữa hai người, cuối cùng trả lại |
| Tự chạm ngực nhưng khuỷu tay gập về sau | Hình học đúng độ dài vẫn có thể diễn sai | Bổ sung lựa chọn hướng gập tay ổn định; kiểm tra cổ tay theo từng diễn viên |
| Cốc/bàn trùng lớp và cảnh bạn bè đứng dù lời kể nói ghế | Tiếp xúc không có điểm tựa | Bàn dùng chung, mặt đỡ nhìn thấy được, bạn bè ngồi, cốc hạ đúng độ cao |
| Bản xuất lần đầu: nhiều cảnh quán cà phê cùng một toàn cảnh | Có động tác nhưng thiếu trọng tâm, không đọc được thay đổi cảm xúc | Cận Nhi nhận lỗi, cận An hạ cốc/đặt câu hỏi, cắt từ khoảng dừng sang người đang chờ |
| “Vài tuần” chỉ có một cuộc ngồi nói chuyện | Hình không chứng minh thời gian trôi | Ba trang tuần lần lượt hiện, không chồng chữ |
| Bản xuất tiếp theo: lịch che đầu An | Chi tiết mới phá bố cục; kiểm tra máy không thay được nhìn hình | Loại bản đó, chuyển lịch vào khoảng tường trống và lớp sau diễn viên; xuất lại |
| Hai dòng chữ nội dung sát vùng nút phải TikTok | Qua render nhưng vẫn có cảnh báo bố cục đáng sửa | Dời chữ về trái, giảm cỡ chữ ở bản dọc; xuất lại và kiểm tra cả hai ngôn ngữ |
| Hai đôi giày chồng nhau ở bản dọc | Thu nhỏ bản ngang không tạo bố cục dọc tốt | Dàn lại vị trí hai ghế cho khung dọc, xuất lại các phần dọc |
| Cảnh ngắn có sai số xương khi seek giữa key | Chỉ kiểm tra key đầu/cuối sẽ bỏ sót méo khớp | Tối thiểu 120 khoảng lấy mẫu chuyển động, giữ nguyên ngưỡng sai số; kiểm tra Chrome ở thứ tự thời gian đảo |
| Trích hình đúng EOF hoặc đúng ranh giới cắt | Có thể thiếu hình cuối hoặc lấy nhầm cảnh sau | Sampling v2 lùi 40 ms trước ranh giới; giữ tương thích receipt v1; có regression test |

Bản đầu lưu ở `outputs/after-breakup/revision-1/`; bản lịch che đầu ở `revision-2/`. [Ảnh so sánh từ hai MP4 thật](../outputs/after-breakup/comparison/encoded-before-after.jpg) cho thấy cảnh toàn trước sửa, cảnh cận và lịch sau sửa. Không dùng preview im lặng để thay cho bằng chứng bản xuất.

## Cải tiến áp dụng cho các chủ đề sau

`ensemble.py` và `performance.py` cho phép nhiều diễn viên được điều khiển độc lập, tay giữ đạo cụ và có điểm tựa rõ. Trình kiểm tra Chrome so cổ tay mỗi người với đường diễn của chính họ, không chỉ kiểm tra tất cả cùng có bộ xương hợp lệ. Kiểm tra seek đảo chiều nhằm bắt animation phụ thuộc lịch sử phát.

`editorial_audit.py` nhận diện lặp đường diễn trong cả cảnh nhiều người; đổi tên nhân vật, ý định hay file SVG không che được lặp. Đường diễn liên tục không bị đánh giá nhầm bằng ba pose metadata cũ. Audit vẫn không tự duyệt nghệ thuật.

Tiêu chí dựng và prompt yêu cầu xem hình đã mã hóa, kiểm tra người nghe, hướng gập khuỷu, khoảng cách ghế, mặt đỡ, che mưa, đạo cụ trước/sau và cận cảnh có động cơ. Bộ cảnh khăn/quán/mưa/cửa của phim này là tài nguyên riêng cho câu chuyện này, không phải template cho mọi chủ đề mới.

## Bằng chứng kiểm tra và phạm vi

Đã xuất đủ sáu bản native 30 fps (1920×1080 hoặc 1080×1920). Kết quả độc lập lưu tại [verification.json](../outputs/after-breakup/verification.json), log tại `outputs/after-breakup/independent-verification.log`.

| Bản | Thời lượng MP4 | Shot | Mẫu ảnh directing | Cảnh báo craft |
|---|---:|---:|---:|---:|
| vi / youtube | 112.882 s | 28 | 257 | 44 |
| vi / shorts/part-01 | 52.942 s | 13 | 99 | 28 |
| vi / shorts/part-02 | 61.582 s | 15 | 158 | 29 |
| en / youtube | 163.850 s | 34 | 289 | 0 |
| en / shorts/part-01 | 77.286 s | 15 | 107 | 1 |
| en / shorts/part-02 | 88.206 s | 20 | 186 | 1 |

Cả sáu bản qua kiểm tra receipt nguồn/HTML/assets/audio/timing, đầy đủ mẫu directing và hash ảnh/video, manifest giao video/MP3/MP4-MP3/WebM-Opus, kích thước/codec/thời lượng và giải mã MP4 đầy đủ. Không phát hiện đoạn đen/đóng băng theo bộ kiểm tra. Lời đọc, timeline và summary của hai master khớp byte với bản đã duyệt; bốn phần dọc giữ đúng PCM trích từ master, chỉ thêm khoảng lặng kết thúc.

HyperFrames có 0 lỗi trên cả sáu bản và 0 cảnh báo layout; vẫn còn cảnh báo craft theo bảng, chủ yếu kiểm tra tốc độ đọc chữ. Không gọi đây là kết quả “không có cảnh báo”. Các layout info về khung bị cắt/mở rộng camera được giữ nguyên. Audit còn cảnh báo một nhóm hình chiếm ưu thế ở vi phần 2 và cả hai phần en; không xóa hoặc đổi tên để che cảnh báo.

Lượt Chrome cuối trên vi phần 2: 110 mẫu diễn viên, sai số xương tối đa 0.02917, điểm tiếp xúc 0, sai số tay 0.04793; seek đảo cho pixel trùng và không có lỗi JavaScript. Đây là bằng chứng hình học của bản được chạy, không suy rộng thành đã chạy Chrome riêng cả sáu bản ở vòng cuối.


Đã chạy 45 kiểm thử trending và đều qua; log: `outputs/after-breakup/tests.log`. Đây là kiểm thử logic/hình học/kiểm tra đầu vào và regression, không đo mức hay của phim.

Ở vòng cuối chỉ thay cảnh xin dừng, các ảnh giữ nguyên được nối với manifest đã xem bằng SHA256 trùng chính xác; mọi ảnh mới đều được xem trong bảng `review/pause-revision/`. Nhật ký từng bản ghi số ảnh tái sử dụng và danh sách ảnh mới, không nhận đã xem trực tiếp lại tất cả bảng mới.

Việc xem hình là xem các chuỗi ảnh trích từ MP4: các pha diễn, tiếp xúc, đầu/giữa/cuối chuyển động và chuyển cảnh, cùng bảng các nhát cắt. Không phải xem phát liên tục kèm nghe. Các phép đo âm thanh chỉ xác nhận tín hiệu, thời lượng, codec và xuất thay thế; tôi chưa nghe kiểm tra cách phát âm hoặc diễn giọng. Phụ đề chia cụm dùng thời gian ước lượng trong cue, không phải căn chỉnh âm vị.

## Phán xét còn khắt khe

Bản sửa có hành động gắn với tình huống và trục đối thoại rõ hơn bản đã loại. Tuy nhiên tôi không gọi là hoàn hảo:

- Bàn tay tròn, chưa có ngón; biểu cảm khuôn mặt còn ít và tiết chế. Chưa có đi bộ, đổi góc nhìn cơ thể hay khớp miệng theo âm vị.
- Các thẻ nghiên cứu rõ nhưng còn mang cảm giác trình chiếu; cần phát triển minh họa dữ liệu có sức kể chuyện hơn cho các tập tiếp theo.
- Phần hai quay lại quán nhiều lần. Đây là cùng cuộc đối thoại và quá trình gặp lại, có thay đổi trạng thái/cỡ cảnh, nhưng sự phong phú không ngang một phim hoạt hình được làm thủ công đầy đủ. Cảnh quán chiếm ưu thế trong audit của phần hai được giữ công khai, không đổi tên để làm sạch số liệu.
- Chưa có kiểm chứng giữ chân người xem, phản hồi khán giả hoặc đánh giá nghe. Không có điểm số nghệ thuật tự chấm.

Các video là bản gửi chủ dự án xem xét; chưa đăng mạng xã hội.
