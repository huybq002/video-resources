# Công cụ MV minh họa

Mọi cải tiến được chủ sở hữu yêu cầu phải vào helper/gate dùng lại và hướng dẫn,
không chỉ sửa script một bài. Kịch bản/cảnh riêng vẫn phải được tác giả viết cho
bài mới; không sao chép trọn shot plan Finding My Own Beat làm mẫu chung.

- `drawing.py`: primitive Cairo dùng lại.
- `characters.py`: người bằng silhouette cong, cast truyền vào; chỉ `stand`, `sit`,
  `hold-umbrella`. Hành động khác bị từ chối; dùng cảnh cận/kết quả hoặc viết pose
  có điểm đỡ rồi kiểm tra. Không có đi bộ/cúi/lip-sync tự động.
- `scene_camera`: đặt toàn bộ bối cảnh, người, ghế, sàn và vật đỡ trong cùng camera.
  Phóng riêng người ngồi làm sai điểm đỡ dù các tọa độ riêng vẫn hợp lệ.
- `shot_audit.py`: so hình sau bỏ vùng title/lyric, tìm cặp gần trùng bất kể tên/ID.
  Không nới ngưỡng, đổi caption, đổi tên hoặc rung/zoom vô nghĩa để qua gate.
  Không phát hiện được mọi lặp ngữ nghĩa; pass không phải duyệt nghệ thuật.
- `studio.py preflight`: audit hình từ renderer trước xuất; `encoded`: audit lại
  ảnh giữa cảnh từ MP4 và kiểm tra hash source/helper/video. Cần xem cả đầu–giữa–
  cuối/contact theo timeline; không chỉ xem ảnh giữa cảnh hay chỉ đọc `passed`.
- `review_loop.py`: ledger và kiểm tra dừng, dùng `--project` + `--source` cho bài
  mới. Project mang `analysis/visual-contract.json` phải có hai preflight và
  encoded audit còn đúng hash. Ledger vẫn giữ mở lyric/nghe-xem chưa xác minh.

Cách kiểm tra ví dụ đang dùng chung tool:

```bash
/tmp/mv-env/bin/python -m unittest discover -s scripts/musicvideo/tests -v
/tmp/mv-env/bin/python scripts/musicvideo/finding_my_own_beat_v7.py --preview
/tmp/mv-env/bin/python scripts/musicvideo/finding_my_own_beat_v7.py
/tmp/mv-env/bin/python scripts/musicvideo/finding_my_own_beat_v7.py --portrait
/tmp/mv-env/bin/python scripts/musicvideo/verify_finding_my_own_beat_v7.py final
python3 scripts/musicvideo/review_loop.py check-stop \
  --project outputs/finding-my-own-beat-v7 \
  --source scripts/musicvideo/finding_my_own_beat_v7.py
```

Renderer v7 gọi preflight thật trước khi mở FFmpeg. Verifier v7 giải mã toàn bộ,
giữ exact PCM nguồn, trích ảnh và gọi encoded gate; exit khác 0 nếu phát hiện cặp
trùng. `studio.py` dùng được với module bài khác có `SHOTS`, `draw`, `P`, `SOURCES`.
Liệt kê mọi helper ảnh trong `SOURCES`; sửa helper khiến receipt cũ hết hiệu lực.
Môi trường `/tmp/mv-env` hiện có PyCairo, Pillow, NumPy, PyAV, imageio-ffmpeg.

Hồi quy: caption khác/ID khác vẫn bị chặn khi hình trùng, chủ thể mới không bị
chặn, camera chung giữ quan hệ mặt đỡ và khôi phục transform, action chưa hỗ trợ
bị từ chối. Mẫu nguồn v6 thực tế bị gate báo 61 cặp gần trùng; đó là số cặp hình,
không phải 61 lỗi ngữ nghĩa độc lập. Bản v5/v6 và audio lịch sử không ghi đè.
