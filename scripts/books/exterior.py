"""Original exterior scenery for the Alchemist example; coordinates in a 1080 square."""


def jar(x, y, scale=1):
    return f'<g transform="translate({x} {y}) scale({scale})"><ellipse rx="28" ry="7" fill="#655642" opacity=".2"/><path d="M-12 -64H12V-51Q38 -32 24 -6Q0 7 -24 -6Q-38 -32 -12 -51Z" fill="#ac7658"/><path d="M-14 -63H14M-22 -25H22" stroke="#d2a580" stroke-width="4"/></g>'


def town():
    # Distant coast and roofs remain behind the market architecture.
    result='<g class="background-detail"><path d="M0 435Q280 310 580 400Q850 290 1080 360V580H0Z" fill="#819f99"/><path d="M0 475Q250 450 480 490H1080V580H0Z" fill="#749ea2"/><path d="M460 495H620L600 510H480Z" fill="#586d69"/><path d="M535 495V414L575 480H540" fill="#ddd0a6" stroke="#6e786a" stroke-width="3"/>'
    for x, y, w in [(60,350,120),(220,390,90),(400,410,80),(570,365,110),(770,330,140),(960,380,100)]:
        result+=f'<path d="M{x} 540V{y}H{x+w}V540" fill="#d7c5a0"/><path d="M{x-5} {y}H{x+w+5}" stroke="#a18c6c" stroke-width="7"/>'
        for xx in range(x+15,x+w-10,30):
            result+=f'<path d="M{xx} {y+28}V{y+52}" stroke="#82948a" stroke-width="9"/>'
    return result+'</g>'


def street_details(closed=False):
    result='<g class="street-detail">'
    for x,y in [(55,590),(285,550),(730,560),(940,620)]:
        result+=f'<path d="M{x} {y}V{y-130}Q{x+38} {y-180} {x+76} {y-130}V{y}Z" fill="#6b6b59"/><path d="M{x+38} {y-156}V{y}M{x+8} {y-92}H{x+68}" stroke="#a58a62" stroke-width="4"/><circle cx="{x+50}" cy="{y-55}" r="4" fill="#c4af79"/>'
    for x,y in [(48,280),(275,365),(700,305),(930,210)]:
        result+=f'<path d="M{x-12} {y-17}H{x-27}V{y+47}H{x-12}M{x+40} {y-17}H{x+55}V{y+47}H{x+40}" fill="#789184"/><path d="M{x-30} {y+55}H{x+58}" stroke="#e0c69e" stroke-width="9"/>'
        result+=f'<path d="M{x+5} {y+56}V{y+76}H{x+35}V{y+56}" fill="#99664e"/><path d="M{x+10} {y+54}Q{x-8} {y+18} {x+15} {y+37}Q{x+39} {y+13} {x+29} {y+56}" fill="#6f8868"/>'
    result+='<path d="M90 650V600H135V650M100 600V584H125V600" fill="#6f6955"/><path d="M97 612H128V640H97Z" fill="#e1bb78"/><path d="M90 585V560H135" stroke="#6f6955" stroke-width="5" fill="none"/>'
    # Paving follows the perspective rather than making a flat grid.
    for y,spread in [(720,90),(790,150),(885,240),(1000,340)]:
        result+=f'<path d="M{540-spread} {y}H{540+spread}M{540-spread-65} {y+14}H{540-spread-20}" stroke="#ad8f6c" stroke-width="3" opacity=".6"/>'
    result+=jar(52,890,.85)+jar(1005,965,1.15)
    result+='<g class="awning"><path d="M330 515L510 500L548 553L326 565Z" fill="#68857b"/><path d="M345 514L370 561M396 509L425 557M450 505L482 555" stroke="#c6bc94" stroke-width="15"/><path d="M330 566V672M537 555V660" stroke="#7d6e50" stroke-width="5"/></g>'
    if closed:
        result+='<path d="M18 600L310 590V815H18ZM710 590H1005V815H710Z" fill="#8d7960"/><path d="M35 615L295 795M295 610L35 795M730 610L985 795M985 610L730 795" stroke="#a8916f" stroke-width="9"/>'
    else:
        result+='<path d="M335 664H530V680H335Z" fill="#897155"/>'
        for x in range(350,525,32):
            result+=f'<path d="M{x} 660V629H{x+21}V660Z" fill="#b4915b"/><path d="M{x-2} 630Q{x+10} 615 {x+23} 630" fill="#a27449"/>'
    return result+'</g>'


def ruin_details():
    result='<g class="ruin-detail" fill="none" stroke="#a19477" stroke-width="4"><path d="M8 455H55M12 525H55M12 595H55M240 440H310M240 510H310M245 580H315M455 350H555M450 420H570M455 500H575M470 580H580M500 300V350M520 420V500"/><path d="M175 275L195 292L180 335M475 660L490 700L473 730" stroke="#534f45"/></g>'
    result+='<path d="M40 828H280L325 853H40ZM75 853H300L340 878H75Z" fill="#8a836a"/><path d="M260 815Q300 765 290 695M287 760L257 733M285 733L316 704" stroke="#69785c" stroke-width="9" fill="none"/>'
    for x,y in [(60,978),(315,1020),(900,1040),(1020,900)]:
        result+=f'<path d="M{x} {y}l-12 -28l18 12l9 -33l4 34l20 -14l-12 29" fill="#536f57"/>'
    result+='<path d="M420 970L650 1010L690 965L460 928Z" fill="#9a8059"/><path d="M449 951L655 990M468 943L668 982" stroke="#c0a378" stroke-width="5"/>'
    return result


def pasture():
    result='<g class="pasture-detail"><path d="M60 685Q120 565 155 681M75 670Q130 530 175 668" fill="#637d65"/><path d="M125 670V748" stroke="#7d7654" stroke-width="17"/><path d="M780 670L900 585L1000 670V733H780Z" fill="#c2b58e"/><path d="M760 670L900 570L1020 670Z" fill="#9a7758"/><path d="M865 733V678H910V733" fill="#6a715b"/>'
    result+='<path d="M0 782Q450 700 1080 790" stroke="#a19a7b" stroke-width="23" fill="none"/><path d="M0 776Q450 694 1080 784" stroke="#b7ae88" stroke-width="7" fill="none"/>'
    for x in range(20,1080,85):
        y=1040+(x%3)*10
        result+=f'<path class="grass" d="M{x} {y}q-12 -35 -22 -43m22 43q2 -45 17 -56m-17 56q20 -27 29 -28" stroke="#778860" stroke-width="4" fill="none"/>'
    result+='<path d="M60 1035L95 1015L130 1045L104 1062Z" fill="#aba07f"/>'
    return result+'</g>'


def desert():
    result='<g class="desert-detail"><path d="M0 665Q230 600 420 675M600 670Q880 565 1080 650M30 825Q300 720 490 815" stroke="#eed3a0" stroke-width="5" opacity=".6" fill="none"/>'
    result+='<path d="M755 655L850 553L945 655Z" fill="#8a8065"/><path d="M850 553L869 655H945Z" fill="#a99c79"/><path d="M840 655V605L872 655" fill="#4e625b"/>'
    result+=jar(933,678,.45)
    result+='<path d="M955 672V639H996V672Z" fill="#a58156"/><path d="M973 640V672" stroke="#d9bb83" stroke-width="4"/>'
    for x,y in [(160,1020),(580,960),(890,1010),(1000,910)]:
        result+=f'<path d="M{x} {y}l-10 -26m10 26l11 -33m-11 33l26 -12" stroke="#9c9568" stroke-width="4"/><ellipse cx="{x+25}" cy="{y+14}" rx="18" ry="5" fill="#b4986c"/>'
    for x,y in [(370,990),(420,963),(470,944),(520,920),(570,897)]:
        result+=f'<path d="M{x} {y}l10 -3m6 11l10 -3" stroke="#a58a61" stroke-width="4"/>'
    return result+'</g>'


def shopfront():
    # Hilltop terrace: a street and harbour below, shop threshold and glass window above.
    result=town()+'<path d="M0 710L1080 650V1080H0Z" fill="#bc9d74"/><path d="M0 850L180 800L320 840L490 810" stroke="#dec299" stroke-width="5" fill="none"/>'
    result+='<path d="M0 25H1080V680H0Z" fill="#cbb28b"/><path d="M25 45H1055V85H25Z" fill="#b39369"/><path d="M80 665V190H600V665Z" fill="#49656b"/><path d="M105 635V215H570V635Z" fill="#809d96"/><path d="M330 215V635M105 420H570" stroke="#b79b6f" stroke-width="12"/><path d="M125 240L275 225L125 390M350 440L550 435L350 600" fill="#dce5c9" opacity=".22"/>'
    result+='<path d="M710 680V260Q825 110 950 260V680Z" fill="#8b775c"/><path d="M745 680V280Q825 165 915 280V680Z" fill="#46616a"/><path d="M735 680H935V705H735Z" fill="#ead0a3"/>'
    result+='<g class="awning"><path d="M35 170H1000L1040 240H5Z" fill="#647f77"/><path d="M80 170L60 240M220 170L210 240M360 170V240M500 170L510 240M640 170L665 240M780 170L815 240M920 170L965 240" stroke="#c8ba8d" stroke-width="35"/></g>'
    for y in [390,555]:
        result+=f'<path d="M115 {y}H565" stroke="#ae9168" stroke-width="9"/>'
        for x in [160,245,410,510]:
            result+=f'<path d="M{x} {y-70}l-18 32l8 32h20l8 -32Z" fill="#b1d2c8" stroke="#e3edcf" stroke-width="2"/>'
    # Open right-hand side of the terrace reveals the hilltop position, not another wall.
    result+='<svg x="690" y="280" width="390" height="410" viewBox="0 160 1080 440" preserveAspectRatio="xMidYMid slice"><rect x="0" y="160" width="1080" height="440" fill="#b4cfc2"/>'+town()+'</svg>'
    result+='<path d="M680 280V700M680 700H1080M700 610H1080M710 610V700M820 610V700M930 610V700M1040 610V700" stroke="#b5966c" stroke-width="13" fill="none"/>'
    result+=jar(1000,830,1.25)+'<path d="M990 758Q940 660 975 640M995 755Q1030 645 1050 670" stroke="#6b8565" stroke-width="10" fill="none"/>'
    return result
