import assert from 'node:assert/strict';
import {catalog,choose} from '../templates/motion/choose.mjs';
const all=Object.keys(catalog);
for(const engine of all) {
 const b={format:catalog[engine][0],engine,verified:[engine]};
 assert.equal(choose(b,all).engine,engine);
 assert.equal(choose(b,all).ready,true);
 assert.equal(choose(b,[]).ready,false);
}
assert.equal(choose({format:'transformation'},all).engine,'hyperframes');
assert.equal(choose({format:'macro'},all).engine,'blender-cycles');
assert.equal(choose({format:'react'},all).ready,false);
assert.equal(choose({format:'react',verified:['remotion']},all).engine,'remotion');
assert.equal(choose({format:'gsap',engine:'remotion'},all).ready,false);
assert.equal(choose({format:'cut'},all).engine,'ffmpeg');
assert.throws(()=>choose({engine:'bad',format:'web'},all));
console.log('PASS',all.length,'routes, unavailable tools, conditions and overrides');
assert.equal(choose({format:'macro',opening:'comparison'},all).engine,'hyperframes');
assert.equal(choose({format:'comparison',opening:'macro'},all).engine,'blender-cycles');
assert.equal(choose({format:'macro',openingFormats:['macro','cut']},['ffmpeg']).engine,'ffmpeg');
assert.equal(choose({format:'comparison',opening:'comparison',sceneFormats:['cut','footage'],payoffFormat:'screen'},all).engine,'ffmpeg');
assert.equal(choose({format:'comparison',opening:'comparison',sceneFormats:['html','svg'],payoffFormat:'type'},all).engine,'hyperframes');
