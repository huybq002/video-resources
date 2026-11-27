"""Original interpretive Little Prince sets; no copied book illustrations or cover art."""
from html import escape

SETS={f'prince_{name}' for name in 'plane drawing box planet baobab sunset rose globe departure king vain drinker business lamp geographer earth snake echo garden fox tame wheat unique train seller thirst walk well wall farewell night empty muzzle stars reflection home'.split()}


def group(body,x=0,y=0,s=1,cls=''):
    return f'<g class="{cls}" transform="translate({x} {y}) scale({s})">{body}</g>'


def actor(x=340,y=990,s=1,role='prince',pose='listen',mood='calm'):
    skin='#efc99e';coat={'prince':'#527aa2','king':'#8c6e98','vain':'#95728b','drinker':'#788b7e','business':'#587887','lamp':'#6c8390','geographer':'#a38b68'}.get(role,'#a67c58');hair='#dcb357' if role=='prince' else '#59493d'
    body='<ellipse cy="2" rx="66" ry="13" fill="#102b44" opacity=".2"/>'
    body+=f'<g class="legs" stroke="{skin}" stroke-width="21" fill="none" stroke-linecap="round"><path d="M-28 -95L-32 -10"/><path d="M28 -95L35 -10"/></g><path d="M-46 -145H46V-80H5V-103H-5V-80H-46Z" fill="#3b5265"/><path d="M-45 -8H-18M23 -8H49" stroke="#514b4b" stroke-width="16" stroke-linecap="round"/>'
    body+=f'<path d="M-48 -270Q0 -292 48 -270L60 -135H-60Z" fill="{coat}" stroke="#344e63" stroke-width="3"/><path d="M0 -255V-142" stroke="#b7c5bc" stroke-width="4"/>'
    if role=='prince':
        body+='<g class="scarf"><path d="M-49 -266Q0 -245 49 -266L43 -240Q0 -220 -42 -242Z" fill="#e0a05c"/><path d="M-40 -248Q-85 -225 -124 -265L-137 -247Q-93 -191 -39 -222Z" fill="#e9ba6d"/></g>'
    for side,sign in [('left',-1),('right',1)]:
        reach=side=='right' and pose in ('offer','draw','point','water')
        handx=sign*(112 if reach else 63);handy=-217 if reach else -157
        body+=f'<g class="{side}-arm"><path d="M{sign*43} -254Q{sign*76} -205 {handx} {handy}" stroke="{coat}" stroke-width="27" fill="none" stroke-linecap="round"/><circle cx="{handx}" cy="{handy}" r="15" fill="{skin}"/>'
        if reach and pose=='draw':body+='<path d="M110 -220L133 -267" stroke="#6c5544" stroke-width="7"/>'
        if reach and pose=='water':body+='<path d="M110 -222H160V-184H110Z" fill="#91b7ba" stroke="#416b7a" stroke-width="3"/><path d="M160 -217L187 -207L180 -200L159 -204" fill="#91b7ba"/>'
        body+='</g>'
    mouth='M-11 -298Q5 -314 23 -298' if mood=='sad' else 'M-11 -306Q7 -290 23 -306'
    body+=f'<g class="head"><path d="M-18 -300V-270H18V-300" fill="{skin}"/><ellipse cy="-341" rx="57" ry="67" fill="{skin}" stroke="#5c6570" stroke-width="3"/><path d="M-56 -338Q-80 -400 -12 -414L30 -405L62 -369L50 -330L31 -371L0 -359L-20 -387L-48 -353Z" fill="{hair}"/><g class="eye" fill="#344451"><circle cx="-19" cy="-342" r="5"/><circle cx="22" cy="-342" r="5"/></g><path d="M-30 -361L-12 -364M13 -364L32 -359" stroke="#705e50" stroke-width="4" fill="none"/><path class="mouth" d="{mouth}" stroke="#a57163" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
    if role=='pilot':body+='<path d="M-60 -375Q-40 -435 25 -409L57 -377L31 -368L-15 -383Z" fill="#665c50"/><path d="M-30 -382H0V-363H-30ZM8 -382H38V-363H8Z" fill="#a7c1be" stroke="#4d595a" stroke-width="5"/>'
    return group(body,x,y,s,'hero' if role=='prince' else 'companion')


def rose(x=760,y=990,s=1,glass=False):
    body='<g class="flower"><path d="M0 0V-170M0 -70Q-65 -130 -70 -95Q-50 -48 0 -63M0 -110Q75 -161 65 -114Q45 -84 0 -94" fill="#6d9278" stroke="#567964" stroke-width="8"/><path d="M-3 -147Q-72 -153 -48 -190Q-47 -221 -15 -205Q2 -239 30 -208Q78 -219 57 -180Q45 -139 -3 -147" fill="#c87883" stroke="#98576a" stroke-width="4"/><path d="M-26 -186Q5 -213 25 -182Q1 -163 -26 -186" fill="#e7a1a0"/></g>'
    if glass:body+='<path class="glass" d="M-105 15V-145Q-105 -290 0 -290Q105 -290 105 -145V15Z" fill="#b2dadd" fill-opacity=".12" stroke="#c4e3dd" stroke-width="5"/><path d="M-77 -154Q-77 -250 -15 -256" fill="none" stroke="#edf4d9" stroke-width="7" opacity=".65"/>'
    return group(body,x,y,s,'rose')


def fox(x=800,y=990,s=1):
    body='<ellipse cy="4" rx="110" ry="12" fill="#253c42" opacity=".2"/><g class="tail"><path d="M30 -60Q145 -210 210 -96Q158 -8 30 -27Z" fill="#bf7446"/><path d="M160 -145Q215 -142 210 -96L164 -51L145 -76Z" fill="#efe3bd"/></g><path d="M-65 -65Q0 -135 61 -63L50 -1H-45Z" fill="#c67a45"/><path d="M-65 -95L-94 -190L-37 -160L10 -170L60 -197L52 -109L-3 -71Z" fill="#d18b52"/><path d="M-64 -102L-4 -72L44 -114L12 -77L-4 -51L-26 -77Z" fill="#f0d8ac"/><g class="eye" fill="#293b43"><circle cx="-42" cy="-125" r="5"/><circle cx="24" cy="-130" r="5"/></g><path d="M-15 -80L3 -81L-3 -70Z" fill="#293b43"/>'
    return group(body,x,y,s,'fox')


def plane():
    return '<g class="plane"><ellipse cx="650" cy="950" rx="350" ry="35" fill="#765d54" opacity=".16"/><path d="M230 805L800 800L920 847L800 885H340Z" fill="#b5bdba" stroke="#526573" stroke-width="6"/><path d="M430 840L620 660H710L625 847Z" fill="#8d9fa6"/><path d="M410 845L700 982H795L620 843Z" fill="#d1c4a6" stroke="#657980" stroke-width="4"/><path d="M255 810L240 714H320L385 813Z" fill="#7b929c"/><path d="M870 770V910" stroke="#526573" stroke-width="12"/><circle cx="430" cy="930" r="32" fill="#47515a"/><path d="M455 873L430 900" stroke="#596574" stroke-width="9"/><path d="M650 815V777Q690 745 730 783V815" fill="#436579" stroke="#526573" stroke-width="5"/></g>'


def scene(plan,prefix):
    kind=plan['set'].removeprefix('prince_')
    if plan['set'] not in SETS:raise ValueError(plan['set'])
    cosmos=kind in ('planet','baobab','sunset','rose','globe','departure','king','vain','drinker','business','lamp','geographer','reflection','home')
    night=cosmos or kind in ('walk','wall','farewell','night','empty','muzzle','stars')
    body=f'<defs><linearGradient id="{prefix}-sky" x2="0" y2="1"><stop stop-color="{"#172b50" if night else "#9ec4cd"}"/><stop offset="1" stop-color="{"#6b718c" if night else "#f1d5ad"}"/></linearGradient></defs><rect width="1080" height="1080" fill="url(#{prefix}-sky)"/>'
    if night:
        body+=''.join(f'<circle class="star" cx="{45+(j*137)%990}" cy="{30+(j*79)%640}" r="{1.5+j%3}" fill="#eee2b7"/>' for j in range(36))
    else:body+='<circle cx="880" cy="160" r="62" fill="#f5e3b2"/>'
    if cosmos:
        body+='<ellipse cx="540" cy="1100" rx="690" ry="420" fill="#a79b9c"/><path d="M0 893Q450 560 1080 885" fill="none" stroke="#ddc6ae" stroke-width="15"/><path d="M50 1030Q380 780 980 1010" fill="none" stroke="#847f8d" stroke-width="5"/>'
        body+='<ellipse cx="170" cy="980" rx="80" ry="25" fill="#87828c"/><ellipse cx="860" cy="990" rx="110" ry="32" fill="#8e8990"/>'
    elif kind in ('garden','fox','tame','wheat','unique'):
        body+='<path d="M0 610Q300 450 650 610T1080 600V1080H0Z" fill="#7d9b86"/><path d="M0 780Q500 620 1080 760V1080H0Z" fill="#a6b28b"/><path d="M30 1080Q500 740 1010 1070" fill="none" stroke="#d0c29a" stroke-width="60"/>'
        body+='<path d="M920 740V310M920 480L760 320M920 430L1050 260" stroke="#7d7963" stroke-width="27"/><g fill="#648d7d"><ellipse cx="830" cy="280" rx="210" ry="120"/><ellipse cx="1000" cy="250" rx="170" ry="130"/></g>'
    else:
        body+='<path d="M0 630Q250 420 600 610Q880 470 1080 600V1080H0Z" fill="#c5af94"/><path d="M0 850Q400 600 1080 830V1080H0Z" fill="#e0c49d"/><path d="M50 975Q300 880 530 955M650 920Q890 865 1060 935" stroke="#f4dbb3" stroke-width="5" fill="none"/>'
    # Props and characters are grounded to the same authored floor, with stable identities.
    if kind in ('plane','thirst','farewell'):body+=plane()
    if kind=='drawing':
        body+='<g class="drawing"><rect x="230" y="210" width="650" height="480" rx="20" fill="#f0e5c8" stroke="#977b64" stroke-width="8"/><path d="M330 535Q350 355 550 370Q690 260 800 460L820 535Z" fill="#b69972" stroke="#796853" stroke-width="8"/><path d="M380 560Q450 465 600 525" stroke="#80694e" stroke-width="5" fill="none"/></g>'
        body+=actor(540,1050,.95,role='pilot',pose='draw')
    elif kind in ('box','muzzle'):
        body+=actor(300,1020,1.15,pose='point')+actor(800,1020,1.1,role='pilot',pose='draw')
        body+='<g class="box"><path d="M425 960V815L580 780L690 815V960L550 1000Z" fill="#c09b6c" stroke="#856f5e" stroke-width="5"/><path d="M425 815L550 857L690 815M550 857V1000" fill="none" stroke="#e7cca0" stroke-width="5"/><circle cx="465" cy="886" r="12" fill="#695c52"/><circle cx="510" cy="904" r="12" fill="#695c52"/></g>'
        if kind=='muzzle':body+='<path d="M730 640L810 655L790 705L720 680Z" fill="none" stroke="#b18a65" stroke-width="10"/>'
    elif kind in ('planet','baobab','sunset','rose','globe','departure','reflection','home'):
        body+='<path d="M95 870L180 710L270 870Z" fill="#8c8090"/><path d="M160 745H204" stroke="#dfb294" stroke-width="12"/>'
        body+=rose(785,985,1.1,glass=kind in ('globe','home','reflection'))
        body+=actor(430,1035,1.15,pose='water' if kind=='rose' else 'listen',mood='sad' if kind in ('departure','sunset') else 'calm')
        if kind=='baobab':
            body+='<g class="baobab"><path d="M700 980Q650 730 710 340L770 350Q790 740 850 980" fill="#84796a"/><path d="M740 500L540 300M745 450L915 210" stroke="#84796a" stroke-width="36"/><g fill="#6d8f7a"><ellipse cx="550" cy="285" rx="160" ry="90"/><ellipse cx="850" cy="225" rx="180" ry="115"/></g></g>'
        if kind=='sunset':body+='<circle cx="850" cy="730" r="100" fill="#e7ac80"/><path d="M310 1020V860H470V1020M300 900H480" stroke="#6e6870" stroke-width="15" fill="none"/>'
        if kind=='departure':body+='<g class="birds" fill="none" stroke="#d8d4c0" stroke-width="5"><path d="M100 180Q145 125 180 175Q220 120 270 165M440 240Q480 200 515 240Q560 195 610 230M750 135Q790 90 825 130Q870 85 920 120"/></g>'
    elif kind in ('king','vain','drinker','business','lamp','geographer'):
        body+=actor(260,1040,1.05,pose='point')+actor(800,1040,1.2,role=kind,pose='offer' if kind in ('king','vain') else 'listen',mood='sad' if kind=='drinker' else 'calm')
        if kind=='king':
            body+='<path d="M720 570L695 500L740 530L785 473L830 530L875 500L850 570Z" fill="#dfb666"/><path d="M650 1040V700H930V1040" fill="none" stroke="#88697e" stroke-width="30"/>'
        if kind=='vain':body+='<path d="M730 580H875M760 578V510H835V578" stroke="#826977" fill="#806277" stroke-width="12"/>'
        if kind in ('business','geographer'):
            body+='<path d="M480 940V740H1000V940M520 940V1040M960 940V1040" stroke="#7c6b65" stroke-width="18" fill="#bb9c82"/><path d="M565 760V640L750 680L930 640V760L750 795Z" fill="#e4d4b3" stroke="#80726b" stroke-width="4"/><path d="M750 680V795" stroke="#8f8072" stroke-width="5"/>'
            if kind=='business':body+='<g class="ledger"><path d="M470 420H980V470H470Z" fill="#cfbd9c"/>'+''.join(f'<circle cx="{500+i*65}" cy="445" r="15" fill="#547b89"/>' for i in range(7))+'</g>'
        if kind=='drinker':body+='<path d="M650 1010H1000V1040H650Z" fill="#8f7468"/><path d="M720 1008V900H755V850H785V900H810V1008Z" fill="#6d8580"/>'
        if kind=='lamp':body+='<path d="M620 1010V270" stroke="#546678" stroke-width="18"/><path class="lamplight" d="M550 290L580 180H660L690 290Z" fill="#eed194" stroke="#687481" stroke-width="8"/><path d="M600 295Q600 245 620 215Q650 250 640 295Z" fill="#fff0bb"/>'
    elif kind in ('garden','unique'):
        for j in range(8):body+=rose(100+(j%4)*260,780+(j//4)*210,.65)
        body+=actor(520,1035,1.16,mood='sad' if kind=='garden' else 'calm')
    elif kind in ('fox','tame','wheat'):
        if kind=='wheat':
            body+=''.join(f'<path d="M{x} 1040V{780+(x%3)*30}M{x} 850L{x-20} 825M{x} 890L{x+20} 860" stroke="#d9bc76" stroke-width="6" fill="none"/>' for x in range(20,1070,40))
        body+=actor(310 if kind=='fox' else 440,1030,1.2,pose='offer')+fox(760 if kind=='fox' else 690,1030,1.2)
    elif kind=='train':
        body+='<path d="M0 890H1080M0 950H1080" stroke="#5b6c73" stroke-width="12"/>'
        body+='<g class="train"><path d="M520 810V580H1190V810Z" fill="#7d9296" stroke="#536575" stroke-width="8"/>'+''.join(f'<rect x="{570+j*155}" y="625" width="100" height="95" rx="10" fill="#c5d5ca"/>' for j in range(4))+'<circle cx="660" cy="840" r="38" fill="#465567"/><circle cx="1010" cy="840" r="38" fill="#465567"/></g>'+actor(300,1035,1.15)
    elif kind=='seller':
        body+=actor(300,1030,1.15)+actor(820,1035,1.2,role='pilot',pose='offer')+'<path d="M530 1030V800H980V1030" stroke="#826f60" stroke-width="18" fill="#ba9d77"/><g class="bottle"><path d="M640 790V710H675V670H710V710H740V790Z" fill="#9bb8a8" stroke="#5b7b78" stroke-width="5"/><circle cx="680" cy="752" r="16" fill="#e5cb96"/></g>'
    elif kind in ('snake','earth','echo'):
        body+=actor(420,1035,1.25,pose='point')
        if kind=='echo':body+='<path d="M550 1080L850 280L1080 890V1080Z" fill="#a49b96"/><path d="M850 280L890 950H1080V890Z" fill="#8c8a91"/><g class="echo" fill="none" stroke="#ebe0be" stroke-width="8"><path d="M550 550Q690 650 550 750M625 505Q825 650 625 795"/></g>'
        else:body+='<g class="snake"><path d="M720 1020Q650 960 745 940Q860 920 800 845Q785 820 830 810" fill="none" stroke="#bb9565" stroke-width="22" stroke-linecap="round"/><circle cx="833" cy="806" r="4" fill="#3c4d59"/></g>'
    elif kind in ('well','walk','wall','night','empty','stars','thirst','farewell','plane'):
        if kind in ('well','wall','night'):body+='<path d="M0 750V650H1080V750Z" fill="#b6a58b" stroke="#958c7f" stroke-width="4"/>'+''.join(f'<path d="M{x} 650V750" stroke="#958c7f" stroke-width="4"/>' for x in range(30,1080,140))
        if kind=='well':
            body+='<path d="M500 1060V870Q650 810 800 870V1060Z" fill="#b8a58c" stroke="#8b8177" stroke-width="5"/><ellipse cx="650" cy="870" rx="150" ry="45" fill="#4b707e"/><path d="M530 870V560H770V870" fill="none" stroke="#8c776a" stroke-width="20"/><circle cx="650" cy="560" r="40" fill="#c5ad83"/><path d="M650 560V840" stroke="#cdb78e" stroke-width="6"/><g class="bucket"><path d="M615 835V765H685V835Z" fill="#7a9297"/><path d="M615 770Q650 700 685 770" stroke="#7a9297" stroke-width="7" fill="none"/></g>'
        if kind!='empty':body+=actor(340,1040,1.15,mood='sad' if kind in ('night','farewell') else 'calm')
        if kind in ('plane','thirst','walk','well','farewell','stars'):body+=actor(850,1040,1.1,role='pilot',pose='offer')
        if kind=='night':body+='<g class="snake"><path d="M670 1020Q580 960 710 940Q830 900 790 840" fill="none" stroke="#c1a575" stroke-width="18"/></g>'
        if kind=='empty':body+='<path d="M380 1010Q440 985 500 1010" stroke="#b6a086" stroke-width="4" fill="none"/>'
    else:raise ValueError(kind)
    return '<g class="world">'+body+'</g>'


def actions(plan,move,length):
    kind=plan['set'].removeprefix('prince_')
    move('.hero .head',{'rotation':-2,'transformOrigin':'50% 90%'},{'rotation':3,'repeat':1,'yoyo':True},at=length*.18,seconds=.8)
    move('.hero .eye',{'scaleY':1,'transformOrigin':'50% 50%'},{'scaleY':.08,'repeat':1,'yoyo':True},at=length*.42,seconds=.12)
    move('.hero .right-arm',{'rotation':0,'transformOrigin':'20% 0%'},{'rotation':-15,'repeat':1,'yoyo':True,'repeatDelay':1},at=length*.3,seconds=.8)
    move('.scarf',{'rotation':-3,'transformOrigin':'80% 20%'},{'rotation':3,'repeat':3,'yoyo':True,'ease':'sine.inOut'},seconds=length/8)
    move('.star',{'opacity':.5},{'opacity':1,'repeat':3,'yoyo':True},seconds=length/8)
    if kind in ('rose','globe','garden','unique','home','reflection'):move('.flower',{'rotation':-2,'transformOrigin':'50% 100%'},{'rotation':2,'repeat':3,'yoyo':True},seconds=length/8)
    if kind in ('fox','tame','wheat'):
        move('.fox .tail',{'rotation':-7,'transformOrigin':'10% 80%'},{'rotation':6,'repeat':3,'yoyo':True},seconds=length/8)
        move('.fox .eye',{'scaleY':1,'transformOrigin':'50% 50%'},{'scaleY':.1,'repeat':1,'yoyo':True},at=length*.6,seconds=.12)
    if kind=='departure':move('.birds',{'x':-150,'y':80},{'x':100,'y':-60,'ease':'none'},seconds=length)
    if kind=='train':move('.train',{'x':-170},{'x':250,'ease':'none'},seconds=length)
    if kind=='well':move('.bucket',{'y':110},{'y':0},at=length*.3,seconds=2.8)
    if kind=='lamp':move('.lamplight',{'opacity':.4},{'opacity':1,'repeat':5,'yoyo':True},seconds=length/12)
    if kind=='echo':move('.echo',{'opacity':.15,'scale':.9,'transformOrigin':'50% 50%'},{'opacity':.7,'scale':1.1,'repeat':2,'yoyo':True},seconds=length/6)
