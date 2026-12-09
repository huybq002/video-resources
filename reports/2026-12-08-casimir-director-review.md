# Casimir — thay nhạc v2 sau phản hồi chủ dự án

Nhạc piano v1 bị chủ dự án bác là không phù hợp. Bản hiện hành thay toàn bộ sáu soundtrack bằng ambient điện tử nguyên bản: lớp hòa âm ngân chậm, không giai điệu dẫn, không trống, không ticking hoặc lưới nhịp. Đây là hướng âm nhạc mới để chủ dự án nghe đánh giá, không tự tuyên bố đã được duyệt.

## Thay đổi và kiểm tra thật

- Tác giả mới: `scripts/trending/episodes/casimir_ambient.py`. Bốn đoạn theo cue với 12 lớp hòa âm tổng hợp, attack/release 5 giây; không dùng piano hoặc bản thu bên ngoài. Nguồn/hash trong `outputs/casimir/music/ambient-provenance.json`.
- Mức nhạc dưới giọng RMS 23,35–26,58 dB (master khoảng 24,9 dB). Hạ khoảng 4–5 dB so với bản piano ở master, đồng thời bỏ giai điệu cao và chuyển hợp âm liên tục. Còn ducking theo giọng, fade vào/ra và nhạc trích từ cùng master cho từng phần dọc.
- Phối lại/remux đủ sáu MP4, không render lại hình. SHA256 dry narration khớp bản đầu. Encoded video payload khớp bản trước ở từng edition. Trích lại đủ 448 mẫu từ MP4 mới và so từng hash JPEG với mẫu đã xem: tất cả giống nhau. Bằng chứng tại mỗi `project/review/audio-revision-picture-identity.json`. Kết quả xem trước được giữ bằng đối chứng hình giống hệt, không giả nhận đã xem lại toàn bộ board mới. Đã mở thêm cut sheets mới của VI master, VI phần 2 và EN master, không thấy thay đổi hình/chữ.
- Kiểm riêng AAC giải mã ở cả sáu bản: zero clipped samples, peak lớn nhất khoảng −0,353 dBFS. Score gần như không có năng lượng trên 1 kHz; đây là phép kiểm phổ cho chủ ý tránh lớp âm cao tranh lời, không chứng nhận âm nhạc hợp tai. `ambient-audio-check.json` ghi từng hash và số đo.
- ASR small được chạy lại trên hai MP4 master mới, không lấy cache nhận dạng của bản piano làm chứng cứ mới. Sáu dry WAV vẫn giữ kết quả riêng. ASR không thay cho nghe.
- Tạo lại các file delivery MP3/MP4-MP3/WebM-Opus và receipts hướng cảnh. Kiểm định độc lập rerun toàn bộ sáu bản, gồm giải mã đủ audio/video, exact PCM các phần dọc, source/frame hashes, hình học và delivery. Các cảnh báo tốc độ đọc VI 45/29/33 không đổi.

## Phạm vi và bàn giao hiện hành

Không có công cụ nghe âm thanh trong phiên này; chưa nghe kiểm liên tục hoặc duyệt chất nhạc bằng tai. Đã xuất đoạn mix VI 25 giây và đoạn nhạc riêng 25 giây cho chủ dự án nghe. Không lấy mức âm/pass kỹ thuật làm bằng chứng nhạc phù hợp. Cấu trúc ambient vẫn có thể không đúng gu mong muốn; nhận xét của chủ dự án quyết định.

Gói hiện hành: `outputs/casimir/Casimir_Ambient_VI_EN_6_videos.zip`, sáu file `outputs/casimir/final/{vi,en}-{master,part-01,part-02}.mp4`. `verification.json` và `ambient-final-verify.log` là lượt mới. CRC và SHA256 từng ZIP entry kiểm khi đóng gói. Bản piano bị bác giữ tại `outputs/casimir/rejected/music-piano-v1/`, không thuộc gói mới. Không đổi hình/phụ đề/nội dung/giọng/lịch, không commit hoặc đăng.

---

## Lịch sử sản xuất v1 — phần âm nhạc dưới đây đã bị thay thế

# Casimir — bàn giao và giới hạn rà soát, 2026-12-08

Đã dựng sáu video theo `.github/prompts/create-reviewed-video.md`. Chú thích và phụ đề chỉ có chữ, không nền đặc hoặc khung bao; phụ đề ở đáy. Phim dùng sơ đồ nguyên bản, không phải cảnh quay thí nghiệm. Không có điểm số tự duyệt hoặc tuyên bố đang trending.

## Nghiên cứu quyết định hình

Câu hỏi: vì sao hai mặt dẫn điện không nối nguồn vẫn có thể hút nhau qua chân không, và thí nghiệm suy ra tương tác đó thế nào? Mười hai beat đi từ hiện tượng đến trường điện từ, điều kiện biên, so sánh năng lượng toàn hệ gồm trường bên ngoài, mô hình lý tưởng, hiệu chỉnh vật liệu, phép đo, lực điện nền và công tách hai mặt trở lại.

Đã truy cập, lưu và đọc bài gốc Casimir 1948, phần mở đầu Jaffe 2005, phần mô tả thí nghiệm/chú thích hình Bressi et al. 2002, abstract APS và tổng quan Lamoreaux. Xem thực Figure 1 (bố trí thí nghiệm, trang 11 preprint) và Figure 2 (SEM, trang 12): fiber sau cần silicon; mặt nguồn và PZT đối diện; chân kẹp cố định. Các nét này quyết định sơ đồ mới, không vẽ tấm thép lớn bay tự do. Hình nguồn chỉ nghiên cứu, không chép vào phim. Sổ nguồn, ảnh/hash và bảng từng cảnh: `outputs/casimir/research/source-ledger.json`, `scene-research.md`.

Công cụ web trả HTTP 404; dùng tải công khai trực tiếp và ghi cách truy cập trong ledger. Publisher full text hạn chế nên dùng preprint cùng abstract APS. Scholarpedia dùng HTTP công khai sau lỗi chứng chỉ HTTPS, không bỏ qua xác minh TLS. Các URL đoán sai không dùng làm bằng chứng.

Giới hạn khoa học giữ trong lời kể/hình: mode là minh họa một chiều, không phải gió hạt hoặc phép đếm photon. Quy luật áp suất nghịch đảo lũy thừa bốn và năng lượng âm nghịch đảo lũy thừa ba áp dụng hai mặt phẳng dẫn hoàn hảo ở nhiệt độ không. Độ dẫn, nhiệt độ, nhám và hình học thực tạo hiệu chỉnh. Bressi suy ra tương tác qua thay đổi tần số cộng hưởng ở 0,5–3 micromet, có kiểm soát điện tĩnh. Readout và đường bias trong phim là định tính, không dữ liệu đo. Hiệu ứng không tự chứng minh năng lượng chân không tuyệt đối và không tạo chu trình năng lượng miễn phí.

## Những bản bị bác và sửa thật

1. Trước TTS, nhà văn bỏ lời giải “hạt bên ngoài đẩy mạnh hơn” hiểu theo nghĩa đen; thay bằng điều kiện biên/năng lượng tương tác. Biên kịch bác việc lấy lực hút nhỏ làm bằng chứng đủ, thêm phép đo tần số, kiểm soát điện tĩnh và phụ thuộc khoảng cách. Đạo diễn bác khe phát sáng chung chung, viết apparatus theo Figure 1 và đồ thị có dấu. Ghi tại `brief.md`.
2. Dựng thực bốn prototype 5 giây, native ngang/dọc 30 fps có giọng sản xuất. Xem MP4 v1 thấy sóng đọc chồng chú thích, nhãn/cột 16 va vùng điều kiện. Dời readout/nhãn, tách vùng tấm kim loại và cột so sánh bản ngang, giữ điều kiện riêng. Kiểm native phát hiện parabol bias sai chiều với độ dịch bình phương tần số; sửa thành parabol úp. V1 lưu `rejected/prototype-v1/`; bốn prototype v2 đã xem và lưu board. Sau đó dời nhãn fiber sát fiber, tách nhãn readout.
3. Preflight dọc báo heading ngoài vùng an toàn, d₂/E/A sát mép. Dời heading xuống, nhãn vào trong. Lượt hiện hành không còn cảnh báo lint/layout/contrast.
4. Xem mẫu MP4 full master VI ban đầu thấy chấm vàng rời đường năng lượng khoảng 55,72 giây dù kỹ thuật đã pass; bác bản đó. Translation lồng nhau và trải lại thời gian tween khi chia cut làm sai quỹ đạo. Thay một target, 30 đoạn tọa độ tuyệt đối, cắt cửa sổ thời gian đúng cut. Render lại VI master, VI phần 1, EN master; EN phần 1 render cuối dùng chuyển động mới. Lưu MP4 lỗi/mix/ảnh tại `rejected/energy-v1/`.
5. Kiểm marker trong browser so với công thức vật lý tại sáu thời điểm trên cả bốn edition có cảnh này: sai số tối đa 0,457 pixel native, ngưỡng 1 pixel. Sau đó xem lại toàn bộ mẫu MP4 cuối: marker bám đường qua cut; lực hướng vào, công tách hướng ra; bar không che nhãn; apparatus/readout phân biệt rõ.

Không đổi lời đọc khi sửa hình. Narration hash ban đầu trong `production-plan.json` được so lại; HTML/direction/audio cuối khóa tại `final-source-lock.json`. Các bản bị bác nằm ngoài gói hiện hành.

## File thực và phạm vi xem

| Bản | Thời lượng container | Kích thước / fps | Shot | Mẫu MP4 đã xem | Board đã xem | line_unread |
|---|---:|---|---:|---:|---:|---:|
| VI master | 129,700 s | 1920×1080 / 30 | 18 | 100 | 17 | 45 |
| VI phần 1 | 59,700 s | 1080×1920 / 30 | 8 | 60 | 10 | 29 |
| VI phần 2 | 71,233 s | 1080×1920 / 30 | 11 | 44 | 8 | 33 |
| EN master | 158,700 s | 1920×1080 / 30 | 23 | 120 | 20 | 0 |
| EN phần 1 | 71,667 s | 1080×1920 / 30 | 11 | 72 | 12 | 0 |
| EN phần 2 | 88,267 s | 1080×1920 / 30 | 13 | 52 | 9 | 0 |

Tổng 448 mẫu MP4 cuối, 76 board theo trình tự, gồm đầu/giữa/cuối hành động, thời điểm tiếp xúc, biên cut/EOF. Đã mở xem tất cả board. Board ngang thu 640×360 mỗi hình, dọc 360×640 để kiểm cỡ nhỏ; có ảnh native riêng từ prototype/browser. Chữ trắng tách nền charcoal/teal, kim loại có cạnh sáng, xanh cho mode, coral cho lực, vàng cho khoảng cách/công; đây là màu quy ước sơ đồ. Chữ không có panel che cơ chế. Chứng cứ mỗi file tại `project/review/editorial-observations.json`, `review/viewing-boards/index.json` và `review/direction/frames.json`, gắn hash video cuối.

## Âm thanh và kiểm định độc lập

Một người kể mỗi ngôn ngữ: VI Hải Đăng đúng allowlist khoa học; EN en-US-EmmaNeural. Sáu dry WAV và hai master MP4 cuối có ASR small riêng, gắn hash. ASR base ban đầu nhận sai/thiếu cụm nên đã kiểm lại bằng small. Nhận dạng vẫn có thể sai Bressi và âm tiết Việt; không thay audio chỉ dựa một kết quả mơ hồ. Không tuyên bố đã nghe liên tục hoặc duyệt giọng bằng tai. Gói có hai WAV không nhạc để nghe riêng.

Piano bốn đoạn, chuỗi nốt viết mới cho tập này; tái sử dụng tiện ích sample/mix. Nhạc cụ Salamander Grand Piano của Alexander Holm, CC BY 3.0, có nguồn/hash/ghi công trong `music/sample-license.json`. RMS nhạc thấp hơn giọng khoảng 19,46–21,04 dB; peak PCM mix tối đa −0,2646 dBFS. Không thay tốc/cao độ giọng. Phần dọc giữ exact PCM master, nhạc trích từ score tương ứng, có hold cuối theo timeline.

Đã chạy độc lập `scripts/trending/examples/casimir/verify.py` sau render và ghi nhận xem ảnh. Sáu bản pass: source/audio/picture/frame hashes hiện hành; scene/browser reverse-seek; hình học marker; piano remux giữ picture payload; decode đầy đủ audio/video bằng ffmpeg `-xerror`; delivery manifest/codecs; native kích thước/30 fps; exact PCM beat [0,6), [6,12). Không phát hiện khoảng đen hoặc đứng hình. Lint/layout/contrast không có cảnh báo. Kết quả: `outputs/casimir/verification.json`, `final-verify.log`. Đây là kiểm định bằng mã riêng, không phải hội đồng con người hoặc chứng nhận thẩm mỹ.

## Hạn chế còn lại

- Sơ đồ giải thích vật lý không thay cảnh quay chân không thật hoặc mô phỏng trường ba chiều; sóng/cột/readout định tính không phải dữ liệu thí nghiệm.
- Cảnh báo tốc độ đọc tiếng Việt vẫn giữ 45/29/33, không hạ ngưỡng lấy pass. Đếm token khoảng trắng có giới hạn với tiếng Việt, nhưng người đọc vẫn có thể cần dừng ở đoạn kỹ thuật. Cụm phụ đề dọc đôi lúc nối qua ranh giới câu; không che hình hoặc bỏ lời kể.
- Thời gian phụ đề trong cue là ước lượng, không căn chỉnh âm vị. Xem mẫu không tương đương xem liên tục mọi frame. ASR, mức âm và giải mã không thay cho nghe kiểm toàn bộ/duyệt giọng truyền cảm.
- Không có dữ liệu retention sau đăng, không tự đăng, đổi lịch hoặc commit/push.

Gói `outputs/casimir/Casimir_VI_EN_6_videos.zip` được tạo từ sáu hash đã kiểm, kèm mô tả/nguồn, chương theo timeline, WAV riêng, license và báo cáo. CRC và SHA256 từng entry được kiểm bởi `package.py`, ghi tại `zip-manifest.json`.
