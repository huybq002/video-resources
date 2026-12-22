"""Sun / quantum-tunnelling picture via Remotion (scene set 'sun'). Reuses the frame-dragging bridge: timeline -> props -> render -> mux."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import frame_dragging_remotion as base
VI={'hookTitle':'Mặt Trời lẽ ra không thể cháy','hookSub':'Vật lý cổ điển: lõi quá lạnh để hạt nhân chạm nhau','coreTemp':'Lõi Mặt Trời ≈ 15,7 triệu K','repel':'Hai proton cùng điện dương: đẩy nhau',
 'barTitle':'Hàng rào Coulomb giữa hai proton','barTop':'≈ 1 MeV (ở ≈ 1 fm)','barWell':'lực hạt nhân mạnh','barThermal':'năng lượng nhiệt ≈ 1 keV (thấp hơn ≈ 1000 lần)','barNote':'minh hoạ, không theo tỉ lệ',
 'histTitle':'Từ nghịch lý đến lời giải','h1y':'Thập niên 1920','h1':'Eddington: sao cháy nhờ hợp nhất hydro|nhưng Mặt Trời bị coi là quá lạnh','h2y':'1928','h2':'Gamow; Gurney và Condon: hạt xuyên|qua hàng rào (phân rã alpha)','h3y':'Ý tưởng','h3':'Cùng cơ chế cho phép proton|hợp nhất ở lõi Mặt Trời',
 'tunTitle':'Đường hầm lượng tử: sóng xuyên qua hàng rào','tunBarrier':'hàng rào','tunWave':'sóng của proton','tunOut':'biên độ nhỏ = xác suất xuyên','decimal':',',
 'gamTitle':'Cửa sổ Gamow: nơi phản ứng xảy ra','gamAxis':'năng lượng proton (keV)','gamKT':'kT ≈ 1,35 keV','gamPeak':'đỉnh Gamow ≈ 6 keV','gamMB':'ít proton nhanh (Maxwell–Boltzmann)','gamTun':'càng nhanh càng dễ xuyên hầm','gamNote':'đường cong chuẩn hoá, minh hoạ',
 'rareTitle':'Hầu hết va chạm đều thất bại','rareHits':'va chạm','rareFused':'hợp nhất','rareScatter':'> 99,99% lần va chạm: chỉ bật ra, không thành deuteri','rareUnit':'tỷ năm','rareWait':'một proton ở lõi chờ trung bình (cần cả lực yếu: p → n)',
 'scTitle':'Mỗi giây ở lõi Mặt Trời','sc1':'kg hydro → heli','sc2':'kg khối lượng → năng lượng','sc3':'W: công suất Mặt Trời','outroTitle':'Đường hầm lượng tử giữ Mặt Trời sáng'}
EN={'hookTitle':'The Sun shouldn\'t be able to shine','hookSub':'Classically, the core is too cold for nuclei to touch','coreTemp':'Solar core ≈ 15.7 million K','repel':'Two positive protons: they repel',
 'barTitle':'The Coulomb barrier between two protons','barTop':'≈ 1 MeV (at ≈ 1 fm)','barWell':'strong nuclear force','barThermal':'thermal energy ≈ 1 keV (≈ 1000× lower)','barNote':'schematic, not to scale',
 'histTitle':'From paradox to solution','h1y':'1920s','h1':'Eddington: stars burn by fusing hydrogen|but the Sun was thought too cold','h2y':'1928','h2':'Gamow; Gurney and Condon: particles pass|through barriers (alpha decay)','h3y':'The idea','h3':'The same mechanism lets protons|fuse in the Sun\'s core',
 'tunTitle':'Quantum tunnelling: a wave passes the barrier','tunBarrier':'barrier','tunWave':'proton wave','tunOut':'small amplitude = chance to cross','decimal':'.',
 'gamTitle':'The Gamow window: where reactions happen','gamAxis':'proton energy (keV)','gamKT':'kT ≈ 1.35 keV','gamPeak':'Gamow peak ≈ 6 keV','gamMB':'few fast protons (Maxwell–Boltzmann)','gamTun':'faster = easier to tunnel','gamNote':'normalised curves, schematic',
 'rareTitle':'Most collisions fail','rareHits':'collisions','rareFused':'fusions','rareScatter':'> 99.99% of collisions just scatter, no deuterium','rareUnit':'billion years','rareWait':'an average core proton waits (needs the weak force too: p → n)',
 'scTitle':'Every second in the Sun\'s core','sc1':'kg of hydrogen → helium','sc2':'kg of mass → energy','sc3':'W: the Sun\'s power','outroTitle':'Quantum tunnelling keeps the Sun shining'}
TR=[{'kind':'slide-left','frames':14,'reason':'From the paradox to the barrier that causes it.'},
    {'kind':'fade','frames':18,'reason':'From the energy picture to the history of the idea.'},
    {'kind':'wipe','frames':16,'reason':'From the story to the physics itself: the wave and the barrier.'},
    {'kind':'slide-left','frames':14,'reason':'From one proton crossing to the statistics of many.'},
    {'kind':'fade','frames':18,'reason':'From the peak of the distribution to how rare success is.'},
    {'kind':'slide-up','frames':16,'reason':'Scale change: from one proton to the whole Sun.'},
    {'kind':'fade','frames':20,'reason':'Return to the core image for the close.'}]
base.CFG.update(labels={'vi':VI,'en':EN},trans=TR,sceneSet='sun')
render=base.render;still=base.still;build=base.build
if __name__=='__main__':
    a=sys.argv
    if a[1]=='still':still(a[2],int(a[3]),a[4])
    else:render(a[1],a[2] if len(a)>2 else 'vi',a[3] if len(a)>3 else 'youtube')
