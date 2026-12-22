import { smooth, lerp } from './util.js';

const neutral={brow:[0,0],sad:0,smile:0,angry:0,surprise:0,tears:0};
const presets={neutral, happy:{smile:1,brow:[-.12,.12]}, sad:{sad:1,brow:[-.4,.4]},
  worried:{sad:.8,brow:[-.45,.45]}, ashamed:{sad:.7,brow:[-.35,.35]},
  angry:{angry:1,brow:[.5,-.5]},surprised:{surprise:1},
  doubt:{brow:[.1,-.3]},confused:{brow:[-.25,.4],sad:.25}};
const face=name=>({...neutral,...presets[name]});
export function expressionAt(actions,t,mood='neutral',tears=false) {
  let result=face(mood);
  for(const a of actions) {
    if(!a.emotion)continue;
    const start=a.t0+(a.reaction_delay||0),end=a.hold??a.t1+.6;
    const w=smooth((t-start)/.28)*(1-smooth((t-end)/.35));
    if(!w)continue;
    const target=face(a.emotion);target.tears=(a.tears??tears)&&a.emotion==='sad'?1:0;
    result={...Object.fromEntries(['sad','smile','angry','surprise','tears'].map(k=>[k,lerp(result[k],target[k],w)])),
      brow:result.brow.map((v,i)=>lerp(v,target.brow[i],w))};
  }
  return result;
}
