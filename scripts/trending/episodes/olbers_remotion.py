"""Olbers' paradox picture via Remotion (scene set 'olbers'). Reuses the frame-dragging bridge."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import frame_dragging_remotion as base
VI={'decimal':',','thousand':'.','hookTitle':'Vì sao bầu trời đêm tối?','hookGlow':'Nếu vũ trụ vô tận và vĩnh cửu: đêm sáng như bề mặt sao',
 'losTitle':'Mọi tầm nhìn đều kết thúc ở một ngôi sao','losObs':'người quan sát','losNote':'bầu trời sẽ sáng như Mặt Trời',
 'shTitle':'Các lớp vỏ cầu quanh ta','shOne':'1 lớp: 4 sao, mỗi sao sáng 1','shTwo':'2 lớp: 16 sao, mỗi sao sáng ¼','shBars':'ánh sáng mỗi lớp: bằng nhau',
 'histTitle':'Một câu hỏi rất cũ','o1y':'1610','o1':'Kepler đặt|câu hỏi','o2y':'Thế kỷ 18','o2':'Halley và|de Chéseaux','o3y':'1823','o3':'Olbers mô tả|(không phải đầu tiên)','o4y':'1848','o4':'Poe, "Eureka":|ánh sáng chưa kịp tới',
 'faTitle':'Tuổi hữu hạn: chỉ thấy phần ánh sáng đã kịp tới','faUnit':'tỷ năm tuổi','faNote':'Mädler 1858 · Kelvin 1901','faBeyond':'ngoài vòng này: ánh sáng chưa tới',
 'rsTitle':'Giãn nở kéo dài bước sóng','rsThen':'khi 379.000 năm tuổi','rsNow':'ngày nay','rsLabel':'nhiệt độ của ánh sáng cổ nhất','rsInvis':'vi sóng cỡ milimét: mắt người không thấy',
 'cbTitle':'Lời giải đầy đủ','cbAge':'tuổi hữu hạn','cbRed':'dịch chuyển đỏ','cbStatic':'nếu vũ trụ tĩnh và vĩnh cửu: nhiệt độ cứ tăng','cbStar':'bằng bề mặt sao','cbCold':'lạnh','cbYears':'sau ~10²³ năm',
 'outroTitle':'Bóng tối là dữ liệu vũ trụ học','outroSub':'vũ trụ có một khởi đầu và đang giãn nở','outroCmb':'vi sóng nền vũ trụ (vô hình) lấp đầy bầu trời'}
EN={'decimal':'.','thousand':',','hookTitle':'Why is the night sky dark?','hookGlow':'If the universe were endless and eternal: night as bright as a star',
 'losTitle':'Every line of sight ends on a star','losObs':'observer','losNote':'the whole sky would blaze like the Sun',
 'shTitle':'Shells of stars around us','shOne':'shell 1: 4 stars, each brightness 1','shTwo':'shell 2: 16 stars, each ¼','shBars':'light from each shell: equal',
 'histTitle':'A very old question','o1y':'1610','o1':'Kepler poses|the question','o2y':'18th century','o2':'Halley and|de Chéseaux','o3y':'1823','o3':'Olbers describes it|(not the first)','o4y':'1848','o4':'Poe, "Eureka":|light not yet arrived',
 'faTitle':'Finite age: we see only light that has arrived','faUnit':'billion years old','faNote':'Mädler 1858 · Kelvin 1901','faBeyond':'beyond this ring: light has not arrived',
 'rsTitle':'Expansion stretches the wavelength','rsThen':'at 379,000 years old','rsNow':'today','rsLabel':'temperature of the oldest light','rsInvis':'millimetre microwaves: invisible to human eyes',
 'cbTitle':'The full answer','cbAge':'finite age','cbRed':'redshift','cbStatic':'a static, eternal universe: temperature keeps rising','cbStar':'= a star\'s surface','cbCold':'cold','cbYears':'after ~10²³ years',
 'outroTitle':'The darkness is cosmological data','outroSub':'the universe had a beginning and is expanding','outroCmb':'invisible cosmic microwave background fills the sky'}
TR=[{'kind':'slide-left','frames':14,'reason':'From the blazing-sky claim to the geometry that causes it.'},
    {'kind':'fade','frames':18,'reason':'From rays to the shell argument.'},
    {'kind':'wipe','frames':16,'reason':'From the maths to the history of the question.'},
    {'kind':'slide-left','frames':14,'reason':'From the question to its first solution: finite age.'},
    {'kind':'fade','frames':18,'reason':'From the light horizon to the stretched wavelength.'},
    {'kind':'slide-up','frames':16,'reason':'From two effects to the combined answer.'},
    {'kind':'fade','frames':20,'reason':'Return to the night sky for the close.'}]
base.CFG.update(labels={'vi':VI,'en':EN},trans=TR,sceneSet='olbers')
render=base.render;still=base.still;build=base.build
if __name__=='__main__':
    a=sys.argv
    if a[1]=='still':still(a[2],int(a[3]),a[4])
    else:render(a[1],a[2] if len(a)>2 else 'vi',a[3] if len(a)>3 else 'youtube')
