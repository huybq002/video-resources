# Chọn giọng VieNeu theo nội dung

Nguồn kiểm tra ngày 2026-11-27:
- https://www.vieneu.io/
- https://docs.vieneu.io/llms.txt
- https://api.vieneu.io/api/v1/voices?engine=v4
- Metadata trong assets/voices_v3_turbo.json của SDK đang cài.

VieNeu Cloud v4 và SDK v3turbo chạy tại máy có danh mục khác nhau. Danh mục Cloud
công khai ghi Duyên Hà My: nữ miền Nam, rõ ràng, TikToker thời trang; Adam Tốp Tốp:
nam miền Nam, cảm xúc, không nghiêm túc, tấu hề; Nhật Phong: nam miền Bắc trẻ,
trìu mến, dễ gần. Đây là mô tả của danh mục, không phải kết quả nghe/chấm âm học.
Không gán các tên này thành alias của giọng local khác. Job hiện vẫn dùng local v3turbo.
Đọc danh mục Cloud không bật Cloud TTS hay tạo yêu cầu tính phí.

## Cơ chế trong tool

scripts/books/video.py prepare gọi scripts/books/voices.py trước khi sinh audio:
1. --voice thắng mọi lựa chọn tự động; tiếp theo là summary.json.voice.
2. Nếu không chỉ định giọng, dùng summary.json.voice_profile hoặc phân tích chủ đề
   của title và toàn bộ narration: hài tình huống, suy tư, bí ẩn/kịch tính, giải thích,
   nhẹ nhàng hoặc trung tính. Quy tắc và xếp hạng biên tập nằm ở tiktok/voices.json.
3. Chỉ chọn giọng có thật trong SDK v3turbo đang cài; lọc voice_preferences.gender
   và voice_preferences.region nếu có. Ví dụ gender=female, region=Bắc.
4. Lưu voice.json: tên chính xác, engine, mô tả giọng từ SDK, profile, từ khóa và lý
   do chọn. Gợi ý sắc thái là suy luận biên tập từ văn bản, không phải bảo đảm diễn xuất.
5. Tên ASCII như Hai Dang được phân giải về ID thật Hải Đăng. Tên không có trong
   engine phải báo lỗi trước TTS, không âm thầm đổi giọng. Không chèn tag cảm xúc
   Cloud vào lời đọc local. Việc chia series giữ cùng voice.json và mẫu audio đã đo.

Profile: comic, reflective, dramatic, explanatory, gentle, neutral.
Ví dụ:

    python scripts/books/voices.py select --summary summary.json
    python scripts/books/voices.py catalog --backend local
    python scripts/books/voices.py catalog --backend cloud
    python scripts/books/video.py prepare --summary summary.json --project outputs/books/local/project

summary.json có thể có voice_profile và voice_preferences; tác giả kịch bản nên chọn
profile cùng lý do biên tập khi sắc thái mỉa mai/bi kịch dễ bị quy tắc từ khóa hiểu sai.
Giọng của chủ sở hữu đã chốt phải được giữ nguyên khi sửa hình hoặc phối nhạc.

Bộ Hoàng tử bé hiện tại giữ lựa chọn cuối của chủ sở hữu: Hải Đăng như bản Nhà giả kim;
truyện Tôi thuê chính mình của ngày mai dùng Adam bựa. Chế độ tự chọn dùng cho những
nội dung sau khi không có lựa chọn giọng rõ ràng.

Cập nhật 2026-11-28: SDK local v3turbo ghi rõ style là deprecated và bị bỏ qua;
phong cách đến từ giọng tham chiếu, không có điều khiển emotion từng câu như các
hướng dẫn Cloud khác. Tool lưu voice_direction, dùng câu/dấu câu và khoảng nghỉ
PCM pause_after_ms (0–1500) giữa beat để tạo nhịp; cue/word/scene được dịch thời gian
cùng nhau, không kéo giãn speech. Đây không phải bảo đảm giọng đã diễn đúng cảm xúc.
Bản thử kịch tính ngay-mai-cai-gia dùng profile dramatic, chọn Thiện Minh từ metadata
local “Nam · Bắc · Phong cách kể chuyện”; không thay giọng bản hài Adam bựa đã duyệt.


Owner correction 2026-12-01: Thiện Minh (alias Anh Khôi) is blacklisted for future
selection, including explicit CLI/summary names and normalized aliases. Blacklist
in tiktok/voices.json overrides the older explicit-first rule. Historical audio is
not rewritten. The breakup revision requests Ngọc Linh as an auditioned replacement;
catalogue gender/style does not prove timbre, warmth or suitability by listening.


## Owner-selected voice pool — 2026-12-02

Future Vietnamese synthesis uses only Đức Trí, Ngọc Linh, Hải Đăng, Thanh Bình,
and Mai Anh. Preferences: books/stories → Đức Trí or Ngọc Linh; mystery decoding
→ Đức Trí; scientific explanations → Hải Đăng; behavioral psychology → Thanh Bình.
Mai Anh is an additional flexible choice. Infer new topic/style needs within these
five voices; keep one narrator per video. Store an explicit allowed voice or an
appropriate voice_profile in a newly authored script. narrative defaults to Đức Trí,
with Ngọc Linh for a female preference; reflective prefers Thanh Bình, dramatic Đức Trí,
explanatory Hải Đăng, neutral Mai Anh. Flexible authored choices among the five remain
valid. The allowlist and blacklist override explicit-first selection, including aliases;
no implicit SDK default may bypass them. Other voices remain in the installed catalogue
but are excluded from future selection. Existing approved audio is not regenerated.
This applies to local Vietnamese voices; English Edge configuration is unchanged.
