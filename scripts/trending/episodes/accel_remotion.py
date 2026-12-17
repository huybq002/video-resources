"""Accelerating-universe picture via Remotion (scene set 'accel')."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import frame_dragging_remotion as base
VI={'decimal':',','hookTitle':'Vũ trụ đang giãn nở nhanh dần','hookExp':'dự kiến: giãn nở chậm lại','hookAct':'thực tế: nhanh dần',
 'exTitle':'Vũ trụ giãn nở (Hubble, 1929)','exUs':'ta','exHubble':'các thiên hà đang rời xa nhau','exSlow':'hấp dẫn → mong đợi chậm dần','exTime':'thời gian →',
 'cnTitle':'Siêu tân tinh loại Ia: nến chuẩn','cnEarth':'Trái Đất','cnNear':'gần: sáng','cnFar':'xa: mờ','cnSame':'cùng độ sáng thật','cnRule':'càng mờ, càng xa','cnWD':'sao lùn trắng vượt ≈ 1,44 khối lượng Mặt Trời → nổ',
 'rsTitle':'Siêu tân tinh xa mờ hơn dự kiến','rsX':'dịch chuyển đỏ (z) →','rsY':'khoảng cách ↑','rsExp':'dự kiến (không có Λ)','rsData':'đo được','rsFar':'xa hơn 10–15%','rsNote':'sơ đồ minh họa, không phải dữ liệu thật',
 'acTitle':'Giãn nở theo thời gian','acX':'thời gian →','acDec':'chậm dần (chỉ vật chất)','acCoast':'đều','acAcc':'nhanh dần: phù hợp dữ liệu','acSigma':'vũ trụ chỉ có vật chất thường: loại ở mức 7–8σ',
 'dnTitle':'Vũ trụ gồm những gì','dnDE':'năng lượng tối','dnDM':'vật chất tối','dnOM':'vật chất thường','dnPct68':'68%',
 'nbPrize':'Nobel Vật lý','nbQ':'Năng lượng tối là gì?','nbNote':'chưa ai biết; hằng số vũ trụ chỉ là mô hình đơn giản nhất',
 'ouBig':'68%','ouTitle':'là thứ ta chưa gọi được tên','ouSub':'đang kéo vũ trụ ra xa nhau nhanh hơn từng ngày'}
EN={'decimal':'.','hookTitle':'The universe is expanding faster and faster','hookExp':'expected: slowing down','hookAct':'found: speeding up',
 'exTitle':'The universe expands (Hubble, 1929)','exUs':'us','exHubble':'galaxies are moving apart','exSlow':'gravity → expected to slow','exTime':'time →',
 'cnTitle':'Type Ia supernovae: standard candles','cnEarth':'Earth','cnNear':'near: bright','cnFar':'far: faint','cnSame':'same true brightness','cnRule':'the dimmer, the farther','cnWD':'white dwarf passes ≈ 1.44 solar masses → explodes',
 'rsTitle':'Distant supernovae are fainter than expected','rsX':'redshift (z) →','rsY':'distance ↑','rsExp':'expected (no Λ)','rsData':'measured','rsFar':'10–15% farther','rsNote':'schematic, not real data',
 'acTitle':'Expansion over time','acX':'time →','acDec':'slowing (matter only)','acCoast':'steady','acAcc':'accelerating: fits the data','acSigma':'a universe of ordinary matter alone: ruled out at 7–8σ',
 'dnTitle':'What the universe is made of','dnDE':'dark energy','dnDM':'dark matter','dnOM':'ordinary matter','dnPct68':'68%',
 'nbPrize':'Nobel Prize in Physics','nbQ':'What is dark energy?','nbNote':'nobody knows; the cosmological constant is just the simplest model',
 'ouBig':'68%','ouTitle':'is something we cannot yet name','ouSub':'pulling the universe apart faster every day'}
TR=[{'kind':'slide-left','frames':14,'reason':'From the surprise to the background: Hubble and expansion.'},
    {'kind':'fade','frames':18,'reason':'From expectation to the tool for measuring it.'},
    {'kind':'wipe','frames':16,'reason':'From the tool to the measurement.'},
    {'kind':'slide-left','frames':14,'reason':'From the data to its interpretation.'},
    {'kind':'fade','frames':18,'reason':'From acceleration to its cause.'},
    {'kind':'slide-up','frames':16,'reason':'From the composition to the prize and the open question.'},
    {'kind':'fade','frames':20,'reason':'Return to the expanding sky for the close.'}]
base.CFG.update(labels={'vi':VI,'en':EN},trans=TR,sceneSet='accel')
render=base.render;still=base.still;build=base.build
if __name__=='__main__':
    a=sys.argv
    if a[1]=='still':still(a[2],int(a[3]),a[4])
    else:render(a[1],a[2] if len(a)>2 else 'vi',a[3] if len(a)>3 else 'youtube')
