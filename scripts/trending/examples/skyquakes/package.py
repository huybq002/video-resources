"""Package verified local editions for manual upload; no external publishing."""
import hashlib,json,shutil,zipfile
from pathlib import Path

root=Path('outputs/skyquakes')
verification=json.loads((root/'verification.json').read_text())
assert len(verification['editions'])==6
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pack=root/'Skyquakes_VI_EN_6_videos';pack.mkdir(exist_ok=True);files=[]
for edition in verification['editions']:
 source=Path(edition['project'])/'output.mp4'
 assert sha(source)==edition['video_sha256'],'Video changed after verification'
 suffix='16x9_Full.mp4' if edition['edition']=='youtube' else '9x16_'+edition['edition'].split('/')[-1]+'.mp4'
 name=f"Skyquakes_{edition['language'].upper()}_{suffix}"
 shutil.copyfile(source,pack/name);files.append(name)
for source,name in [(root/'thumbnail-vi.png','thumbnail-vi.png'),(root/'thumbnail-en.png','thumbnail-en.png'),(root/'publishing/description-vi.txt','description-vi.txt'),(root/'publishing/description-en.txt','description-en.txt'),(root/'CREDITS.txt','CREDITS.txt')]:
 shutil.copyfile(source,pack/name);files.append(name)
lines=['SKYQUAKES — TIẾNG KÈN TRÊN TRỜI','6 MP4 H.264/AAC, 30 fps; native 1920×1080 và 1080×1920.','VI: Hải Đăng, VieNeu local v3turbo. EN: Emma, Edge TTS.','Một người kể chuyện mỗi ngôn ngữ; piano nguyên bản theo năm phần nội dung.','','Thời lượng / kết quả kiểm kỹ thuật:']
for edition in verification['editions']:
 lines.append(f"{edition['language'].upper()} {edition['edition']}: {edition['duration_seconds']:.3f}s; {edition['direction_frames']} mẫu hình đã mở xem; cảnh báo còn lại: {edition['warning_counts']}.")
lines += ['','Đã kiểm nguồn/hash, giải mã toàn bộ audio/video, exact-PCM lời kể cho phần dọc, direction/delivery, payload hình sau trộn piano và kiểm đoạn đen/đóng băng. ZIP kiểm CRC và SHA256 từng entry.','ASR trên lời kể sáu bản và âm thanh MP4 hai master không phát hiện đoạn lặp ngoài kịch bản dài từ tám token. ASR không xác nhận mọi từ đều đúng hoặc giọng hay.','Giới hạn: xem hình theo mẫu không phải xem/nghe liên tục. Chưa nghe duyệt giọng/nhạc bằng tai; chưa có kết quả khán giả. Timing chữ trong cue là ước tính. Cảnh báo tốc độ đọc được giữ nguyên, không hạ ngưỡng.','Nghịch nhiệt thay đổi đường truyền, không tạo ra tiếng nổ. Hạ âm biển thường không nghe trực tiếp được; cơ chế vật lý có thật không tự xác nhận nguyên nhân của một clip cụ thể. Một số báo cáo lịch sử còn chưa xác định nguồn trong tài liệu được dùng.','Hình và dạng sóng là minh họa nguyên bản, không phải dữ liệu hay phục dựng. Âm trầm mở đầu tự tổng hợp ở vùng nghe được, không phải bản ghi skyquake thật hay hạ âm gốc.','Nguồn khoa học/mô tả và credit nhạc đi kèm. USGS được đọc ở mức tóm tắt xuất bản, không tuyên bố đọc toàn bộ bài.','Upload ZIP lên Google Drive rồi giải nén, chọn file theo ngôn ngữ/tỷ lệ. Đăng thủ công; không có video nào được tự đăng.']
(pack/'README.txt').write_text('\n'.join(lines)+'\n');files.append('README.txt')
target=root/'Skyquakes_VI_EN_6_videos.zip'
with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_STORED) as archive:
 for name in files:archive.write(pack/name,arcname=pack.name+'/'+name)
entries=[]
with zipfile.ZipFile(target) as archive:
 assert archive.testzip() is None
 for item in archive.infolist():
  local=pack/Path(item.filename).name;digest=hashlib.sha256(archive.read(item)).hexdigest()
  assert digest==sha(local)
  entries.append({'name':item.filename,'bytes':item.file_size,'sha256':digest,'crc32':format(item.CRC,'08x')})
assert len(entries)==12
record={'zip':str(target),'bytes':target.stat().st_size,'sha256':sha(target),'entry_crc_and_sha256':'passed','entries':entries}
(root/'zip-manifest.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='entries'},indent=2))
