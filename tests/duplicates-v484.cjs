const assert=require('node:assert/strict');
require('../assets/new-bank-v407.js');require('../assets/unit-bank-v428.js');const o=require('../assets/olympiad-v457.js');
const m=MTBank407.pythagoras8.A[0],u=MTUnitBank420.triangles9[0].A[0],d=MTUnitBank420.statistics9[2].D[0],e=o[45];
const hyp=r=>{const [a,b]=r[0].match(/\d+/g).map(Number);assert.equal(r[2],Math.hypot(a,b));return [a,b].sort((a,b)=>a-b).join(',');};assert.notEqual(hyp(m),hyp(u));
const count=n=>Array.from({length:6},(_,i)=>i+1).flatMap(x=>Array.from({length:6},(_,i)=>i+1).map(y=>[x,y])).filter(([x,y])=>x+y===n).length;
const a=Number(d[0].match(/суму (\d+)/)[1]),b=Number(e[3].match(/суму (\d+)/)[1]);assert.notEqual(a,b);assert.equal(d[2],count(a));assert.equal(e[5],count(b));assert.match(e[4],/sumę 10/);assert.match(u[1],/9 i 12/);console.log('Two reviewed cross-bank duplicate pairs differentiated; four keys verified.');
