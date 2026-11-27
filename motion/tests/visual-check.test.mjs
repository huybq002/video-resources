import test from 'node:test';
import assert from 'node:assert/strict';
import { checkFilm } from '../tools/visual-check.mjs';

function film() {
 return {style:'B2',cast:{hero:{bottom:'shorts',shirt:'#c95840',hairStyle:'long'}},
  places:{office:{far:[{type:'room'},{type:'window'}],mid:[{type:'desk'}],ambient:[{type:'curtain'}]}},
  scenes:[{id:'work',place:'office',t0:0,t1:5,cast:{hero:{x:960,y:920}},actions:[{who:'hero',verb:'walk',t0:1,t1:3,to:[1100,920]}]}]};
}
test('the same cast/rig checks work across scale and facing changes',()=>{
 for(const facing of [-1,1])for(const scale of [.4,1,1.5]) {
  const f=film();f.scenes[0].cast.hero.s=scale;f.scenes[0].cast.hero.facing=facing;
  assert.deepEqual(checkFilm(f),[]);
 }
});
test('rejects unsupported clothing and accidental identity changes',()=>{
 const f=film();f.cast.hero.bottom='trousers';
 f.scenes[0].cast.hero.look={hairStyle:'bald'};
 const errors=checkFilm(f).join('\n');
 assert.match(errors,/no long trousers/);assert.match(errors,/costume_change/);
 f.cast.hero.bottom='shorts';f.scenes[0].cast.hero.costume_change='A deliberate haircut after the time jump';
 assert.deepEqual(checkFilm(f),[]);
});
test('rejects sparse lifeless scenic sets but permits deliberate minimal art',()=>{
 const f=film();f.places.office={far:[{type:'wall'}]};
 const errors=checkFilm(f).join('\n');assert.match(errors,/too sparse/);assert.match(errors,/no ambient life/);
 f.places.office.visual_mode='minimal';assert.match(checkFilm(f).join('\n'),/visual_reason/);
 f.places.office.visual_reason='An isolated memory with a single symbolic object';assert.deepEqual(checkFilm(f),[]);
 delete f.places.office.visual_mode;f.style='B1';assert.deepEqual(checkFilm(f),[]);
});
test('rejects a non-finite walk target instead of rendering a broken body',()=>{
 const f=film();f.scenes[0].actions[0].to=[NaN,920];
 assert.match(checkFilm(f).join('\n'),/invalid bones or floor contact/);
});
test('supported rest rejects mismatched/too high seats, short beds and travel conflicts',()=>{
 const f=film(),scene=f.scenes[0];
 scene.actions=[{who:'hero',verb:'sit',t0:.3,t1:4,support:{kind:'seat',x:960,y:863.5,floor:920,w:100}}];
 assert.deepEqual(checkFilm(f),[]);
 scene.actions[0].support.y=700;
 assert.match(checkFilm(f).join('\n'),/contact/);
 scene.actions[0].support={kind:'bed',x:960,y:850,floor:920,w:80};scene.actions[0].verb='lie';
 assert.match(checkFilm(f).join('\n'),/contact/);
 scene.actions[0].support.w=500;
 assert.deepEqual(checkFilm(f),[]);
 scene.actions.push({who:'hero',verb:'walk',t0:1,t1:2,to:[1000,920]});
 assert.match(checkFilm(f).join('\n'),/overlaps supported rest/);
 scene.actions.pop();scene.actions[0].support.w=NaN;
 assert.match(checkFilm(f).join('\n'),/invalid support/);
});

test('bed preflight reserves complete entry and rise before allowing travel',()=>{
 const f=film(),scene=f.scenes[0];scene.t1=10;
 const a={who:'hero',verb:'lie',t0:1,t1:5,support:{kind:'bed',x:960,y:855,floor:920,w:500}};
 scene.actions=[a];assert.deepEqual(checkFilm(f),[]);
 scene.actions.push({who:'hero',verb:'walk',t0:6.5,t1:8,to:[1060,920]});
 assert.match(checkFilm(f).join('\n'),/overlaps supported rest/);
 scene.actions[1].t0=7.4;scene.actions[1].t1=9;assert.deepEqual(checkFilm(f),[]);
 scene.actions.pop();a.t1=2.5;assert.match(checkFilm(f).join('\n'),/at least 2.4 seconds/);
});
