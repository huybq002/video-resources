// Pure scene evaluation: no previous frame state, so cuts, seeks and workers agree.
import { skeleton } from './skeleton.js';
import { smooth, lerp, clamp } from './util.js';

export const PROP_GRIPS=Object.freeze({bag:[.5,.09],cup:[.65,.48],coin:[.5,.5],
  bread:[.5,.5],ring:[.5,.55],lantern:[.5,.08],jar:[.5,.3],stick:[.5,.5]});
const hand=(f,name='front')=>f.joints[name==='back'?'armBack':'armFront'][2];
const blend=(a,b,u)=>[lerp(a[0],b[0],u),lerp(a[1],b[1],u)];
export const holderAt=(p,t)=>(p.held||[]).find((h,i,all)=>t>=h.t0&&(t<h.t1||(i===all.length-1&&t===h.t1)));

export function propState(p,frames,t) {
  if((p.from!=null&&t<p.from)||(p.until!=null&&t>p.until))return {visible:false};
  const hold=holderAt(p,t),owner=hold?.who||p.follow?.who;
  if(owner&&(!frames[owner]||!frames[owner].visible))return {visible:false,owner};
  if(hold) {
    const f=frames[owner],pt=hand(f,hold.hand),scale=p.scale_with_actor?f.scale:1;
    return {visible:true,owner,hand:hold.hand||'front',anchor:p.grip||PROP_GRIPS[p.prop]||[.5,.5],
      x:pt[0]+(hold.dx||0)*f.scale,y:pt[1]+(hold.dy||0)*f.scale,s:(p.s??.5)*scale,rot:p.rot??0};
  }
  if(p.follow) {
    const f=frames[owner];
    return {visible:true,owner,anchor:[.5,.5],x:f.at.x+(p.follow.dx||0)*f.at.facing,
      y:f.at.y+(p.follow.dy||0),s:p.s??.5,rot:p.rot??0,flip:p.follow.flip?f.at.facing:1};
  }
  return {visible:true,anchor:[.5,.5],x:p.x,y:p.y,s:p.s??.5,rot:p.rot??0};
}

export function stageFrame(scene,actors,t,hidden=[]) {
  const frames={};
  for(const [id,a] of Object.entries(actors)) {
    const f=a.sample(t,...a.home,a.s);
    f.visible=!hidden.includes(id)&&!(scene.enter?.[id]!=null&&t<scene.enter[id])&&!(scene.exit?.[id]!=null&&t>scene.exit[id]);
    frames[id]=f;
  }
  for(const transfer of scene.transfers||[]) {
    if(t<transfer.t0||t>transfer.t1)continue;
    const point=transfer.point;
    const w=t<=transfer.contact?smooth((t-transfer.t0)/(transfer.contact-transfer.t0)):
      1-smooth((t-transfer.contact)/(transfer.t1-transfer.contact));
    for(const [id,name] of [[transfer.from,transfer.fromHand||'front'],[transfer.to,transfer.toHand||'front']]) {
      const f=frames[id];if(!f)continue;
      f.p.handTargets={...f.p.handTargets,[name]:blend(hand(f,name),point,w)};
      f.joints=skeleton(f.at,f.p,f.scale);
    }
  }
  const props=Object.fromEntries((scene.props||[]).map(p=>[p.id,propState(p,frames,t)]));
  // Authored attention only; hidden actors still have freshly evaluated positions for reverse angles.
  for(const cue of scene.attention||[]) {
    if(t<cue.t0||t>cue.t1)continue;
    const f=frames[cue.who];if(!f)continue;
    const target=Array.isArray(cue.target)?cue.target:frames[cue.target]?.joints.hc||
      (props[cue.target]?.visible?[props[cue.target].x,props[cue.target].y]:null);
    if(!target)continue;
    const w=smooth((t-cue.t0)/.22)*smooth((cue.t1-t)/.22),head=f.joints.hc;
    f.gaze={x:clamp((target[0]-head[0])/140,-1,1)*w,y:clamp((target[1]-head[1])/130,-1,1)*w};
  }
  return {frames,props};
}
