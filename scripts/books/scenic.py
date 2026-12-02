"""Detailed SVG story sets and authored GSAP actions for portrait book films."""
from html import escape
from exterior import town, street_details, ruin_details, pasture, desert, shopfront


def group(body, x=0, y=0, scale=1, cls=''):
    return f'<g transform="translate({x} {y}) scale({scale})" class="{cls}">{body}</g>'


def person(x, floor, scale=1, role='hero', pose='stand', facing=1, cls='', mood='neutral'):
    colors={'hero':('#c59945','#634233','#d9ad80'), 'alchemist':('#566f78','#43565b','#b68560'), 'king':('#e5dac2','#b89a69','#b98b64'), 'merchant':('#608d91','#37545d','#b68560'), 'woman':('#8e6278','#574557','#c29670'), 'thief':('#9c654d','#4e4647','#b78c65'), 'extra':('#c5b290','#67685b','#bd9777')}
    coat,pants,skin=colors[role]
    body='<ellipse cx="0" cy="0" rx="47" ry="9" fill="#152e3b" opacity=".19"/>'
    body+=f'<g class="legs" fill="none" stroke="{skin}" stroke-width="17" stroke-linecap="round"><path class="leg-far" d="M-18 -65L-21 -8"/><path class="leg-near" d="M18 -65L24 -8"/></g><path d="M-32 -5H-9M15 -5H38" stroke="#3d3e3a" stroke-width="12" stroke-linecap="round"/>'
    body+=f'<path d="M-38 -144Q0 -160 38 -144L48 -58Q0 -43 -48 -58Z" fill="{coat}"/><path d="M-25 -143L-14 -61" stroke="#fff0cc" stroke-width="3" opacity=".3"/><path d="M-39 -78Q0 -63 40 -78" fill="none" stroke="#594a3c" stroke-width="9"/><path d="M-5 -146L6 -76" stroke="#86673e" stroke-width="3"/>'
    body+=f'<g class="left-arm"><path d="M-30 -138Q-58 -115 -44 -84" fill="none" stroke="{coat}" stroke-width="23" stroke-linecap="round"/><circle cx="-44" cy="-80" r="11" fill="{skin}"/></g>'
    arm = 'M30 -138L57 -111L88 -120' if pose=='offer' else ('M30 -138L47 -103L78 -106' if pose=='work' else 'M30 -138L45 -103L41 -81')
    body+=f'<g class="right-arm"><path d="{arm}" fill="none" stroke="{coat}" stroke-width="22" stroke-linecap="round"/><circle cx="{88 if pose=="offer" else 78 if pose=="work" else 41}" cy="{-120 if pose=="offer" else -106 if pose=="work" else -79}" r="11" fill="{skin}"/></g>'
    body+=f'<path d="M-12 -165V-145H12V-165" fill="{skin}"/><g class="head"><ellipse cx="0" cy="-183" rx="28" ry="34" fill="{skin}"/><path d="M-27 -184Q-43 -229 -3 -226Q33 -225 29 -186L16 -202L-10 -208Z" fill="#403b37"/>'
    body+='<path class="eyebrow-face" d="M8 -187L18 -184" stroke="#433e35" stroke-width="3" stroke-linecap="round"/><circle class="eye" cx="12" cy="-190" r="2.8" fill="#2a3537"/><path class="mouth" d="M9 -172Q16 -169 20 -175" fill="none" stroke="#865e48" stroke-width="2"/>'
    if mood == 'sad':
        body=body.replace('M9 -172Q16 -169 20 -175','M9 -169Q16 -178 22 -170').replace('M8 -187L18 -184','M8 -189L18 -194')
    if role in ('king','merchant','alchemist'):
        body+='<path d="M-24 -180Q-28 -142 0 -140Q22 -145 24 -177L9 -167L-6 -170Z" fill="#ddd6c0"/>'
    if role=='king':
        body+='<path d="M-29 -211L-35 -242L-13 -229L0 -249L13 -229L35 -242L29 -211Z" fill="#d8b65d"/><circle cy="-220" r="4" fill="#a75d4c"/>'
    if role=='hero':
        body+='<path d="M-31 -213Q-33 -231 -5 -233Q28 -236 34 -214Z" fill="#7b5b3c"/><path d="M-40 -211H43" stroke="#9a7749" stroke-width="9" stroke-linecap="round"/>'
    body+='</g>'
    if role=='hero':
        body+='<path d="M-31 -119L-22 -83L-42 -75L-52 -108Z" fill="#76513a"/>'
    if pose=='sleep':
        return group(group('<g transform="translate(75 -5) rotate(-72)">'+body+'</g>',x,floor,scale),cls=cls)
    return group(group(group(body,scale=1 if facing==1 else -1).replace('scale(-1)','scale(-1 1)'),x,floor,scale),cls=cls)


def sheep(x,y,s=1):
    return group('<ellipse cy="2" rx="38" ry="7" fill="#29414a" opacity=".18"/><path d="M-23 -27L-25 -3M20 -27L23 -3" stroke="#786b56" stroke-width="7"/><path d="M-38 -44Q-48 -70 -27 -70Q-20 -88 1 -77Q24 -89 32 -65Q52 -61 39 -38Q16 -23 -11 -29Q-38 -20 -38 -44" fill="#eee4c9"/><path d="M31 -61Q58 -76 63 -50Q63 -28 42 -33Z" fill="#6b5b4c"/><circle cx="54" cy="-54" r="3" fill="#172f37"/>',x,y,s,'sheep')


def camel(x,y,s=1,cls=''):
    return group('<ellipse rx="100" ry="10" fill="#75563d" opacity=".2"/><path d="M-65 -52L-73 -5M-32 -51L-20 -5M40 -55L45 -5M72 -63L84 -8" fill="none" stroke="#98734d" stroke-width="10" stroke-linecap="round"/><path d="M-85 -71Q-73 -103 -42 -85Q-17 -146 11 -91Q52 -100 68 -84L81 -153Q103 -175 119 -154L139 -151L139 -139L102 -132L98 -60Q73 -31 31 -42L-47 -40Q-88 -38 -85 -71Z" fill="#bc925c"/><path d="M-41 -89L-27 -55L25 -55L39 -88Z" fill="#7d655c"/><path d="M-22 -95V-126H20V-95" fill="#55767a"/><path d="M119 -140Q160 -101 144 -53" fill="none" stroke="#654b36" stroke-width="2"/><circle cx="116" cy="-155" r="3" fill="#3e3f37"/>',x,y,s,cls)


def cup(x,y,s=1,cls=''):
    return group('<path d="M-27 -52H27L20 -5Q0 5 -20 -5Z" fill="#a9d9d6" fill-opacity=".65" stroke="#e5f1e5" stroke-width="2"/><path d="M-25 -38H25L20 -6Q0 4 -20 -6Z" fill="#b48142"/><path d="M27 -43Q54 -45 45 -20Q39 -12 23 -16" fill="none" stroke="#b7dbd4" stroke-width="4"/><path d="M-15 -48L-11 -6M7 -48L10 -6" stroke="#f0f9e3" stroke-width="2" opacity=".6"/>',x,y,s,cls)


def crystal(x,y,s=1,cls=''):
    return group('<path d="M0 -73L-24 -40L-16 -10L0 0L19 -13L25 -41Z" fill="#8bbfc1" fill-opacity=".55" stroke="#d8f0e8" stroke-width="2"/><path d="M0 -73L-7 -40L0 0L10 -40Z" fill="#e7f6ec" fill-opacity=".4"/><path d="M-24 -40H25" stroke="#d8f0e8" stroke-width="1.5"/>',x,y,s,cls)


def hills(night=False):
    return '<path d="M0 510Q220 210 480 465Q700 130 1080 440V1080H0Z" fill="#527b7b" opacity=".45"/><path d="M0 620Q320 400 610 620Q850 430 1080 610V1080H0Z" fill="#829b83" opacity=".5"/>'


def street():
    result='<path d="M0 690L550 525L1080 700V1080H0Z" fill="#bc9570"/><path d="M260 1080L510 550H610L890 1080Z" fill="#d7b98e"/>'
    for x,y,w,h in [(0,170,220,480),(245,290,200,330),(680,210,180,420),(875,120,205,570)]:
        result+=f'<g><path d="M{x} {y+h}V{y}H{x+w}V{y+h}" fill="#c4a57c"/><path d="M{x+12} {y}V{y-22}H{x+w-12}V{y}" fill="none" stroke="#ae8b63" stroke-width="10"/>'
        for xx in range(x+35,x+w-25,65):
            result+=f'<path d="M{xx} {y+80}V{y+40}Q{xx+15} {y+15} {xx+30} {y+40}V{y+80}Z" fill="#46616a"/><path d="M{xx} {y+55}H{xx+30}" stroke="#9d8667" stroke-width="3"/>'
        result+='</g>'
    for y in [740,820,930]:
        result+=f'<path d="M100 {y}L280 {y-25}M710 {y}L920 {y+20}" stroke="#ae8e6a" stroke-width="4"/>'
    result+='<path d="M60 345Q500 455 1000 300" stroke="#53696b" stroke-width="3" fill="none"/>'
    for x in range(160,950,120):
        result+=f'<path class="flags" d="M{x} 370L{x+32} 382L{x+12} 427Z" fill="{["#ce8a60","#658b8b","#d1ac66"][x%3]}"/>'
    return result


def interior():
    result='<path d="M0 60H1080V830H0Z" fill="#c7af8b"/><path d="M0 850V1080H1080V850L850 780H220Z" fill="#9d7e5f"/><path d="M20 850V80H1060V850" fill="none" stroke="#9e7f5f" stroke-width="35"/><path d="M770 560V190Q875 20 980 190V560Z" fill="#739697"/><path d="M780 540V195Q875 65 970 195V540Z" fill="#acccbd"/><path d="M875 110V550M780 310H970" stroke="#9d815e" stroke-width="10"/>'
    for y in [300,470,640]:
        result+=f'<path d="M55 {y}H650V{y+18}H55Z" fill="#705b4b"/>'
        for k,x in enumerate(range(100,650,98)):
            result+=crystal(x,y,0.55+(k%3)*0.16)
    result+='<path d="M120 1080L350 800H770L1050 1080Z" fill="#a1694f" opacity=".6"/><path d="M180 1050L390 820H735L960 1050Z" fill="none" stroke="#c5ac7d" stroke-width="5"/><ellipse cx="820" cy="820" rx="82" ry="22" fill="#826a50"/><path d="M757 800L773 690H862L883 800" fill="#a3855d"/><path d="M797 710Q720 610 759 580M820 710Q897 600 851 550M820 680Q815 570 808 535" stroke="#537a69" stroke-width="12" fill="none"/>'
    return result


def scene(plan, prefix):
    if plan['set'].startswith('prince_'):
        from prince_scenes import scene as prince_scene
        return prince_scene(plan,prefix)
    from desert_scenes import SETS, scene as desert_scene
    if plan['set'] in SETS:
        return desert_scene(plan,prefix)
    kind=plan['set']
    night=kind in ('ruins','dream','empty_market')
    sky=('#122e43','#496878') if night else ('#b2d2ca','#efddae')
    body=f'<defs><linearGradient id="{prefix}-sky" x2="0" y2="1"><stop stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient><radialGradient id="{prefix}-light"><stop stop-color="#ffe9a8" stop-opacity=".4"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient><pattern id="{prefix}-grain" width="41" height="47" patternUnits="userSpaceOnUse"><circle cx="4" cy="7" r="1" fill="#fff4d1" opacity=".17"/><circle cx="24" cy="29" r="1.4" fill="#263d42" opacity=".12"/></pattern></defs>'
    body+=f'<rect width="1080" height="1080" fill="url(#{prefix}-sky)"/><circle cx="840" cy="160" r="{48 if night else 68}" fill="{ "#eee5b7" if night else "#ffebba"}"/>'
    if night:
        body+=''.join(f'<circle class="star" cx="{70+(j*137)%940}" cy="{40+(j*67)%300}" r="{1.4+j%3}" fill="#f3e7c6"/>' for j in range(24))
    if kind in ('ruins','field','dream','caravan'):
        body+=hills(night)
    if kind=='ruins':
        body+='<path d="M0 900V350L150 210L320 345V600H430V275L530 245L590 290V880Z" fill="#786c5c"/><path d="M55 690V410L145 290L240 405V690Z" fill="#243e47"/><path d="M0 820H1080V1080H0Z" fill="#62766a"/><path d="M380 880V200M380 430L260 310M380 330L570 190" fill="none" stroke="#625a43" stroke-width="42"/><g class="leaves" fill="#496f67"><ellipse cx="355" cy="150" rx="175" ry="90"/><ellipse cx="530" cy="200" rx="150" ry="80"/><ellipse cx="230" cy="265" rx="120" ry="75"/></g><path d="M700 920L740 910L760 930L730 950ZM80 920L100 900L140 920Z" fill="#b0a17b"/>'
        body+=ruin_details()+person(540,950,1.15,pose='sleep',cls='hero')+sheep(730,940,1.1)+sheep(860,910,.85)+sheep(160,1010,1.1)
    elif kind=='dream':
        body+='<path d="M0 770Q450 610 1080 760V1080H0Z" fill="#b89a6a"/><path d="M150 690L455 260L760 690Z" fill="#d8b77d"/><path d="M455 260L550 690H760Z" fill="#9d7f52"/><path d="M600 710L790 420L1010 710Z" fill="#c5a36c"/><path class="route" d="M490 1080Q400 900 730 760" fill="none" stroke="#f4daa3" stroke-width="8" stroke-dasharray="16 13"/>'
        body+=person(430,920,1.15,cls='hero')+person(700,865,.65,role='extra',pose='offer',cls='child')
        body+='<g class="treasure"><path d="M730 730V660Q780 610 830 660V730Z" fill="#6c5340" stroke="#e3c37b" stroke-width="5"/><path d="M730 680H830M780 675V700" stroke="#e9cf83" stroke-width="7"/></g>'
    elif kind=='fortune':
        body+='<rect y="100" width="1080" height="980" fill="#685d65"/><path d="M80 100Q400 470 140 990M1000 100Q660 470 950 990" fill="#936d78"/><path d="M40 980H1040V1080H40Z" fill="#4b5054"/><path d="M260 950H850L780 740H330Z" fill="#ad805b"/><path d="M280 925H830L795 790H320Z" fill="#c2a26e"/><path d="M370 840H700" stroke="#8e6858" stroke-width="4"/>'
        body+=person(260,840,1.25,role='woman',pose='offer')+person(790,1000,1.28,cls='hero')
        body+='<ellipse class="glow" cx="530" cy="820" rx="130" ry="60" fill="#ead1a1" opacity=".15"/><path d="M500 805H560V860H500Z" fill="#d9c492"/><path d="M530 815V850M515 833H545" stroke="#976b4f" stroke-width="3"/>'
    elif kind in ('king','stones','field'):
        body+=town()+street()+street_details() if kind!='field' else '<path d="M0 760Q350 640 1080 760V1080H0Z" fill="#9da67c"/><path d="M90 1080Q370 840 850 760" fill="none" stroke="#d2c39a" stroke-width="90"/>'+pasture()
        if kind=='field':
            body+=person(510,900,1.45,pose='offer',cls='hero')+sheep(210,930,1.3)+sheep(350,1020,1.1)+sheep(800,930,1.15)+sheep(900,1020,.9)
            body+='<path d="M570 720L880 880" stroke="#745b3d" stroke-width="4" fill="none"/>'
        else:
            body+='<path d="M70 820H480V850H70ZM100 850V950M450 850V950" stroke="#826449" stroke-width="18" fill="#a98b66"/>'
            body+=person(340,930,1.45,role='king',pose='offer',cls='king')+person(690,930,1.45,pose='offer',facing=-1,cls='hero')
            if kind=='stones':
                body+='<g class="stones"><ellipse cx="490" cy="757" rx="14" ry="20" fill="#f1e8d1"/><ellipse cx="529" cy="757" rx="14" ry="20" fill="#293b42" stroke="#d8d2b8" stroke-width="2"/></g>'
    elif kind in ('market','empty_market'):
        body+=town()+street()
        for x in [15,700]:
            body+=f'<path d="M{x} 580V940M{x+310} 580V940" stroke="#6f6650" stroke-width="9"/><path d="M{x-10} 580H{x+320}L{x+275} 500H{x+30}Z" fill="#a9694d"/><path d="M{x} 580H{x+310}" stroke="#e4c38a" stroke-width="13"/><path d="M{x} 840H{x+300}V870H{x}Z" fill="#88694f"/>'
            for k in range(6):
                body+=f'<ellipse cx="{x+35+k*43}" cy="{823-k%2*12}" rx="20" ry="12" fill="{["#b68748","#71896b","#d0a15d"][k%3]}"/>'
        body+=street_details(closed=kind=='empty_market')
        if kind=='market':
            body+=person(170,795,.7,role='extra')+person(450,760,.55,role='extra')+person(670,780,.6,role='woman')+person(360,720,.45,role='merchant')+person(950,820,.65,role='woman')+person(525,1000,1.5,cls='hero',mood='sad')+person(780,930,1.25,role='thief',cls='thief')
            body+='<g class="purse"><path d="M780 780L769 817Q800 840 829 817L817 780Z" fill="#714932"/><path d="M783 780H814" stroke="#dfbc77" stroke-width="4"/></g>'
        else:
            body+=person(520,990,1.6,cls='hero',mood='sad')
            body+='<path class="shadow" d="M470 995L220 1080H600Z" fill="#25434d" opacity=".3"/>'
    elif kind in ('shop','display','tea','merchant','savings','decision'):
        body+=shopfront() if kind in ('display','tea') else interior()
        body+='<path d="M790 190L970 190L650 900H350Z" fill="#fff0b7" opacity=".08"/><g class="dust" fill="#fff3cd" opacity=".3">'+''.join(f'<circle cx="{550+(j*67)%310}" cy="{350+(j*71)%450}" r="{1+j%2}"/>' for j in range(18))+'</g>'
        body+=person(800,1000,1.3,role='merchant',pose='offer',cls='merchant')+person(400,1000,1.4,pose='work' if kind in ('shop','display','tea') else 'offer',cls='hero')
        body+='<path d="M65 900H950V930H65Z" fill="#705849"/><path d="M90 930V1080M925 930V1080" stroke="#765e4c" stroke-width="16"/>'
        if kind=='shop':
            body+=crystal(510,900,1.6,'hero-prop')+'<path class="cloth" d="M480 865L520 838L550 860L521 880Z" fill="#e9dbc0"/>'
        if kind=='display':
            body+='<g class="display"><g transform="translate(-5 160) scale(.48 .78)"><path d="M90 855V690H635V855M90 735H635M90 855H635" stroke="#9e7b50" stroke-width="14" fill="none"/>'+''.join(crystal(x,733,0.8) for x in [155,265,375,485,580])+'</g></g>'
        if kind=='tea':
            body+=cup(730,905,1.5,'cup')+'<g class="steam" fill="none" stroke="#f1e9cc" stroke-width="4" opacity=".7"><path d="M710 800Q690 770 715 745M740 800Q760 770 740 740"/></g><g class="teapot" transform="translate(270 30)"><path d="M270 840Q240 790 300 780Q360 780 365 830L405 800L380 860H285Z" fill="#688e92"/><path d="M260 810Q220 800 230 835L270 850" fill="none" stroke="#a0c4bc" stroke-width="7"/></g><path class="pour" d="M675 830Q705 832 730 842" fill="none" stroke="#c7a85f" stroke-width="5"/>'
        if kind=='merchant':
            body+='<g class="vision"><path d="M700 70Q990 40 1000 250Q900 365 690 270Z" fill="#e1cfaa" opacity=".9"/><path d="M750 250V140H890V250Z" fill="#344953"/><path d="M750 175H890" stroke="#c6a258" stroke-width="13"/><path d="M950 260V110L970 75L990 110V260" fill="#b59567"/></g>'
        if kind=='savings':
            body+='<g class="coins">'+''.join(f'<ellipse cx="{230+k*38}" cy="{880-(k%3)*9}" rx="17" ry="6" fill="#d7b663" stroke="#f3d78e" stroke-width="2"/>' for k in range(8))+'</g><path d="M70 790H280V860H70Z" fill="#d3bb8f"/><path d="M95 810H250M95 825H220M95 840H240" stroke="#9c7c55" stroke-width="3"/>'
        if kind=='decision':
            body+='<path d="M400 900L420 810H560L580 900Z" fill="#87623f"/><path d="M440 820Q490 760 540 820" fill="none" stroke="#bd9a66" stroke-width="9"/><g class="stones"><ellipse cx="600" cy="877" rx="15" ry="20" fill="#ece5ce"/><ellipse cx="645" cy="877" rx="15" ry="20" fill="#263b42" stroke="#a5b5ad" stroke-width="2"/></g>'
    elif kind=='caravan':
        body+='<path d="M0 630Q250 500 550 670Q850 470 1080 650V1080H0Z" fill="#bf9e6b"/><path d="M0 820Q300 670 630 880Q900 700 1080 840V1080H0Z" fill="#d8b782"/><path d="M0 1040Q500 860 900 700" fill="none" stroke="#ab8c61" stroke-width="5" stroke-dasharray="10 15"/>'
        body+=desert()+group(camel(270,860,.8)+camel(530,800,.7)+camel(770,750,.6),cls='caravan')+person(280,1040,1.25,cls='hero')
        body+='<path d="M1060 200Q980 500 1070 1080" fill="none" stroke="#536c6a" stroke-width="45"/><path class="leaves" d="M1060 200Q900 90 790 230M1060 200Q930 270 850 390M1060 200Q1000 20 920 30" fill="none" stroke="#557b70" stroke-width="22"/>'
    else:
        raise ValueError(f'Unknown scenic set: {kind}')
    body+=f'<rect width="1080" height="1080" fill="url(#{prefix}-grain)" pointer-events="none"/>'
    return '<g class="world">'+body+'</g>'


def actions(plan, selector, start, length):
    """All animation belongs to this cue's absolute time; seeking never depends on prior frames."""
    out=[]
    def move(target, before, after, at=0, seconds=1):
        import json
        after=dict(after,duration=seconds)
        out.append(f'tl.fromTo("{selector} {target}",{json.dumps(before)},{json.dumps(after)},{start+at});')
    # Camera reveals the place, then moves closer to the story action at the authored beat.
    zoom = 1.32 if plan['set'].startswith('prince_') and plan.get('framing')=='close' else 1.21 if plan['set'] in ('shop','tea','king','stones','decision','merchant') else 1.12
    move('.world',{'scale':1,'x':0,'y':0,'svgOrigin':'540 820'}, {'scale':zoom,'x':plan.get('pan',0),'y':-18,'ease':'none'},seconds=length)
    kind=plan['set']
    # One blink and one authored reaction; no perpetual mouth/gesture loops.
    if kind.startswith('prince_'):
        from prince_scenes import actions as prince_actions
        prince_actions(plan,move,length)
        return out
    from desert_scenes import SETS, actions as desert_actions
    if kind in SETS:
        desert_actions(kind,move,length)
        move('.companion .head',{'rotation':0,'transformOrigin':'50% 90%'},{'rotation':5,'repeat':1,'yoyo':True,'ease':'sine.inOut'},at=length*.4,seconds=.5)
    if kind != 'ruins':
        move('.hero .eye',{'scaleY':1,'transformOrigin':'50% 50%'},{'scaleY':.05,'duration':.09,'repeat':1,'yoyo':True,'ease':'none'},at=length*.38,seconds=.09)
        tilt = 10 if kind in ('market','empty_market') else -7 if kind in ('dream','merchant') else 5
        move('.hero .head',{'rotation':0,'transformOrigin':'50% 90%'},{'rotation':tilt,'ease':'power2.inOut'},at=length*.2,seconds=.65)
        move('.hero .head',{'rotation':tilt,'transformOrigin':'50% 90%'},{'rotation':0,'ease':'power2.inOut'},at=length*.65,seconds=.7)
    if kind in ('king','stones','merchant'):
        listener='.merchant' if kind=='merchant' else '.king'
        move(listener+' .head',{'rotation':0,'transformOrigin':'50% 90%'},{'rotation':6,'ease':'sine.inOut','repeat':1,'yoyo':True},at=length*.45,seconds=.35)
    if kind in ('field','dream','fortune','savings','decision','empty_market','caravan'):
        angle = -24 if kind in ('empty_market','decision') else 20
        move('.hero .left-arm',{'rotation':0,'transformOrigin':'50% 0%'},{'rotation':angle,'ease':'power2.inOut'},at=length*.25,seconds=.75)
        move('.hero .left-arm',{'rotation':angle,'transformOrigin':'50% 0%'},{'rotation':0,'ease':'power2.inOut'},at=length*.7,seconds=.7)
    if kind in ('king','stones','market','empty_market'):
        move('.flags',{'rotation':-3,'transformOrigin':'50% 0%'},{'rotation':3,'ease':'sine.inOut','yoyo':True,'repeat':3},seconds=length/4)
    if kind in ('ruins','caravan'):
        move('.leaves',{'rotation':-1,'transformOrigin':'60% 70%'},{'rotation':1,'ease':'sine.inOut','yoyo':True,'repeat':3},seconds=length/4)
    if kind in ('shop','display','tea','merchant','savings','decision'):
        move('.dust',{'y':0,'opacity':.25},{'y':-25,'opacity':.6,'ease':'none'},seconds=length)
    if kind=='dream':
        move('.treasure',{'opacity':0},{'opacity':1,'ease':'power2.out'},at=length*.42,seconds=1.4)
        move('.child',{'x':0},{'x':28,'ease':'power2.inOut'},at=length*.2,seconds=2)
    if kind=='fortune':
        move('.glow',{'opacity':.05},{'opacity':.55,'ease':'sine.inOut'},at=length*.2,seconds=3)
    if kind in ('king','stones'):
        move('.king .right-arm',{'rotation':0,'transformOrigin':'0% 0%'}, {'rotation':-9,'ease':'power2.inOut'},at=length*.3,seconds=1.2)
    if kind=='stones':
        move('.stones',{'x':-40,'y':0,'opacity':1},{'x':50,'y':0,'opacity':1,'ease':'power2.out'},at=length*.45,seconds=1.3)
    if kind=='market':
        move('.thief',{'x':0},{'x':220,'ease':'power2.in'},at=length*.62,seconds=length*.32)
        move('.purse',{'x':0},{'x':220,'ease':'power2.in'},at=length*.62,seconds=length*.32)
        move('.thief .leg-near',{'rotation':-18,'transformOrigin':'50% 0%'},{'rotation':18,'ease':'sine.inOut','yoyo':True,'repeat':7},at=length*.62,seconds=length*.04)
        move('.thief .leg-far',{'rotation':18,'transformOrigin':'50% 0%'},{'rotation':-18,'ease':'sine.inOut','yoyo':True,'repeat':7},at=length*.62,seconds=length*.04)
    if kind=='empty_market':
        move('.hero',{'y':0},{'y':12,'ease':'power2.out'},at=length*.15,seconds=1.5)
    if kind=='shop':
        move('.cloth',{'x':-5,'y':0},{'x':8,'y':-4,'ease':'sine.inOut','yoyo':True,'repeat':3},at=length*.12,seconds=length*.14)
        move('.hero .right-arm',{'rotation':0,'transformOrigin':'0% 0%'},{'rotation':-3,'ease':'sine.inOut','repeat':3,'yoyo':True},at=length*.12,seconds=length*.14)
    if kind=='display':
        move('.display',{'y':45,'opacity':0},{'y':0,'opacity':1,'ease':'power2.out'},at=length*.28,seconds=1.8)
    if kind=='tea':
        move('.pour',{'opacity':0},{'opacity':1,'ease':'power1.out'},at=length*.2,seconds=.4)
        move('.pour',{'opacity':1},{'opacity':0,'ease':'power1.in'},at=length*.53,seconds=.5)
        move('.steam',{'y':12,'opacity':0},{'y':-18,'opacity':.7,'ease':'sine.out'},at=length*.4,seconds=length*.5)
    if kind=='merchant':
        move('.vision',{'opacity':0,'y':20},{'opacity':1,'y':0,'ease':'power2.out'},at=length*.23,seconds=1.8)
    if kind=='savings':
        move('.coins',{'opacity':0,'y':-35},{'opacity':1,'y':0,'ease':'power2.out'},at=length*.25,seconds=1.2)
    if kind=='decision':
        move('.stones',{'opacity':0},{'opacity':1,'ease':'power2.out'},at=length*.22,seconds=1)
    if kind=='caravan':
        move('.caravan',{'x':-35},{'x':55,'ease':'none'},seconds=length)
    return out
