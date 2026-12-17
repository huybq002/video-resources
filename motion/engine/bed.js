// A physical bed action has two stages: sit on the edge, then lower the torso/lift the feet.
// Reverse the same path to rise; absolute-time sampling makes seeks and workers identical.
import {clamp} from './util.js';
export const BED_TRANSITION=2.4;
export const BED_SEAT=.85;
const eased=x=>{x=clamp(x);return x*x*x*(10+x*(-15+6*x));};
export function bedPhase(t,action) {
  const elapsed=t<action.t1?t-action.t0:BED_TRANSITION-(t-action.t1);
  return {weight:eased(elapsed/BED_SEAT),recline:eased((elapsed-BED_SEAT)/(BED_TRANSITION-BED_SEAT))};
}
