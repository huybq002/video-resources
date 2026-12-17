"""Authored suspense/family cartoon: real cutaways, a choice and a resolved ending.

Drawings are original. Shot positions within measured voice cues are editorial
estimates, not word alignment. The shot manifest is also the rendered shot list.
"""
import html
import json
import math
from pathlib import Path
import shutil
import urllib.request

# Different drawings/actions within a spoken beat; no uniform crop-only cuts.
CUTS = [
 [('warning','hook','Bản tương lai','Ngăn nhận ca'),('arrival','action','Hai phiên bản','Đối mặt trước cổng'),('photo-before','b-roll','Ảnh mẹ','Giới thiệu ký ức sắp mất')],
 [('offer','b-roll','Hợp đồng','Bốn giờ đổi lấy một ca'),('accept','action','Bàn tay','Nhấn nhận, bỏ qua phí'),('confident','reaction','Hiện tại','Tựa lưng vì tưởng được rảnh')],
 [('incoming','b-roll','Cuộc gọi của mẹ','Chuông rung trên bàn'),('decline','action','Bàn tay','Tắt cuộc gọi và nhắn mai về'),('photo-fading','reaction','Ảnh mẹ','Khuôn mặt phai khỏi ảnh')],
 [('terms','b-roll','Điều khoản','Lộ phí lấy ký ức'),('countdown','b-roll','Đồng hồ','Thời gian hủy đang cạn'),('panic','reaction','Hiện tại','Hoảng hốt nhìn đồng hồ')],
 [('old-phone','action','Bản tương lai','Đưa điện thoại cũ'),('drafts','b-roll','Tin nhắn','Nhiều lời hẹn chưa gửi'),('realise','reaction','Hiện tại','Nhận ra thói quen của mình')],
 [('confession','reaction','Bản tương lai','Cúi mắt, thú nhận mất giọng mẹ'),('empty-photo','b-roll','Ảnh kỷ niệm','Chỉ còn một người'),('tear','reaction','Hiện tại','Im lặng, rưng rưng')],
 [('cancel','action','Điện thoại','Yêu cầu khóa vĩnh viễn'),('unfinished','b-roll','Báo cáo','Tờ giấy còn dang dở'),('confirm','action','Bàn tay','Xác nhận trả lại giờ rảnh')],
 [('portal-close','payoff','Bản tương lai','Mỉm cười rồi cổng khép'),('photo-restored','b-roll','Ảnh mẹ','Khuôn mặt trở lại'),('answer','action','Hiện tại','Nhấc máy nghe mẹ')],
 [('mother-call','reaction','Mẹ trong bếp','Chờ con trả lời'),('promise','action','Hiện tại bên cửa','Hứa tối nay về'),('cake','b-roll','Bánh sinh nhật','Nến còn cháy cạnh mâm cơm')],
 [('street','action','Con phố chiều','Nhân vật thực sự đi về nhà'),('report-done','b-roll','Báo cáo','Hoàn thành bằng chính tay mình'),('reunion','payoff','Mẹ và con','Gặp nhau trước cửa'),('dinner','ending','Hai mẹ con','Cùng đứng bên bàn cơm, lưu khoảnh khắc đoàn tụ')],
]
CAPTIONS = [
 ['Đừng nhận ca làm này!','Tôi, sau hai mươi năm','Tấm ảnh mẹ trên bàn'],
 ['Được bốn tiếng rảnh','Tôi bỏ qua dòng chữ nhỏ','Tưởng được rảnh rồi'],
 ['Mẹ đang gọi…','Mai con về nhé','Mẹ biến mất khỏi tấm ảnh'],
 ['Mỗi giờ mất một kỷ niệm','Còn ba phút để hủy','Tôi bắt đầu hoảng sợ'],
 ['Anh đưa tôi điện thoại','Mai con về nhé','Vẫn là những lời hẹn'],
 ['Anh không còn nhớ giọng mẹ','Chỉ còn mình tôi','Tôi hiểu cái giá rồi'],
 ['Hủy và khóa vĩnh viễn?','Báo cáo vẫn còn đó','Tôi xác nhận hủy'],
 ['Cổng thời gian khép lại','Tấm ảnh rõ dần','Lần này, tôi nghe máy'],
 ['Mai con có về không?','Tối nay con về','Để mẹ hâm cơm'],
 ['Tối nay, tôi về nhà','Tự làm xong báo cáo','Không hẹn đến ngày mai','Tối nay, có hai mẹ con'],
]


def compose(data, project, character, room):
    from retention import check_project
    timing=json.loads((project/'timeline.json').read_text());cues=timing['cues']
    if len(cues)!=len(CUTS):raise ValueError('This authored script needs ten measured cues')
    assets=project/'assets';assets.mkdir(exist_ok=True)
    cached=Path(__file__).resolve().parents[2]/'outputs/publish/ban-than-ngay-mai/project/assets/gsap.min.js'
    if cached.exists():shutil.copy2(cached,assets/'gsap.min.js')
    else:urllib.request.urlretrieve('https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js',assets/'gsap.min.js')
    ink='#344b53'
    def text(value,x=540,y=600,size=48,color=ink):
        return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" font-weight="bold" fill="{color}">{html.escape(value)}</text>'
    def actor(x=540,y=1580,s=.95,role='hero',mood='happy',phone=False,pose=None):
        a=character(x,y,s,mood,holding_phone=phone)
        # Authored silhouettes: warning, alarm and regret cannot share hanging arms.
        def arm(side,path,hand):
            nonlocal a
            original=('M-105 -565L-170 -395L-130 -300' if side=='left'
                      else 'M105 -565L165 -410L125 -290')
            old_hand=('cx="-130" cy="-295"' if side=='left' else 'cx="125" cy="-285"')
            a=a.replace(original,path).replace(old_hand,f'cx="{hand[0]}" cy="{hand[1]}"')
        if pose=='warn':arm('right','M105 -565L195 -620L175 -755',(175,-755))
        elif pose=='alarm':
            arm('left','M-105 -565L-185 -610L-200 -735',(-200,-735))
            arm('right','M105 -565L185 -610L200 -735',(200,-735))
        elif pose=='weary':
            arm('left','M-105 -565L-155 -415L60 -380',(60,-380))
            arm('right','M105 -565L155 -415L-60 -380',(-60,-380))
        elif pose=='regret':arm('left','M-105 -565L-150 -470L-40 -545',(-40,-545))
        elif pose=='listen':
            arm('right','M105 -565L235 -650L150 -805',(150,-805))
            # Move the same held prop with the re-posed wrist, behind the head/ear.
            a=a.replace('<rect x="85" y="-440"','<g transform="translate(25 -520)"><rect x="85" y="-440"')
            a=a.replace('stroke="none"/></g><g class="head">','stroke="none"/></g></g><g class="head">')
        if role in ('older','mother'):
            a=a.replace('class="hero"',f'class="{role}"').replace('#b26c58','#617d8a' if role=='older' else '#819778').replace('#68544c','#b7afa2')
        if role=='older':
            a=a.replace('<path d="M-6 -815','<path d="M-104 -865H-16V-805H-104ZM16 -865H104V-805H16ZM-16 -838H16" stroke="#40515b" stroke-width="8" fill="none"/><path d="M-6 -815')
        if role=='mother':
            a=a.replace('<g class="head">','<g class="head"><circle cx="120" cy="-1015" r="63" fill="#b7afa2" stroke="#303b3d" stroke-width="8"/>')
            a=a.replace('M-100 -295H100V-190H10V-240H-10V-190H-100Z','M-100 -295H100L145 -165H-145Z').replace('#5c6060','#819778')
        if mood=='shock':a=a.replace('M-40 -755Q0 -700 40 -755','M-24 -740Q0 -785 24 -740Q0 -700 -24 -740')
        return a
    def portal():
        return '<g class="portal"><ellipse cx="780" cy="870" rx="220" ry="540" fill="#9cc8ca44" stroke="#779eac" stroke-width="24"/><ellipse cx="780" cy="870" rx="180" ry="490" fill="#bad8c777" stroke="#dcdfb1" stroke-width="9"/></g>'
    def photo(fading=False,missing=False):
        b='<rect width="1080" height="1920" fill="#9d8970"/><path d="M0 1500L1080 1250M0 1750L1080 1500" stroke="#bda17e" stroke-width="14"/><rect x="105" y="380" width="830" height="700" rx="18" fill="#b18b5d" stroke="#584e45" stroke-width="15"/><rect x="145" y="420" width="750" height="620" fill="#d5decb"/>'
        b+=actor(350,1020,.52,mood='happy')
        if not missing:b+='<g class="memory">'+actor(730,1020,.52,role='mother')+'</g>'
        else:b+=text('…',740,850,90,'#a0b09d')
        return b
    def phone(title,lines,button=None):
        b='<rect width="1080" height="1920" fill="#d8d6cb"/><rect x="145" y="150" width="790" height="1590" rx="65" fill="#f7edda" stroke="#354b54" stroke-width="20"/><path d="M430 215H650" stroke="#354b54" stroke-width="17" stroke-linecap="round"/>'
        b+=text(title,x=480,y=380,size=43)
        for j,line in enumerate(lines):
            b+=f'<rect x="205" y="{470+j*160}" width="550" height="125" rx="18" fill="#d9dfcf"/>'+text(line,x=480,y=550+j*160,size=32)
        if button:b+='<g class="button"><rect x="230" y="980" width="500" height="110" rx="22" fill="#a56756"/>'+text(button,x=480,y=1050,size=36,color='#fff0d6')+'</g>'
        return b
    def hand():
        return '<g class="finger"><path d="M780 1920L630 1460L590 1320Q570 1265 610 1250Q650 1240 670 1290L740 1420L715 1160Q710 1100 755 1100Q792 1100 800 1160L835 1480L1010 1630L1080 1920Z" fill="#f1d5b2" stroke="#344b53" stroke-width="9"/></g>'
    def cake():
        return '<g class="cake"><ellipse cx="540" cy="1200" rx="350" ry="65" fill="#987958"/><path d="M310 950H770V1170Q540 1260 310 1170Z" fill="#d5a18d" stroke="#6c665a" stroke-width="9"/><ellipse cx="540" cy="950" rx="230" ry="70" fill="#f8e4bb" stroke="#6c665a" stroke-width="7"/>'+''.join(f'<path d="M{x} 945V820" stroke="#b66a5a" stroke-width="18"/><ellipse class="flame" cx="{x}" cy="790" rx="18" ry="33" fill="#efb95a"/>' for x in (430,540,650))+'</g>'
    def drawing(name):
        if name in ('photo-before','photo-fading','photo-restored','empty-photo'):return photo(name=='photo-fading',name=='empty-photo')
        if name=='warning':return room()+actor(535,2400,2.15,role='older',mood='sad',pose='warn')
        if name in ('arrival','old-phone','portal-close'):
            return room()+portal()+actor(270,1580,.78,mood='shock' if name=='arrival' else 'sad')+actor(790,1580,.78,role='older',mood='sad' if name=='old-phone' else 'happy',phone=name=='old-phone')
        if name in ('offer','accept'):return phone('NHẬN CA LÀM',['LÀM MỘT BÁO CÁO','NHẬN BỐN TIẾNG RẢNH','Phí dịch vụ: xem điều khoản'],'NHẬN CA')+(hand() if name=='accept' else '')
        if name=='incoming':return phone('MẸ ĐANG GỌI',['Cuộc gọi đến','18:57'],'NGHE MÁY')
        if name=='decline':return phone('TIN NHẮN CHO MẸ',['Mai con về nhé.','Cuộc gọi đã từ chối'],'GỬI')+hand()
        if name=='terms':return phone('PHÍ DỊCH VỤ',['MỖI GIỜ RẢNH','MẤT MỘT KỶ NIỆM','QUÁ HẠN: KHÔNG HOÀN LẠI'])
        if name=='countdown':
            return '<rect width="1080" height="1920" fill="#2f424d"/><circle cx="540" cy="860" r="330" fill="#405664" stroke="#dbb270" stroke-width="20"/><path class="clock-hand" d="M540 860V600" stroke="#f3dba7" stroke-width="18"/>'+text('CÒN BA PHÚT',y=1350,size=60,color='#f5dbb2')
        if name=='drafts':return phone('TIN NHẮN CHƯA GỬI',['Mai con về nhé.','Mai con về nhé.','Mai con về nhé.','Hàng trăm lời hẹn…'])
        if name in ('cancel','confirm'):return phone('HỦY HỢP ĐỒNG',['TRẢ LẠI BỐN TIẾNG','KHÓA ỨNG DỤNG VĨNH VIỄN','TỰ HOÀN THÀNH BÁO CÁO'],'XÁC NHẬN HỦY')+(hand() if name=='confirm' else '')
        if name in ('unfinished','report-done'):
            b='<rect width="1080" height="1920" fill="#9e896e"/><rect x="170" y="370" width="740" height="950" rx="20" fill="#f5e7cc" stroke="#635e50" stroke-width="10"/>'+text('BÁO CÁO',y=500,size=55)
            for j in range(7 if name=='report-done' else 2):b+=f'<path d="M240 {610+j*80}H{800-j%2*100}" stroke="#82968b" stroke-width="12"/>'
            if name=='report-done':b+='<path class="tick" d="M600 1180L670 1240L830 1050" fill="none" stroke="#658d74" stroke-width="28"/>'
            return b
        if name in ('confession','realise','panic','tear'):
            setting=room().replace('#e7dfcc','#cbd5d4').replace('#c3b49d','#a6b4b2')
            b=setting+actor(540,2380,2.1,role='older' if name=='confession' else 'hero',mood='shock' if name=='panic' else 'sad',pose='alarm' if name=='panic' else 'weary' if name=='confession' else 'regret')
            if name=='tear':b+='<path class="tear" d="M662 650Q623 720 663 745Q705 720 662 650Z" fill="#82afb8"/>'
            return b
        if name in ('mother-call','cake','dinner'):
            b='<rect width="1080" height="1920" fill="#e6d6b6"/><path d="M0 1320H1080V1920H0Z" fill="#b19a79"/><rect x="80" y="220" width="350" height="420" fill="#6f8892" stroke="#7f725c" stroke-width="20"/><circle cx="330" cy="330" r="55" fill="#e9cf94"/><path d="M50 1150H1020V1250H50Z" fill="#ac8967"/>'
            b+='<path d="M600 230H1010V640H600Z" fill="#9ba28a" stroke="#7f725c" stroke-width="12"/><path d="M805 235V635M760 395V470M850 395V470" stroke="#d6c7a0" stroke-width="10"/><path d="M50 1160V1350H1030V1160M280 1160V1350M810 1160V1350" fill="#b39570" stroke="#877558" stroke-width="7"/><path d="M0 750H1080M0 890H1080M0 1030H1080" stroke="#d4c3a3" stroke-width="5"/><path d="M80 1150V1060H270V1150Z" fill="#6b837d"/><path d="M65 1060H285M130 1030H220" stroke="#54685f" stroke-width="14"/><path d="M540 0V110M430 180Q540 40 650 180Z" fill="#c09a64" stroke="#7f725c" stroke-width="10"/>'
            if name=='cake':return b+cake()
            if name=='mother-call':return b+actor(600,1580,.95,role='mother',phone=True,pose='listen')
            # Both figures behind table, legs naturally occluded by the table front.
            b+=actor(300,1510,.72)+actor(760,1510,.72,role='mother')
            b+='<g class="dinner-table"><ellipse cx="540" cy="1490" rx="510" ry="130" fill="#a77d5a" stroke="#645d4e" stroke-width="10"/><path d="M70 1490V1840H1010V1490Q540 1720 70 1490Z" fill="#b18c66"/><ellipse cx="310" cy="1475" rx="110" ry="35" fill="#f4e6c8"/><ellipse cx="760" cy="1475" rx="110" ry="35" fill="#f4e6c8"/><ellipse cx="540" cy="1510" rx="80" ry="30" fill="#7c966c"/></g>'
            return b
        if name=='street':
            b='<rect width="1080" height="1920" fill="#d6b99a"/><circle cx="740" cy="470" r="145" fill="#e3ca94"/>'
            for j,(x,h,c) in enumerate([(0,680,'#9b9b8b'),(220,540,'#bba88c'),(560,830,'#889995'),(820,640,'#a5a28b')]):
                b+=f'<rect x="{x}" y="{1250-h}" width="240" height="{h}" fill="{c}"/>'
                for yy in range(1300-h,1190,130):b+=f'<path d="M{x+40} {yy}H{x+90}M{x+140} {yy}H{x+190}" stroke="#ead9b3" stroke-width="60"/>'
            b+='<path d="M0 1270H1080V1920H0Z" fill="#7f8880"/><path d="M0 1510H1080" stroke="#e7d6b4" stroke-width="10" stroke-dasharray="80 80"/>'
            b+='<path d="M25 1230V690M0 690H125" stroke="#4e6666" stroke-width="17"/><path d="M65 700L130 700L160 765H40Z" fill="#f2daa2"/><path d="M850 1230V980" stroke="#737b5f" stroke-width="28"/><circle cx="850" cy="850" r="155" fill="#809574"/><path d="M0 1810H1080" stroke="#b4b7a2" stroke-width="35"/>'
            return b+actor(370,1580,.75)
        if name=='reunion':
            b='<rect width="1080" height="1920" fill="#aaa18b"/><rect x="165" y="220" width="750" height="1500" fill="#5f6b66"/><rect x="200" y="255" width="680" height="1400" fill="#e4cda5"/><path d="M0 1720H1080V1920H0Z" fill="#8d806e"/>'
            return b+actor(390,1580,.78)+actor(710,1580,.72,role='mother')
        return room()+actor(600,1580,.93,phone=name in ('answer','promise'),pose='listen' if name in ('answer','promise') else None)
    scenes=[];anim=[];shots=[]
    def tween(selector,a,b,t):anim.append(f'if(document.querySelector({json.dumps(selector)}))tl.fromTo({json.dumps(selector)},{json.dumps(a)},{json.dumps(b)},{t});')
    for beat_index,(cue,cuts) in enumerate(zip(cues,CUTS)):
        start=cue['startMs'];end=cues[beat_index+1]['startMs'] if beat_index+1<len(cues) else timing['durationMs']
        # Hook is an immediate reaction; the rest follows the measured voice cue.
        weights=[[1,1,1],[.45,.3,.25],[.32,.22,.46],[.45,.25,.3],[.2,.5,.3],
                 [.65,.15,.2],[.4,.25,.35],[.45,.2,.35],[.3,.45,.25],[.2,.18,.27,.35]][beat_index]
        bounds=[start];fraction=0
        for weight in weights:
            fraction+=weight/sum(weights);bounds.append(start+round((end-start)*fraction))
        if beat_index==0:bounds=[start,min(start+2500,bounds[1]),bounds[2],end]
        for j,(name,role,subject,action) in enumerate(cuts):
            a,b=bounds[j],bounds[j+1];length=(b-a)/1000;sid=f's{len(shots)}'
            if length>7:raise ValueError(f'Author more cuts for {name}: {length:.2f}s')
            caption=CAPTIONS[beat_index][j]
            scenes.append(f'<section class="scene" id="{sid}"><svg viewBox="0 0 1080 1920" role="img" aria-label="{html.escape(subject)}"><g class="camera">{drawing(name)}</g></svg><div class="caption">{html.escape(caption)}</div></section>')
            shots.append(dict(startMs=a,endMs=b,role=role,asset=name,subject=subject,action=action))
            anim.extend([f'tl.set("#{sid}",{{opacity:1}},{a/1000});',f'tl.set("#{sid}",{{opacity:0}},{b/1000});'])
            tween(f'#{sid} .camera',{'scale':1,'svgOrigin':'540 960'},{'scale':1.025,'duration':length,'ease':'none'},a/1000)
            if not name.startswith('photo-') and name!='empty-photo':
                for r,who in enumerate(('hero','older','mother')):
                    blink=.25+max(.1,length-.65)*(.17+r*.2+(len(shots)%3)*.1)
                    tween(f'#{sid} .{who} .eyes',{'scaleY':1,'transformOrigin':'50% 50%'},{'scaleY':.05,'duration':.12,'repeat':1,'yoyo':True},a/1000+blink)
            if not name.startswith('photo-') and name!='empty-photo':tween(f'#{sid} .head',{'rotation':0,'transformOrigin':'50% 90%'},{'rotation':-4 if name in ('tear','confession') else 3,'duration':1.2,'ease':'sine.inOut'},a/1000+.2)
            if name in ('accept','decline','confirm'):
                tween(f'#{sid} .finger',{'y':150},{'y':-95,'duration':.7,'ease':'power2.out'},a/1000+.3)
                tween(f'#{sid} .button',{'opacity':1},{'opacity':.5,'duration':.12,'repeat':1,'yoyo':True},a/1000+1)
            if name=='old-phone':
                tween(f'#{sid} .arm-right',{'rotation':0,'transformOrigin':'10% 0%'},{'rotation':-42,'duration':.75,'ease':'power2.out'},a/1000+.15)
            if name in ('answer','promise','mother-call'):
                tween(f'#{sid} .arm-right',{'rotation':0,'transformOrigin':'10% 0%'},{'rotation':-3,'duration':1.2,'ease':'sine.inOut'},a/1000+.15)
            if name=='warning':
                tween(f'#{sid} .arm-right',{'rotation':28,'transformOrigin':'10% 0%'},{'rotation':0,'duration':.55,'ease':'back.out(1.15)'},a/1000+.05)
            if name=='panic':
                for side,angle in (('left',-25),('right',25)):
                    tween(f'#{sid} .arm-{side}',{'rotation':angle,'transformOrigin':'50% 0%'},{'rotation':0,'duration':.45,'ease':'back.out(1.2)'},a/1000+.1)
            if name in ('realise','tear'):
                tween(f'#{sid} .arm-left',{'rotation':-18,'transformOrigin':'75% 0%'},{'rotation':0,'duration':.8,'ease':'power2.out'},a/1000+.1)
            if name in ('photo-fading','photo-restored'):
                before,after=(1,0) if name=='photo-fading' else (0,1)
                tween(f'#{sid} .memory',{'opacity':before},{'opacity':after,'duration':length*.8},a/1000+.1)
            if name=='countdown':tween(f'#{sid} .clock-hand',{'rotation':0,'svgOrigin':'540 860'},{'rotation':85,'duration':length,'ease':'none'},a/1000)
            if name=='portal-close':
                tween(f'#{sid} .older',{'opacity':1},{'opacity':0,'duration':length*.75},a/1000+.2)
                tween(f'#{sid} .portal',{'scaleX':1,'svgOrigin':'780 870'},{'scaleX':.001,'duration':length*.8},a/1000+.2)
            if name=='tear':tween(f'#{sid} .tear',{'y':0,'opacity':0},{'y':80,'opacity':.8,'duration':1.5},a/1000+.3)
            if name=='street':
                tween(f'#{sid} .hero',{'x':-280},{'x':340,'duration':length,'ease':'none'},a/1000)
                for leg,sign in [('leg-left',1),('leg-right',-1)]:
                    tween(f'#{sid} .{leg}',{'rotation':-12*sign,'transformOrigin':'50% 0%'},{'rotation':12*sign,'duration':.35,'repeat':math.ceil(length/.35),'yoyo':True,'ease':'sine.inOut'},a/1000)
            if name=='reunion':
                tween(f'#{sid} .hero',{'x':-160},{'x':65,'duration':1.2},a/1000)
                tween(f'#{sid} .mother .arm-left',{'rotation':0,'transformOrigin':'90% 0%'},{'rotation':36,'duration':1.2},a/1000+.3)
            if name in ('cake','dinner'):
                tween(f'#{sid} .flame',{'scaleX':.8,'transformOrigin':'50% 100%'},{'scaleX':1.2,'duration':.45,'repeat':math.ceil(length/.45),'yoyo':True},a/1000)
            if name in ('arrival','confident','panic','realise','answer','promise','street','reunion','dinner'):
                for k in range(int(min(length,(cue['endMs']-a)/1000)/.42)):
                    anim.append(f'tl.set("#{sid} .hero .talk",{{opacity:{0 if k%3==0 else .75}}},{a/1000+k*.42});')
            anim.append(f'if(document.querySelector("#{sid} .talk"))tl.set("#{sid} .talk",{{opacity:0}},{min(b,cue["endMs"])/1000});')
    duration=timing['durationMs']/1000
    doc='''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Thời gian để trở về</title><script src="assets/gsap.min.js"></script><style>*{box-sizing:border-box}html,body{margin:0;background:#e6d6b6;font-family:"DejaVu Sans",sans-serif}#root{width:1080px;height:1920px;position:relative;overflow:hidden}.scene{position:absolute;inset:0;opacity:0}.scene svg{width:1080px;height:1920px}.caption{position:absolute;left:125px;top:1080px;width:650px;padding:15px 20px;font-size:48px;line-height:1.28;font-weight:bold;color:#fff0d7;background:#344b53ed;border-radius:15px;text-align:center}</style></head><body><div id="root" data-composition-id="emotional" data-width="1080" data-height="1920" data-start="0" data-duration="DURATION">SCENES<audio id="voice" src="voiceover.wav" data-start="0" data-duration="DURATION" data-track-index="0"></audio><script>const tl=gsap.timeline({paused:true});ANIMATIONS window.__timelines={emotional:tl};</script></div></body></html>'''
    from caption_layout import bottom_captions
    doc=doc.replace('DURATION',str(duration)).replace('SCENES',''.join(scenes)).replace('ANIMATIONS','\n'.join(anim))
    doc=bottom_captions(doc)
    (project/'index.html').write_text(doc)
    (project/'hyperframes.json').write_text(json.dumps({'paths':{'assets':'assets','compositions':'compositions'}}))
    (project/'edit-plan.json').write_text(json.dumps({'timing':'Estimated cuts inside measured VieNeu cues; no forced word alignment','shots':shots},ensure_ascii=False,indent=2)+'\n')
    print(check_project(project))
