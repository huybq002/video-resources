# Voynich — nhật ký dựng và kiểm chứng, 2026-12-02

**Trạng thái: đã xuất và kiểm chứng sáu video cuối.** Đã xem 923 ảnh trích từ
video cuối; không tuyên bố xem/nghe liên tục hoặc duyệt chất giọng. Các bản bị
loại được lưu riêng, không dùng làm tệp giao.

## Nội dung và lựa chọn kể chuyện

Tài liệu khám phá khoa học do chủ dự án đặt hàng, không phải kết quả chọn chủ đề
đang tăng trưởng trên thị trường. Một người kể chuyện cho mỗi ngôn ngữ, 24 nhịp.
Bản Việt dùng local VieNeu Ngọc Linh; bản Anh dùng Edge en-US-EmmaNeural. Đây là
nhận diện giọng từ metadata, không phải xác nhận đã nghe và duyệt chất giọng.
Thiện Minh / Anh Khôi không được sử dụng.

Kịch bản đi từ nét mực nhìn thấy được tới khoảng cách giữa tuổi vật liệu và nghĩa
văn bản, rồi hỏi một lời giải có thể kiểm tra cần những gì. Kết thúc trở lại cảm
giác rất gần một người viết xa xưa nhưng chưa nghe được điều họ muốn nói. Không
phát minh bản dịch, tác giả, ký tự, ngôn ngữ hay thí nghiệm giải mã thành công.

Biên kịch giữ hai điểm tựa: phần đầu trả lời khoa học đã biết gì; phần sau trả
lời làm sao phân biệt một đề xuất với một kết quả được kiểm chứng. Hai phần dọc
dùng các nhịp [0,12), [12,24), có câu mở đầu và kết ý riêng; toàn bộ lời kể được
bao phủ. Thời lượng theo nội dung, không kéo dài cho đủ tám phút.

Đạo diễn chọn ảnh bản thảo thật và đồ họa giải thích nguyên gốc: toàn trang,
chi tiết hoa, chữ viết, cạnh sách, vòng thiên văn, bình đựng; đối chiếu ngang ở
16:9 và dọc ở 9:16. Không tái sử dụng phòng, cặp nhân vật hoặc hành động điện
thoại từ video chia tay. Đã đối chiếu ảnh contact sheet của
`outputs/after-breakup-v7/vi/youtube/project/review/director_sheet_1.jpg`.
Đây là hình thức tài liệu bằng ảnh và sơ đồ, không phải hoạt hình nhân vật lịch sử.

## Nguồn và phạm vi xác minh

- [Yale highlight](https://beinecke.library.yale.edu/collections/highlights/voynich-manuscript):
  MS408, tác giả/chữ viết chưa xác định, vật liệu phù hợp bản thảo thế kỷ XV,
  sáu nhóm hình minh họa, tên người buôn sách và mốc 1912. Câu “chưa giải mã”
  giới hạn theo mô tả Yale đã đối chiếu, không giả vờ khảo sát mọi tuyên bố mới.
- [Yale catalog](https://pre1600ms.beinecke.library.yale.edu/docs/pre1600.ms408.HTM):
  cấu trúc vật thể và nhóm hình. Ước đoán niên đại cũ không được kể thành ngày viết chính xác.
- [McCrone, 1 April 2009](https://library.yale.edu/sites/default/files/2026-06/voynich_analysis.pdf):
  đã xem trang đầu của bản scan, ghi nhận vellum và chữ nâu đen. Không tuyên bố
  OCR/đọc hết báo cáo hóa học.
- [Ảnh Yale được Archive lưu lại](https://archive.org/details/voynich_MS_408):
  PDF nguồn khớp MD5 `215bf62d5d136e1c8f5f5bcb4d316b33`; metadata ghi Public
  Domain Mark 1.0. Không suy diễn rằng đã xác minh một trang cấp phép Yale hiện hành.
  `outputs/voynich/research/asset-provenance.json` ghi trang PDF và SHA256 ảnh.
  Chạy lại `fetch_sources.py` vào thư mục riêng cho chín ảnh giống hệt byte:
  `outputs/voynich/research/reproducibility.json`.

A/B/C và các hình hình học là ví dụ minh họa quy tắc; không phải ký tự hay bản
dịch Voynich. Phép thử trên trang chưa dùng và sơ đồ tái kiểm tra là giải thích
nguyên tắc, không phải báo cáo một nghiên cứu Voynich đã thực hiện. Chuỗi
dấu–âm–từ–nghĩa không được dùng để khẳng định mọi hệ chữ đều ghi âm.

## Những bản bị loại và sửa thực tế

| Vòng | Lỗi quan sát/đo được | Sửa và bằng chứng |
|---|---|---|
| Trước dựng | Ảnh cạnh sách có lề trắng lớn; chọn nhầm trang rễ cây cho cảnh bình | Cắt vùng ảnh thật; đổi sang trang PDF 176 có bình, đã xem ảnh gốc; không thêm nét mực |
| v1 | 20 đoạn bị bộ dò xem là đứng hình trên bản ngang Việt | Loại bản, giữ `outputs/voynich/rejected-v1/`; đổi giữ ảnh tĩnh thành quan sát tài liệu có chuyển động liên tục |
| v2 | Còn 10 đoạn đứng hình; dấu dẫn quá nhỏ, sơ đồ trống | Loại bản, giữ `rejected-v2/`; đưa chữ thật vào trường quan sát và làm rõ chuyển động giải thích, không lặp lại từ đầu |
| Nghiên cứu chuyển động | Cần thử các cảnh khó trước khi xuất lại dài | Hai `SILENT-MOTION-STUDY-*.mp4` là mẫu chẩn đoán không tiếng; không gọi là video kể chuyện hoàn chỉnh |
| v3/v4 | Video qua kiểm tra kỹ thuật nhưng phụ đề dọc có “giải.” khoảng 252 ms | Chia lại cụm, giữ nguyên từng từ và PCM; cụm ngắn nhất của phần Việt đầu tăng lên 1.179 s; xem lại frame 104.2 s |
| v4 | 17/19 cảnh báo vùng an toàn ở hai phần Việt; chữ 25–27 px; ba cảnh báo tương phản bản ngang | Đưa chú thích dọc vào vùng chung an toàn, chữ tối thiểu 30 px, nền tối đo theo chữ; chuyển nhãn ngang khỏi giấy và phụ đề |
| Preflight v5 | Một nhãn Anh bị lặp đúng vị trí; nền phụ đề che nhãn gần chân hình | Bỏ nhãn lặp, thu vùng ảnh ngang để có khoảng riêng cho chú thích; xem lại snapshot browser và chạy lại preflight |
| Ảnh MP4 dọc v5 | Ô sơ đồ che một phần ảnh chữ sau khi thu vùng an toàn; bộ dò báo 2.3 s đứng hình từ 29.9 s ở phần Việt thứ hai | Loại bản, giữ `rejected-portrait-v5/`; tách ảnh chữ lên trên toàn bộ sơ đồ, dẫn mắt qua tâm từng ô; quan sát liên tục hai trang tham chiếu trong phép thử trang mới |

Một lượt gọi preflight trực tiếp thiếu PATH của ffprobe nên thất bại phần kiểm tra
âm thanh. Đã chạy lại với wrapper ffmpeg/ffprobe; không coi lỗi môi trường đó là
một lượt kiểm tra đạt. Các bước render cuối dùng đúng môi trường.

Kiểm tra độc lập lần đầu còn phát hiện manifest `verified.json`/`delivery.json`
của bản ngang Việt bị xóa khi biên dịch lại bố cục, dù hình cuối vẫn trùng mã băm.
Không bỏ qua điều kiện: verifier nay chạy lại `video.verify`; các bản âm thanh/
video thay thế và delivery manifest của bản ngang Việt đã được xuất lại trước
lượt kiểm tra cuối. Log lỗi delivery giữ ở
`outputs/voynich/verification-missing-manifest.log`.

Ba kiểm thử hồi quy `scripts/trending/test_captions.py` đã chạy và đạt: không để
đuôi câu lóe riêng, giữ câu ngắn có chủ ý, giữ nguyên chữ/thời gian và chiều rộng
hai dòng cho cả Việt/Anh. `caption-validation.json` kiểm tra sáu bản có đầy đủ lời
kể, tối đa hai dòng và thời gian dương có thứ tự. Nội suy thời gian trong từng
cue là ước lượng, không phải căn chỉnh từ đã được nghe và xác nhận.

## Kết quả cuối

Tất cả H.264, 30 fps; đúng kích thước gốc, giải mã toàn bộ video/âm thanh đạt.

| Bản | Thời lượng đo | Kích thước | Cảnh | Ảnh đã xem | Cảnh báo tốc độ đọc |
|---|---:|---|---:|---:|---:|
| vi · youtube | 240.820 s | 1920×1080 | 49 | 225 | 62 |
| vi · shorts/part-01 | 117.020 s | 1080×1920 | 25 | 109 | 50 |
| vi · shorts/part-02 | 125.580 s | 1080×1920 | 25 | 121 | 57 |
| en · youtube | 261.964 s | 1920×1080 | 50 | 232 | 1 |
| en · shorts/part-01 | 128.356 s | 1080×1920 | 25 | 109 | 2 |
| en · shorts/part-02 | 135.388 s | 1080×1920 | 26 | 127 | 0 |

Bộ dò không phát hiện đoạn đứng hình hoặc màn hình đen ở cả sáu bản. Kiểm tra
độc lập đã chạy lại `video.verify`, kiểm tra mã băm toàn bộ ảnh hướng diễn và
receipt, giải mã đầy đủ hình/âm thanh bằng ffmpeg `-xerror`, kiểm tra MP3,
MP4/MP3, WebM/Opus và mã băm delivery. Không đổi PCM lời kể qua các vòng sửa hình;
bốn phần dọc khớp chính xác PCM trích từ hai bản dài, có phần giữ im lặng ở cuối.

Cả sáu bản không còn cảnh báo bố cục hoặc tương phản. Các cảnh báo còn lại đều
`line_unread`: 62/50/57 ở Việt; 1/2/0 ở Anh. Bộ kiểm tra đếm các cụm chữ thành
đơn vị đọc; nhiều từ tiếng Việt tách âm tiết bằng khoảng trắng nên không thể áp
ngay cách đếm từ tiếng Anh. Tuy vậy không xóa hoặc tự xem cảnh báo là vô hại. Thời gian phụ đề trong cue
vẫn là ước lượng. Credit đầu khá ngắn, được nhắc lại lâu hơn ở cảnh nhận diện
thư viện. Hình chuyển hòa ngắn có pha hai nhãn chồng mờ khi chuyển.

Bằng chứng có thể kiểm tra lại:

- `outputs/voynich/verification.json`: kết quả từng bản, SHA256 video/lời kể/code, số ảnh và cảnh báo.
- `outputs/voynich/final-verification.log`: lượt kiểm tra độc lập cuối đạt đủ sáu bản.
- `outputs/voynich/{vi,en}/{youtube,shorts/part-01,shorts/part-02}/project/output.mp4`: sáu tệp giao.
- Mỗi project có `review/direction/frames.json`, ảnh mã hóa, `review/editorial-observations.json` gắn đúng SHA256 video và `delivery.json`.
- `outputs/voynich/publishing/{vi,en}.txt` và hai `thumbnail-{vi,en}.png` đã tạo; hai thumbnail đã được xem.

Ngoài ba kiểm thử phụ đề đã đạt, cú pháp Python của composer, fetch, verifier và
phụ đề đã kiểm tra; `git diff --check -- scripts/trending/captions.py` không lỗi.
Không phát sinh kiểm thử giọng giả hoặc tuyên bố nghiên cứu xu hướng thị trường.

## Giới hạn đánh giá

Xem contact sheets và frame trích không tương đương xem/nghe liên tục cả sáu video.
Kiểm tra hình, giải mã âm thanh, codec và mã băm không chứng minh phát âm hoàn hảo,
giọng kể có cảm xúc, giữ chân khán giả hay chất lượng nghệ thuật tuyệt đối.
Các sơ đồ vẫn dùng một ngôn ngữ đồ họa nhất quán, không phải mỗi cảnh một kỹ thuật
hoàn toàn mới. Những cảnh báo tốc độ đọc còn lại phải được ghi lại, không xóa để
làm đẹp báo cáo. Chưa đăng mạng xã hội, commit hoặc thay đổi lịch chạy.
