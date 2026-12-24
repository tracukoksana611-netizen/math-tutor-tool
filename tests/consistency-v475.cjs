const assert=require('node:assert/strict');
const b=require('../assets/olympiad-v457.js');require('../assets/new-bank-v407.js');require('../assets/unit-bank-v428.js');
const n=globalThis.MTBank407,u=globalThis.MTUnitBank420;
const nums=s=>s.match(/\d+(?:[,.]\d+)?/g)||[];
let count=0, mismatches=[];
function pair(a,b,id){assert(a.trim()&&b.trim(),id); if(JSON.stringify(nums(a))!==JSON.stringify(nums(b)))mismatches.push(id);count++;}
let total=0;
function row(r,id){assert.equal(r.length,5,id);assert(Number.isFinite(r[2]),id);pair(r[0],r[1],id+' question');pair(r[3],r[4],id+' solution');total++;}
for(const [t,o] of Object.entries(n))for(const [l,rs] of Object.entries(o))rs.forEach((r,i)=>row(r,`${t}/${l}/${i}`));
for(const [t,o] of Object.entries(u))for(const [s,ls] of Object.entries(o))for(const [l,rs] of Object.entries(ls))rs.forEach((r,i)=>row(r,`${t}/${s}/${l}/${i}`));
b.forEach((r,i)=>{assert.equal(r.length,10);assert(Number.isFinite(r[5]));pair(r[3],r[4],`olympiad/${i} question`);pair(r[6],r[7],`olympiad/${i} hint`);pair(r[8].join('\n'),r[9].join('\n'),`olympiad/${i} solution`);assert.equal(r[8].length,r[9].length);total++;});
assert.match(b[1][3],/лише трьох/);assert.match(b[1][4],/dokładnie trzech/);assert.match(b[15][8][2],/легша третя/);assert.match(b[15][9][2],/lżejsza jest trzecia/);assert.match(b[65][3],/між бічними сторонами/);assert.match(b[73][3],/окремим об’єктом/);assert.match(b[73][4],/osobny obiekt/);assert.match(u.trig8[6].D[0][0],/до горизонталі/);assert.match(u.trig8[6].D[0][1],/względem poziomu/);
console.log(JSON.stringify({tasks:total,bilingualPairs:count,numericTokenDifferences:mismatches}));
