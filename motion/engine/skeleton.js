// Shared anatomical geometry. Ground contact moves the pelvis, never shortens a bone.
import { footPlan } from './gait.js';
export const DIM = Object.freeze({ thigh: 66, shin: 64, upper: 54, fore: 50, torso: 116, neck: 7, head: 37 });
// The floor mark is the bottom of the shoe outline, not the ankle joint.
export const FOOT = Object.freeze({ sole: 10.5, halfAnkle: 6.5, outline: 3 });
export const ACTOR_HEIGHT = FOOT.sole + DIM.thigh + DIM.shin + DIM.torso + DIM.neck + DIM.head * 1.92;
export function legOutline(leg, scale=1) {
  const normal=(a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy);return [-dy/d,dx/d];};
  const a=normal(leg[0],leg[1]),b=normal(leg[1],leg[2]);
  const d=Math.hypot(a[0]+b[0],a[1]+b[1])||1, knee=[(a[0]+b[0])/d,(a[1]+b[1])/d];
  const offsets=[a.map(v=>v*9*scale),knee.map(v=>v*9*scale),b.map(v=>v*FOOT.halfAnkle*scale)];
  return [...leg.map((p,i)=>add(p,offsets[i])),...leg.map((p,i)=>add(p,offsets[i],-1)).reverse()];
}
export const legSupport = (leg, scale=1) => Math.max(...legOutline(leg,scale).map(p=>p[1]+1.4*scale),leg[2][1]+FOOT.sole*scale);
const add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k];

// Two-bone reach with a stable elbow side. Unreachable targets clamp, never stretch a bone.
export function reachLimb(base,target,upper,fore,facing) {
  const dx=target[0]-base[0],dy=target[1]-base[1],requested=Math.hypot(dx,dy);
  const d=Math.max(Math.abs(upper-fore)+1e-5,Math.min(upper+fore,requested));
  const ux=requested>1e-8?dx/requested:facing,uy=requested>1e-8?dy/requested:0;
  const along=(upper*upper-fore*fore+d*d)/(2*d),height=Math.sqrt(Math.max(0,upper*upper-along*along));
  return [base,[base[0]+ux*along-uy*height*facing,base[1]+uy*along+ux*height*facing],
    [base[0]+ux*d,base[1]+uy*d]];
}
export const reachArm=(base,target,facing,scale=1)=>reachLimb(base,target,DIM.upper*scale,DIM.fore*scale,facing);

export function skeleton(at, p, scale = 1) {
  const F = at.facing, lean = p.lean * F;
  const u = [Math.sin(lean), -Math.cos(lean)], n = [-u[1], u[0]];
  const limb = (base, angles, l1, l2) => {
    const [a, b] = angles;
    const knee = [base[0] + Math.sin(a) * F * l1 * scale, base[1] + Math.cos(a) * l1 * scale];
    return [base, knee, [knee[0] + Math.sin(a + b) * F * l2 * scale, knee[1] + Math.cos(a + b) * l2 * scale]];
  };
  // Generic crouches bend the knees; authored seated/kneeling angles already supply the bend.
  const legAngles = angles => {
    if (Math.abs(angles[0]) < 0.5 && Math.abs(angles[1]) < 0.5 && p.crouch > 0.01) {
      const bend = Math.acos(1 - Math.min(0.85, p.crouch) * 0.8);
      return [angles[0] + bend, angles[1] - 2 * bend];
    }
    return angles;
  };
  const backAngles = legAngles(p.lR), frontAngles = legAngles(p.lL);
  const legAt = (hip, angles, side) => limb(add(hip, n, side * F * 11 * scale), angles, DIM.thigh, DIM.shin);
  const support = Math.max(legSupport(legAt([0, 0], backAngles, -1),scale), legSupport(legAt([0, 0], frontAngles, 1),scale));
  const hip = [at.x, at.y - support];
  let legBack,legFront,contacts;
  if(at.journey&&at.journey.distance>1e-7) {
    contacts=footPlan(at.journey,scale,DIM,FOOT.sole);
    hip[1]=at.y-(FOOT.sole+(DIM.thigh+DIM.shin)*Math.cos(.07))*scale;
    for(const [name,side] of [['back',-1],['front',1]]) {
      const base=add(hip,n,side*F*11*scale),target=contacts[name].ankle;
      const dx=target[0]-base[0],reach=(DIM.thigh+DIM.shin)*scale-1e-5;
      hip[1]=Math.max(hip[1],target[1]-Math.sqrt(Math.max(0,reach*reach-dx*dx))-(base[1]-hip[1]));
    }
    const solve=(name,side)=>reachLimb(add(hip,n,side*F*11*scale),contacts[name].ankle,DIM.thigh*scale,DIM.shin*scale,-F);
    legBack=solve('back',-1);legFront=solve('front',1);
  }
  const rest=p.support;
  if(rest?.weight>0) {
    const w=rest.weight;
    hip[0]+=(rest.x-hip[0])*w;
    if(rest.kind==='seat'||rest.kind==='bed') {
      const q=rest.recline||0;
      hip[1]+=(rest.y-(18+12*q)*scale-hip[1])*w;
      const seated=(angles,side)=>{
        const base=add(hip,n,side*F*11*scale),natural=limb(base,angles,DIM.thigh,DIM.shin)[2];
        const step=68+side*5;
        const target=[rest.x+F*(step+(120+side*4-step)*q)*scale,
          (rest.floor-FOOT.sole*scale)*(1-q)+(rest.y-FOOT.sole*scale)*q-Math.sin(Math.PI*q)**2*20*scale];
        return reachLimb(base,[natural[0]+(target[0]-natural[0])*w,target[1]],DIM.thigh*scale,DIM.shin*scale,-F);
      };
      legBack=seated(backAngles,-1);legFront=seated(frontAngles,1);
    }
  }
  legBack ||= legAt(hip,backAngles,-1);legFront ||= legAt(hip,frontAngles,1);
  // Breathing and gait bob compress the upper body; planted feet stay on their floor mark.
  const torso = DIM.torso - (p.bob || 0);
  const neckB = add(hip, u, torso * scale);
  const sh = add(hip, u, torso * 0.88 * scale);
  sh[1] -= (p.shrug || 0) * 5 * scale;
  const armAt = (angles, side) => {
    const base=add(sh,n,side*F*23*scale);
    let target=p.handTargets?.[side===1?'front':'back'];
    if(!target&&['seat','bed'].includes(rest?.kind)&&rest.weight>0) {
      const natural=limb(base,[angles[0]+p.lean,angles[1]],DIM.upper,DIM.fore)[2];
      const q=rest.recline||0;
      const lap=[hip[0]+F*(43+side*5-68*q)*scale,hip[1]-8*scale];
      target=natural.map((v,i)=>v+(lap[i]-v)*rest.weight);
    }
    const bend=p.handTargets?.[side===1?'front':'back']?F:side*F;
    return target?reachArm(base,target,bend,scale):limb(base,[angles[0]+p.lean,angles[1]],DIM.upper,DIM.fore);
  };
  const ang = lean + (p.headDrop * 0.6 + p.head * 0.2) * F;
  const hc = [neckB[0] + Math.sin(ang) * (DIM.neck + DIM.head * 0.92) * scale,
    neckB[1] - Math.cos(ang) * (DIM.neck + DIM.head * 0.92) * scale];
  const result={hip,neckB,sh,u,n,hc,legBack,legFront,armBack:armAt(p.aR,-1),armFront:armAt(p.aL,1),contacts};
  return result;
}
