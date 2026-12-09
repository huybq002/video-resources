# Tâm lý học Aiducation — nghiên cứu hình thực, 2026-12-09

Yêu cầu chủ dự án: học màu và phong cách của
[kênh @tm.l.hc.aiducatio](https://www.tiktok.com/@tm.l.hc.aiducatio).
Đây là nghiên cứu ngôn ngữ hình ảnh, không phải xác nhận kênh đang trending.

## Nguồn và giới hạn

Trang hồ sơ thông thường trả challenge shell. Trang nhúng chính thức
<https://www.tiktok.com/embed/@tm.l.hc.aiducatio> trả danh sách 11 video;
oEmbed xác nhận tên kênh. Lưu HTML và JSON thực ở
`outputs/research/aiducation-2026-12-09/`. CDN video trực tiếp không kết nối được;
dùng Tikwm để lấy bản MP4 khớp ID/tác giả đã có trong trang nhúng chính thức.
Đây là phương án tải để nghiên cứu, không phải quyền tái sử dụng video.

| Video chính thức | Độ dài đo bằng ffprobe | Số khung đã mở xem |
|---|---:|---:|
| [4.000 tuần](https://www.tiktok.com/@tm.l.hc.aiducatio/video/7714909424040660231) | 90,301 giây | 30 |
| [Hạnh phúc và cách phản hồi tin vui](https://www.tiktok.com/@tm.l.hc.aiducatio/video/7715622473013726482) | 111,394 giây | 37 |
| [Đừng xen vào nhân quả](https://www.tiktok.com/@tm.l.hc.aiducatio/video/7716435756272651538) | 65,567 giây | 22 |

Tổng 89 khung, lấy mẫu mỗi 3 giây tại khoảng 1,5 + 3n giây, mở đủ 9 bảng ảnh
theo thứ tự; xem thêm 6 ảnh bìa. Không phải xem liên tục hay nghe toàn bộ audio.
Mẫu này cho thấy trạng thái và cách xây hình; không đo được chính xác thời lượng
từng nét vẽ, nhịp cắt dưới 3 giây, giọng, nhạc, hoặc hiệu quả giữ người xem.
Không xác nhận các khẳng định tâm lý/triết lý trong video tham chiếu.
Không suy ra công cụ dựng, font chính xác, TTS hay quy trình AI của kênh.

## Quan sát và cách chuyển thành lựa chọn nguyên bản

| Quan sát có timestamp | Áp dụng vào tool |
|---|---|
| Nền giấy trắng ngà, rìa hơi tối trong cả ba clip | Không gian sơ đồ sáng, gradient giấy rất nhẹ; không đổi màu trời đêm thành ngà |
| 4.000 tuần, khoảng 1,5–10,5s: số đỏ, lưới và phần tô xuất hiện lần lượt | Một biến đổi chính mỗi lượt lời; vẽ đường nối/đồ vật trước, thêm trạng thái rồi giữ kết quả |
| 4.000 tuần 37,5–43,5s: đồng hồ cát → kim cương → hành động cụ thể | Hình phải có quan hệ giải thích; hình mới bổ sung thông tin, không chỉ đổi nhãn |
| 49,5–58,5s: danh sách, ngã rẽ, có/không | Bố cục so sánh có cấu trúc; giữ vật liên quan cùng khung khi cần đối chiếu |
| 73,5–88,5s: trò chơi, lưới tuần, kết bằng con người/niềm vui | Dùng callback hình và kết thúc có ý; không dừng giữa lập luận |
| Hạnh phúc 25,5–43,5s: người kể tin và hai kiểu phản hồi | Nhân vật nét đơn giản, cảm xúc/quan hệ rõ; không cần rig phức tạp để truyền ý |
| 55,5–58,5s và 73,5–76,5s: cân, lưới đối chiếu | Sơ đồ nguyên bản phục vụ câu nói; không dùng toàn bộ hình từ video khác |
| Nhân quả 43,5–55,5s: người áo đỏ, đường gãy, ranh giới và kính/cân | Màu áo nhận diện giữ nguyên; đỏ của ký hiệu phải được giải thích theo cảnh |
| Tay áo trắng và bút cam đỏ xuất hiện ở nhiều trạng thái đang vẽ | Học thứ tự xuất hiện của nét, không bắt buộc chèn một bàn tay lớn che hình |
| Phụ đề ngắn gần dưới vùng minh họa; clip nhân quả có pill nền tối | Giữ chữ tối trên giấy và caption ở đáy theo rule của chủ dự án; bỏ pill/backplate |

Đen mực, đỏ san hô và vàng nhạt là nhận xét bằng mắt. Các mã màu của tool là lựa
chọn mới, **không phải phép đo chính xác màu của kênh**: paper `#faf7ef`, ink
`#252423`, coral `#ce5146`, yellow `#f4dc87`; xanh lá/xanh lam dùng ít, theo ý nghĩa.
Vàng dùng cho vật liệu/trang sách, không thêm hộp màu sau chữ trái rule hiện hành.

## Quy tắc dựng mới

1. Với tâm lý, sách/kể chuyện và đoạn cơ chế phù hợp: ưu tiên paper/ink nguyên bản.
   Một điểm nhìn chính, khoảng trắng có chủ đích, chữ ngắn; native 9:16 bố trí lại
   chủ thể thay vì crop ngang. Nhân vật nữ/nam phân biệt đơn giản bằng cast/hair/
   trang phục đã chọn; không tự suy giới tính chỉ từ tóc.
2. Mỗi câu kể phải có vật/thao tác/hậu quả tương ứng. Cho hình xuất hiện theo đơn vị
   ý, rồi giữ đủ lâu để đọc. Không vẽ lại cùng một người/đồ vật từ đầu mỗi câu;
   giữ cảnh khi ý đang tiếp diễn. Không coi một canvas giấy chung là đa dạng bối cảnh.
3. `WhiteboardStage.stroke` là nét path thật hiện dần; `reveal` là fade ngắn cho
   fill/nhãn. Không mô tả fade này là bàn tay vẽ chữ. Nhân vật là minh họa tĩnh được
   dựng dần, không phải diễn xuất liên tục/đi bộ/nhép miệng.
4. Độ tương phản chữ mực/giấy cao. Coral cho điểm nhấn lớn; không nhồi nhiều màu,
   không đổi toàn bộ palette theo vòng lặp. Chữ không có nền/hộp che hình.
5. Cảnh vật lý ban ngày/ban đêm, ảnh tài liệu và đặc trưng địa chất/thiên văn giữ
   đúng nguồn sáng, vật liệu, màu quan sát được. Chuyển sang giấy phải là chuyển
   sang sơ đồ giải thích có chủ đích, không thay cả hiện tượng thật bằng icon.
6. Một người kể mỗi ngôn ngữ, giữ chính sách giọng đã chọn. Không thay giọng/nhạc
   chỉ vì cập nhật hình. Kiểm snapshot rồi MP4 thật, cả cỡ xem điện thoại.

## Tài nguyên chữ và thử nghiệm

Patrick Hand do Patrick Wagesreiter thiết kế, SIL OFL 1.1, có subset tiếng Việt theo
[metadata Google Fonts](https://github.com/google/fonts/blob/main/ofl/patrickhand/METADATA.pb),
[giấy phép](https://github.com/google/fonts/blob/main/ofl/patrickhand/OFL.txt).
Đây là lựa chọn của project, không khẳng định kênh dùng font này. Font/giấy phép/hash
được lưu tại `scripts/trending/assets/paper-ink/`. Không có ảnh/âm thanh/logo/kịch bản
tham chiếu nào được ghép vào video mẫu.

Mẫu dựng `scripts/trending/examples/paper-ink/` là truyện hư cấu minh họa 24 giây,
không tiếng, hai tỷ lệ. Nó kiểm chứng công cụ và hướng hình, không phải video tâm
lý có nội dung khoa học đã thẩm định, bản lồng tiếng hay kết quả giữ chân khán giả.
