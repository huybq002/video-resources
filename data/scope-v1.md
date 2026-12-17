# Phạm vi v1: chỉ làm thứ mà bộ dựng hiện tại làm tốt bằng hoặc hơn đối thủ

Cơ sở: nghiên cứu vidIQ ngày 2026-12-10 (số liệu vidIQ, chưa xem từng video). Đối chiếu với những gì
`scripts/trending` làm được thật, không phải điều mong muốn.

## 1. Chúng ta làm được gì so với tài khoản tham chiếu

| Yếu tố chất lượng | Tham chiếu làm | Bộ dựng hiện tại | Kết luận |
|---|---|---|---|
| Hoạt hình người que tối giản 2D, 37-75 s (@nolledge, @moneyinmono) | Có | Có (`WhiteboardStage.person`, charts) | Làm được, **phạm vi v1** |
| Biểu đồ/số liệu chạy theo lời (cột, đường, xu, giỏ hàng) | Ít, thường chỉ chữ | Có, chính xác (`charts.py`, số tính bằng script) | **Lợi thế**: hơn họ |
| Nguồn và số giả định ghi rõ | Hiếm | Có (`claims.json`, nhãn "số giả định") | **Lợi thế** |
| Cảnh phong phú: nhà, xe, đám cưới, nhiều nhân vật diễn (@moneyinmono) | Có | Không | Ngoài phạm vi |
| 3D (@outsidethematrix21, @fu.xing.animation) | Có | Không | Ngoài phạm vi |
| Người thật nói trước camera, tin nóng (đa số kênh VN) | Có | Không | Ngoài phạm vi |
| Video dài 15-25 phút kiểu How Money Works, Economics Explained | Có | Chưa (bản thử 2,2-2,9 phút) | Hoãn YouTube dài |
| Nhạc nền, hiệu ứng âm thanh | Có | Chưa | **Thiếu: phải có trước khi đăng** |
| Phụ đề theo cụm từ, ngắt nhịp | Có | Chưa (phụ đề cả đoạn) | **Thiếu: phải có trước khi đăng** |
| Giọng người thật | Có | TTS (VieNeu), chưa ai nghe | Cần người Việt nghe duyệt |

## 2. Phạm vi v1 (thu hẹp)

- **Một series, một format:** "Cùng thu nhập, hai lựa chọn" (một cặp người que, một biểu đồ, một kết quả bằng số),
  45-75 giây, dọc 9:16. Tiếng Việt trên TikTok trước; bản tiếng Anh cùng kịch bản sau khi bản Việt qua cổng chất lượng.
- **Chủ đề cho phép** (lõi cơ chế, bền, tính được bằng số giả định): lãi kép, tiền gửi so với lạm phát (lãi suất thực),
  thuê và mua, trả góp và lãi vay, lạm phát lối sống, quỹ khẩn cấp.
- **Hook bằng con số hoặc tình huống cụ thể**, rồi mới đến khái niệm. Dạng "X là gì" mở đầu bằng định nghĩa bị loại
  (@bee.bo176: các video "M1 là gì", "M2 là gì" chỉ ~400 view; video có hook tin nóng đạt 83K-84K).
- **Tạm dừng:** tin nóng theo ngày, tiền mã hóa, chính trị và thuế, tâm lý tiền, vật lý đời thường, YouTube dài,
  phát hiện sai nguồn. Các hạng mục này quay lại khi v1 qua cổng chất lượng và có số liệu thật của kênh.

## 3. Cổng chất lượng: video không qua cổng thì không đăng

Mỗi mục kiểm được bằng script hoặc bằng người nghe/xem, ghi kết quả vào báo cáo của video.

1. **Hook:** có con số hoặc tình huống cụ thể trong 3 giây đầu.
2. **Độ dài:** 45-75 giây; kết thúc có thể lặp lại về cảnh mở đầu.
3. **Chuyển động:** không có đoạn tĩnh quá 1 giây (kiểm bằng so khung hình 5 fps, như lần render trước).
4. **Lấp khung hình:** hình chiếm khung từ dưới tiêu đề đến trên phụ đề, không mảng trống lớn.
5. **Số liệu:** mọi con số tính lại bằng script từ giả định ghi trong `claims.json`; nhãn "số giả định" hiện trên hình.
6. **Nguồn:** mọi khẳng định thực nghiệm có nguồn đã mở và đọc; chưa đọc thì không dùng.
7. **Giọng:** một người nói tiếng Việt bản ngữ nghe và duyệt giọng đọc và cách dùng từ.
8. **Âm thanh:** có nhạc nền (bản quyền rõ) hạ nhỏ khi nói, âm lượng khoảng -16 LUFS.
9. **Phụ đề:** chia theo cụm từ, khớp giọng, không quá một dòng trên khổ dọc.
10. **Không lời khuyên cá nhân:** giữ nguyên `policy_check.py` và nhãn công bố AI trong `channel.json`.

## 4. Việc cần làm trước video đầu tiên của v1

1. Viết lại kịch bản "lạm phát" thành mẫu cặp đối lập (cùng lương, giá tăng, hai cách giữ tiền) dài ~60 giây.
2. Thêm nhạc nền và hiệu ứng âm thanh vào bước render (`render.py`).
3. Làm phụ đề theo cụm từ từ thời gian đo thật của giọng.
4. Đo cổng 3 và 4 bằng script thay vì mắt.
5. Cho một người Việt nghe thử giọng Ngọc Linh (và giọng thay thế trong `tiktok/voices.json`).
