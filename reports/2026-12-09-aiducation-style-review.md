# Nghiên cứu Aiducation và nâng cấp công cụ dựng — 2026-12-09

Đã thêm hướng minh họa paper/ink nguyên bản vào tool và prompt để làm các video
mới gần tinh thần kênh chủ dự án đưa. Phạm vi bàn giao lần này là công cụ, nghiên
cứu và hai **mẫu hình không tiếng 24 giây**, không phải một tập mới đã có TTS/nhạc.

## Nguồn thực sự đã xem

Xem [nghiên cứu chi tiết](../tiktok/references/aiducation-study-2026-12-09.md):
trang nhúng chính thức trả 11 video; tải ba MP4 khớp ID qua phương án Tikwm khi
CDN trực tiếp không truy cập được. Đã mở đủ 89 khung theo thời gian trên 9 bảng ảnh,
thêm sáu ảnh bìa. Các MP4 dài 90,301 / 111,394 / 65,567 giây, đo bằng ffprobe.
Tư liệu lưu trong `outputs/research/aiducation-2026-12-09/`.

Đặc trưng quan sát: giấy ngà, nét đen, đỏ san hô/vàng dùng ít, người nét đơn giản,
nhiều khoảng trắng, chữ ngắn và hình được xây dần để giải thích quan hệ. Có bàn
tay/bút trong tham chiếu; mẫu mới học thứ tự nét xuất hiện, không sao chép bàn tay
hay đưa footage tham chiếu vào sản phẩm. Mã màu/font mới do project chọn, không
khẳng định đã xác định chính xác mã màu/font của kênh.

Không nghe toàn bộ audio, không xem liên tục ba clip, không xác nhận các luận điểm
khoa học trong đó, không có dữ liệu giữ người xem hoặc bằng chứng trending hiện tại.

## Thay đổi có thể dùng lại

- `whiteboard.py`: scene_graph native cho giấy/ink, nét path hiện dần thật, fill/
  nhãn hiện ngắn rồi giữ nguyên, nhân vật nét có áo màu, ba tư thế tĩnh, hai kiểu tóc
  và ba sắc thái mặt. Chân có nét kê đúng baseline. Không hứa đi bộ/rig diễn xuất.
- `motion.py`: thêm strokeDashoffset có giới hạn; chặn reveal trên path tô kín,
  không chuẩn hóa, thiếu target ở bất kỳ phase nào hoặc offset ngoài khoảng.
- `compose.py`: tùy chọn `captions.theme=paper-ink` để chữ tối, không backplate,
  giữ vị trí đáy. Mặc định cũ không đổi. Theme này dành cho edition nền giấy;
  với cảnh vật lý tối hoặc video trộn nhiều nền phải kiểm tương phản theo cảnh,
  không áp chữ tối hàng loạt chỉ để đồng bộ phong cách.
- Patrick Hand có tiếng Việt, SIL OFL 1.1: font, giấy phép và source/hash được lưu
  trong `scripts/trending/assets/paper-ink/`; giấy phép cũng nằm trong metadata
  của SVG nhúng font. Font được nhúng local, không cần tải lúc render.
- Cập nhật criteria, README, prompt sản xuất được rà soát, daily-render và AGENTS.
  Phong cách này ưu tiên cho minh họa tâm lý/kể chuyện phù hợp. Cảnh vật lý vẫn
  phải có hình dạng, vật liệu và ánh sáng ngày/đêm đúng nguồn; chuyển sang giấy
  là chuyển sang sơ đồ, không nhuộm mọi bối cảnh về cùng một màu.

Không sửa giọng/audio/video đã được duyệt, không sửa workflow/lịch, không commit,
push hoặc đăng nội dung. Các thay đổi khác có sẵn trong working tree không thuộc
lần nâng cấp này.

## Lượt rà soát và sửa

Mẫu ban đầu dùng DejaVu đậm, trông cứng hơn ngôn ngữ viết tay đã quan sát; sau khi
mở snapshot đã đổi sang Patrick Hand có giấy phép. Những snapshot tạm này được
ghi đè trong quá trình dựng; bằng chứng được giữ đầy đủ là bản cuối bên dưới.
Mặt người chờ đợi được đổi sang trung tính/lo, mặt đoạn có tin nhắn mới chuyển
sang vui; áo và nét kê chân giữ nhất quán. Trang sách có màu vật liệu vàng nhạt.

Harness trình duyệt ban đầu trả về đối tượng GSAP từ evaluate khiến việc kiểm tra
bị treo; sửa thành seek không trả đối tượng. Một số lượt export dọc bị đóng browser
giữa chừng; không coi đó là thành công. Đã thêm checkpoint nguồn HTML cho frames:
nguồn đổi thì xóa frames cũ, nguồn không đổi mới được tiếp tục. Cả hai lượt cuối
đều kết thúc với render_fps=12 trong receipt khớp HTML, đủ 288 frame liên tục.

Test tích hợp ban đầu dùng framing diagram mà thiếu ba nhãn bắt buộc; fixture
được sửa sang insert cho minh họa không thuộc sơ đồ ba nhãn. Không nới gate đó.

## Kiểm chứng đã chạy

```bash
PYTHONPATH=scripts/trending/tests /tmp/pharaoh-venv/bin/python -m unittest test_whiteboard test_authored_motion test_compose test_scene_graph -v
```

**27 tests PASS**; log: `outputs/research/aiducation-2026-12-09/unit-tests.log`.
Test tích hợp đi qua composer/direction receipt ở cả hai tỷ lệ, kiểm hash nguồn và
giữ nguyên bytes audio giả lập. Bytes này chỉ dùng cho unit test, không phải TTS.

Hai mẫu dùng scene_graph/materialize và compile_motion thật của production, nhưng
cố ý không tạo giả narration hay receipt của một video sản xuất hoàn chỉnh.
Trình duyệt kiểm offset ở đầu/giữa/cuối, thay đổi pixel thực của nét vẽ, caption
không ra ngoài canvas và ảnh sau seek tới/lùi giống nhau. Receipt riêng ở
`proof/{youtube,tiktok}/review/checks.json`.

`verify_export.py` đã kiểm hai MP4: đúng native aspect/resolution, 24 giây,
12 fps, 288 frame, không stream audio; giải mã toàn file không lỗi. Đối chiếu bốn
ảnh từ mỗi MP4 với source frame cùng thời điểm: sai số RGB trung bình khoảng
1,46–1,56 trên 255, dưới ngưỡng 4 của fixture. Số này chỉ kiểm bản encode đúng
nguồn, không đánh giá đẹp/xấu.

Đã mở đủ **96 khung từ MP4 thực** (mỗi 0,5 giây, sáu bảng ảnh), đồng thời xem
snapshot native chọn lọc. Quan sát: nét/nhãn xuất hiện theo thứ tự, hình cuối được
giữ đọc rõ, không có backplate sau chữ, không crop mất chủ thể ở bản dọc. Cảnh cuối
quay lại điện thoại là callback có thay đổi nội dung, không tính là một bối cảnh mới.
Các khoảng giữ hình tĩnh là có chủ đích; không báo “không frozen frame”.

## File bàn giao

Tất cả trong `outputs/research/aiducation-2026-12-09/proof/`:

| File | Kích thước hình | SHA256 |
|---|---|---|
| `paper-ink-16x9-silent.mp4` | 1920×1080 | `36446622c33feec0e7790d54bab3268b58f412239e34e61a102b2d8151759151` |
| `paper-ink-9x16-silent.mp4` | 1080×1920 | `605db9fa6e7a35add46ff232c26ad0bff2fbfc2a3fa58fc480d6f5b18753b907` |

`export-checks.json` lưu thông số/hash/đối chiếu; bảng ảnh ở
`{youtube,tiktok}/encoded-review/board-{1,2,3}.jpg`.

## Giới hạn còn lại

Đây là bằng chứng công cụ/hướng hình, không phải tập tâm lý có kịch bản/âm thanh
hoàn thiện hay chứng minh tăng retention. Các nhân vật được vẽ dần rồi đứng tĩnh,
không thực hiện hành động cầm/úp điện thoại hay lật trang liên tục. Hình minh họa
được đặt trên canvas giấy chung theo kiểu sơ đồ; tập mới vẫn cần bố cục, vật thể,
tình tiết mới theo lời kể và nghiên cứu riêng cho từng vật thể thật. Những nhãn phụ
nhỏ trong mẫu cần tăng cỡ nếu chúng mang thông tin bắt buộc ở bản đăng điện thoại.
Phần mở đầu của mẫu ưu tiên chứng minh reveal; hook của video sản xuất phải được
viết và rà soát riêng. Không tuyên bố “hoàn hảo”, nghe thử, hoặc chất lượng nghệ
thuật tự động đạt chỉ vì tests/hash qua.
