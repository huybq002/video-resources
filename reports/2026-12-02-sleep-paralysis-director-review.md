# Bóng đè — sản xuất và kiểm chứng, 2026-12-02

**Chủ dự án yêu cầu đóng gói bản hiện có; phần kết bị phản hồi thiếu nội dung, chưa được bổ sung. Không coi đây là duyệt nội dung cuối.**

## Biên tập và nguồn

Đơn đặt hàng trực tiếp, không gọi là chủ đề đã có số liệu trending. Một người kể
mỗi ngôn ngữ, Việt Hải Đăng theo lựa chọn chủ dự án; Anh Edge Emma. Lời kể thật
đã tạo: 221,940 s / 265,140 s. 26 beat, hai phần dọc [0,13) và [13,26), native riêng.

Đã truy cập trực tiếp NHS, NIH/NLM MedlinePlus, toàn văn Sharpless 2016, Stefani &
Högl 2021 và mô hình giả thuyết của Jalal 2018. Cache/hash/phạm vi có ở
outputs/sleep-paralysis/research/source-ledger.json. Web tool trả 404, NINDS 403;
không viện dẫn nội dung không truy cập được. Không dùng hình hay đoạn văn của bài
nghiên cứu; cảnh phòng ngủ và mọi sơ đồ là SVG gốc.

Đã sửa cách khẳng định ban đầu: REM atonia chồng lấn ý thức là cơ chế có cơ sở;
vai trò mạng lưới đe dọa/hạch hạnh nhân trong ảo giác là hướng mô hình, không
bằng chứng một vùng duy nhất tạo mọi bóng đen. Không giả ảnh fMRI/EEG hoặc ca bệnh.
Cơ hoành tiếp tục hoạt động; áp lực ngực là cảm giác được ghi nhận, không vẽ quái
vật đè lên ngực hay nói mọi cơ đều tắt. Các gợi ý ngủ đều dựa NHS, không hứa chữa
khỏi; cơn lặp lại gây lo âu/mệt mỏi có hướng trao đổi nhân viên y tế. Không lấy một
cơn để chẩn đoán ngủ rũ, không kê thuốc.

## Các vòng sửa đã có bằng chứng

| Vòng | Phát hiện | Điều chỉnh |
|---|---|---|
| Viết | Ý tưởng ban đầu quy kết mạnh hoạt động hạch hạnh nhân gây ảo giác | Phân biệt cơ chế REM với giả thuyết mạng lưới và giới hạn nghiên cứu |
| Shot plan v1 | Gate thiếu B-roll có mục đích | Chỉ định cutaway chu kỳ REM, hô hấp, lịch ngủ và hồ sơ đúng vai trò |
| Browser v1 | Phòng ngủ ngang scale theo chiều rộng, tràn xuống vùng phụ đề; số đêm dọc chạm mép 100 px | Thu phòng theo cả hai chiều, dựng riêng góc chân giường bản dọc, dời số vào trong; giữ ảnh rejected-browser-v1 |
| Browser v1 | Hai thanh độ dài khác nhau chưa diễn đạt rõ REM và thức chồng lấn | Dải ý thức bắt đầu trước khi dải ức chế REM kết thúc; con trỏ ở đúng phần giao |
| Rà soát hướng diễn v2 | Cảnh giải thích thành phần trùng hình chồng lấn; ảo ảnh ở cảnh phân biệt cảm nhận vẫn đang hiện thêm; hai cảnh hồ sơ lặp | Tách ba thành phần trạng thái, cho ảo ảnh tan đúng ý, dùng chuỗi đánh giá riêng cho giới hạn chẩn đoán; bước tổng kết cho ức chế REM kết thúc |

Các ảnh browser không được gọi là video hoàn thành. Những vòng MP4 bị loại được giữ lại:

- v2: kiểm tra video mã hóa phát hiện **24 khoảng gần đứng hình**, không có khoảng
  đen. Bộ sơ đồ chuyển động nhỏ không đọc rõ ở video; lưu MP4/log/plan ở
  `outputs/sleep-paralysis/rejected-render-v2-vi-master/`.
- v4: sau khi tách các sơ đồ trùng và tăng độ rõ của trạng thái/con trỏ, còn
  **7 khoảng gần đứng hình**, không có khoảng đen. Chúng tập trung ở phòng ngủ và
  bước chân trong giấc mơ; lưu bằng chứng ở `rejected-render-v4-vi-master/`.
- v5: bản ngang Việt đã qua lần kiểm tra video đầu với **0 khoảng đứng hình,
  0 khoảng đen**. Máy quay tiến gần mặt/bàn tay để xem sự bất động, mở rộng để quan sát căn
  phòng khi ảo ảnh tan; toàn bộ phòng cùng di chuyển qua khung cố định để không
  làm lệch tiếp xúc cơ thể/giường. Bước chân trong ô giấc mơ to hơn, chân thật vẫn
  nằm yên. Không nới ngưỡng phát hiện đứng hình.
- Bản dọc: sau khi xem ảnh thực tế, phóng phần phòng từ 660 lên 880 px trong
  khung 1080 px để mặt/bàn tay dễ thấy hơn, vẫn giữ riêng vùng phụ đề dưới.
- v5 dọc Việt phần 2: **7 khoảng gần đứng hình**, không có khoảng đen. Khác với
  bản ngang, ba thanh cảm giác và hai thanh so sánh chỉ cao 10 px trong khung
  1080×1920, cảnh nằm nghiêng chiếm quá ít chiều cao. Giữ MP4/log/plan ở
  `rejected-render-v5-vi-portrait-02/`. Vòng v6 chỉ sửa bản dọc phần 2 của hai ngôn
  ngữ: thanh chỉ báo 40 px, hình chăn và nếp gấp lớn hơn, nệm giữ nâng gối/cơ thể.
  Không thay bản ngang đã kiểm tra, không thay lời đọc, không nới detector.
  Bản dọc Việt v6 đã xuất và qua kiểm tra ban đầu với 0 đứng hình/0 đen.
- Rà soát trước đóng gói: HF báo 5/3 chú thích Việt dọc và 6/4 chú thích Anh
  dọc vượt vùng an toàn trung tâm khi xuống dòng (không phải phụ đề lời kể).
  Không gắn cờ bỏ qua: nâng các ghi chú không thuộc phòng ngủ lên baseline 1195 px,
  dời dòng trạng thái trong sơ đồ chồng lấn để giữ khoảng cách. Bản dọc vẫn giữ
  phụ đề dưới theo lựa chọn chủ dự án. MP4 Việt trước sửa được giữ tại
  `rejected-layout-vi-portrait-{01,02}/`.
- Bản ngang Anh v5 bị loại: 4 khoảng gần đứng hình ở cảnh phân biệt ác mộng,
  không có khoảng đen; thêm 3 HF dead_stretch ở sơ đồ chồng lấn. Giữ MP4/log ở
  `rejected-render-v5-en-master/`. Cho thanh so sánh/cảm giác Anh đủ cao 40 px;
  tiếp cận sơ đồ chồng lấn theo camera nhỏ để nhìn rõ ranh giới được giải thích,
  giữ chuyển động liên tục qua các cut trong cùng beat. Preflight bản Anh sửa
  không còn dead_stretch. Cả bốn preflight dọc sửa có 0 layout warning, chỉ còn
  cảnh báo tốc độ đọc đã ghi nhận, không nới các kiểm tra.
- Môi trường: một lần capture Anh bị hủy với `render_cancelled_parent_exited`
  trước khi có MP4 hoàn chỉnh. Log riêng `en/youtube/project/render-cancelled-parent-exited.log`;
  chạy lại trong phiên được theo dõi. Đây không phải một video đã hoàn thành.
- Bản dọc Anh phần 1: phát hiện 1 khoảng gần đứng hình 2,07 s ở beat định nghĩa
  ranh giới ngủ/thức; giữ tại `rejected-render-en-portrait-01/`. Vòng sửa tăng
  dấu chuyển trạng thái 24→44 px cho riêng bản dọc Anh, đưa nhãn lên trên dải để
  không che chữ khi dấu chạy qua. Không thay nội dung hoặc lời kể.
- Bản dọc Anh phần 2: 1 khoảng gần đứng hình 2,27 s ở beat giới hạn chẩn đoán,
  không có khoảng đen; giữ tại `rejected-render-en-portrait-02/`. Tăng độ rõ lớp
  highlight 0,24→0,32 và thêm dấu hướng đọc đi qua ba hàng thông tin. Dấu này chỉ
  dẫn đọc mô hình, không mô phỏng xét nghiệm hay ra chẩn đoán. Đã xuất lại.
- Thumbnail: bỏ chữ tiêu đề sẵn trong nền minh họa bị chồng với headline. Đây là
  thay đổi thumbnail, không thay hình hoặc lời kể trong video.

Chuyển động máy quay không phải bằng chứng nội dung hay; cần xem ảnh mã hóa cuối
và giữ giới hạn của việc lấy mẫu. Không dùng số lần cắt hay kiểm tra máy để tự
phong chất lượng nghệ thuật.

## Piano

Giai điệu mới riêng cho giấc ngủ, chậm 60–66 BPM, từ nhận diện cảm giác bất lực
đến giải thích rõ và kết thúc bình tĩnh. Không dùng lại bài Bermuda. Chỉ tái dùng
bộ mẫu đàn Salamander Grand Piano của Alexander Holm, CC BY 3.0 và hàm phối; credit
và cache hash giữ đầy đủ.

Kiểm tra metadata của bản phối đầu phát hiện lỗi biến `sections` trong hàm tái
sử dụng bị che bởi danh sách kết quả, khiến chỉ bốn nốt kết được tạo. Đã sửa tên
biến chứa kết quả, giữ nguyên các đoạn/chốt mặc định của Bermuda; không tái tạo
các video Bermuda cũ. Bản phối Việt sửa có **5 đoạn, 188 sự kiện nốt**, từ 0,12 s
đến 217,01 s. Hàm tập này và verifier nay chặn bản thiếu đoạn/nốt; delivery và
review ảnh phải chạy lại theo hash MP4 mới. Đây là kiểm tra dữ liệu và tín hiệu,
không phải khẳng định đã nghe duyệt âm thanh.

Hai regression test sử dụng PCM giả đã chạy và pass: giữ các đoạn mặc định của
Bermuda, và dùng đúng các đoạn tùy chọn mà không biến chúng thành danh sách rỗng.
Log: `outputs/sleep-paralysis/piano-regression.log`. Các kiểm tra này không thay
việc kiểm tra bản phối thật. Không dùng nhạc kinh dị/heartbeat/jumpscare. Chỉ ghép
nhạc sau khi xuất hình, giữ nguyên luồng hình và tệp lời kể; kiểm chứng cuối còn chờ.

## Kết quả cuối

Đã xem đủ 724 ảnh hướng diễn mã hóa của sáu bản (159/74/85 Việt; 203/78/125 Anh). Đây là lấy mẫu, không xem/nghe liên tục.

Kiểm định sản xuất nghiêm ngặt đã chạy nhưng dừng ở bản Việt ngang: còn hai cảnh báo HyperFrames `dead_stretch` dài 4,075 s và 3,335 s, mặc dù bộ kiểm tra video mã hóa báo 0 frozen/0 black. Không gọi strict gate là đạt. Kiểm tra đóng gói riêng giữ lại các cảnh báo này và kiểm tra giải mã/hash/PCM; kết quả ghi ở `packaging-verification.json` khi hoàn tất.

Chủ dự án phản hồi nội dung thiếu kết luận rồi yêu cầu đóng gói các video. Gói chứa bản hiện có, chưa viết/đọc/xuất lại phần kết. Tình trạng này cũng được ghi trong README của ZIP.

## Giới hạn

Không tự chấm điểm nghệ thuật, không khẳng định nghe liên tục, không có số liệu
khán giả. Sơ đồ là khái niệm, không dữ liệu bệnh nhân. Phụ đề nội cue ước lượng.
Không commit, đăng mạng xã hội hoặc thay lịch chạy.

## Gói giao bản hiện có

Kiểm tra đóng gói riêng đã hoàn tất cho cả sáu video: giải mã đầy đủ hình/âm thanh, kích thước/FPS, hash delivery/direction, nhạc và PCM excerpt đều đạt. Không thay thế strict production gate đã thất bại ở trên hoặc yêu cầu sửa nội dung.

ZIP `outputs/sleep-paralysis/Sleep_Paralysis_VI_EN_6_videos.zip`: 98252833 byte; 6 MP4 cùng 2 thumbnail, 2 mô tả, credit nhạc và README trạng thái. CRC mọi entry và SHA256 từng entry đã đối chiếu. SHA256 ZIP: `f859ade4a3f061df94e92c18a608cf2ed79ef403d98cd07cc5991d4d9741701d`.
