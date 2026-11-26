import test from 'node:test';
import assert from 'node:assert/strict';
import { DIM, FOOT, skeleton, legSupport } from '../engine/skeleton.js';
import { Graphics } from 'pixi.js';
import { Actor, VERB_NAMES } from '../engine/rig.js';
import { paintFoot } from '../engine/figure.js';

const rest = { lean:0, crouch:0, bob:0, head:0, headDrop:0, shrug:0, aL:[0.12,0.08], aR:[0.12,0.08], lL:[0.07,0], lR:[-0.07,0] };
const poses = [rest,
 {...rest,crouch:0.78,lL:[1.55,-1.55],lR:[1.45,-1.45]},
 {...rest,crouch:0.55,lL:[1.5,-1.5],lR:[0,-1.55]},
 {...rest,crouch:0.15,lean:0.5},
 {...rest,crouch:0.95,lean:1.45,lL:[-1.45,0.1],lR:[-1.35,0.1]},
 {...rest,lean:0.28,lL:[0.7,-1.3],lR:[-0.7,-0.1],aL:[-0.6,1.5],aR:[1.2,1.5]}];
const dist = (a,b) => Math.hypot(a[0]-b[0],a[1]-b[1]);
const close = (a,b) => assert.ok(Math.abs(a-b)<1e-7, `${a} != ${b}`);

test('bones retain their length at every pose, facing and scale', () => {
 for (const p of poses) for (const facing of [-1,1]) for (const scale of [0.5,1,1.6]) {
  const s=skeleton({x:960,y:920,facing},p,scale);
  for (const [limb,l1,l2] of [[s.legFront,DIM.thigh,DIM.shin],[s.legBack,DIM.thigh,DIM.shin],[s.armFront,DIM.upper,DIM.fore],[s.armBack,DIM.upper,DIM.fore]]) {
   close(dist(limb[0],limb[1]),l1*scale);close(dist(limb[1],limb[2]),l2*scale);
  }
 }
});
test('support reaches the floor without pushing knees or ankles through it', () => {
 for (const p of poses) {
  const s=skeleton({x:960,y:920,facing:1},p);
  const ys=[...s.legFront,...s.legBack].map(pt=>pt[1]);
  close(Math.max(legSupport(s.legFront),legSupport(s.legBack)),920);
  assert.ok(ys.every(y=>y<920));
 }
});
test('shoe artwork touches the floor and encloses the ankle in either direction',()=>{
 for(const facing of [-1,1])for(const scale of [.4,1,1.6])for(const sandals of [false,true]) {
  const g=new Graphics();
  paintFoot(g,[960,920-FOOT.sole*scale],facing,scale,0x553322,0xeecbaa,sandals);
  const b=g.getLocalBounds();
  close(b.maxY,920);
  assert.ok(b.minY<920-FOOT.sole*scale);
  assert.ok(b.minX<960-FOOT.halfAnkle*scale&&b.maxX>960+FOOT.halfAnkle*scale);
  g.destroy();
 }
});
test('breathing keeps planted ankles fixed throughout an idle cycle',()=>{
 const actor=new Actor('breathing',{},[],[]);
 const first=skeleton({x:960,y:920,facing:1},actor.pose(0,{}));
 for(let t=0;t<8;t+=.1) {
  const s=skeleton({x:960,y:920,facing:1},actor.pose(t,{}));
  for(const part of ['legFront','legBack'])for(let i=0;i<3;i++)for(let axis=0;axis<2;axis++)close(s[part][i][axis],first[part][i][axis]);
 }
 actor.g.destroy();actor.view.destroy();
});
test('actual action blends retain bone lengths and contact through transitions',()=>{
 for(const verb of VERB_NAMES.filter(v=>!['face','talk'].includes(v)))for(const facing of [-1,1]) {
  const actor=new Actor(verb,{facing},[{verb,t0:1,t1:3,to:[960+facing*240,920]}],[]);
  for(let t=.8;t<4.2;t+=.06)for(const scale of [.5,1,1.5]) {
   const at=actor.place(t,960,920),s=skeleton(at,actor.pose(t,at),scale);
   for(const limb of [s.legBack,s.legFront]) {
    close(dist(limb[0],limb[1]),DIM.thigh*scale);close(dist(limb[1],limb[2]),DIM.shin*scale);
   }
   close(Math.max(legSupport(s.legFront,scale),legSupport(s.legBack,scale)),920);
  }
  actor.g.destroy();actor.view.destroy();
 }
});
test('sitting places knees forward and ankles below the knees', () => {
 const s=skeleton({x:960,y:920,facing:1},poses[1]);
 for (const l of [s.legFront,s.legBack]) {
  assert.ok(l[1][0]>l[0][0]+DIM.thigh*0.9);
  assert.ok(l[2][1]>l[1][1]+DIM.shin*0.95);
 }
});
test('turning mirrors the complete skeleton without changing its proportions', () => {
 for (const p of poses) {
  const a=skeleton({x:960,y:920,facing:1},p),b=skeleton({x:960,y:920,facing:-1},p);
  for (const part of ['legFront','legBack','armFront','armBack']) for (let i=0;i<3;i++) {
   close(a[part][i][0]+b[part][i][0],1920);close(a[part][i][1],b[part][i][1]);
  }
 }
});
