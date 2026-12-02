// Architectural and set details, drawn into existing parallax layers with paper.js.
// Keep the acting area clear; furniture and greenery frame the story instead of covering faces.
export const SCENERY = {
  chair: ({P,style},e) => {
    const {x,y,w=90,floor=930,facing=1}=e,F=facing;
    const rect=(a,b,c,d,color)=>style(new P.Path.Rectangle([Math.min(a,a+c),b],[Math.abs(c),d]),color,2.5);
    rect(x-F*38,y-145,F*12,145,e.frame||'#725c47');
    rect(x-F*34,y-136,F*64,105,e.color||'#9caa91');
    rect(x-F*34,y,F*(w+34),12,e.color||'#9caa91');
    for(const xx of [x-F*26,x+F*(w-12)])rect(xx,y+12,F*8,floor-y-12,e.frame||'#725c47');
  },
  daybed: ({P,style},e) => {
    const {x,y,w=500,floor=930}=e,left=x-w/2;
    style(new P.Path.Rectangle([left-8,y+12],[w+16,18]),e.frame||'#80644d',3);
    for(const xx of [left+12,left+w-24])style(new P.Path.Rectangle([xx,y+30],[12,floor-y-30]),e.frame||'#80644d',2);
    style(new P.Path.Rectangle({point:[left,y],size:[w,20],radius:8}),e.color||'#c3b6a2',3);
    style(new P.Path.Line([left+8,y+11],[left+w-8,y+11]),null,1).opacity=.25;
  },
  bookcase: ({P,style},e) => {
    const {x,y,w=260,h=350}=e;
    const rect=(xx,yy,ww,hh,c,sw=2)=>style(new P.Path.Rectangle([xx,yy],[ww,hh]),c,sw);
    rect(x+10,y-h+10,w,h,'#a38b6a',0).opacity=0.2;
    rect(x,y-h,w,h,e.color||'#806248',3);rect(x+14,y-h+12,w-28,h-24,'#493e35',1);
    for(let row=0;row<4;row++) {
      const sy=y-h+18+row*(h-28)/4;
      for(let j=0;j<7;j++) {const bh=34+((j*17+row*23)%34);rect(x+23+j*(w-44)/7,sy+(h-28)/4-bh-9,(w-48)/7-4,bh,['#68847c','#c8a36b','#ad7059','#768397','#d7c5a5'][(j+row)%5],1);}
      rect(x+10,sy+(h-28)/4-7,w-20,9,'#b18c61',2);
    }
  },
  desk_items: ({P,style},e) => {
    const {x,y}=e;
    style(new P.Path({segments:[[x,y],[x+83,y],[x+94,y+19],[x+5,y+19]],closed:true}),'#f4edda',1.5);
    for(let i=0;i<3;i++)style(new P.Path.Line([x+15,y+5+i*4],[x+65,y+5+i*4]),null,1).opacity=0.3;
    style(new P.Path.Rectangle([x+108,y-30],[25,40]),'#637e77',2);
    for(let i=0;i<3;i++) style(new P.Path.Line([x+115+i*6,y-15],[x+109+i*9,y-63+i*7]),null,3).strokeColor=['#a87550','#4c6b80','#d1ad61'][i];
    style(new P.Path.Line([x+181,y+8],[x+181,y-88]),null,8).strokeColor='#554d45';
    style(new P.Path.Line([x+181,y-88],[x+151,y-113]),null,7).strokeColor='#554d45';
    style(new P.Path({segments:[[x+124,y-119],[x+162,y-119],[x+179,y-93],[x+107,y-93]],closed:true}),'#d3b274',2);
    style(new P.Path.Ellipse({center:[x+181,y+8],radius:[27,7]}),'#5f584f',2);
  },
  wall_clock: ({P,style},e) => {
    const {x,y,r=42}=e;
    style(new P.Path.Circle([x+3,y+5],r),'#79644b',0).opacity=0.18;
    style(new P.Path.Circle([x,y],r),'#f4edda',4);
    for(let i=0;i<12;i++){const a=i*Math.PI/6;style(new P.Path.Line([x+Math.sin(a)*r*.78,y-Math.cos(a)*r*.78],[x+Math.sin(a)*r*.90,y-Math.cos(a)*r*.90]),null,2);}
    style(new P.Path.Line([x,y],[x-r*.4,y-r*.2]),null,4);style(new P.Path.Line([x,y],[x+r*.2,y-r*.62]),null,3);
    style(new P.Path.Circle([x,y],3),'#5a4c40',0);
  },
  sunbeam: ({P,style},e) => {
    const {x,y,w=240,h=500}=e;
    const beam=style(new P.Path({segments:[[x,y],[x+w,y],[x+w+h*.7,y+h],[x+h*.35,y+h]],closed:true}),e.color||'#fff0bb',0);beam.opacity=e.alpha??0.16;
  },
  townhouse: ({P,style},e) => {
    const {x,y,w=400,h=530}=e;
    const rect=(xx,yy,ww,hh,c,sw=2)=>style(new P.Path.Rectangle([xx,yy],[ww,hh]),c,sw);
    rect(x+16,y-h+12,w,h,'#5c635e',0).opacity=0.12;
    rect(x,y-h,w,h,e.wall||'#c8bba3',3);
    style(new P.Path({segments:[[x-18,y-h],[x+w*.45,y-h-115],[x+w+20,y-h]],closed:true}),e.roof||'#716963',3);
    for(let j=1;j<5;j++) {
      const u=j*18/115, left=x-18+(w*.45+18)*u, right=x+w+20-(w*.55+20)*u;
      style(new P.Path.Line([left+5,y-h-j*18],[right-5,y-h-j*18]),null,1).opacity=0.18;
    }
    rect(x-6,y-h+9,w+12,13,'#e9dcc1',1);
    for(let r=0;r<2;r++)for(let c=0;c<2;c++){
      const wx=x+w*(.14+c*.46),wy=y-h+58+r*h*.31,ww=w*.22,hh=h*.19;
      rect(wx-7,wy-7,ww+14,hh+14,'#e6d9bf');rect(wx,wy,ww,hh,e.glass||'#8fadb6');
      const reflection=style(new P.Path({segments:[[wx+5,wy+4],[wx+ww*.45,wy+4],[wx+ww*.8,wy+hh-5],[wx+ww*.5,wy+hh-5]],closed:true}),'#fff1d0',0);reflection.opacity=.16;
      if((r+c)%2===0){rect(wx+3,wy+3,ww*.16,hh-6,'#d3c5ab',0).opacity=.7;rect(wx+ww*.81,wy+3,ww*.16,hh-6,'#d3c5ab',0).opacity=.7;}
      style(new P.Path.Line([wx+ww/2,wy],[wx+ww/2,wy+hh]),null,3).strokeColor='#e6d9bf';
      style(new P.Path.Line([wx,wy+hh*.52],[wx+ww,wy+hh*.52]),null,3).strokeColor='#e6d9bf';
      rect(wx-10,wy+hh+3,ww+20,9,'#8e7d69');
      if(r===0){rect(wx-2,wy+hh+10,ww+4,17,'#9b6c51');for(let j=0;j<5;j++)style(new P.Path.Circle([wx+7+j*ww/5,wy+hh+8],8),'#6d895a',1);}
    }
    const dx=x+w*.42,dy=y-h*.30,dw=w*.23;
    rect(dx-8,dy-8,dw+16,h*.30+8,'#e7d6b7');rect(dx,dy,dw,h*.30,e.door||'#536b65',3);
    rect(dx+9,dy+16,dw-18,h*.11,'#94aaa7');rect(dx+9,dy+h*.16,dw-18,h*.10,e.door||'#536b65');
    style(new P.Path.Circle([dx+dw*.82,dy+h*.16],3),'#d8bb78',1);
    rect(dx-13,y-4,dw+26,10,'#bcb5a7');rect(dx-24,y+6,dw+48,10,'#aba99e');
    style(new P.Path.Line([x+w-10,y-h+24],[x+w-10,y-5]),null,5).strokeColor='#8d8a7d';
    rect(x+w*.72,y-h-85,26,80,'#ad8b71');
  },
  paving: ({P,style,rnd},e) => {
    const top=e.y??790;
    style(new P.Path.Rectangle([0,top],[1920,1080-top]),e.color||'#b5b0a1',0);
    let y=top,row=0;
    while(y<1080){const h=9+(y-top)*.12,w=h*3.4;for(let x=-w;x<1920;x+=w){const xx=x+(row%2)*w*.5;const p=style(new P.Path.Rectangle([xx+2,y+2],[w-4,h-3]),row%3===0?'#c4c0b3':'#b7b4a8',1);p.strokeColor='#918d80';p.opacity=.8;}y+=h;row++;}
  },
  gardenbed: ({P,style,rnd},e) => {
    const {x,y,w=320,h=90}=e;
    style(new P.Path.Ellipse({center:[x+w/2,y],radius:[w/2,h/2]}),'#776748',2);
    for(let i=0;i<25;i++){const xx=x+rnd()*w,yy=y-h*.25+rnd()*h*.5;
      style(new P.Path.Ellipse({center:[xx,yy-20-rnd()*25],radius:[10+rnd()*18,18+rnd()*12]}),['#66855a','#7e985f','#56764f'][i%3],1);
      if(i%3===0){const c=[xx,yy-35];style(new P.Path.Circle(c,5),e.flower||'#d4ab79',0);}
    }
  },
  courtyard_wall: ({P,style},e) => {
    const {x,y,w=650,h=280}=e;
    style(new P.Path.Rectangle([x,y-h],[w,h]),e.color||'#baa98e',3);
    for(let r=0;r<h/38;r++)for(let c=0;c<w/90;c++){
      const xx=x+c*90+(r%2)*45;if(xx+86>x+w)continue;
      const p=style(new P.Path.Rectangle([xx+2,y-h+r*38+3],[86,32]),null,1);p.strokeColor='#8b806c';p.opacity=.35;
    }
    style(new P.Path.Rectangle([x-8,y-h-14],[w+16,18]),'#d8c8a9',2);
  },
};
