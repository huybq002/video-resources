// Distance-driven steps. A stance foot stays at one WORLD point; only the swing foot moves.
import { clamp, smooth, lerp } from './util.js';

export function stepCount(distance,run,scale=1) {
  return Math.max(2,Math.ceil(distance/((run?56:40)*scale)/2)*2);
}

export function footPlan(journey,scale,dimensions,sole) {
  const {from,to,progress,run}=journey,dx=to[0]-from[0],dy=to[1]-from[1],distance=Math.hypot(dx,dy);
  const facing=Math.abs(dx)>1e-8?Math.sign(dx):journey.facing;
  const steps=stepCount(distance,run,scale),q=clamp(progress)*steps;
  const index=Math.min(steps-1,Math.floor(q)),u=Math.min(1,q-index);
  const offset=(11+(dimensions.thigh+dimensions.shin)*Math.sin(.07))*scale;
  const landing=(j,side)=>{
    const fraction=j<0?0:j>=steps-2?1:(j+1+.35)/steps;
    return [from[0]+dx*fraction+side*facing*offset,from[1]+dy*fraction-sole*scale];
  };
  const result={steps,index,phase:u};
  for(const [name,side,parity] of [['front',1,0],['back',-1,1]]) {
    if(progress>=1){result[name]={ankle:landing(steps-1,side),planted:true};continue;}
    const swinging=index%2===parity,last=swinging?index-2:index-1;
    const start=landing(last,side),end=landing(index,side),w=smooth(u);
    const ankle=swinging?[lerp(start[0],end[0],w),lerp(start[1],end[1],w)-Math.sin(Math.PI*u)**2*(run?30:17)*scale]:start;
    result[name]={ankle,planted:!swinging||u<1e-8||u>1-1e-8};
  }
  return result;
}
