#!/usr/bin/env python3
"""An original, commissioned breakup story. Scene staging is authored, never a topic template.

Two independently scoped actors share a screen axis. Narration determines cut lengths;
portrait parts retain exact master PCM. No competitor assets or trend claims.
"""
import argparse,copy,json,math,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from compose import compose
from ensemble import draw_ensemble
from performance import validate
from episodes.notification_attention import rect,path,circle,text,group

INK='#283d48';PAPER='#fff4df';CORAL='#bd6b62';BLUE='#486777';AMBER='#d6a04b'
CAST={'hero_color':CORAL,'listener_color':BLUE,'characters':{
 'nhi':{'skin':'#e4af91','hair':'#493a3f','hair_style':'bob','gender':'woman','outfit':'cardigan','shirt':CORAL,'trousers':'#625664'},
 'an':{'skin':'#ca9877','hair':'#293d47','hair_style':'cropped','gender':'man','outfit':'collared-shirt','shirt':BLUE,'trousers':'#374d5d'},
 'friend':{'skin':'#b77e60','hair':'#3c302e','hair_style':'curls','shirt':'#858d57','trousers':'#5b6353'}}}
TITLES=[('Còn duyên?','Is it fate?'),('Ghế trống','The empty chair'),('Chiếc khăn','The scarf'),('Ngày mưa','The rainy day'),('Cánh cửa đóng','The closed door'),('Mình là ai?','Who am I now?'),('Sau chia tay','After a breakup'),('Không phải lời tiên tri','No prophecy'),('Cuộc sống trở lại','Life beyond the breakup'),('Một lời hỏi','An invitation'),('Chỉ một cuộc hẹn','One meeting'),('Sẵn sàng lắng nghe','Ready to listen'),('Cần cả hai','It takes two'),('Quay lại hay lặp lại?','Reunion or repeat?'),('Cùng ngồi xuống','Sitting down together'),('Nói điều đã giấu','Saying what was unsaid'),('Lần này khác gì?','What changes this time?'),('Điều từng chia cắt','What separated them'),('Lặp lại và căng thẳng','Cycling and distress'),('Liên hệ ≠ định mệnh','Association ≠ destiny'),('Dừng để nghe','A pause to listen'),('Qua nhiều cuộc gặp','Across several meetings'),('Trả lại chiếc khăn','Returning the scarf'),('Một cơ hội, hai lựa chọn','One chance, two choices'),('Cánh cửa cơ hội','An opportunity'),('Chọn cách ở bên nhau','Choosing how to stay')]
INTENTS=['Face the empty seat without filling it with a promise','Notice the chair where An used to sit','Touch the scarf but leave it in the bag','Make room under the dry edge of the shelter','Wait outside a door without forcing it open','Compare the former shared identity with the person she is now','Separate documented distress from a personal prediction','Let two paths remain separate rather than join them magically','Turn toward an old friend and engage again','Offer a question that leaves room for no','Read one acceptance without treating it as a promise','Carry the scarf while preparing to hear an unwanted answer','Hold space for the other person to decide','Notice the old pattern before restarting','Sit opposite each other with the scarf still between them','Admit the silence instead of calling it fate','Lower the cup before asking what would change','See withdrawal and pressure as a shared pattern','Name an association without inventing a causal claim','Refuse to turn group-level data into an individual verdict','Ask for a pause then return while the other waits','Compare several meetings rather than one tender afternoon','Return the scarf without pulling the other person closer','Offer another meeting while leaving an open exit','Make space rather than claim a guaranteed reunion','Choose to continue without a promised ending']


def actor(name,index,stance='seated',facing='right',mode='speak',prop=None):
    """Each action has an intention, distinct wrist arc and asynchronous reaction."""
    y=-235 if stance=='seated' else -330
    left=[-65,-160] if stance=='seated' else [-65,-260]
    idle=[82,-180] if stance=='seated' else [82,-258]
    reach=[132,y];eye=[340,-385 if stance=='seated' else -510]
    sad=index in (0,1,4,5,11,14);brow=7 if sad else 2
    if mode=='listen':
        keys=[{'at':0,'intent':'Attend without interrupting','right':idle,'left':left,'gaze':eye,'brow':2},
          {'at':.28,'intent':'Follow the speaker with the eyes','right':idle,'left':left,'gaze':[310,eye[1]-12],'head_tilt':-2,'brow':4},
          {'at':.7,'intent':'Acknowledge only after the other person finishes','right':[idle[0]+10,idle[1]-8],'left':left,'gaze':eye,'head_tilt':5,'mouth':1},
          {'at':1,'intent':'Leave room for an answer','right':idle,'left':left,'gaze':eye,'head_tilt':1,'mouth':2}]
    elif mode=='cup':
        keys=[{'at':0,'intent':'Stop drinking before answering','right':[115,-315],'left':left,'gaze':eye,'brow':4},
          {'at':.4,'intent':'Lower the cup toward its visible support','right':[175,-235],'left':left,'gaze':[175,-235],'brow':3},
          {'at':.72,'intent':'Ask a concrete question while keeping the cup still','right':[175,-235],'left':[-30,-215],'gaze':eye,'head_tilt':-4,'mouth':-2},
          {'at':1,'intent':'Wait rather than reach for her hand','right':[175,-235],'left':left,'gaze':eye,'mouth':1}]
    elif mode in ('self','pause','wait','offer'):
        chest=[0,-242 if stance=='seated' else -367]
        target=chest if mode in ('self','pause') else reach if mode=='offer' else idle
        keys=[{'at':0,'intent':INTENTS[index],'right':idle,'left':left,'gaze':[130,-220] if mode=='wait' else eye,'brow':brow,'mouth':-4},
          {'at':.25,'intent':'Pause before choosing the next words','right':idle,'left':left,'gaze':[70,-210],'head_tilt':5,'brow':6},
          {'at':.6,'intent':'Own the feeling without making a demand','right':target,'left':left,'gaze':eye,'head_tilt':-2,'mouth':1},
          {'at':.85,'intent':'Keep the response open','right':target,'left':left,'gaze':eye,'brow':3,'mouth':2},
          {'at':1,'intent':'Allow the other person time','right':idle,'left':left,'gaze':eye,'mouth':1}]
    elif mode=='withdraw':
        keys=[{'at':0,'intent':'Want to speak but hesitate','right':reach,'left':left,'gaze':eye,'brow':6},
          {'at':.3,'intent':'Pull the hand back from the closed threshold','right':idle,'left':left,'gaze':[90,-250],'head_tilt':6,'brow':9,'mouth':-5},
          {'at':.7,'intent':'Stay on this side of the closed door','right':[idle[0]-10,idle[1]+4],'left':left,'gaze':[30,-220],'lean':-3,'mouth':-6},
          {'at':1,'intent':'Let the silence remain unresolved','right':idle,'left':left,'gaze':[80,-280],'head_tilt':4,'mouth':-5}]
    else:
        lift=[105+(index%3)*12,y-12-(index%4)*8]
        keys=[{'at':0,'intent':INTENTS[index],'right':idle,'left':left,'gaze':[120,-210] if sad else eye,'brow':brow,'mouth':-4 if sad else 0},
          {'at':.22,'intent':'Find the person or object before responding','right':[100,y+25],'left':left,'gaze':eye,'head_tilt':-3+(index%3)},
          {'at':.55,'intent':INTENTS[index],'right':lift,'left':left,'gaze':eye,'lean':2+(index%3),'brow':2,'mouth':2 if index>10 else -1},
          {'at':.82,'intent':'Let the other person choose a response','right':[98,y+16],'left':left,'gaze':eye,'head_tilt':3,'mouth':1},
          {'at':1,'intent':'Settle without claiming a promised ending','right':idle,'left':left,'gaze':eye,'brow':2,'mouth':2 if index>=20 else -2}]
    spec={'version':1,'actor':name,'stance':stance,'facing':facing,'keys':keys,'blinks':[{'at':.37 if mode=='listen' else .78,'duration':.035}]}
    if mode in ('self','pause'):spec['arm_bend']={'right':-1}
    if mode=='pause':
        # Asking for time is a different visible action from owning an admission.
        # A brief raised hand settles onto the lap; thought happens in the gaze,
        # then she looks back instead of repeating the chest-touch gesture.
        spec.pop('arm_bend',None)
        keys[:]=[
          {'at':0,'intent':'Ask for a moment without ending the conversation','right':idle,'left':left,'gaze':eye,'mouth':-2},
          {'at':.22,'intent':'Briefly signal a pause','right':[130,-240],'left':left,'gaze':eye,'head_tilt':-2,'brow':5,'mouth':1},
          {'at':.45,'intent':'Lower the hand and look down to think','right':[90,-165],'left':left,'gaze':[95,-100],'head_tilt':9,'brow':4,'mouth':-3},
          {'at':.65,'intent':'Take the requested moment without another gesture','right':[90,-165],'left':left,'gaze':[95,-100],'head_tilt':9,'brow':4,'mouth':-3},
          {'at':.85,'intent':'Look back to resume while An still waits','right':[90,-165],'left':left,'gaze':eye,'head_tilt':1,'brow':2,'mouth':2},
          {'at':1,'intent':'Continue the conversation deliberately','right':idle,'left':left,'gaze':eye,'head_tilt':0,'mouth':1}]
        spec['blinks']=[{'at':.52,'duration':.035}]
    if mode=='listen':
        # Authored responses to THIS story, not the same nod copied over every line.
        reactions={
          3:([175,-505],-2,-2,4), 8:([320,-385],4,-1,5),
          13:([175,-235],-1,6,-3), 14:([175,-235],3,4,-2),
          15:([330,-385],5,5,-1), 16:([175,-235],-3,5,-2),
          20:([100,-235],-4,3,0), 21:([330,-385],2,1,3),
          23:([240,-510],-2,3,1),24:([170,-505],4,-2,5),
          25:([330,-510],1,-1,4)}
        gaze,tilt,brow,mouth=reactions[index]
        keys[0].update(gaze=gaze,brow=brow,mouth=mouth)
        keys[1].update(gaze=gaze,head_tilt=tilt,brow=brow,mouth=mouth)
        keys[2].update(gaze=eye,head_tilt=tilt/2,mouth=mouth+1)
        keys[3].update(gaze=eye,head_tilt=0,mouth=mouth)
        if index==20:
            keys[1]['right']=[75,-165];keys[2]['right']=[85,-175]
            keys[2]['intent']='Look back only after she returns to the conversation'
        if index in (14,15):keys[2]['right']=[75,-192]
        spec['blinks']=[{'at':{3:.32,8:.48,13:.62,14:.51,15:.78,16:.39,20:.44,21:.66,23:.53,24:.36,25:.81}[index],'duration':.035}]
    if mode=='wait' and index in (4,17):
        for key in keys:key.update(gaze=[195,-400],mouth=-5,brow=6)
        keys[2]['head_tilt']=4;keys[3]['gaze']=[100,-290]
    if mode=='wait' and index==25:
        for key in keys:key.update(gaze=eye,brow=-1,mouth=3)
        keys[2].update(head_tilt=1,lean=2);keys[3].update(head_tilt=0,mouth=4)
    if mode=='wait' and index in (11,14):
        keys[0]['gaze']=[175,-235];keys[1]['gaze']=[175,-235]
        keys[2].update(right=[115,-215],head_tilt=1,brow=4,mouth=-1)
        keys[3].update(right=[115,-215],head_tilt=0,brow=2,mouth=0)
    if mode=='self' and index==15:
        # Owning a mistake is difficult: delay eye contact; no stock upbeat smile.
        for key in keys:key.update(brow=6,mouth=-2)
        keys[0].update(gaze=[100,-180],head_tilt=7)
        keys[1].update(gaze=[100,-180],head_tilt=7)
        keys[2].update(gaze=eye,head_tilt=2,mouth=-1)
        keys[3].update(gaze=eye,head_tilt=1,mouth=0)
    if mode=='listen' and index==15:
        for key in keys:key.update(mouth=-2,brow=4)
        keys[2].update(head_tilt=1,mouth=-1)
        keys[2]['intent']='Let the admission register without an automatic approving smile'
    if index==25:
        for key in keys:key['mouth']=min(key.get('mouth',0),2)
    if mode=='cup':
        spec.update(prop={'kind':'cup','hand':'right'},supports=[{'id':'cafe-table','kind':'surface','point':[175,-235]}],contacts=[{'hand':'right','start':.4,'end':1,'target':[175,-235],'support':'cafe-table','reason':'The cup remains on the table while his fingers stay around it; no unsupported release'}])
    elif prop:spec['prop']={'kind':prop,'hand':'right'}
    return validate(spec)


def tween(target,a,b,start=0,end=1,reason='Reveal the changing object state'):
    return {'target':'.'+target,'from':a,'to':b,'start':start,'end':end,'reason':reason,'ease':'sine.inOut'}


def scarf(x,y,s=1,cl='scarf'):
    b=path('M-78 -20Q-25 -40 20 -23L91 3L63 53L9 23Q-31 6 -74 22Z',INK,3,AMBER)
    b+=path('M-54 -24L-58 16M-27 -29L-31 13M8 -25L-1 19M39 -14L24 30M68 -3L49 42','#f6d38e',7)
    b+=path('M63 53L58 65M72 40L71 56M80 28L82 41',AMBER,5)
    return group(group(b,transform=f'translate({x} {y}) scale({s})'),cl)


def backdrop(kind,W,H,p,index):
    floor=.79*H;b=rect(0,0,W,H,'#e8dfd6')
    if kind=='cafe':
        b+=rect(0,0,W,floor,'#d9cabb')+rect(W*.05,H*.12,W*.40,H*.43,'#adc2c4',8,INK)
        for j in range(4):
            b+=rect(W*(.06+j*.105),H*.12,W*.055,H*.08,'#b96c60')
        b+=path(f'M{W*.25} {H*.12}V{H*.55}M{W*.05} {H*.33}H{W*.45}',PAPER,7)
        b+=rect(W*.68,H*.17,W*.21,H*.26,'#b8a190',8)+rect(W*.70,H*.19,W*.17,H*.20,'#dbcda6',4)
        b+=path(f'M0 {floor}H{W}',INK,5)+rect(0,floor,W,H-floor,'#baa68e')
        b+=rect(0,H*.87,W,H*.13,'#8e786450')
        # A single shared tabletop; character rigs keep their original seat anchors.
        table=H*(.79 if p else .84)-223*(1.02 if p else .9)
        b+=group(path(f'M{W*.37} {table}H{W*.63}',INK,13)+path(f'M{W*.50} {table}V{floor}M{W*.43} {floor}H{W*.57}',INK,8),'cafe-table')
        px,py=W*.14,H*.55
        b+=rect(px-17,py-24,34,24,CORAL,4,INK)+path(f'M{px} {py-24}V{py-70}',INK,3)+circle(px-12,py-47,13,'#65765c')+circle(px+10,py-63,14,'#65765c')
    elif kind=='shelter':
        b=rect(0,0,W,H,'#8297a2')
        for j in range(6):b+=rect(W*j/5,H*.22-(j%2)*30,W*.17,H*.40,'#687d8c')
        b+=rect(0,H*.72,W,H*.28,'#536e7b')+path(f'M0 {H*.86}H{W}', '#d1c8a4',5)
        for j in range(10):b+=path(f'M{j*W/9} {H*.90}h{W*.08}', '#b5c4bc',4)
        rain=''.join(path(f'M{W*(.02+(j%3)*.035 if j%2 else .91+(j%3)*.03)} {H*.12+(j%7)*H*.08}l-10 65','#c3d3dc',2) for j in range(28))
        b+=group(rain,'rain')
        roof=H*(.20 if p else .035)
        b+=rect(W*.14,roof,W*.72,20,'#495463',6)+rect(W*.16,roof+20,14,H*.80-roof-20,'#485563')+rect(W*.82,roof+20,14,H*.80-roof-20,'#485563')
        b+=rect(W*.18,H*.78,W*.64,H*.05,'#b6a894')
    elif kind=='hallway':
        b=rect(0,0,W,H,'#b5aeb7')+rect(0,0,W*.43,H*.8,'#d6bca9')+rect(0,H*.8,W,H*.2,'#837d8a')
        b+=rect(W*.43,0,W*.14,H*.8,'#666674')
        b+=rect(W*.43,H*.12,W*.14,H*.68,'#4d525e',4,INK)+rect(W*.448,H*.14,W*.105,H*.64,'#886f70',2)
        b+=circle(W*.53,H*.48,7,AMBER)+path(f'M{W*.44} {H*.13}V{H*.79}',PAPER,3)
        b+=path(f'M{W*.03} {H*.8}H{W*.42}M{W*.58} {H*.8}H{W*.97}',PAPER,4)
        # An illustrated cutaway: her room and his corridor have distinct floors
        # and furnishings, divided by the closed threshold, not one shared hall.
        b+=rect(0,H*.8,W*.43,H*.2,'#b99980')
        b+=rect(W*.04,H*.61,W*.10,H*.19,'#9f7d66',5)
        b+=path(f'M{W*.09} {H*.61}V{H*.44}',INK,4)
        b+=path(f'M{W*.04} {H*.45}L{W*.065} {H*.34}H{W*.115}L{W*.14} {H*.45}Z',INK,2,'#ecd8ae')
        b+=rect(W*.88,H*.22,W*.06,H*.12,'#cfced1',6,INK)
    elif kind=='park':
        b=rect(0,0,W,H,'#c8d7cc')+rect(0,H*.65,W,H*.35,'#9da989')
        for x in (.08,.9):
            b+=rect(W*x,H*.25,23,H*.52,'#7c725c')+circle(W*x,H*.27,W*.12,'#798d75')
        b+=path(f'M0 {H*.90}Q{W*.4} {H*.67} {W} {H*.88}', '#d1c5aa',80)
    elif kind=='flat':
        mirror_y,mirror_h=(.23,.45) if p else (.06,.65)
        b+=rect(0,H*.8,W,H*.2,'#b39e91')+rect(W*.65,H*mirror_y,W*.20,H*mirror_h,'#a8b6b9',30,INK)
        b+=path(f'M{W*.69} {H*(mirror_y+.04)}L{W*.81} {H*(mirror_y+mirror_h-.06)}', '#d9e3dd',9)
        b+=rect(W*.06,H*.29,W*.27,H*.31,'#c2a590',6)+path(f'M{W*.08} {H*.32}H{W*.30}',PAPER,3)
    else:
        b=rect(0,0,W,H,'#e7e0d2')+circle(W*.85,H*.2,W*.28,'#d2cebd')+rect(0,H*.84,W,H*.16,'#b8b8a5')
    return b


def artwork(index,variant,fmt,lang):
    p=fmt=='tiktok';W,H=(675,1200) if p else (1200,675);w,h=int(W*1.6),int(H*1.6)
    kinds={0:'cafe',1:'cafe',2:'flat',3:'shelter',4:'hallway',5:'flat',6:'evidence',7:'evidence',8:'park',9:'flat',10:'evidence',11:'cafe',12:'evidence',13:'cafe',14:'cafe',15:'cafe',16:'cafe',17:'hallway',18:'evidence',19:'evidence',20:'cafe',21:'cafe',22:'cafe',23:'park',24:'shelter',25:'park'}
    kind='hallway' if index==15 and variant else kinds[index];b=backdrop(kind,W,H,p,index);actors=[];motions=[]
    title=TITLES[index][0 if lang=='vi' else 1]
    # No repeated chapter heading over actors' heads; the picture carries the scene.
    object_indices=(2,6,7,9,10,12,18,19,22)
    # Secondary cuts reveal an object or evidence rather than rename the same portrait.
    object_view=index in object_indices or (variant and index in (0,1,3,4,11,13,14,15,16,17,21))
    if index==5:object_view=False
    if index==21 and not object_view:
        # Visible time passage: three calendar pages over the same recurring cafe.
        x,y=W*.46,H*(.25 if p else .10);cw,ch=W*.14,H*(.16 if p else .20)
        for week in (1,2,3):
            page=rect(x,y,cw,ch,PAPER,7,INK)+rect(x,y,cw,22,CORAL,4)
            page+=text(x+cw/2,y+ch*.40,'TUẦN' if lang=='vi' else 'WEEK',19,INK,'middle')
            page+=text(x+cw/2,y+ch*.82,str(week),int(ch*.40),INK,'middle')
            b+=group(page,'calendar-'+str(week))
        motions.append(tween('calendar-1',{'opacity':1},{'opacity':0},.30,.34,reason='Remove the previous week before showing the new calendar page'))
        motions.append(tween('calendar-2',{'opacity':0},{'opacity':1},.34,.38,reason='Another week and another meeting'))
        motions.append(tween('calendar-2',{'opacity':1},{'opacity':0},.64,.68,reason='Finish week two before week three; only one page is readable at once'))
        motions.append(tween('calendar-3',{'opacity':0},{'opacity':1},.68,.72,reason='A third meeting makes the passage of weeks visible'))
    if object_view:
        y=H*.48;cx=W*.5
        if index in (0,1):
            # The sentence is about an absent person, not two magically moving cups.
            yy=H*.79;x=W*.60
            b+=path(f'M{x-65} {yy-155}H{x+65}M{x-57} {yy-155}V{yy}M{x+57} {yy-155}V{yy}M{x+60} {yy-155}V{yy-325}H{x-60}', '#718387',16)
            b+=rect(W*.10,yy-170,W*.27,22,'#9f7d66',9)
        elif index in (2,11,13,14,22):
            b+=rect(W*.12,y-100,W*.76,240,'#9f7d66',18,INK)
            if index in (2,11):b+=path(f'M{cx-155} {y+70}V{y-85}Q{cx-115} {y-145} {cx+5} {y-70}L{cx+95} {y+90}Z',INK,5,'#6e6574')
            b+=scarf(cx,y,1.4,'kept-scarf')
            # Wrist follows the scarf; the two share exactly the same displacement.
            hand=path(f'M{cx-210} {y+105}L{cx-96} {y+5}', CORAL,33)+circle(cx-91,y,15,'#e4af91')
            if index==2 or (index==22 and not variant):b+=group(hand,'scarf-hand')
            if index==22 and variant:
                # The return has already happened. Show An receiving the scarf,
                # not Nhi replaying the same forward movement after a cut.
                b+=group(path(f'M{cx+225} {y+100}L{cx+112} {y+5}',BLUE,33)+circle(cx+108,y,15,'#ca9877'),'receiving-hand')
                motions.append(tween('kept-scarf',{'x':W*.12},{'x':W*.12},reason='The returned scarf stays on An’s side of the table'))
            for target in ('kept-scarf','scarf-hand'):
                if index==2:
                    # Lift from the bag, hesitate, then actually put it back.
                    motions.extend([tween(target,{'y':0},{'y':-65},0,.42,reason='Start taking the washed scarf out of the bag'),tween(target,{'y':-65},{'y':0},.65,1,reason='Hesitate and return the scarf to the bag; the hand remains attached')])
                elif index==22 and not variant:
                    motions.append(tween(target,{'x':-W*.07},{'x':W*.12},reason='Hand and scarf cross together toward An, completing the earlier withheld return'))
        elif index in (6,18,19):
            b+=rect(W*.10,y-160,W*.80,340,PAPER,18,INK)
            lines=([('Sau chia tay','After a breakup'),('Bản thân thay đổi','Self-concept changes'),('Đau buồn được ghi nhận','Distress was documented')] if index==6 else [('Chia tay ↔ tái hợp','Breakup ↔ reunion'),('Đi cùng căng thẳng','Associated with distress'),('Không phải quan hệ nhân quả','Causation not established')])
            if variant and index==6:lines=[('Bản thân thay đổi','Self-concept changes'),('Có thể đi cùng đau buồn','Can accompany distress'),('Không dự đoán tái hợp','Does not predict reunion')]
            if variant and index==18:lines=[('Chia tay rồi tái hợp','Repeated on/off cycles'),('Có mối liên hệ','An observed association'),('Chưa chứng minh nguyên nhân','Causation not established')]
            if index==19:lines=[('Dữ liệu nhóm','Group-level evidence'),('≠','≠'),('Kết cục riêng của bạn','Your individual outcome')]
            for j,pair in enumerate(lines):b+=text(W*.44 if p else cx,y-75+j*83,pair[0 if lang=='vi' else 1],22 if p else 31,INK,'middle')
            b+=text(cx,y+142,'Slotter et al., 2010' if index==6 else 'Monk et al., 2018',19,BLUE,'middle')
            b+=group(path(f'M{W*.18} {y+25}H{W*.82}',CORAL,5),'evidence-line')
            motions.append(tween('evidence-line',{'scaleX':.1},{'scaleX':1},reason='Underline the distinction being narrated, without a fabricated quantitative chart'))
        elif index in (9,10):
            b+=rect(W*.10,y-205,W*.78,440,INK,27)+rect(W*.125,y-185,W*.73,396,PAPER,20)
            b+=rect(W*.35,y-199,W*.28,10,'#94a3a6',5)
            lines=([('Em muốn nói chuyện.','I would like to talk.'),('Anh có muốn gặp không?','Would you like to meet?')] if index==9 else [('Ừ, mình gặp nhau.','Yes, we can meet.'),('An','An')])
            for j,pair in enumerate(lines):b+=text(W*.44 if p else cx,y-40+j*80,pair[0 if lang=='vi' else 1],23 if p else 34,INK,'middle')
            b+=group(circle(W*.78,y+115,30,BLUE)+path(f'M{W*.78-12} {y+113}l10 10 17 -22',PAPER,5),'invitation')
            motions.append(tween('invitation',{'opacity':0,'scale':.65},{'opacity':1,'scale':1},.25,.75,reason='An answer appears only after an invitation that leaves room to decline'))
        elif index==7:
            # A kept memory and an unanswered future are different things. This is
            # a drawn photograph, not a quantitative or scientific diagram.
            b+=rect(W*.12,H*.31,W*.38,H*.31,PAPER,8,INK)
            for x,col,hair in ((W*.24,CORAL,'#493a3f'),(W*.39,BLUE,'#293d47')):
                b+=rect(x-23,H*.48,46,H*.10,col,9)+circle(x,H*.43,24,'#e4af91')+path(f'M{x-24} {H*.43}q0 -43 48 -8',hair,13)
            b+=text(W*.31,H*(.60 if p else .68),'Kỷ niệm' if lang=='vi' else 'A memory',25,INK,'middle')
            b+=rect(W*(.55 if p else .60),H*.31,W*(.23 if p else .26),H*.31,'#d9d8cc',8,INK)+text(W*(.66 if p else .73),H*.52,'?',70 if p else 95,BLUE,'middle')
            b+=text(W*(.62 if p and lang=='vi' else .66 if p else .73),H*(.60 if p else .68),'Ngày mai' if lang=='vi' else 'Tomorrow',23 if p and lang=='vi' else 25,INK,'middle')
        elif index==12:
            # Two people have separate decisions. An invitation is not a joint yes.
            choices=((W*.50,BLUE,'An','?'),) if variant else ((W*.29,CORAL,'Nhi','✓'),(W*(.65 if p else .70),BLUE,'An','?'))
            for x,col,name,symbol in choices:
                b+=rect(x-W*.14,H*.30,W*.28,H*.34,INK,20)+rect(x-W*.12,H*.32,W*.24,H*.29,PAPER,14)
                b+=text(x,H*.40,name,30,col,'middle')+text(x,H*.55,symbol,65,col,'middle')
            label=('Câu trả lời của An' if lang=='vi' else 'An’s answer remains his') if variant else ('Không thể chọn thay' if lang=='vi' else 'Neither can choose for both')
            b+=text(W*.46 if p else cx,H*(.24 if p else .71),label,23 if p else 25,INK,'middle')
        else:
            # An episode-specific reverse detail: rain outside, a door latch, or two cups.
            if index in (3,24):
                b+=path(f'M{W*.18} {H*.57}H{W*.82}',PAPER,14)
                b+=group(path(f'M{W*.17} {H*.60}Q{W*.5} {H*.67} {W*.83} {H*.60}', '#a9c7d0',9),'rain-reflection')
                motions.append(tween('rain-reflection',{'opacity':.25},{'opacity':.9},reason='Contrast the rain with the space the pair choose to share'))
            elif index in (4,15,17):
                b+=group(rect(W*.45,H*.38,W*.10,H*.18,'#9a8781',8)+circle(W*.53,H*.48,15,AMBER),'door-detail')
                motions.append(tween('door-detail',{'scale':1},{'scale':1.035},reason='Emphasize the closed threshold that the dialogue has not crossed'))
            elif index==5:
                b+=rect(W*.24,H*.3,W*.52,H*.35,PAPER,16,INK)+text(cx,H*.48,'Nhi',70,CORAL,'middle')
                b+=group(path(f'M{W*.32} {H*.56}H{W*.68}',CORAL,7),'identity-line');motions.append(tween('identity-line',{'scaleX':.2},{'scaleX':1},reason='Locate her own name rather than the former couple identity'))
            elif index==16:
                yy=H*.56;x=W*.58
                b+=rect(W*.12,yy,W*.76,H*.08,'#9f7d66',18)
                b+=rect(x-27,yy-62,54,60,PAPER,8,INK)+path(f'M{x+27} {yy-51}q35 0 30 27q-2 15 -30 12',INK,5)
                b+=group(path(f'M{x+150} {yy+85}L{x+42} {yy-12}', BLUE,29)+circle(x+35,yy-17,14,'#ca9877'),'cup-release-hand')
                motions.append(tween('cup-release-hand',{'x':0,'y':0},{'x':W*.12,'y':H*.03},.1,.8,reason='Leave the already placed cup on the visible table and give the question room'))
            else:
                b+=rect(W*.12,H*.55,W*.76,H*.08,'#9f7d66',18)
                for j,x in enumerate((W*.37,W*.63)):
                    body=rect(x-27,H*.49,54,66,PAPER,9,INK)+path(f'M{x+27} {H*.50}q35 0 30 30q-2 15 -30 12',INK,5)
                    b+=group(body,'cup-detail-'+str(j))
                # Cups remain supported. A small shadow changes across later visits;
                # no prop levitation is used as a substitute for acting.
                b+=group(rect(W*.16,H*.55,W*.68,7,'#6c5a4938'),'table-shadow')
                if index==21:motions.append(tween('table-shadow',{'scaleX':.35},{'scaleX':1},reason='A changed window shadow accompanies the explicitly narrated passage of weeks'))
    else:
        stance='standing' if kind in ('shelter','hallway','park','flat') and index!=8 else 'seated'
        two=index in (3,4,8,13,14,15,16,17,20,21,23,24,25)
        floor=.79 if p else .84;scale=1.02 if p else .9
        names=['nhi',('friend' if index==8 else 'an')] if two else ['nhi']
        for j,name in enumerate(names):
            facing='right' if j==0 else 'left'
            mode='wait' if j==1 and index in (4,17) else 'listen' if (j==1 and index!=16) or (j==0 and index==16) else 'cup' if index==16 else 'withdraw' if index in (4,17) else 'self' if index in (5,15) else 'pause' if index==20 else 'wait' if index in (0,1,11,14,25) else 'offer' if index in (3,8,23,24,25) else 'speak'
            spec=actor(name,index,stance,facing,mode)
            if index==8 and variant:
                # Her friend's presence has registered: stop explaining with a hand
                # and meet their eyes. The reverse cut must not restart the gesture.
                for key in spec['keys']:
                    key.update(right=[82,-180],gaze=[320,-385],mouth=1,brow=2)
                spec['keys'][0].update(gaze=[90,-160],mouth=-2,brow=4)
            if index==5 and variant:
                for key in spec['keys']:key.update(right=[82,-258],gaze=[340,-510],mouth=-3,brow=5)
                spec['keys'][0].update(gaze=[95,-260],head_tilt=6)
            if index in (23,24,25) and variant:
                for key in spec['keys']:key.update(right=[82,-258],left=[-65,-260],mouth=1,brow=2)
                spec['keys'][0].update(gaze=[100,-300],mouth=-1)
            actors.append({'id':name,'performance':spec,'x':((.19 if j==0 else .81) if p and stance=='seated' else (.24 if j==0 else .76)) if two else .37,'floor':floor,'scale':scale})
        # A close reaction earns a different framing, rather than a camera zoom on idle.
        if index==0:actors[0].update(x=.38,scale=1.23 if p else 1.12)
        if index in (3,24):
            actors[0]['x']=.32;actors[1]['x']=.68
        if index==1:
            x=W*.72;yy=H*floor
            b+=path(f'M{x-45} {yy-145}H{x+45}M{x-40} {yy-145}V{yy}M{x+40} {yy-145}V{yy}M{x-44} {yy-145}V{yy-280}', '#718387',12)
        if kind=='hallway':
            # Keep people on opposite sides of the visibly closed door.
            actors[0]['x']=.25;actors[1]['x']=.75
        if index==5:
            # An actual reflected person replaces the unrelated name card/letter.
            # The second independently scoped rig uses the same authored pose keys.
            reflection=copy.deepcopy(actors[0]);reflection.update(id='nhi-reflection',x=.75)
            reflection['performance']['facing']='left'
            actors.append(reflection)
            # Same scale/head height as the person; clip the body to the mirror.
            # The previous miniature reflection read as a second small character.
            b+=draw_ensemble(actors[:-1],CAST,W,H)
            mirror_y,mirror_h=(.23,.45) if p else (.06,.65)
            b+=f'<defs><clipPath id="mirror-window"><rect x="{W*.65}" y="{H*mirror_y}" width="{W*.20}" height="{H*mirror_h}" rx="30"/></clipPath></defs>'
            b+='<g clip-path="url(#mirror-window)">'+draw_ensemble([reflection],CAST,W,H)+'</g>'
        else:b+=draw_ensemble(actors,CAST,W,H)
        if index==11:
            # Keep the scarf visibly inside her bag until the meeting, not floating
            # over the chest where the old table anchor did not actually exist.
            bx=W*.58;by=H*.72
            b+=path(f'M{bx-58} {by}v95h115v-95q-57-70-115 0Z',INK,4,'#6e6574')+scarf(bx,by+25,.44)
        if index in (13,14,15,16,20,21):
            table=H*floor-223*scale
            b+=scarf(W*(.40 if p else .5),table-20,.45,'table-scarf')
    if kind=='shelter':motions.append(tween('rain',{'y':-22},{'y':32},reason='Visible falling rain establishes the shelter and its dry boundary'))
    focus=None
    if actors and index in (8,15,16,20,23,24,25) and (index in (15,16,20) or variant):
        focus='friend' if index==8 else 'an' if index==16 or variant else 'nhi'
        chosen=next(a for a in actors if a['id']==focus)
        zoom=1.55 if p else 2.05
        face_height=510 if chosen['performance']['stance']=='standing' else 384
        fx=chosen['x']*W;fy=chosen['floor']*H-face_height*chosen['scale']
        target_x=W*(.42 if focus=='nhi' else .58);target_y=H*(.40 if p else .35)
        # Extend the same wall/floor beyond the establishing view before reframing.
        # Cropping into a camera must not expose transparent vertical side bands.
        wall,floor_color={'park':('#c8d7cc','#9da989'),'shelter':('#8297a2','#536e7b')}.get(kind,('#d9cabb','#baa68e'))
        b=rect(-W,-H,3*W,3*H,wall)+rect(-W,H*.79,3*W,2*H,floor_color)+b
        b=group(b,transform=f'translate({target_x-fx*zoom} {target_y-fy*zoom}) scale({zoom})')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g transform="scale(1.6)">{b}</g></svg>'
    return svg,actors,motions,kind,object_view


def make_plan(project,indices,gsap):
    summary=json.loads((project/'summary.json').read_text());timing=json.loads((project/'timeline.json').read_text());fmt=summary['video_format'];lang=summary['language'];shots=[];resources=project/'resources';resources.mkdir(exist_ok=True)
    for local,index in enumerate(indices):
        cue=timing['cues'][local];end=timing['cues'][local+1]['startMs'] if local+1<len(indices) else timing['durationMs'];duration=end-cue['startMs']
        # The first question remains a visual hook <=3s, even if the voice needs longer.
        count=max(1,math.ceil(duration/7000));count=max(count,2 if (local==0 and duration>3000) or index in (15,20) else 1)
        # Read/consider one meaningful image without cutting to an identical copy
        # or restarting an action. The measured hold stays within the 11s gate.
        held_detail=index in (2,5,7,9,10,12,19,22) and duration<=11000
        if held_detail:count=1
        beat=[]
        for variant in range(count):
            svg,actors,motions,kind,is_object=artwork(index,variant,fmt,lang)
            sid=f'breakup-{index:02d}-{variant}';rel=f'resources/{sid}.svg';(project/rel).write_text(svg)
            phases=[{'stage':stage,'at':at,'pose':pose,'emotion':emotion,'gaze':'right','description':desc,'svg_asset':rel} for stage,at,pose,emotion,desc in [('anticipation',0,'rest','sad',INTENTS[index]),('contact',.3,'point','worried','Find the other person or the meaningful object before responding'),('reaction',.68,'open','resolved','Let the consequence register rather than repeat the first pose')]]
            shot={'id':sid,'role':'hook' if local==0 and variant==0 else 'ending' if local==len(indices)-1 and variant==count-1 else 'b-roll' if is_object else 'action',
              'subject':TITLES[index][1]+(' — physical detail' if variant else ''),'action':INTENTS[index]+(' through the tangible detail' if variant else ''),'motivation':INTENTS[index],
              'set':kind,'light':'night' if kind=='hallway' else 'warm','emotion':'sad' if index<8 else 'resolved','pose':'point','framing':'insert' if is_object else 'close-up' if index in (15,16,20) else 'medium',
              'weight':1,'palette':'cool' if kind in ('shelter','hallway') else 'warm','svg_asset':rel,'provenance':'Original project-authored breakup story SVG, original cast, independently authored actor motion. No competitor footage.',
              'transition':'dissolve' if index in (3,4,21) and variant==0 and local>0 else 'cut','transition_reason':'Enter or leave a remembered time' if index in (3,4) else 'Reveal a new choice, response or physical consequence',
              'lighting':{'source':'moon' if kind=='shelter' else 'lamp' if kind=='hallway' else 'window','side':'left','color':'#b4ceda' if kind in ('shelter','hallway') else '#ffe4b0','intensity':.12,'reason':'The visible window or rain-facing opening establishes a stable left key; cool memories contrast with the present cafe'},
              'camera':{'view':'profile' if actors else 'front','axis':'left','reason':'Nhi remains screen-left and An screen-right; object cuts reveal the decision instead of crossing the conversation axis','move':{'x':0,'push':1.025,'reason':'A restrained push directs attention toward the newly disclosed choice while the authored action unfolds'}},
              'acting':{'intent':INTENTS[index],'eyeline':'Toward the counterpart, then the scarf or cup; listener tracks the speaker','continuity':'Same scarf, hair and clothing; closed door remains closed, no forced reunion; seats and feet remain anchored','object_action':INTENTS[index],'phases':phases},
              'motion':motions,'new_information':INTENTS[index]+(' — show the listener allowing space' if variant and index in (15,20) else ''), 'visual_family':('physical-detail' if is_object else 'two-person-interaction' if len(actors)>1 else 'solitary-reaction')}
            if actors:shot['ensemble']=actors
            if held_detail and duration>7000:
                shot['hold_reason']='Let the narrated distinction or continuous physical action register without an identical reset cut; restrained camera movement preserves attention'
            if shot['transition']!='cut':shot['transition_ms']=350
            beat.append(shot)
        if local==0 and duration>3000:
            # Split the question at 2.4s, preserving all narration after the cut.
            beat[0]['weight']=2400;beat[1]['weight']=duration-2400
        shots.append(beat)
    claim_defs=[{'id':'self-concept','text':'Breakup studies documented changes and reduced clarity in self-concept associated with distress, not an individual reunion prediction.','source':summary['sources'][0]},
      {'id':'cycling','text':'Relationship cycling was associated with psychological distress; the observational association does not establish that every reunion fails.','source':summary['sources'][1]}]
    claims=[c for c,at in zip(claim_defs,(6,18)) if at in indices]
    sets={kind:{'kind':'custom','identity':kind+' original breakup-story setting','continuity':'Nhi coral bob, An blue crop, amber striped scarf; stable left/right relationship axis', 'layers':['Background architecture, weather or evidence field','Middle action and independently posed characters or physical detail','Foreground table, scarf, threshold or route markers']} for kind in ('cafe','flat','shelter','hallway','park','evidence')}
    direction={'version':1,'claims':claims,'sets':sets,'palettes':{'warm':{'wall':'#d9cabb','floor':'#baa68e','sky':'#adc2c4','trim':CORAL,'meaning':'Present-day conversation is warm but does not promise romance'},'cool':{'wall':'#b5aeb7','floor':'#837d8a','sky':'#8297a2','trim':BLUE,'meaning':'Memory, distance and the closed threshold are cooler than the chosen present'}},
      'script':{'opening_question':summary['beats'][0]['narration'],'contradiction':'Missing someone and a coincidence do not decide whether two people should reunite','mechanism':'Self-concept after separation and the difference between cycling and a deliberate mutual choice','payoff':summary['retention']['resolution'],'limits':'Original fiction informed by publisher abstracts; no diagnosis, personal prediction, causal claim or promise of reunion',
      'beats':[{'purpose':INTENTS[index],'visual_evidence':TITLES[index][1],'cause_from':[] if local==0 else [local-1],'claim_ids':['self-concept'] if index==6 else ['cycling'] if index==18 else []} for local,index in enumerate(indices)]}}
    plan={'style_id':summary['visual_style'],'content_id':summary['content_id'],'language':lang,'cast':CAST,'captions':{'phrase_layout':True},'direction':direction,'editions':{fmt:shots}}
    (project/'input-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));compose(project/'summary.json',project,project/'input-plan.json',gsap)
    print('COMPOSED',project,timing['durationMs'],sum(map(len,shots)),'shots',flush=True)


def build(root,gsap):
    from assemble_editions import assemble
    from retention import finish_narration
    from batch import check_excerpt
    scripts=ROOT/'scripts/trending/examples/after-breakup'
    for lang in ('vi','en'):
        master=root/lang/'youtube/project';make_plan(master,list(range(26)),gsap)
        for part,(a,b) in enumerate(((0,13),(13,26)),1):
            short=root/lang/f'shorts/part-{part:02d}/project';summary=json.loads((scripts/f'short-{part}-{lang}.json').read_text())
            assemble([(master,i) for i in range(a,b)],summary,short)
            timing=finish_narration(short,json.loads((short/'timeline.json').read_text()),summary['retention']['tail_ms']);(short/'timeline.json').write_text(json.dumps(timing,ensure_ascii=False,indent=2))
            shutil.copyfile(master/'voice.json',short/'voice.json');check_excerpt(master,short,{'start_beat':a,'end_beat':b})
            make_plan(short,list(range(a,b)),gsap)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT/'outputs/after-breakup');p.add_argument('--gsap',type=Path,help='Optional local GSAP; otherwise use the composer asset/download behavior');a=p.parse_args();build(a.root.resolve(),a.gsap)
