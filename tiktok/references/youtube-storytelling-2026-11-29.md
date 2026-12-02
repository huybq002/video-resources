# Tham khảo YouTube để cải tiến hoạt hình kể chuyện

Ngày khảo sát: 2026-11-29. Mục tiêu: truyện Việt 60–120 giây, nhân vật hoạt hình,
có diễn biến cảm xúc, cú lật và cái kết; phụ đề ở **bottom** theo yêu cầu chủ kênh.

## Nguồn gốc và phương pháp

Tìm trên YouTube, kiểm tra tên video/kênh trực tiếp từ trang watch của tác giả.
Xem các ảnh storyboard do YouTube cung cấp ở mốc đầu/giữa/cuối; video dài lấy mẫu
5 giây, Black Friday Ninja lấy mẫu 1 giây. Lấy được phụ đề tiếng Anh có timestamp
của Domics, The Egg, TED-Ed và Black Friday Ninja bằng yt-dlp. Hair Love không có
phụ đề tiếng Anh khả dụng trong lần kiểm tra này; phân tích phần hình. Dữ liệu
tham khảo lưu local trong outputs/research/youtube-storytelling-2026-11-29/,
được gitignore; không đưa tài sản/thoại/nhạc của họ vào bản xuất.

Đây là khảo sát có mục tiêu, không phải bảng xếp hạng thị trường hay các video được
chọn ngẫu nhiên. Không có dữ liệu retention riêng của các kênh. Storyboard lấy mẫu
không đủ để đếm mọi cut hoặc suy ra chính xác động tác giữa hai mẫu; không báo số
shot/giây hay chất lượng giọng/nhạc của đối thủ như thể đã đo/nghe toàn bộ video.

## Các dạng đáng học

| Dạng | Video gốc | Quan sát tại mốc mẫu | Ứng dụng cho tool |
|---|---|---|---|
| Storytime cá nhân, nét đơn giản | [Crushes — Domics](https://www.youtube.com/watch?v=eNGgfPs0Xp8), 7:27 | 10–45s: trao đổi, cận phản ứng, hình suy nghĩ; 60/120s đổi nơi chốn; 355s nét mặt có ngượng ngùng | Diễn bằng cả mặt/tay/dáng, đổi cảnh theo ký ức; cận cảnh ưu tiên cảm xúc |
| Hài hoạt hình dọc ngắn | [Black Friday Ninja — The Land Of Boggs](https://www.youtube.com/watch?v=qpT3AzjugVg), 0:23 | 0–3s đám đông/quầy hàng; 4–17s hành động và vật thể; 18–22s về ghế sofa rồi chốt bằng màn hình mua hàng | Dựng nguyên nhân → hành động → phản ứng → vật chứng trả lời; chốt thành kết quả |
| Ngụ ngôn giả tưởng | [The Egg — Kurzgesagt](https://www.youtube.com/watch?v=h6fcK_fRYaI), 8:06 | 5–20s tai nạn và cứu hộ; 45–60s đổi không gian; 120/190/290s dùng hình ảnh để diễn ý tưởng trừu tượng | Mỗi lần lộ quy tắc của thế giới phải có thay đổi thị giác; màu và tỉ lệ hỗ trợ tâm trạng |
| Truyền thuyết có cao trào và giải quyết | [Savitri and Satyavan — TED-Ed](https://www.youtube.com/watch?v=1vB0gFi8uow), 5:41 | 39–54s hành trình đổi địa điểm; 120/270s ánh sáng/không gian căng thẳng; phụ đề 305–315s xác nhận kết quả rồi hai người trở về | Ngoại cảnh tạo tiến triển; cao trào gắn lựa chọn; kết quả phải hiện trên hình |
| Phim gia đình giàu diễn xuất | [Hair Love — Sony Pictures Animation](https://www.youtube.com/watch?v=kNw8V_Fkw28), 6:48 | 60s vật dụng trên màn hình; 90/120/160s hành động và phản ứng khác nhau; 240s ảnh gia đình; 325/360s chuyển sang tương tác gần gũi | Dùng đồ vật gia đình làm mối nối, giữ chỗ cho phản ứng và tương tác khi đoàn tụ |

Nguồn đối chiếu thêm: [The Greatest Regret You’ll Ever Have — Pursuit of Wonder](https://www.youtube.com/watch?v=nh940RAEk-Q).
Mẫu 5–30s dùng nhiều ảnh/footage, 45/60s có đồ họa tối giản, cuối chuyển sang phần
sách/giới thiệu. Đây gần dạng video essay hơn bộ rig nhân vật hiện tại; chỉ tham khảo
cách hình đi theo ý, chưa chọn làm mẫu mặc định cho truyện hoạt hình.

## Kết luận biên tập cho dự án

Hướng phù hợp nhất là **storytime có nhân vật rõ + tình huống giả tưởng có cái giá +
đoạn kết gia đình/cảm xúc nhìn thấy được**. Đây là lựa chọn biên tập cho nội dung đang
làm, không phải khẳng định tổ hợp này sẽ viral. Với chuyện hài, dùng nhịp hành động/
phản ứng/vật chứng như video Boggs; với chuyện suy tư, cho phản ứng dài hơn. Bản ngang
nhiều phút cần cách mở và nhịp chương riêng. Khi chuyển sang dọc ngắn, viết lại opening
phù hợp thời lượng, không bê nguyên phần mở đầu/branding của các video ngang.

1. Trước một cut, hỏi **thông tin gì vừa thay đổi?** Chỉ chuyển cảnh khi có nguyên nhân,
   phát hiện, phản ứng hoặc quyết định. Không tăng số cut bằng cách crop cùng hình.
2. Một hành động có nhịp chuẩn bị → thực hiện/chạm vật → phản ứng → ổn định. Giao cho
   nhân vật một tư thế đúng ý đồ, rồi animate động tác; chớp mắt/nod/zoom không đủ.
3. Mặt, vai và tay phải cùng nói một cảm xúc. Cảnh báo: tay ngăn; giật mình: tay bật
   lên; hối tiếc: co người/ôm tay/đặt tay lên ngực; nghe điện thoại: cổ tay và máy ở tai.
   Kiểm ảnh đầu/chạm/kết thúc để tránh tay/đạo cụ tách nhau.
4. Ngoại cảnh cho biết nơi đến, đường đi và việc đã làm được. Ở cú cận cảm xúc, giảm
   chi tiết cạnh tranh với mặt. Đổi ánh sáng/màu theo hoàn cảnh có chủ đích.
5. Vật kỷ niệm cần có trạng thái trước/sau và trở lại ở đoạn kết. Lần trở lại phải bổ
   sung ý nghĩa/hậu quả, thay vì chỉ phát lại cảnh cũ.
6. Chừa nhịp cho phản ứng sau thông tin quan trọng. Có thể cho giọng tiếp tục khi cắt
   sang vật thể hoặc người nghe; không buộc mỗi câu là một cảnh, cũng không cắt đều.
7. Kết: sau khi quy tắc được giải thích, nhân vật thực sự chọn và làm. Hiện kết quả và
   giữ hình sau lời cuối; người xem không phải đoán phần bị thiếu.

## Những thay đổi đã đưa vào code

- caption_layout.py dùng chung cho các composer sách/truyện: caption neo bottom,
  portrait chừa 220px đáy, landscape chừa 70px. Chiều cao thay đổi theo nội dung,
  không neo caption bằng một tọa độ top ở giữa hình.
- Chỉ caption narration được đánh dấu ngoại lệ cho vùng social-safe trung tâm rất
  bảo thủ của HyperFrames. Chữ/điều khoản trong bối cảnh vẫn kiểm bình thường. Đây
  là lựa chọn bố cục của chủ kênh; không tuyên bố mọi giao diện TikTok giống nhau.
- emotional_cartoon.py thêm tư thế warn/alarm/weary/regret/listen, động tác tay vào
  tư thế, điện thoại đi cùng cổ tay ở tai; chớp mắt lệch nhịp theo nhân vật.
- Cận cảnh căng thẳng chuyển nền lạnh hơn, cảnh nhà mẹ giữ màu ấm; chỉnh giọt nước
  mắt về đúng má. Kịch bản, cue, giọng và bản phối đã duyệt được giữ nguyên.
- Prompt yêu cầu chuỗi diễn xuất và mô tả mục đích mỗi cut. Đây chưa phải một engine
  tự tái tạo phong cách của các kênh hay diễn xuất chuyên nghiệp.

## Cách kiểm chứng sau này

Bản v3 kiểm bằng render/ảnh thực/audio decode; việc cải thiện retention chưa được đo.
Sau khi đăng thủ công, xem chỗ rời video, thời gian xem và tỷ lệ hoàn thành theo độ dài,
chủ đề và nguồn người xem. Thử opening/diễn xuất từng yếu tố; không suy ra nhân quả từ
lượt xem công khai của những kênh tham khảo. Ghi bài học vào learning của pipeline.
