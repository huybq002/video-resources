"""Sun & quantum tunnelling (VI + EN, ~100 s). Sources/limits: outputs/sun-tunneling/research/source-ledger.md.
Facts: Gamow factor, Proton-proton chain, Coulomb barrier, Sun pages (Wikipedia); Adelberger et al. 2011 arXiv:1004.2318 (Gamow peak ~6 keV)."""
import json,sys
from pathlib import Path
SOURCES=['https://arxiv.org/abs/1004.2318','https://en.wikipedia.org/wiki/Gamow_factor','https://en.wikipedia.org/wiki/Proton%E2%80%93proton_chain','https://en.wikipedia.org/wiki/Coulomb_barrier','https://en.wikipedia.org/wiki/Quantum_tunnelling','https://en.wikipedia.org/wiki/Sun']
VI=[
'Theo vật lý cổ điển, Mặt Trời gần như không thể phát sáng. Lõi của nó quá lạnh để các hạt nhân hydro chạm vào nhau. Vậy mà nó vẫn cháy, nhờ một hiệu ứng lượng tử.',
'Hai proton đều mang điện dương nên đẩy nhau. Muốn hợp nhất, chúng phải lại gần cỡ một phần triệu tỷ mét, nơi hàng rào điện cao cỡ một triệu electron-volt. Lõi Mặt Trời nóng khoảng mười lăm phẩy bảy triệu kelvin, nhưng năng lượng nhiệt của một proton chỉ cỡ một nghìn electron-volt, thấp hơn khoảng một nghìn lần.',
'Thập niên hai mươi, Arthur Eddington cho rằng các ngôi sao cháy nhờ hợp nhất hydro, nhưng nhiệt độ Mặt Trời bị coi là quá thấp. Năm 1928, George Gamow, và độc lập Gurney với Condon, dùng cơ học lượng tử giải thích phân rã alpha: một hạt có thể xuyên qua hàng rào mà vật lý cổ điển cấm.',
'Trong cơ học lượng tử, proton có tính chất của sóng. Sóng không dừng đột ngột ở hàng rào, mà yếu dần khi đi vào trong nó. Nếu hàng rào đủ mỏng, vẫn còn một phần nhỏ biên độ ở phía bên kia, nghĩa là có một xác suất nhỏ để hai proton hợp nhất.',
'Có hai hiệu ứng ngược nhau. Proton càng nhanh càng dễ xuyên hàng rào, nhưng proton nhanh lại càng hiếm. Kết quả là phần lớn phản ứng xảy ra trong một dải hẹp gọi là đỉnh Gamow, khoảng sáu nghìn electron-volt ở nhiệt độ của Mặt Trời.',
'Dù vậy, phần lớn va chạm vẫn thất bại: hơn chín mươi chín phẩy chín chín phần trăm lần hai proton va nhau chỉ bật ra. Muốn thành deuteri còn cần lực yếu biến một proton thành neutron. Vì thế một proton trung bình ở lõi phải chờ khoảng chín tỷ năm mới hợp nhất được.',
'Nhưng lõi Mặt Trời có một lượng proton khổng lồ. Mỗi giây, khoảng sáu trăm hai mươi tỷ ki-lô-gam hydro được biến thành heli, và hơn bốn tỷ ki-lô-gam khối lượng hóa thành năng lượng, tương đương công suất ba phẩy tám nhân mười mũ hai mươi sáu oát.',
'Mặt Trời sáng vì các hạt nhân xuyên qua thứ lẽ ra không thể vượt. Một hiệu ứng lượng tử đang giữ cho ánh sáng của chúng ta cháy.']
EN=[
'By classical physics, the Sun should barely be able to shine. Its core is too cold for hydrogen nuclei to touch. Yet it burns, thanks to a quantum effect.',
'Two protons are both positively charged, so they repel. To fuse, they must come within about a millionth of a billionth of a meter, where the electric barrier is around one million electron-volts. The Sun\'s core is about fifteen point seven million kelvin, but a proton\'s thermal energy is only around one thousand electron-volts, roughly a thousand times lower.',
'In the 1920s, Arthur Eddington argued that stars burn by fusing hydrogen, but the Sun\'s temperature was thought too low. In 1928, George Gamow, and independently Gurney and Condon, used quantum mechanics to explain alpha decay: a particle can pass through a barrier that classical physics forbids.',
'In quantum mechanics, a proton behaves like a wave. The wave does not stop dead at a barrier; it weakens as it goes inside. If the barrier is thin enough, some amplitude remains on the other side, which means two protons have a small chance of fusing.',
'Two effects pull in opposite directions. The faster a proton, the easier it tunnels, but fast protons are rarer. So most reactions happen in a narrow band called the Gamow peak, about six thousand electron-volts at the Sun\'s temperature.',
'Even so, most collisions fail: more than ninety-nine point nine nine percent of the time, two protons colliding just scatter. And to make deuterium, the weak force must turn a proton into a neutron. So the average proton in the core waits about nine billion years before it fuses.',
'But the Sun\'s core holds an enormous number of protons. Every second, about six hundred twenty billion kilograms of hydrogen become helium, and more than four billion kilograms of mass turn into energy, a power of three point eight times ten to the twenty-six watts.',
'The Sun shines because nuclei pass through what they should not be able to cross. A quantum effect keeps our light burning.']
def summary(lang):
 T=VI if lang=='vi' else EN
 d={'genre':'explainer','content_id':f'sun-quantum-tunneling-2026-12-16-{lang}','language':lang,'title':'Vì sao Mặt Trời cháy được? Nhờ đường hầm lượng tử' if lang=='vi' else 'Why the Sun can shine: quantum tunnelling',
 'caption':'AI narration. Original schematic diagrams, not solar imagery.','sources':SOURCES,'research_ledger':'outputs/sun-tunneling/research/source-ledger.md','video_format':'youtube','visual_style':'layered-cutout-explainer-v1','scene_contract':1,
 'retention':{'version':1,'tail_ms':1200,'hook_payoff':'The Sun should not shine classically; quantum tunnelling lets protons fuse.','resolution':'Rare tunnelling events, enormously many protons: 3.8e26 W.'},
 'beats':[{'narration':t,'pause_after_ms':350} for t in T]}
 if lang=='vi':d['voice']='Đức Trí';d['voice_profile']='cosmic';d['narration_tempo']=1.08
 else:d['voice']='en-US-AndrewMultilingualNeural'
 return d
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for l in('vi','en'):(out/f'summary-{l}.json').write_text(json.dumps(summary(l),ensure_ascii=False,indent=2)+'\n')
 print({l:sum(len(t.split()) for t in (VI if l=='vi' else EN)) for l in('vi','en')})
