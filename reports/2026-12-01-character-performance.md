# Vòng đạo diễn: nhân vật và bộ diễn xuất dùng chung — 2026-12-01

Mục tiêu: sửa khả năng diễn của hệ thống cho nhiều câu chuyện. Không đổi lời dẫn đã
duyệt để che lỗi hình. Không chấm “hoàn hảo” bằng số test hay số cảnh.

## Lỗi quan sát và các vòng sửa

| Quan sát từ hình thực tế | Nguyên nhân | Đã sửa |
|---|---|---|
| Nhân vật v5 có chân lơ lửng, toàn thân xoay quanh đầu bút | Hình cắt rời xoay nguyên khối, thiếu cấu trúc ngồi và điểm tựa | Rig profile riêng: hông, đùi, gối, cổ chân; chân bám sàn, ghế đỡ hông |
| Cánh tay thay tư thế đột ngột hoặc rời mặt bàn | Ba hình diễn thay nhau; không có ràng buộc cổ tay | Nội suy chuyển động liên tục, tay hai đoạn giữ chiều dài, cổ tay ghim vào điểm tiếp xúc được vẽ |
| Mặt ít phản ứng, cùng kiểu cười/gật đầu bất kể nội dung | Diễn xuất dựa vào preset thay vì thông tin nhân vật vừa nhận | Khóa diễn có ý định, hướng nhìn, nghiêng đầu/thân, lông mày, miệng; diễn khác nhau theo lựa chọn |
| Prototype có khe hở cổ, chân đứng vòng kiềng | Tỷ lệ cổ/hông chưa hợp lý | Kéo phần cổ nối vào đầu, chỉnh độ cao hông và giải chân |
| Prototype ngồi có đùi dốc, thân như đứng trên ghế | Hông ngồi quá cao | Hạ hông/ghế, chỉnh độ cao bàn và tay; kiểm tra lại ảnh native |
| Fixture nghe điện thoại trông như giơ máy làm hiệu | Tay hợp lệ về toán nhưng đặt máy xa tai | Đặt máy cạnh tai, phản ứng rồi hạ xuống trước khi nhìn người đối diện; xem lại hình MP4 cả hai tỷ lệ |
| Lần render thật đầu tiên bị chặn vì đứng hình 3.06667s ở công tắc cũ | Bản vi-wide nguồn thiếu động tác rút tay sau bấm | Thêm rút tay có chủ đích, render lại; giữ nguyên ngưỡng phát hiện đứng hình |
| Kiểm tra layout bản dọc en cảnh báo nhãn thí nghiệm sát mép trên | Nhãn trong hình dùng vị trí chưa đủ khoảng trống cho giao diện Shorts/Reels | Hạ nhãn ở cả hai bản dọc, giữ kích thước chữ và render/kiểm tra lại; không thêm ngoại lệ safe-zone |

## Thay đổi có thể dùng lại

`scripts/trending/performance.py` là rig opt-in, không phải bộ cảnh cho một chủ đề.
Tác giả phải viết mục tiêu → thông tin mới → phản ứng → lựa chọn cho từng cảnh.
Hỗ trợ đứng/ngồi profile, nhìn hai phía, tay/chân hai đoạn, điểm tựa được vẽ,
đạo cụ theo tay và diễn liên tục; có thiết kế tóc/màu cho từng nhân vật.
Không tự động áp dụng chuỗi động tác của một chủ đề vào chủ đề khác.

Compiler, preflight và bộ lấy ảnh kiểm tra đã tích hợp rig này. Bộ kiểm tra biên tập
phát hiện chuỗi khóa diễn vật lý lặp ngay cả khi đổi tên nhân vật/ý định/đạo cụ hỗ trợ;
đây là cảnh báo cần xem hình, không phải chứng nhận tính mới. README, criteria,
character-direction.md và daily-render.md hướng dẫn tác giả dùng cơ chế này và kiểm
tra điểm tựa, hướng nhìn, tiếp xúc, trước/trong/sau hành động ở video đã mã hóa.

## Bằng chứng kiểm tra

- `python -m unittest discover -s scripts/trending/tests`: **35 test đạt**. Kiểm tra
  chiều dài xương qua nhiều mẫu, chân cố định, cổ tay khi thân đổi tư thế, tiếp xúc
  sai/ngoài tầm, khóa thời gian/NaN, đổi nét mặt/hướng mắt, compiler/receipt và đổi
  tên không che được chuỗi diễn lặp; ảnh review phải phủ khóa diễn và tiếp xúc.
  Log: `outputs/character-performance-review/tests.log`.
- Hai fixture native 1920×1080 và 1080×1920, 24 giây, 12fps, **không có lời dẫn**.
  Bốn tình huống riêng: do dự thanh toán, giữ tay kiểm tra cần gạt, nghe rồi hạ điện
  thoại, tiếp tục công việc khi chú ý bị kéo đi. Đây là bài thử cơ học/diễn xuất;
  cùng một phòng được cố ý giữ cố định, không đại diện cho đa dạng bối cảnh hay một
  phim nhiều chủ đề có thể đăng. Cần gạt là điểm nắm cố định, chưa mô phỏng vật lý.
- Playwright kiểm tra DOM thật tại 32 thời điểm không theo thứ tự mỗi tỷ lệ, tiếp
  xúc tay và chân, chiều dài xương tay/chân, và ảnh giống nhau sau tua ngược.
  `outputs/character-performance-review/browser-verification.json` lưu sai số và SHA
  của MP4. Không dùng callback chạy theo đồng hồ để giả hoạt cảnh khi seek.
- Đã xem các ảnh trích từ MP4 fixture theo thứ tự trước/giữa/sau trên cả hai tỷ lệ;
  lỗi giơ điện thoại được sửa sau vòng xem này. Các bản này luôn được gắn nhãn silent
  fixture, không thay cho bốn video có giọng thật.
- Tập thật được dựng riêng ở `outputs/behavior-character-v6/`, từ v5. Ba cảnh nhân
  vật dùng rig chung trên bối cảnh gốc; các cảnh bằng chứng/giải thích vẫn được giữ.
  Lần vi-wide lỗi được giữ ở `vi-youtube-first-rejected.log`; không tính là bản đạt.

## Giới hạn và phán xét đạo diễn

Đã cải thiện điểm tựa, tính liên tục và quan hệ tay–đồ vật. Tuy nhiên, chưa đạt mức
diễn xuất nhân vật xuất sắc: bàn tay còn đơn giản, cơ thể ít biến dạng, thay đổi nét
mặt ở khung rộng còn nhỏ; ba cảnh ngồi trong tập thật vẫn là diễn tiết chế tương tự.
Đây là nền tảng để tác giả viết hành động phong phú hơn, không phải bằng chứng rằng
mọi chủ đề sẽ tự động hay hơn. Bộ thử giữ cùng bối cảnh không chứng minh tính mới
giữa các tập; vẫn phải đối chiếu đầu ra gần đây và viết tài nguyên riêng theo chủ đề.

Chưa có bước đi, đổi hướng thân liên tục, chuyển front/profile, khớp ngón tay hay
khớp miệng theo âm vị. Không tuyên bố đã nghe bằng tai, đánh giá hoàn hảo, tăng giữ
chân người xem hay có dữ liệu thị trường mới. Nhịp phụ đề trong cue vẫn là ước lượng.

## Kết quả xuất thật đã hoàn tất

| Bản | Kích thước native | Thời lượng MP4 | Ảnh chỉ đạo đã xem |
|---|---|---|---|
| vi/youtube | 1920×1080, 30fps | 100.252s | 164 ảnh / 10 sheet |
| vi/tiktok | 1080×1920, 30fps | 100.252s | 167 ảnh / 10 sheet |
| en/youtube | 1920×1080, 30fps | 122.404s | 166 ảnh / 10 sheet |
| en/tiktok | 1080×1920, 30fps | 122.404s | 166 ảnh / 10 sheet |

Đã xem cả 40 sheet ảnh trích từ bốn MP4 theo thứ tự hành động (663 mẫu), gồm khóa
diễn mới, tiếp xúc, các cảnh còn lại và kết thúc. Đây là xem ảnh theo thời điểm,
không phải tuyên bố đã phát/nghe toàn bộ video như người xem.

Kiểm tra độc lập đã chạy lại trên cả bốn bản: receipt hình/nguồn hợp lệ, toàn bộ
ảnh review khớp SHA video hiện tại, delivery hợp lệ, giải mã toàn bộ MP4 với
FFmpeg `-xerror` đạt, 0 frozen/0 black. SHA của summary.json, timeline.json và
voiceover.wav đều giống hệt v5 tương ứng. Bằng chứng máy:
`outputs/behavior-character-v6/verification.json` và `independent-verification.log`.
Không suy diễn việc giữ nguyên WAV thành đã nghe và xác nhận giọng.

HyperFrames cuối: 0 lỗi/0 cảnh báo layout ở cả bốn bản. Craft vẫn còn cảnh báo
phụ đề (vi-wide 35, vi-portrait 51, en-wide 0, en-portrait 1); đây không phải bản
“sạch mọi cảnh báo”. Chưa sửa nhịp đọc phụ đề trong vòng sửa nhân vật này. Tài liệu
review từng bản ghi cả giới hạn hình: phụ đề dọc có thể che vùng giày ở một số mẫu.

Fixture trình duyệt cuối: sai số xương tối đa 0.019708 đơn vị local, sai số điểm
tiếp xúc tay/chân 0, ảnh không đổi sau tua ngược, không lỗi JavaScript. Kết quả này
chứng minh hoạt cảnh có thể seek và giữ ràng buộc, không chứng minh cảm xúc hay.

Video thật: `outputs/behavior-character-v6/{vi,en}/{youtube,tiktok}/project/output.mp4`.
Bản thử câm: `outputs/character-performance-review/{youtube,tiktok}/silent-acting.mp4`.
Không commit/push, không đăng mạng xã hội, không kích hoạt lịch chạy trong vòng này.
