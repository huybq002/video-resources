# Nước siêu lạnh — báo cáo sản xuất, 2026-12-02

**Hoàn tất sáu file cuối và ZIP. Kiểm định độc lập đạt; còn cảnh báo tốc độ đọc được liệt kê bên dưới. Không coi kiểm tra kỹ thuật là duyệt nghe hoặc chứng nhận nghệ thuật.**

## Viết và khoa học

32 beat Việt/Anh, một người kể mỗi ngôn ngữ: Hải Đăng / Emma. Hai chương có câu
hỏi và kết luận riêng; nội dung không dừng ở màn chai chuyển trắng. Kết giải thích
đủ ba khâu: làm lạnh trước → tạo mầm → nhiệt ẩn tỏa ra và cần đường thoát nhiệt.

Đã truy cập trực tiếp/cached/hash các giải thích do Physics Van, University of
Illinois biên soạn; OpenStax University Physics; abstract tác giả Lu/Raz trên arXiv,
có DOI PNAS 2017. Không dùng các phỏng đoán/độc giả gửi của trang Q&A làm kết quả
thí nghiệm có kiểm soát. Web tool HTTP404, một số trang khác 403/404, không viện
dẫn các trang không đọc được.

Sửa hai tiền đề: đây là supercooling, không phải inverse Mpemba; băng lan khắp
chai không có nghĩa 100% khối lượng thành băng cứng. Phép tính lý tưởng
4186×5/333000 = 0,06285, khoảng 6% khối lượng; bỏ qua nhiệt dung chai/trao đổi nhiệt.
Không khẳng định đây là nhiệt độ, tỉ phần băng hoặc tốc độ đo trên chai minh họa.
Không nói nước tinh khiết không thể đông, mọi tạp chất đều tạo mầm, hoặc gõ mạnh
hơn bảo đảm thành công.

## Các vòng loại và sửa

- Kịch bản Anh đầu có phần dọc 2 dài hơn 180 s; rút câu giải thích trùng ở beat 27,
  giữ đủ ý phân biệt mặt trước với đông hoàn toàn. Tạo lại lời Anh trước khi chốt
  hash sản xuất; bản Việt không bị đổi. Bản soạn hình đọc cue cũ trong lúc TTS mới
  chưa xong bị chặn vì text không khớp; đã chạy lại sau khi TTS hoàn tất.
- Preflight chặn origin SVG không được hỗ trợ và dissolve dài hơn phần giữ hình
  sau hook. Dùng origin hợp lệ và hard cut có mục đích vào mô hình đá nhão.
- Xem browser: nhãn cụm băng bị hình chạm; sửa khoảng cách. Mũi tên pha/nhiệt ban
  đầu dễ hiểu nhầm chiều chuyển pha thành dòng nhiệt; đổi thành năng lượng đi vào
  mô hình tan và đi ra khỏi mô hình đông. Làm rõ ngưỡng của nhiệt kế khái niệm.
- Hình mặt trước ban đầu co giãn cả tinh thể, không đúng ý tăng trưởng: đổi thành
  lộ dần trường tinh thể bằng clip. Vòng clip tiếp theo làm mất băng dù bố cục
  qua: ID clip trùng giữa các shot và group bên trong clipPath gây vùng cắt rỗng.
  Tách ID từng shot và dùng rect trực tiếp trong clipPath; ảnh trước/giữa/sau cùng
  kiểm tra pixel xác nhận trường băng xuất hiện và vẫn có nước lỏng. Đây là kiểm
  tra đồ họa browser, không đo tỉ phần vật lý hoặc duyệt MP4.
- Hai lần capture bị hủy (`render_cancelled_parent_exited` / chủ động dừng khi
  phát hiện clip sai); không tính là xuất phim thành công.
- MP4 Việt v4 thực sự xuất xong nhưng bị loại: **22 khoảng gần đứng hình, 0 đen**.
  Giữ MP4/log/plan/review tại outputs/supercooling/rejected-render-v4-vi-master/.
  Mầm, nhánh băng, chỉ báo nhiệt, biểu tượng so sánh và đường thoát nhiệt chiếm quá
  ít diện tích để đọc chuyển động. Tăng chi tiết vật thể, thêm ô cận cảnh cùng
  quá trình và các gói năng lượng mang nghĩa rõ; không thêm camera trôi hay nới
  ngưỡng phát hiện. Vòng v5 còn 2 khoảng gần đứng hình ở mầm trên bề mặt và
  lưới khối lượng; tăng kích thước/độ rõ của thay đổi thật. Bản Việt ngang cuối
  đạt 0 frozen / 0 black, có 192 mẫu hình mã hóa đã xem trên 11 sheet.
- Các cảnh so sánh trạng thái, biến số chai và chuỗi nguyên nhân đã được thay
  từ ba thanh chung thành bình nước, hạt/bề mặt/đồng hồ và biểu tượng cơ chế gốc.
  Không dùng lại phòng ngủ, nhân vật hoặc động tác tập trước.

- Bản Anh ngang v6 bị loại với 3 khoảng gần đứng hình ở beat 12/17/22; tăng
  kích thước mầm/tinh thể và đường viền khối lượng, cho hành động đọc được sớm
  hơn mà không đổi lời kể hoặc nới ngưỡng. Các lần hủy do mất parent không tính
  là thành công; các vòng tiếp theo ghi riêng bên dưới.
- Bản Việt dọc phần 1 v6 bị loại với 6 khoảng gần đứng hình ở mặt trước băng.
  Tăng chai và vùng hành động trong bố cục dọc, chỉnh thời điểm tiếp xúc/khởi
  phát. Bản xuất lại đạt 0 frozen / 0 black; 99 mẫu trên 6 board đã xem.
- Rà gói đăng phát hiện credit nhạc cụ được sao chép kèm tên/diễn biến tập bóng
  đè. Sửa tên thành Supercooled Water và năm phần nhạc đúng tập hiện tại trong
  cả CREDITS và mô tả vi/en. Giai điệu thực đã được soạn riêng trước đó; lỗi này
  nằm ở mô tả credit, không đổi nguồn/giấy phép nhạc cụ.

- Bản Anh ngang v7 còn 2 khoảng gần đứng hình (131,467 s / 2,567 s và
  242,167 s / 2,000 s), nên bị loại. Xem 9 ảnh MP4 tại các thời điểm tương ứng
  cho thấy ô phóng đại đã phủ kín băng trong khi mặt trước còn đi xuống phía
  dưới, và cuối đoạn lưới chỉ còn thay đổi đường viền nhỏ. Sửa ô chi tiết theo
  dõi chính ranh giới đang tăng trưởng; sáu ô tử số được dựng tăng dần trong
  toàn lời giải tính toán. Không dùng camera toàn cảnh trôi để né detector.
  Bản Anh ngang v8 xuất lại đạt 0 frozen / 0 black; sau phối piano, đã xem đủ
  255 mẫu hình mã hóa trên 15 sheet và kiểm định độc lập file cuối.

- Bản Việt dọc phần 2 ban đầu bị loại: **10 khoảng gần đứng hình, 0 đen**.
  Xem sheet MP4 cho thấy biểu tượng trong ba hàng và gói nhiệt quá nhỏ so với
  khung dọc. Dựng lại hàng cao hơn, biểu tượng 2,1× với nhãn riêng; tinh thể,
  sáu ô tử số và gói nhiệt lớn hơn. Không đổi khung ngang đã đạt. Xem 12 ảnh
  browser vi/en xác nhận nhãn/hình không đè nhau; kiểm tra chênh sáng ở các
  thời điểm lỗi là phép đo ảnh browser hỗ trợ chẩn đoán, không thay kiểm tra
  MP4. Bản Việt phần 2 xuất lại đạt **0 frozen / 0 black** trước phối piano.

- Bản Anh dọc phần 1 bị loại với 4 khoảng 2,0 s tại beat 4 (30,567 / 33,333 /
  35,733 / 41,700 s). Sheet MP4 cho thấy ba đường nhấn định nghĩa quá mảnh
  khi bản Anh đọc lâu hơn. Tăng diện tích nhấn đọc ở đúng cảnh phân biệt các
  thuật ngữ, ghi rõ đó không phải đồ thị nhiệt độ/thời gian thí nghiệm. Sửa
  chỉ bản Anh dọc phần 1; bản xuất lại đạt 0 frozen / 0 black, 135 mẫu
  hình mã hóa đã xem trên 8 board.

- Bản Anh dọc phần 2 ban đầu còn 5 khoảng gần đứng hình tại 3,033 / 60,100 /
  70,367 / 129,000 / 165,433 s. Xem năm frame MP4 tại các chỗ lỗi xác nhận
  tinh thể nét mảnh, lưới dùng chưa hết vùng dọc và đường thoát nhiệt quá ngắn.
  Thêm lõi lục giác vào tinh thể minh họa, tăng lưới 100 ô trong vùng trống,
  thêm ký hiệu năng lượng đang rời tinh thể và bố trí chai lệch trái ở đoạn
  kết để dòng nhiệt có đường đi dài, dễ đọc. Đã xem bốn ảnh browser mới;
  các vòng kiểm định lại ghi bên dưới. Không thay audio hoặc ngưỡng detector.

- Vòng tiếp theo của Anh dọc phần 2 còn duy nhất một khoảng 2,067 s tại
  70,367 s, cuối beat tính toán. Thêm nhãn lớn MODEL ESTIMATE / NOT MEASURED
  được lộ dần trong câu cuối (khoảng cue tương ứng), khiến hình thể hiện đúng
  giới hạn mà người kể đang nói. Không dùng rung/zoom hay giảm ngưỡng. Bản xuất
  v11 đạt 0 frozen / 0 black; đã phối piano và xem 122 mẫu trên 7 board, nhưng
  kiểm định độc lập tiếp theo vẫn loại bản này vì vị trí chữ ngoài vùng an toàn.

- Kiểm định độc lập lần đầu qua bản Việt ngang nhưng chặn bốn bản dọc vì
  `outside_safe_zone`: tiêu đề có bbox top=280, cao hơn vùng Shorts top=288;
  nhãn MODEL ESTIMATE / NOT MEASURED và ghi chú chuỗi nguyên nhân thấp hơn
  đáy an toàn 1248. Công cụ preflight vẫn trả exit 0 / ok=true khi có warning,
  nên chỉ dựa vào trạng thái thành công đã bỏ sót. Đã thêm yêu cầu đọc structured
  warnings vào prompt bàn giao. Hạ tiêu đề 20 px, đưa nhãn giới hạn vào band
  1090–1240, bố trí lại lưới/công thức và bỏ ghi chú trùng với ba hàng giải thích.
  Giữ nguyên mọi lời kể và hai master. Xem ba ảnh browser mới không chồng hình;
  preflight lại trước khi render. Các bản bị loại lưu tại rejected-safe-zone-*/.
  Cả bốn bản dọc xuất lại đạt 0 layout/contrast warnings và 0 frozen/black;
  đã xem lại đủ 447 mẫu mới sau phối piano, cập nhật observations với hash
  của file cuối. Giữ 447 mẫu của hai master không đổi, tổng 894 mẫu cuối.

## Âm thanh và nguồn lực

Nhạc piano mới chia 5 phần theo cue, giai điệu riêng cho tập này; nhạc cụ là bộ
mẫu Salamander Grand Piano, Alexander Holm, CC BY 3.0, có cache/hash/credit.
Phối sau hình, giữ nguyên luồng video/lời kể, kiểm tra ducking và peak bằng tín hiệu.
Chưa gọi đó là nghe duyệt giọng hay âm nhạc.

## Kết quả và giới hạn

Kiểm định độc lập cuối chạy thật `scripts/trending/examples/supercooling/verify.py`
và đạt cả sáu edition. Log: `outputs/supercooling/final-verification.log`;
receipt: `outputs/supercooling/verification.json`. Lần đầu bị chặn vẫn được giữ ở
`rejected-safe-zone-verification.log`; không sửa verifier hoặc giảm ngưỡng.

| Ngôn ngữ / bản | Thời lượng đo (s) | Shot | Mẫu mã hóa đã xem | Cảnh báo đọc |
|---|---:|---:|---:|---:|
| VI / youtube | 289.280 | 37 | 192 | 96 |
| VI / shorts/part-01 | 143.280 | 19 | 99 | 69 |
| VI / shorts/part-02 | 147.520 | 19 | 91 | 76 |
| EN / youtube | 348.136 | 57 | 255 | 0 |
| EN / shorts/part-01 | 173.256 | 29 | 135 | 0 |
| EN / shorts/part-02 | 176.400 | 29 | 122 | 1 |

Tất cả là native 30 fps: master 1920×1080, dọc 1080×1920. Kiểm lại giải mã toàn bộ
âm thanh/video, nguồn khoa học/nhạc cụ, bảo toàn hash lời kể ban đầu, payload hình
sau remux piano, direction/review/delivery và exact-PCM bounds [0,16), [16,32).
Tất cả 0 frozen / 0 black và 0 layout / contrast warning. Piano thấp hơn lời
19.0–20.6 dB theo RMS đo; peak lớn nhất -0.26 dBFS.

Đã thực sự mở và xem **894 mẫu mã hóa trên 53 sheet/board cuối**, gồm phase, tiếp xúc
và dissolve. Hai thumbnail cũng đã mở xem. Không khẳng định xem/nghe liên tục,
duyệt phát âm/giọng/nhạc bằng tai, có thí nghiệm thật, dữ liệu trend hay retention.

Giới hạn còn lại:

- Các cảnh là mô hình nguyên bản: trường băng/tia sáng/mầm/đồng hồ/nhiệt đều
  khái niệm, không phải ảnh đo. Một số nét nhánh tinh thể vượt khung xanh của
  mô hình phóng đại; đây không được dùng như thành chai vật lý. Cảnh đưa mầm
  là cutaway cơ chế, không phải hướng dẫn cho đá đi xuyên nắp đóng.
- Thời gian phụ đề trong cue là ước tính. Cảnh báo `line_unread` giữ nguyên
  trong bảng; bộ đếm theo khoảng trắng làm tiếng Việt có nhiều token hơn từ
  ngôn ngữ học, nhưng không tự chứng minh tất cả người xem sẽ đọc kịp. Bản Anh
  phần 2 có câu “solid through impact alone.” hiện khoảng 1,23 s so với floor
  công cụ khoảng 1,27 s. Không tắt hoặc hạ ngưỡng cảnh báo.
- Lưới sáu ô là tử số khối lượng trong phép tính, không phải sáu vùng thể tích
  băng hay tốc độ phát triển đo được. Nhãn giới hạn hiện theo câu kết của beat;
  chữ phụ nhỏ cần xem ở kích thước native. Các thanh nhấn định nghĩa không phải
  đồ thị nhiệt/thời gian. Hai lớp tiêu đề trong cảnh có hòa lẫn ngắn ở dissolve;
  phụ đề lời kể vẫn chỉ một lớp dưới.

ZIP: `outputs/supercooling/Supercooling_VI_EN_6_videos.zip`,
105,711,937 bytes, 12 entry (6 MP4, 2 mô tả, 2 thumbnail, README và credit).
Đã mở kiểm CRC và đối chiếu SHA256 từng entry với file nguồn.
SHA256 ZIP: `e7522c3ee452839ca683402ffc9a2cab671a71e3a4f367a13b14c896650f339d`.
Manifest: `outputs/supercooling/zip-manifest.json`.

Kiểm mã: `py_compile` các script tập và `git diff --check` đạt. Không đổi renderer
chung, không commit, đăng hoặc sửa lịch chạy.

## Prompt bàn giao cho AI khác

`.github/prompts/create-reviewed-video.md` ghi lại quy trình tám giai đoạn từ
request/ý tưởng, khôi phục context, nguồn, ba lượt biên tập, hình sát lời, giọng,
native render đến xem MP4 → sửa → kiểm định độc lập → ZIP. Có điều kiện dừng,
giới hạn công cụ, preservation/hash và bài học preflight ok=true vẫn có warning.
Đã kiểm UTF-8, tám giai đoạn, code fence và 12 đường dẫn vận hành. Đây là kiểm
tài liệu, không phải bằng chứng một AI khác đã thực thi thành công prompt.
