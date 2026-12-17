"""Commissioned atom/recording distinction, retaining sourced stellar context."""
import importlib.util,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('context_author',HERE.parent/'magnetar/author.py');base=importlib.util.module_from_spec(sp);sp.loader.exec_module(base)
SOURCES=base.SOURCES+['https://arxiv.org/html/astro-ph/0009333','https://www.kioxia.com/en-jp/rd/technology/nand-flash.html','https://www.magtek.com/content/documentationfiles/d99800004.pdf']
TEXT=list(base.TEXT);HEAD=list(base.HEAD);SOURCE_MAP=list(base.SOURCE_MAP);RANGES=base.RANGES
revisions={
0:('Đưa thẻ ATM hay điện thoại lại gần sao từ, chuyện gì sẽ xảy ra? Điều lạ nhất không phải mất dữ liệu, mà là vật chất có thể đổi cấu trúc.','What would happen to a bank card or phone near a magnetar? Lost data is only the beginning: matter itself can behave differently.','Không chỉ là mất dữ liệu','More than lost data',5),
4:('Dải từ trên thẻ lưu dữ liệu bằng những vùng từ hóa. Một từ trường đủ mạnh có thể làm thay đổi cách ghi ấy; thẻ chip là một cơ chế khác.','A card’s magnetic stripe stores information in magnetized regions. A sufficiently strong field can alter that recording. A card’s chip works differently.','Dải từ khác chip','A stripe is not a chip',7),
5:('Điện thoại lại lưu ảnh và tin nhắn trong bộ nhớ flash, bằng điện tích. Vì vậy, không thể nói từ trường xóa điện thoại giống hệt xóa dải từ.','Phones store photos and messages in flash memory using electric charge. It is misleading to say a magnetic field erases a phone just like a magnetic stripe.','Điện thoại: bộ nhớ flash','Phones: flash memory',6),
6:('Nhưng trong từ trường cực mạnh, câu hỏi đi sâu hơn bộ nhớ. Nó tác động đến trạng thái của electron, và cách electron phân bố quanh hạt nhân.','In an extreme field, the question goes deeper than memory. The field changes electron states and how electrons are distributed around a nucleus.','Đi sâu vào nguyên tử','Inside the atom',5),
7:('Hãy lấy nguyên tử hiđrô ở trạng thái cơ bản. Khi không có từ trường, đám mây xác suất electron có đối xứng cầu; electron không phải viên bi chạy trên vòng tròn.','Take a hydrogen atom in its ground state. Without a magnetic field its electron probability cloud is spherical. The electron is not a bead orbiting on a ring.','Hiđrô · trạng thái cơ bản','Hydrogen · ground state',5),
8:('Trong trường đủ mạnh, electron bị giam chặt hơn theo phương vuông góc với đường sức. Đám mây trở nên hẹp ngang, thuôn theo hướng từ trường.','In a sufficiently strong field, electrons are tightly confined across the field. The cloud becomes narrow across it and elongated along its direction.','Hẹp ngang · thuôn dọc trường','Narrow across · elongated along',5),
9:('Đây là mô hình lượng tử, không phải nguyên tử bị kéo như kẹo. Không phải mọi đám mây electron ban đầu đều hình cầu; trạng thái và điều kiện vật chất rất quan trọng.','This is quantum structure, not an atom stretched like candy. Not every electron cloud starts spherical. The state and physical conditions matter.','Mô hình · không phải ảnh nguyên tử','A model · not an atom photograph',5),
19:('Vậy thẻ mất cách ghi từ và nguyên tử đổi cấu trúc là hai hiện tượng khác nhau. Gần sao từ, bức xạ, nhiệt và hấp dẫn cũng khiến chuyến thử điện thoại ấy không thể thực hiện.','Changing a stripe’s recording and changing atomic structure are different effects. Radiation, heat and gravity also make our imagined phone experiment impossible.','Hai cơ chế · một thí nghiệm tưởng tượng','Two mechanisms · one thought experiment',5)}
for i,(vi,en,hv,he,src) in revisions.items():TEXT[i]=(vi,en);HEAD[i]=(hv,he);SOURCE_MAP[i]=src
# Keep the second-half observational payoff while explicitly resolving the opening.
def main():
 for lang,c in [('vi',0),('en',1)]:
  d=json.loads((HERE.parent/'magnetar'/f'summary-{lang}.json').read_text());d.update(content_id='magnetar-atoms-2026-12-07',sources=SOURCES);d['beats']=[{'narration':t[c],'pause_after_ms':320 if i in (0,3,9,10,19) else 180} for i,t in enumerate(TEXT)];d['retention']['resolution']='Distinguish magnetic recording from charge-based flash, explain transverse confinement of ground-state hydrogen, and resolve the imaginary approach with physical limits.'
  (HERE/f'summary-{lang}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
  for part,(a,b) in enumerate(RANGES,1):
   z={**d,'video_format':'tiktok','beats':d['beats'][a:b]};(HERE/f'short-{part}-{lang}.json').write_text(json.dumps(z,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
