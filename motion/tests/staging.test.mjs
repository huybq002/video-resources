import test from 'node:test';
import assert from 'node:assert/strict';
import { Actor } from '../engine/rig.js';
import { stageFrame, PROP_GRIPS } from '../engine/staging.js';
import { reachArm, DIM } from '../engine/skeleton.js';
import { expressionAt } from '../engine/expression.js';
import { checkFilm } from '../tools/visual-check.mjs';

const near=(a,b,eps=1e-5)=>assert.ok(Math.abs(a-b)<eps,`${a} != ${b}`);
const distance=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
function fixture() {
 const actors={};
 for(const [id,x,facing,s] of [['a',850,1,.96],['b',1080,-1,1.1]]) {
  const a=new Actor(id,{facing},[],[]);a.home=[x,930];a.s=s;actors[id]=a;
 }
 const scene={id:'exchange',place:'stage',t0:0,t1:5,cast:{a:{x:850,y:930,s:.96},b:{x:1080,y:930,s:1.1,facing:-1}},actions:[],
  props:[{id:'bag',prop:'bag',s:.5,x:960,y:800,held:[{who:'a',t0:0,t1:2},{who:'b',t0:2,t1:5}]}],
  transfers:[{prop:'bag',from:'a',to:'b',t0:1,contact:2,t1:3,point:[965,700]}]};
 return {actors,scene};
}
test('IK preserves both bones on either side, including unreachable requests',()=>{
 for(const facing of [-1,1])for(const scale of [.4,1,1.6])for(const target of [[80,10],[-80,40],[900,900],[0,0]]) {
  const arm=reachArm([0,0],target,facing,scale);
  near(distance(arm[0],arm[1]),DIM.upper*scale);near(distance(arm[1],arm[2]),DIM.fore*scale);
 }
});
test('handoff meets both hands and preserves prop position/size across ownership',()=>{
 const {actors,scene}=fixture(),contact=stageFrame(scene,actors,2);
 for(const f of Object.values(contact.frames))assert.ok(distance(f.joints.armFront[2],[965,700])<1e-5);
 const before=stageFrame(scene,actors,2-1e-6).props.bag,after=stageFrame(scene,actors,2+1e-6).props.bag;
 assert.equal(before.owner,'a');assert.equal(after.owner,'b');
 near(before.x,after.x);near(before.y,after.y);near(before.s,after.s);
 assert.deepEqual(after.anchor,PROP_GRIPS.bag);
});
test('held and following props disappear with the owner, placed props remain',()=>{
 const {actors,scene}=fixture();
 scene.props.push({id:'following',prop:'coin',follow:{who:'b'},s:.2},{id:'table',prop:'cup',x:400,y:700});
 const s=stageFrame(scene,actors,4,['b']);
 assert.equal(s.props.bag.visible,false);assert.equal(s.props.following.visible,false);assert.equal(s.props.table.visible,true);
});
test('seeking backwards or hiding a character cannot reuse stale hand positions',()=>{
 const {actors,scene}=fixture();
 const first=stageFrame(scene,actors,1.4);
 stageFrame(scene,actors,4,['a']);stageFrame(scene,actors,0);
 assert.deepEqual(stageFrame(scene,actors,1.4),first);
});
test('attention targets a partner or prop only during its authored cue',()=>{
 const {actors,scene}=fixture();scene.attention=[{who:'a',target:'b',t0:0,t1:1},{who:'b',target:'bag',t0:3,t1:5}];
 assert.ok(stageFrame(scene,actors,.5).frames.a.gaze.x>0);
 assert.equal(stageFrame(scene,actors,2).frames.a.gaze,undefined);
 assert.ok(stageFrame(scene,actors,4).frames.b.gaze.y>0);
});
test('emotion has reaction delay and smooth onset/release; sadness does not force tears',()=>{
 const actions=[{t0:1,t1:2,emotion:'sad',reaction_delay:.2}];
 assert.equal(expressionAt(actions,1.1).sad,0);
 const middle=expressionAt(actions,1.3);assert.ok(middle.sad>0&&middle.sad<1);assert.equal(middle.tears,0);
 near(expressionAt(actions,1.2-1e-5).sad,expressionAt(actions,1.2+1e-5).sad);
 assert.equal(expressionAt(actions,4).sad,0);
 assert.equal(expressionAt([{...actions[0],tears:true}],1.8).tears,1);
});
test('preflight rejects unreachable contact and overlapping owners',()=>{
 const {scene}=fixture();
 const film={style:'B1',cast:{a:{bottom:'shorts'},b:{bottom:'skirt'}},places:{stage:{}},scenes:[scene]};
 assert.deepEqual(checkFilm(film),[]);
 scene.transfers[0].point=[1200,100];assert.match(checkFilm(film).join('\n'),/unreachable handoff/);
 scene.props[0].held[0].t1=2.2;assert.match(checkFilm(film).join('\n'),/overlapping owners/);
 scene.props[0].held[0].t1=2;scene.transfers=[];
 assert.match(checkFilm(film).join('\n'),/changing owners needs a handoff/);
});
