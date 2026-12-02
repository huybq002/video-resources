# Còn duyên — nghiên cứu, viết lại và sửa hình từ MP4

Bản sản xuất đã xuất và kiểm chứng ở `outputs/after-breakup-v7/`, gồm VI/EN: mỗi ngôn ngữ một
master ngang và hai phần dọc gốc. Các bản v2/v3 trước đó không còn là bản giao cuối.
Không commit, đăng YouTube hoặc thay lịch. Kết quả dưới đây lấy từ file xuất cuối,
bảng hình đã xem và kiểm chứng độc lập; không lấy kết quả của bản dựng bị loại.

## Nghiên cứu thực tế

Đã đọc skill dự án yt-viral/yt-script và chạy công cụ upstream swipe.py, hookscore.py.
Trang công khai Psych2Go và The School of Life cung cấp tín hiệu lượt xem tương đối;
không có dữ liệu velocity, analytics hay retention. Không gọi chủ đề chủ kênh yêu cầu
là một trend đã được chứng minh. Rover có quá ít video niêm yết để so median đáng tin.
Đã xem 72 frame / sáu bảng từ ba video về tổn thương/chia tay; không có transcript,
nghe hoặc xem liên tục. [Nguồn, thời điểm, phương pháp và giới hạn](../tiktok/references/psychology-youtube-study-2026-12-01.md).
Không lấy hình, nhân vật, nhạc hoặc kịch bản đối thủ vào phim.

## Ba lượt biên tập, cùng một người thực hiện

Nhà văn: bỏ lời trấn an chung, viết một nhu cầu khó thừa nhận qua chi tiết: ghế trống,
khăn giặt rồi mà chưa trả, nhớ cả con người mình từng là. Chiếc khăn cuối cùng được
trả; cảm xúc không biến mất bằng một câu triết lý. Không chẩn đoán hay hứa tái hợp.

Biên kịch: 26 beat có quan hệ nguyên nhân–lựa chọn–hệ quả. Ký ức trú mưa có đối trọng
là cửa đóng. Một tin nhắn chỉ nhận lời gặp, chưa nhận lời quay lại. Hành vi thay đổi
được thử qua nhiều cuộc gặp. Kết thúc mở về tình yêu nhưng khép được cách giao tiếp.
Một người kể chuyện ngôi thứ ba xuyên suốt mỗi ngôn ngữ; không chia vai đọc Nhi/An.

Đạo diễn: thay thẻ đề mục/đứng nói bằng chi tiết đang kể, đối chiếu cửa đóng với việc
xin dừng rồi nhìn lại; giữ người nghe có phản ứng riêng và chưa cười tán thành ngay.
Nhân vật đơn giản, nhận diện Nhi nữ / An nam bằng thiết kế đã tác giả xác định;
không thêm tạo hình cầu kỳ. Phụ đề ở dưới, bản dọc dựng riêng, không crop master.

Đây là ba góc kiểm tra biên tập, không phải ba chuyên gia độc lập hay ba điểm số
chứng minh phim hay. Tiêu chí dùng lại đã đưa vào criteria.md và prompt lập kế hoạch/
xuất phim; bối cảnh và diễn xuất của tập này không phải mẫu dùng cho mọi chủ đề.

## Các lượt bị loại và sửa tiếp

- v4: xem toàn bộ tám bảng / 139 frame phần dọc VI đầu tiên. Câu ghế trống lại cắt
  sang hai cốc; cốc chuyển động không có tay; câu soi gương hiện thẻ tên/lá thư;
  khăn nổi trước ngực. Dừng các lượt xuất còn lại; không nói v4 đã hoàn tất sáu video.
- v5: xem toàn bộ chín bảng / 160 frame phần dọc VI đầu tiên. Đã có ghế trống, tay
  lấy khăn rồi cất lại, nhưng phản chiếu như người thu nhỏ và sơ đồ hai đường lặp.
  Loại tiếp; không hoàn tất sáu bản v5.
- v6: xem chín bảng phần dọc VI đầu và toàn bộ 21 bảng / 378 frame master VI. Tìm
  được bàn tay chạm khăn trong câu “không ai vội chạm vào”, các insert cắt lại y hệt,
  phần đầu phản chiếu bị cắt và trong/ngoài cửa chưa rõ. Ba bản VI đã xuất; dừng EN.
  Receipt loại có SHA của chính MP4 trong review/editorial-rejection.json.
- v7: bỏ tay ở cảnh khăn chưa ai chạm; một hình đủ ý được giữ liên tục tối đa 11s có
  lý do thay vì cắt về bản sao. Trả khăn dài ở EN có trạng thái An nhận, không diễn
  lại động tác trả. Nâng/mở gương; thêm nội thất phòng và hành lang phân biệt hai bên.
  Các sửa hình từ v5 trở đi giữ nguyên byte narration đã đo của v4.

## Giọng và lỗi kỹ thuật đã sửa

Giọng bị loại xác nhận từ voice.json là Thiện Minh, alias SDK Anh Khôi. Blacklist
trong tiktok/voices.json được chặn ở chọn tự động, explicit, tên không dấu, alias,
TTS trực tiếp trước load model và trước synthesize. Giao diện/gán giọng cũng bỏ nó.
Audio cũ chỉ giữ lịch sử. Ngọc Linh là ứng viên thật từ catalogue local: nữ/Bắc/
kể chuyện, đã sinh audio mới. Không gọi giọng này là đã nghe duyệt, trầm/ấm hay
hợp tai chỉ từ metadata. Không có công cụ nghe trong phiên này.

Trang phục giữ một torso chuyển động, tay áo theo xương, bàn tay riêng. Browser
đầu phát hiện sai số xương 0.19161 > 0.15; tăng bake >=240 khoảng /60Hz rồi kiểm lại,
không nới ngưỡng. Tăng mẫu làm HTML 16.7MB bị chặn bởi 16MiB; giảm thập phân dư và
bỏ tween thuộc tính không đổi, không bỏ mẫu hình học. Cảnh cận tay áo sửa đúng màu
người đang hành động. Các lần thất bại được giữ trong báo cáo, không đổi thành pass.

## Giới hạn

Hai nghiên cứu chỉ đọc abstract publisher qua Crossref: Slotter 2010 về self-concept/
distress; Monk 2018 về cycling/distress. Không đọc toàn văn, không suy diễn nhân quả
hay tiên đoán một mối quan hệ. Các cảnh là hư cấu nguyên gốc.

Rig còn đơn giản: không ngón tay, bước đi, xoay góc người hay khớp môi theo âm vị.
Một số phần nghiên cứu vẫn là thẻ giải thích; phụ đề chia theo thời lượng ước tính
trong cue. Xem frame có thể bỏ sót lỗi giữa mẫu. Không nghe hoặc xem phát liên tục,
không tự chứng nhận “hoàn hảo”, không có bằng chứng cảm xúc/giữ chân từ khán giả.

Kiểm tra dùng lại: editorial-audit.py nay so byte SVG của các cảnh liền nhau, kể cả
đổi tên tài nguyên; vẫn chỉ đưa cảnh báo để xem, không tự duyệt. Cảnh báo bắt được
hai nhát lặp trong EN trước khi xuất: lấy khăn và hai điện thoại ở phần kết dài hơn
master vì thêm hold. Sửa lấy khăn thành một hành động liền mạch; nhát kết chuyển
sang riêng lựa chọn còn mở của An. Regression tái hiện hai file đổi tên giống hệt
và một file thật sự đổi hình. 47 test trending qua; 8 voice unittest và 6 voice-assign
pytest đã qua trong lượt sửa này, tổng 61. Không đổi test lỗi thành pass bằng nới ngưỡng.

Rà cuối v7 còn phát hiện nhãn trong cảnh kỷ niệm/tương lai và hai lựa chọn của
phần dọc đầu nằm sát vùng UI: VI 5, EN 2 cảnh báo layout. Dời chữ và câu hỏi vào
vùng an toàn rồi xuất lại riêng hai phần dọc này, giữ nguyên audio. Không dùng
safe-zone override cho chữ trong cảnh. Số kiểm chứng cuối phải lấy sau lượt này.
Ảnh encoded sau lượt dời nhãn xuống .61H cho thấy chữ đè lên viền điện thoại,
dù EN hết cảnh báo layout. Loại bố cục đó; đưa nhãn lên .24H, phía trên hai hình.
Nhãn VI “Ngày mai” cũng cần dịch trái thêm để tránh vùng nút. Các lượt xuất bổ sung
này là sửa lỗi thật, không được bỏ qua bằng việc dẫn kết quả kiểm tra trước sửa.

Đã bỏ mốc cứng 480–720s trong batch cho master trending theo yêu cầu thời lượng
theo nội dung. Master vẫn phải có duration hữu hạn >=30s; parts/book giữ 30–180s.
13 test batch qua, gồm master 207.5s và 900s đi tiếp vào kiểm chứng hình, còn
0/29.999s/Infinity/NaN/bool bị chặn. Tổng lượt test liên quan: 74 test qua.
Không khôi phục workflow bị xóa hay tuyên bố lịch tự chạy đã hoạt động.

## Kết quả file giao cuối

| Ngôn ngữ / bản | Giây MP4 | Frame đã xem trong bảng | Bảng đã xem | Layout warnings | Craft warnings |
|---|---:|---:|---:|---:|---:|
| vi / youtube | 207.522000 | 347 | 20 | 0 | 68 |
| vi / shorts/part-01 | 96.622000 | 133 | 8 | 0 | 39 |
| vi / shorts/part-02 | 112.542000 | 217 | 13 | 0 | 51 |
| en / youtube | 252.674000 | 354 | 20 | 0 | 0 |
| en / shorts/part-01 | 121.254000 | 136 | 8 | 0 | 1 |
| en / shorts/part-02 | 133.067000 | 221 | 13 | 0 | 3 |

Đã xem toàn bộ 82 bảng / 1.408 frame direction của sáu file giao cuối, theo thứ tự
cảnh và các pha/chuyển cảnh. Không cộng frame của các bản bị loại vào tổng này.

Kiểm chứng độc lập chạy thành công: sáu file decode đầy đủ bằng ffmpeg -xerror;
H.264/AAC, 30fps, native 1920×1080 / 1080×1920; thời lượng khớp timeline trong
0.12s; receipt direction/hình review khớp hash nguồn và MP4; delivery đủ các bản
thay thế; không có interval frozen/black bị detector phát hiện. Audio master giữ
nguyên byte từ v4; bốn phần dọc khớp PCM đoạn tương ứng và silent hold đã đo.
Không còn cảnh báo layout; các cảnh cận crop có chủ đích đã xem.

Craft warnings còn lại đều là line_unread: thời gian hiển thị phụ đề ngắn hơn
ngưỡng heuristic của HyperFrames. Đặc biệt VI đếm các tiếng tách bằng dấu cách,
không tương đương hoàn toàn số từ tiếng Anh. Đây vẫn là cảnh báo cần công khai,
không được gọi là đã tối ưu tốc độ đọc. Không đổi narration/speed để che cảnh báo.

Raw: `outputs/after-breakup-v7/verification.json`, `verification.log`,
`tests-{trending,batch,voices,voice-assign}.log`; mỗi project có
`review/editorial-review.json` ràng buộc SHA video và `review/direction/frames.json`.
Script tái kiểm chứng: `outputs/after-breakup-v7/verify_final.py` (chạy từ repo root,
venv của dự án và ffmpeg/ffprobe hợp lệ trong PATH).

[So sánh ảnh trước–sau từ MP4](../outputs/after-breakup-v7/comparison/before-after.jpg).
Tổng 74 test liên quan qua; git diff --check qua. Chưa nghe duyệt giọng mới, chưa xem
phát liên tục với âm thanh và chưa có dữ liệu khán giả. Vì vậy không kết luận tất cả
yêu cầu cảm xúc/nhịp nghe đã đạt hay phim hoàn hảo; kết quả hiện tại là bản sửa hình
và kịch bản đã kiểm tra với các giới hạn nêu rõ.
