const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
const source = fs.readFileSync(require('node:path').join(__dirname, '../public/assets/learning.js'), 'utf8');
function boot(initial, fail=false) {
  let value=initial;
  const ctx={localStorage:{getItem:()=>value,setItem:(k,v)=>{if(fail)throw Error('quota');value=v;}}};
  vm.createContext(ctx);vm.runInContext(source,ctx);
  return {api:ctx.ODLearning,raw:()=>value};
}
const b=boot(), l=b.api, id='od1-unit-12', t=1700000000000, day=86400000;
l.unit(id).placements={words:{w1:'doctor'},phrases:{p1:'would-like-to-have'}};l.save();
assert.equal(boot(b.raw()).api.unit(id).placements.words.w1,'doctor');
l.record(id,'word-w1',false,t);assert.equal(l.due(id,t).length,1);
l.record(id,'word-w1',true,t+1000);assert.equal(l.due(id,t+1000).length,1,'same sitting correction must stay in review');
l.record(id,'word-w1',true,t+day);assert.equal(l.due(id,t+day).length,0);
assert.equal(l.due(id,t+2*day).length,1);
const old=l.profile().id;l.add('第二个孩子');assert.equal(Object.keys(l.unit(id).items).length,0);l.select(old);assert.equal(l.unit(id).items['word-w1'].attempts,3);
const bad=boot('{broken');bad.api.save();assert.equal(bad.raw(),'{broken');assert.equal(bad.api.export(),'{broken');assert.ok(bad.api.warning());
const blocked=boot(null,true);blocked.api.save();assert.ok(blocked.api.warning());
const dirty=JSON.parse(b.raw());dirty.profiles[0].units[id].step=999;dirty.profiles[0].units[id].done=[1,1,99,'x'];
const clean=boot(JSON.stringify(dirty)).api.unit(id);assert.equal(clean.step,0);assert.equal(clean.done.length,1);
console.log('PASS: persistence, review scheduling, profile isolation, malformed records, blocked storage, normalization');
