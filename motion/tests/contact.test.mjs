import test from 'node:test';
import assert from 'node:assert/strict';
import {Actor} from '../engine/rig.js';
import {DIM,FOOT,legSupport} from '../engine/skeleton.js';
const d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const near=(a,b,e=1e-5)=>assert.ok(Math.abs(a-b)<e,`${a} != ${b}`);
function bones(s,scale) {
 for(const [limb,a,b] of [[s.legFront,66,64],[s.legBack,66,64],[s.armFront,54,50],[s.armBack,54,50]]) {
  near(d(limb[0],limb[1]),a*scale);near(d(limb[1],limb[2]),b*scale);
 }
}
test('walk/run stance feet stay fixed in world space, including mirrored/scaled/depth paths',()=>{
 for(const verb of ['walk','run'])for(const facing of [-1,1])for(const scale of [.5,1,1.5])for(const dy of [0,-90]) {
  const a=new Actor('gait',{facing},[{verb,t0:1,t1:5,to:[960+facing*400,930+dy]}],[]);
  const planted={};
  for(let t=1;t<5;t+=.007) {
   const f=a.sample(t,960,930,scale),s=f.joints;bones(s,scale);
   for(const [name,limb] of [['front',s.legFront],['back',s.legBack]]) {
    const c=s.contacts[name];near(d(limb[2],c.ankle),0);
    if(c.planted) {
     const key=`${name}:${s.contacts.index}`;
     if(planted[key])near(d(planted[key],limb[2]),0);
     planted[key]=limb[2];
    }
   }
  }
  const before=a.sample(5-1e-7,960,930,scale).joints,after=a.sample(5+1e-7,960,930,scale).joints;
  for(const name of ['legBack','legFront'])near(d(before[name][2],after[name][2]),0,.001);
  a.g.destroy();a.view.destroy();
 }
});
test('supported sitting keeps soles on floor through entry/exit and pelvis on cushion at rest',()=>{
 for(const facing of [-1,1])for(const scale of [.65,1,1.4]) {
  const r={kind:'seat',x:960,y:930-56.5*scale,floor:930,w:100*scale};
  const a=new Actor('sit',{facing},[{verb:'sit',t0:1,t1:4,support:r}],[]);
  for(let t=.9;t<5.3;t+=.015) {
   const f=a.sample(t,960,930,scale),s=f.joints;bones(s,scale);
   near(Math.max(legSupport(s.legFront,scale),legSupport(s.legBack,scale)),930);
   if(f.p.support?.weight>.999)near(s.hip[1]+18*scale,r.y,.1);
  }
  a.g.destroy();a.view.destroy();
 }
});
test('lying rests on mattress without stretching bones, both directions and scales',()=>{
 for(const facing of [-1,1])for(const scale of [.65,1,1.4]) {
  const a=new Actor('lie',{facing},[{verb:'lie',t0:0,t1:4,support:{kind:'bed',x:960,y:930-65*scale,floor:930,w:500*scale}}],[]);
  const f=a.sample(2.8,960,930,scale),s=f.joints;bones(s,scale);
  const low=Math.max(s.sh[1]+30*scale,s.hip[1]+28*scale,s.hc[1]+DIM.head*scale,legSupport(s.legFront,scale),legSupport(s.legBack,scale));
  near(low,930-65*scale);
  for(const limb of [s.legFront,s.legBack])near(limb[2][1]+FOOT.sole*scale,930-65*scale);
  a.g.destroy();a.view.destroy();
 }
});
test('bed entry/release passes through sitting, keeps fixed bones, returns to standing and is seekable',()=>{
 for(const facing of [-1,1])for(const scale of [.65,1,1.4]) {
  const y=930-65*scale;
  const a=new Actor('bed',{facing},[{verb:'lie',t0:1,t1:5,support:{kind:'bed',x:960,y,floor:930,w:500*scale}}],[]);
  for(let t=.8;t<=7.6;t+=.009) {
   const f=a.sample(t,960,930,scale),s=f.joints;bones(s,scale);
   assert.ok(s.hc[1]+DIM.head*scale<=y+.01,'head must not cross mattress surface');
   const q=f.p.support?.recline||0;
   if(q===0)near(Math.max(legSupport(s.legFront,scale),legSupport(s.legBack,scale)),930);
  }
  const seated=a.sample(1.85,960,930,scale),flat=a.sample(3.5,960,930,scale),risen=a.sample(7.41,960,930,scale);
  near(seated.p.support.recline,0);near(seated.joints.hip[1]+18*scale,y);
  near(flat.p.support.recline,1);assert.ok(facing*(flat.joints.hc[0]-flat.joints.hip[0])<0);
  near(risen.p.lean,0);assert.equal(risen.p.support,undefined);
  for(const boundary of [1,1.85,3.4,5,6.55,7.4]) {
   const before=a.sample(boundary-1e-5,960,930,scale),after=a.sample(boundary+1e-5,960,930,scale);
   for(const part of ['hip','hc'])assert.ok(d(before.joints[part],after.joints[part])<.01,`jump at ${boundary}`);
   for(const part of ['legFront','legBack','armFront','armBack'])
    for(let i=0;i<3;i++)assert.ok(d(before.joints[part][i],after.joints[part][i])<.01,`joint jump at ${boundary}`);
  }
  const expected=a.sample(2.4,960,930,scale);a.sample(7,960,930,scale);
  assert.deepEqual(a.sample(2.4,960,930,scale),expected);
  a.g.destroy();a.view.destroy();
 }
});
test('look/emotion cues cannot erase the supported bed pose',()=>{
 const rest={verb:'lie',t0:1,t1:5,support:{kind:'bed',x:960,y:865,floor:930,w:500}};
 const a=new Actor('bed',{},[rest,{verb:'look',t0:2,t1:4,emotion:'sad'}],[]);
 const f=a.sample(3.5,960,930);near(f.p.lean,-Math.PI/2);near(f.p.support.recline,1);
 a.g.destroy();a.view.destroy();
});
