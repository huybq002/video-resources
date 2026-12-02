"""Original later-arc settings for The Alchemist: oasis, journey and homecoming."""
SETS = {'englishman','books','camp','war_route','oasis','well','fatima','alchemy_student',
        'hawks','chiefs','oasis_defense','alchemist','stars','farewell','journey_pair',
        'war_camp','cliff','wind','storm','monastery','pyramids','digging','thieves',
        'reveal','return','treasure_home','reflection','home_sunset'}


def palm(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0Q-20 -150 5 -330" stroke="#8b7951" stroke-width="26" fill="none"/><path class="palm-leaf" d="M5 -330Q-115 -420 -190 -320M5 -330Q-135 -330 -180 -210M5 -330Q80 -430 160 -320M5 -330Q130 -350 180 -240M5 -330Q-20 -450 -70 -440" stroke="#668267" stroke-width="22" fill="none"/></g>'


def tent(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 0L-15 -145L130 0Z" fill="#b79a70"/><path d="M-15 -145L30 0H130Z" fill="#8c775b"/><path d="M-32 0L-7 -65L20 0Z" fill="#3c5357"/><path d="M-150 0H155M-15 -145V-175" stroke="#867454" stroke-width="4"/></g>'


def bird(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-65 15Q-18 -25 0 0Q25 -40 70 -10L18 16L0 34L-16 17Z" fill="#3f5355"/></g>'


def scene(plan,prefix):
    from scenic import person,camel,group,sheep
    from exterior import desert,ruin_details
    kind=plan['set'];night=kind in ('camp','stars','reflection','reveal')
    top,bottom=('#183648','#6b827e') if night else ('#a9cec8','#ebd1a0')
    body=f'<defs><linearGradient id="{prefix}-sky" x2="0" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1080" fill="url(#{prefix}-sky)"/><circle cx="860" cy="145" r="52" fill="#f5dfac"/>'
    if night:
        body+=''.join(f'<circle cx="{40+(j*127)%1000}" cy="{30+(j*71)%360}" r="{1+j%3}" fill="#ede5bf"/>' for j in range(30))
    body+='<path d="M0 580Q240 410 550 590Q810 400 1080 570V1080H0Z" fill="#baa173"/><path d="M0 810Q270 610 600 790Q880 610 1080 760V1080H0Z" fill="#d9ba84"/><path d="M50 925Q280 870 480 920M690 860Q870 800 1080 840" stroke="#efce95" stroke-width="4" fill="none"/>'
    oasis={'oasis','well','fatima','hawks','chiefs','oasis_defense','alchemist','farewell','alchemy_student'}
    if kind in oasis:
        body+='<path d="M0 740Q250 620 1080 740V1080H0Z" fill="#a7aa78"/><ellipse class="water" cx="780" cy="820" rx="210" ry="65" fill="#82aca5"/><path d="M645 817Q780 790 900 820M715 842H860" stroke="#bed9bb" stroke-width="4" fill="none"/>'
        body+=tent(390,730,.72)+tent(800,700,.7)+palm(140,850,1.3)+palm(970,770,1.05)+palm(570,690,.65)
    if kind in ('englishman','books','camp','war_route','journey_pair','stars','war_camp','cliff','wind','storm'):
        body+=desert()+camel(810,740,.55)+tent(230,730,.5)
    # Establishing shots preserve people at readable scale, with closer reaction cuts below.
    if kind in ('englishman','books'):
        body+=person(370,1020,1.4,cls='hero')+person(760,1020,1.35,role='extra',pose='offer',cls='companion')
        body+='<g class="book"><path d="M790 810L865 790V875L790 895L715 875V790Z" fill="#6a807d" stroke="#e2d3aa" stroke-width="4"/><path d="M790 810V895M730 818L775 830M805 825L850 812" stroke="#dfd4b2" stroke-width="3"/></g>'
    elif kind=='camp':
        body+=person(350,1030,1.3,cls='hero')+person(750,1030,1.3,role='merchant',cls='companion')
        body+='<path d="M450 1030L610 1000M460 1005L600 1035" stroke="#826044" stroke-width="13"/><path class="flame" d="M470 1005Q440 960 495 905Q480 970 520 948Q565 880 560 985L585 1006Z" fill="#dda463"/>'
    elif kind in ('oasis','war_route','journey_pair','stars','farewell','alchemist'):
        role='woman' if kind=='farewell' else 'alchemist'
        body+=person(330,1020,1.4,cls='hero')+person(740,1020,1.4,role=role,pose='offer',cls='companion')
        if kind=='alchemist': body+=bird(760,720,.45)
    elif kind in ('well','fatima'):
        body+=person(350,1010,1.45,cls='hero')+person(810,1010,1.35,role='woman',pose='offer',cls='companion')
        body+='<path d="M470 1080V875Q570 820 690 875V1080Z" fill="#a18c67"/><ellipse cx="580" cy="876" rx="110" ry="35" fill="#4f777a" stroke="#cfb88b" stroke-width="14"/><path d="M490 870V655H665V870" fill="none" stroke="#8d7958" stroke-width="16"/><path d="M580 660V830" stroke="#a6926a" stroke-width="5"/><path d="M545 835V800H610V835Z" fill="#a88259"/>'
    elif kind=='alchemy_student':
        body+=person(380,1020,1.4,cls='hero')+person(760,1020,1.4,role='extra',pose='work',cls='companion')
        body+='<path d="M450 950H900V980H450Z" fill="#896d50"/><path d="M600 945V850H725V945Z" fill="#586f70"/><path class="flame" d="M620 1045Q590 1000 650 980Q650 1020 690 995L705 1045Z" fill="#d79d52"/>'
    elif kind=='hawks':
        body+=person(510,1040,1.4,cls='hero')+group(bird(390,300,1.1),cls='bird-one')+group(bird(710,340,.9),cls='bird-two')
    elif kind in ('chiefs','oasis_defense'):
        body+=tent(540,850,2.4)+person(300,1040,1.35,cls='hero')+person(650,1040,1.45,role='king',cls='companion')+person(900,1000,1.1,role='merchant')
        if kind=='oasis_defense':
            body+='<path d="M780 910V600M980 925V620" stroke="#806a4e" stroke-width="7"/><path d="M780 602H885L820 650H780Z" fill="#64847c"/>'
    elif kind in ('war_camp','cliff','wind','storm'):
        body+=tent(840,780,1)+person(350,1040,1.5,cls='hero')+person(770,1040,1.35,role='alchemist',cls='companion')
        if kind in ('war_camp','cliff'):
            body+=person(950,980,1.1,role='extra')+'<path d="M1000 960V610" stroke="#705c45" stroke-width="7"/>'
        if kind in ('wind','storm'):
            body+='<g class="sand-wind" fill="none" stroke="#e9d09f" stroke-width="10" opacity=".8"><path d="M-150 600Q300 440 800 590T1250 530M-200 770Q300 630 720 740T1250 710M-120 950Q400 810 900 910T1280 800"/><path d="M210 550Q660 350 790 670Q870 950 420 900" stroke-width="22"/></g>'
    elif kind=='monastery':
        body+='<path d="M40 1050V160H1040V1050Z" fill="#bba682"/><path d="M100 1040V410Q250 130 410 410V1040M670 1040V410Q820 130 980 410V1040" fill="#8e927a" stroke="#cdb990" stroke-width="30"/>'
        body+=person(280,1040,1.4,cls='hero')+person(750,1040,1.4,role='alchemist',pose='work',cls='companion')
        body+='<path d="M350 920H950V960H350Z" fill="#8d7354"/><path class="gold" d="M520 900L550 850H650L685 900Z" fill="#d9b463"/><path d="M740 890Q680 810 730 770H840Q880 840 820 890Z" fill="#728784"/>'
    elif kind in ('pyramids','digging','thieves','reveal'):
        body+='<path d="M30 720L420 200L790 720Z" fill="#c6a168"/><path d="M420 200L525 720H790Z" fill="#9e8155"/><path d="M640 730L860 400L1080 730Z" fill="#d5b67e"/>'
        body+=person(440,1040,1.4,pose='work' if kind=='digging' else 'stand',cls='hero',mood='sad' if kind=='thieves' else 'neutral')
        if kind in ('thieves','reveal'):
            body+=person(800,1030,1.35,role='thief',pose='offer',cls='companion')
        if kind=='digging':
            body+='<ellipse cx="685" cy="1010" rx="110" ry="35" fill="#9c8058"/><path class="spade" d="M540 800L660 990L700 980L660 940" fill="#7c8c84" stroke="#876b4c" stroke-width="8"/>'
    elif kind in ('return','treasure_home','home_sunset','reflection'):
        body+='<path d="M0 925V350L160 200L340 350V850H450V260H560V925Z" fill="#98866a"/><path d="M60 780V420L160 300L260 420V780Z" fill="#526e70"/><path d="M0 920H1080V1080H0Z" fill="#a5a17a"/><path d="M700 1000V300M700 540L540 350M700 430L900 240" stroke="#887351" stroke-width="38"/><g fill="#6e8b6b"><ellipse cx="640" cy="220" rx="190" ry="110"/><ellipse cx="850" cy="270" rx="160" ry="90"/></g>'
        body+=ruin_details()+person(400,1040,1.5,cls='hero')
        if kind in ('treasure_home','reflection','home_sunset'):
            body+='<g class="treasure"><path d="M650 1040V920H850V1040Z" fill="#906a43" stroke="#c6a56a" stroke-width="8"/><path d="M650 920L660 850H850L850 920Z" fill="#a68350" stroke="#d5ba7e" stroke-width="8"/>'
            body+=''.join(f'<circle cx="{670+(j*37)%160}" cy="{940+(j*19)%55}" r="12" fill="#e1c27c"/>' for j in range(15))+'</g>'
    else:
        raise ValueError(kind)
    return '<g class="world">'+body+'</g>'


def actions(kind,move,length):
    if kind=='hawks':
        move('.bird-one',{'x':-70,'y':0},{'x':90,'y':45,'ease':'none'},seconds=length)
        move('.bird-two',{'x':70,'y':25},{'x':-95,'y':-10,'ease':'none'},seconds=length)
    if kind in ('wind','storm'):
        move('.sand-wind',{'x':-130,'opacity':.3},{'x':100,'opacity':.9,'ease':'none'},seconds=length)
    if kind in ('camp','alchemy_student'):
        move('.flame',{'scaleY':.8,'transformOrigin':'50% 100%'},{'scaleY':1.12,'repeat':9,'yoyo':True,'ease':'sine.inOut'},seconds=length/10)
    if kind=='digging':
        move('.spade',{'rotation':-7,'transformOrigin':'20% 10%'},{'rotation':7,'repeat':3,'yoyo':True,'ease':'sine.inOut'},at=length*.15,seconds=length*.16)
    if kind in ('monastery','treasure_home','home_sunset'):
        move('.gold' if kind=='monastery' else '.treasure',{'opacity':.2},{'opacity':1,'ease':'power2.out'},at=length*.15,seconds=2)
