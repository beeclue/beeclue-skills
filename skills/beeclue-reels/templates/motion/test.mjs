import {audit,route} from './check.mjs';
import assert from 'node:assert/strict';
import fs from 'node:fs';
const d=JSON.parse(fs.readFileSync('src/brief.json'));
assert.deepEqual(audit(d).errors,[]);
assert.equal(route(d),'remotion');
assert.equal(route({format:'gsap'}),'hyperframes');
assert.equal(route({format:'html',engine:'remotion'}),'remotion');
for(const change of [p=>p.lines[1].start=1,p=>p.mode='production',p=>p.palette[1]=p.palette[0],p=>p.minimumNarrators=3,p=>p.scenes[0].end=3,p=>p.sounds[0].src='../bad.wav',p=>p.lines[0].scene=1]){
  const p=structuredClone(d);change(p);assert(audit(p).errors.length);
}
console.log('PASS routing, voice handoffs, missing audio, contrast, roles, pacing, paths and scene alignment');

assert.throws(()=>route({format:'cut'}),/native workflows/);
assert.throws(()=>route({engine:'unsupported'}),/Unknown renderer/);
assert.equal(route({format:'comparison',engine:'hyperframes'}),'hyperframes');
