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
