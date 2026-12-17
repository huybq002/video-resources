> **Owner rejected this v1 after delivery.** Its technical checks did not establish
> narration accuracy or scene quality. Subsequent ASR of its actual encoded VI
> audio found an unexpected repeated clause around 31–41s; see
> `outputs/pharaoh-v2/audio-audit/baseline-vi/audio-review.json`.
> Do not use this report as artistic approval. Revision/tool findings are separate.

# Lời nguyền Pharaoh — báo cáo sản xuất 2026-12-03

Tập đặt trực tiếp theo ý tưởng của chủ kênh, không phải một chủ đề được xác nhận đang trending.
Hai master Việt/Anh và bốn phần dọc native đã qua kiểm định độc lập cuối.
Các số liệu dưới đây lấy từ outputs/pharaoh/verification.json, không phải từ kế hoạch.

## Nội dung và nguồn

Câu hỏi: vì sao một cái chết sau khi mở mộ trở thành bằng chứng trong một câu chuyện về lời nguyền?
Kịch bản 24 beat, một người kể chuyện mỗi ngôn ngữ, có hai chương và phần kết trả lời cả thống kê lẫn nấm mốc.

- Mark R Nelson, BMJ 2002: https://pmc.ncbi.nlm.nih.gov/articles/PMC139048/ — 44 người phương Tây được ghi chép, 25 có khả năng phơi nhiễm, 19 thuộc nhóm so sánh; ngày mất có cho 25 và 11. Tuổi mất trung bình 70/75 không phải số năm sống sau khai quật. Không tìm thấy liên hệ có ý nghĩa thống kê không chứng minh hai nhóm giống hệt nhau. Mẫu nhỏ, thiếu hồ sơ và bỏ ngoài nhiều người Ai Cập giới hạn kết luận.
- CDC: https://www.cdc.gov/aspergillosis/about/index.html — nguy cơ Aspergillus có thật, đa số người hít bào tử không mắc bệnh; nhóm suy giảm miễn dịch/bệnh phổi dễ tổn thương hơn. Đây không phải chẩn đoán năm 1923.
- Griffith Institute: https://www.griffith.ox.ac.uk/discoveringTut/ — bối cảnh khám phá năm 1922. Không chép ảnh lưu trữ có quyền được bảo lưu.

Công cụ web lỗi; đã tải/đọc các trang gốc bằng HTTPS, có cache/hash/phạm vi mệnh đề trong research/source-ledger.json. Không nguồn nào được dùng để xác nhận bào tử trong vụ này sống từ thời an táng. Bệnh sử Carnarvon được thuật lại không bị đổi thành ca nhiễm nấm đã xác nhận.

## Các lượt bị loại và sửa

Nhà văn/biên kịch: bỏ cách giải thích đóng kín kiểu “nấm đã giải mã lời nguyền”; giữ sự tò mò bằng vấn đề người sống bị bỏ khỏi danh sách và ba bước hiện diện → phơi nhiễm → gây bệnh. Thêm kết luận hai phần và đoạn kết về cách một tiêu đề trở thành niềm tin.

Đạo diễn: bản browser đầu lặp trang báo với các thanh ngang và lưới người. Đã thay bằng bệnh sử ba giai đoạn, hai nhóm 25/19 riêng, tuổi mất trên cùng nền so sánh, tám ngày mất chưa biết, hồ sơ người sống được đưa trở lại. Biểu tượng 1922 dưới “tuổi mộ” bị bỏ vì dễ hiểu sai. Không dùng lại chai nước/tủ đông/phòng ngủ của các tập trước; đã mở đối chiếu sheet đầu của supercooling và sleep-paralysis, đây không phải rà toàn bộ thư viện.

Preflight phát hiện lỗi đường dẫn ffprobe môi trường, chữ dọc vượt vùng an toàn, tween đọc/đá mộ trùng và dấu hỏi tương phản thấp khi fade. Đã cấu hình binary thật, sửa vị trí/chuyển động/độ trong suốt; không hạ ngưỡng.

MP4 30 fps đầu bị loại: 30 đoạn gần đứng hình, 0 đen. Bản lỗi và log giữ tại rejected-encoded-v1/. Đã mở xem director_sheet_2.jpg và director_sheet_3.jpg của bản đó. Chỉ chuyển biểu tượng nhỏ không đủ tạo diễn tiến đọc rõ: sửa thẻ bệnh sử, đưa nhóm hồ sơ vào so sánh, trang danh sách nhường chỗ cho hồ sơ người sống, đưa tám hồ sơ thiếu vào sổ, bào tử rõ hơn và đưa các thẻ bằng chứng lên bàn. Đây là chuyển động đối tượng minh họa, không thêm drift camera hoặc mô phỏng số liệu sinh học.

Piano ban đầu bị chặn vì cache thiếu mẫu Fs2 cho bè trầm mới. Đã tải đúng mẫu từ cùng bộ Salamander và bổ sung hash/credit; không nới giới hạn chuyển cao độ một bán âm. Các bản thử thật với lời kể ở 3 fps đã đi từ 1–2 cảnh báo còn lại về 0 frozen/black trên cả sáu. Chúng chỉ để thử chuyển động, không được coi là bản bàn giao. Sau đó còn sửa khoảng cách hàng hồ sơ và chú thích bị chồng trong landscape, rồi kiểm lại trước khi render sáu file 30 fps.

## Kết quả kiểm định cuối

| Ngôn ngữ / bản | Giây | Shot | Mẫu mã hóa đã xem | Cảnh báo |
|---|---:|---:|---:|---|
| VI / youtube | 321.960 | 47 | 191 | {} |
| VI / shorts/part-01 | 164.620 | 24 | 96 | {} |
| VI / shorts/part-02 | 158.880 | 24 | 99 | {} |
| EN / youtube | 255.648 | 41 | 167 | {} |
| EN / shorts/part-01 | 129.948 | 21 | 84 | {} |
| EN / shorts/part-02 | 127.240 | 21 | 87 | {'craft': 2} |

Đã mở xem 724 mẫu direction cuối qua contact board, gồm trạng thái trước/giữa/sau, điểm cuối chuyển động và dissolve. Các frame JPEG trùng byte có thể được gom cùng một ô; mapping và hash có trong review/viewing-boards/index.json. Biên bản editorial gắn SHA256 từng MP4 cuối; không lấy số frame trích xuất làm bằng chứng tự duyệt nghệ thuật.

Kiểm độc lập chạy thật scripts/trending/examples/pharaoh/verify.py: nguồn/nhạc cụ, đúng giọng, giữ hash lời kể ban đầu, payload hình sau remux piano, direction/review, codec/kích thước/30 fps, exact-PCM [0,12) và [12,24), delivery và giải mã toàn bộ audio/video. Tất cả cuối có 0 frozen/black và 0 cảnh báo layout/contrast/source-lint. Log: outputs/pharaoh/final-verification.log.

Piano riêng gồm năm phần theo cue; nhạc cụ Salamander Grand Piano của Alexander Holm, CC BY 3.0. Mức nền thấp hơn lời theo RMS: 19.2–20.4 dB; peak lớn nhất -1.55 dBFS. Các phép đo không thay thế nghe duyệt.

## Giới hạn

Hình lăng mộ, hồ sơ, lá phổi và bào tử là minh họa nguyên bản; không phải phục dựng, ảnh đo, bệnh án thật hay hoạt ảnh theo tốc độ bệnh. Các thẻ bằng chứng dùng chuyển động đồ họa có chủ đích, camera chủ yếu trực diện để đọc; không có diễn viên lịch sử hoặc khẳng định diễn xuất người thật.

Màu hai nhóm chỉ khả năng phơi nhiễm/nhóm so sánh, không chỉ chết/sống. Thanh tuổi được vẽ dần để giới thiệu hai số cố định, không phải chuỗi dữ liệu theo thời gian. Cửa mộ và hồ sơ trở lại có chủ đích; chuyển cảnh cuối 0,3 giây còn hòa chồng tiêu đề ngắn. Hai cảnh báo EN dọc phần 2 là các cụm năm từ hiện khoảng 1,43 giây, dưới sàn công cụ 1,50 giây; chưa sửa bằng cách đổi lời kể hoặc hạ ngưỡng.

Xem theo mẫu/contact sheet không phải phát/nghe liên tục. Chưa xác nhận phát âm, chất giọng và nhạc bằng tai; chưa có số liệu khán giả/retention hoặc chứng cứ xu hướng hiện tại. Timing chữ trong cue là ước tính. Cảnh báo line_unread còn lại được giữ nguyên trong bảng nếu có; không tự suy ra người xem đều đọc kịp hoặc video hoàn hảo.

## Bàn giao

Các project ở outputs/pharaoh/{vi,en}/{youtube,shorts/part-01,shorts/part-02}/project/.
ZIP chứa 6 MP4, 2 mô tả có nguồn, 2 thumbnail đã mở xem, README và credit nhạc. Không tự đăng, commit hoặc đổi lịch job.

ZIP: outputs/pharaoh/Pharaoh_VI_EN_6_videos.zip (102,563,660 bytes). CRC và SHA256 từng entry: passed. SHA256 ZIP: `d262ff669f32e4521a616bee54306bb083dade8c45b6c150276acba8c4606dc7`.

Kiểm mã py_compile các script mới, whitespace cho cả file chưa tracked và git diff --check. Giữ nguyên thư mục scripts/musicvideo/ có sẵn.
