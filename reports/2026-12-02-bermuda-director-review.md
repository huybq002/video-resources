# Bermuda — nhật ký dựng và kiểm chứng, 2026-12-02

**Trạng thái: sáu bản cuối đã xuất với piano mới; kiểm định độc lập và đóng ZIP đạt.**

## Biên tập khoa học

Video do chủ dự án đặt hàng; không tự gắn nhãn có số liệu thị trường trending.
Một người kể chuyện mỗi ngôn ngữ; 28 nhịp. Việt dùng Ngọc Linh, Anh yêu cầu
Edge Emma. Không sử dụng giọng Thiện Minh/Anh Khôi trong blacklist. Metadata
không chứng minh đã nghe và duyệt chất giọng.

Phần đầu đi từ đường tam giác trên bản đồ đến mức phơi nhiễm, thời tiết, vùng
nước nông, Gulf Stream, cộng véc-tơ và độ lệch từ. Phần sau mở bằng bong bóng
khí, chuyển sang lực nổi, thí nghiệm có điều kiện, giới hạn quy kết metan, sóng
bất thường và yêu cầu bằng chứng của điều tra. Hai phần dọc bao phủ [0,14) và
[14,28), có câu hỏi và kết ý riêng. Lời kể chuẩn bị một lần; sửa hình giữ PCM.

Không dùng số tai nạn, lưu lượng giao thông hoặc phần trăm rủi ro bịa đặt.
Ví dụ mức phơi nhiễm chỉ so sánh khái niệm. Không kể rằng từ trường Bermuda
làm kim quay loạn, không gọi góc lệch bằng không là trục trặc, không ấn định một
góc từ thực tế ở Bermuda. Không kết luận metan hoặc sóng lớn giải thích mọi vụ
mất tích. Thiếu bằng chứng không được biến thành bằng chứng siêu nhiên hoặc
một nguyên nhân tự nhiên chắc chắn.

## Nguồn thực sự truy cập

- [NOAA Bermuda](https://oceanservice.noaa.gov/facts/bermudatri.html): cơ quan
  nêu không có bằng chứng tần suất mất tích bí ẩn cao hơn các vùng biển lớn,
  đông tàu tương tự; ranh giới không chính thức, thời tiết, nước nông và sai sót
  con người. Trang ghi nội dung gốc năm 2010 không sửa; không gọi đây là phân
  tích dữ liệu tai nạn mới năm 2026.
- [NCEI](https://www.ncei.noaa.gov/products/magnetic-declination): góc giữa Bắc
  thật và hướng từ địa phương, thay đổi theo vị trí và thời gian. Kim phản ứng
  thành phần từ trường ngang tại chỗ, không chỉ chính xác vào một cực từ.
- [NOAA Gulf Stream](https://oceanservice.noaa.gov/facts/gulfstreamspeed.html):
  dòng ấm mạnh, đi bắc dọc Florida rồi đông bắc ra Đại Tây Dương. Không dùng tốc
  độ trang nêu làm tốc độ thực của một tai nạn hay marker trên bản đồ.
- [NOAA rogue waves](https://oceanservice.noaa.gov/facts/roguewaves.html): hiện
  tượng có thật, lớn hơn gấp đôi sóng xung quanh, tăng cường sóng và dòng chảy
  đối hướng có thể góp phần; không có dự báo chính xác mọi trường hợp.
- [May & Monaghan, 2003](https://doi.org/10.1119/1.1582187): đã đọc abstract và
  metadata do nhà xuất bản nộp [Crossref](https://api.crossref.org/works/10.1119/1.1582187).
  Thí nghiệm/mô phỏng vật nổi trên bong bóng lớn, chìm có điều kiện; động cơ
  nghiên cứu ở Biển Bắc. Chưa đọc được toàn văn AIP (403), không tuyên bố đã
  kiểm tra toàn bộ phương pháp, kích thước hay tính chất tương tự mô hình.
- [OpenStax](https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy):
  lực nổi và cân bằng với trọng lượng. Hình lực là minh họa định tính, không CFD.

Web tool trả HTTP 404; đã chuyển sang tải trực tiếp các nguồn chính thức. Hai
URL Gulf Stream đoán trước trả soft-404 và bị bỏ; dùng link thật lấy từ trang
NOAA Bermuda. USGS gas hydrate trả 403; không đưa phân bố địa chất không kiểm
chứng vào video. `outputs/bermuda/research/source-ledger.json` chứa SHA256 các
bản cache được dùng và phạm vi kiểm chứng.

## Hình ảnh và những bản bị loại

Toàn bộ SVG, bản đồ sơ đồ, tàu, mưa, đáy biển, véc-tơ, sóng và ô hồ sơ là nguyên
gốc. Không dùng footage đối thủ, AIS, dữ liệu tai nạn, ảnh hiện trường hoặc ghi
hình thí nghiệm. Hai sóng sin và đường tổng có quan hệ cộng đúng ở đơn vị mô
hình; không là mô phỏng biển thực. Bản dọc bố trí riêng, không crop bản ngang.

| Vòng | Lỗi có bằng chứng | Sửa / phạm vi |
|---|---|---|
| Browser v1 | GSAP ghi đè vị trí SVG khiến tàu trượt về góc/ra khỏi cảnh; tâm kim sai | Tách vị trí tàu vào group cha không animation; đặt điểm xoay kim tại tâm thật |
| Preflight v1 | Nhãn véc-tơ vàng đè chú thích; một số nhãn Anh tạo dòng rỗng | Tách vùng nhãn/chú thích, rút nhãn Course; không thêm ngoại lệ bỏ kiểm tra |
| Phụ đề v4 | Bản dọc Anh thứ hai còn một từ `weight.` khoảng 379 ms | Cân lại trường hợp 7 từ thành cụm 3/4 thay vì giữ đuôi một từ; bốn kiểm thử phụ đề đạt, gồm trường hợp thực tế này |
| MP4 v4 | Xuất thật 278 s nhưng bị bộ dò báo 27 khoảng gần đứng hình, không có đoạn đen | Loại bản; giữ video, log, receipt, edit plan và review trong `outputs/bermuda/rejected-render-v4/`; không giao tệp này |
| Chẩn đoán v5 | Còn khoảng gần đứng ở bản đồ, kim dọc và lực nổi | Thử native 12 fps không tiếng; không gọi là video kể chuyện hoàn chỉnh; sửa vật thể và quá trình thực, không thêm camera drift |
| Preflight bản dọc v6 | Chú thích kết luận NOAA chồng nhãn Florida; render bị chặn trước xuất | Dời riêng chú thích bản dọc lên trên bản đồ; giữ bản ngang đã kiểm tra và toàn bộ lời kể |
| MP4 dọc VI phần 2 v6 | 30 fps phát hiện một khoảng gần đứng hình 21,3–23,3 s, dù mẫu 12 fps trước đó không báo | Lưu bản bị loại trong `rejected-render-v6-vi-part02`; tăng độ rõ vùng khí và cho vật nổi phản ứng ngay; kiểm tra native 30 fps rồi mới xuất lại |
| Xem MP4 bản ngang | Banner giữa bản đồ che phần nhãn Florida ở bản Anh; check tự động không phát hiện | Xem frame 1920×1080 để xác nhận, lưu `rejected-map-banner-{vi,en}`, đưa banner lên trên bản đồ và xuất lại hai master |
| Biên tập hình | Dấu check ở ô hồ sơ dễ gợi một vụ cụ thể đã kiểm tra xong | Đổi thành đường placeholder và dấu hỏi; các tờ thông tin được tập hợp nhưng không bịa giá trị hoặc kết quả |

Kiểm tra hình học browser đo vị trí tàu và điểm xoay kim trên cả sáu bản tại
đầu/giữa/cuối từng shot. Đây là kiểm tra cơ học, không tự duyệt diễn xuất hoặc
thẩm mỹ. 480 mẫu browser đạt; sai số điểm xoay kim đo được là 0 px.

## Piano theo yêu cầu mới của chủ dự án

Đã thay lớp nhạc tổng hợp mặc định bằng sáng tác piano nguyên gốc, dùng mẫu
Salamander Grand Piano của Alexander Holm (CC BY 3.0). Đã đọc README giấy phép
trực tiếp từ kho Tonejs/audio; 13 tệp nốt và README được lưu, kiểm SHA256. Không
dùng lại một ca khúc. Credit được thêm vào mô tả xuất bản Việt/Anh và gói giao.

`scripts/trending/episodes/bermuda_piano.py` viết năm đoạn theo cue đo thật: tò mò,
giải thích hàng hải rõ ràng, câu hỏi thí nghiệm tiết chế, năng lượng sóng và kết
luận lắng. Tiếng piano có attack/decay của mẫu đàn thật; không có pad tổng hợp,
trống hoặc hiệu ứng kinh dị. Các bản dọc lấy đúng vùng nhạc master, thêm fade ở
đầu/cuối phần. Giai điệu/hoà âm là lựa chọn biên tập, không bằng chứng đã nghe
và duyệt cảm giác.

Mỗi lần đổi nhạc so SHA của luồng H.264 trước/sau remux và SHA tệp lời kể. Các
định dạng giao được xuất lại. Hai bản dọc Việt dùng lại đánh giá hình chỉ sau
khi toàn bộ ảnh trích và sheet được xác nhận byte-identical; các master sửa
banner được xem lại. Mẫu piano riêng 35 s được chuẩn hoá -20 LUFS để nghe thử,
không đại diện mức nhạc dưới lời kể.

## Kết quả cuối

| Ngôn ngữ / bản | Giây | Kích thước | Shot | Ảnh hướng diễn đã xem | Cảnh báo đọc |
|---|---:|---|---:|---:|---:|
| vi / youtube | 278.160 | 1920×1080, 30 fps | 36 | 167 | 64 |
| vi / shorts/part-01 | 134.400 | 1080×1920, 30 fps | 16 | 73 | 57 |
| vi / shorts/part-02 | 145.540 | 1080×1920, 30 fps | 21 | 98 | 54 |
| en / youtube | 300.824 | 1920×1080, 30 fps | 43 | 194 | 0 |
| en / shorts/part-01 | 146.512 | 1080×1920, 30 fps | 21 | 92 | 0 |
| en / shorts/part-02 | 156.092 | 1080×1920, 30 fps | 23 | 106 | 0 |

Lệnh thực sự chạy thành công, exit 0:

```bash
env PATH=/tmp/voynich-bin:$PATH /tmp/voynich-venv/bin/python -u scripts/trending/examples/bermuda/verify.py
/tmp/voynich-venv/bin/python /tmp/bermuda-package.py
```

`outputs/bermuda/verification.json` và `verification.log` ghi kết quả độc lập của
sáu bản cuối: giải mã toàn bộ hình/tiếng đạt; 0 khoảng gần đứng hình và 0 đoạn đen
được bộ dò báo; native đúng kích thước, 30 fps; delivery MP4/MP3/WebM và hash đạt.
Tệp lời kể còn đúng SHA ban đầu. Bốn phần dọc là trích PCM chính xác từ master;
nhạc phần dọc ràng buộc SHA score master hiện tại. Toàn bộ receipt và ảnh hướng
diễn gắn đúng SHA video cuối; không dùng receipt của các bản bị loại.

Tổng 730 mẫu hướng diễn mã hoá được xem qua contact sheets. Các mẫu bao gồm đầu/giữa/
cuối hành động, thời điểm tiếp xúc và chuyển cảnh, không phải xem liên tục toàn
video. Hai phần dọc Việt giữ đánh giá hình sau remux chỉ khi mọi ảnh mẫu và sheet
cũ/mới byte-identical; có bằng chứng carry-forward trong editorial-observations.
Các master sửa banner đã trích và xem lại. Chú thích không che Florida nữa;
kim xoay đúng tâm, lực nổi và sóng có biến đổi rõ trong mẫu đã xem; ô hồ sơ không
chứa số liệu vụ tai nạn giả. Những shot giữ cùng mô hình sóng/hồ sơ phục vụ lời
giải thích liên tục, không được tính là ý tưởng thị giác mới chỉ vì đổi shot ID.

Piano thấp hơn RMS lời kể 19.76–20.06 dB; peak PCM mix
-3.29 đến -2.52 dBFS. H.264 payload trước/sau thay nhạc giống nhau
ở cả sáu bản. Đây là kiểm tra mức và tính toàn vẹn, không duyệt nghe. Mẫu piano
35 s ở `outputs/bermuda/music/Bermuda_Piano_Preview.mp3` để nghe riêng; mức preview
được chuẩn hoá, không là âm lượng nhạc nền thực tế.

HyperFrames: 0 cảnh báo layout và 0 cảnh báo tương phản ở cả sáu bản. Các cảnh báo
còn lại đều là `line_unread`: Việt 64/57/54, Anh 0/0/0 theo thứ tự master/phần 1/
phần 2. Không xoá cảnh báo hoặc tăng tốc giọng để che chúng. Kiểm tra phụ đề riêng
xác nhận nguyên văn, tối đa hai dòng, không cụm nào dưới 500 ms; phân bố từ trong
cue vẫn ước lượng, không phải forced alignment đã nghe. Các nhãn khoa học nhỏ cần
xem ở native; contact sheets thu nhỏ không chứng minh mọi chữ dễ đọc trên điện thoại.

Gói giao `outputs/bermuda/Bermuda_VI_EN_6_videos.zip`: 121,215,394 bytes
(khoảng 121.2 MB), sáu MP4, hai mô tả có nguồn/credit, hai thumbnail
và một MUSIC_CREDITS. CRC và SHA256 từng entry đạt; không đóng các bản bị loại.
SHA256 ZIP: `d8cd1809d4cdb0804c5dec596416a769a5e02dca34ad96f207cb7f9ff6c786f2`. Chi tiết từng tệp: `zip-manifest.json`.


## Giới hạn

Không tuyên bố đã nghe liên tục, chất giọng hoàn hảo hoặc có kết quả giữ chân
khán giả. Tất cả mô hình là minh họa, không dữ liệu đo thực tế. Thời gian chia
phụ đề trong cue là ước lượng. Không đăng mạng xã hội, commit hoặc đổi lịch job.
