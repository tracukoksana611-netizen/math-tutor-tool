const assert=require('node:assert/strict'),bank=require('../assets/game-bank-v521'),gen=require('../assets/generator-v527-core'),core=require('../assets/generator-v526-core'),changes=require('./condition-changes-v577.json');
for(const c of changes){const task=bank.ua[c.grade].find(x=>x.id===c.topic).units.find(x=>x.id===String(c.unit)).items[c.item];assert.equal(task.q,c.new);assert.equal(task.a,c.answer);assert(task.solution.trim());assert(core.accepts(task.a,task));}
assert.equal(changes.length,28);let seed=577,count=0;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
for(const unit of ['1','2','6'])for(const level of 'ABCD'){
 const filter={lang:'ua',grade:'8',scope:'all',topic:'similarity8',unit,level};const tasks=gen.build(filter,10,rng).tasks;assert.equal(tasks.length,10);
 for(const t of tasks){const read=name=>Number(t.q.match(new RegExp(name+'=(\\d+)'))?.[1]);let a=read('AB'),d=read('DE');let k=d/a;assert(core.inScope(filter,t));let expected;
 if(unit==='1'){assert(t.q.includes('трикутниках ABC і DEF'));expected=level==='B'?Number(t.q.match(/EF=(\d+)/)[1])/k:level==='C'?k*Number(t.q.match(/периметр ABC дорівнює (\d+)/)[1]):k*Number(t.q.match(/BC=(\d+)/)[1]);}
 else if(unit==='2'){assert.equal(Number(t.q.match(/DF=(\d+)/)[1])/Number(t.q.match(/AC=(\d+)/)[1]),k);assert(t.q.includes('трикутниках ABC і DEF'));expected=level==='A'?k:level==='C'?Number(t.q.match(/Площа ABC дорівнює (\d+)/)[1])*k*k:k*Number(t.q.match(/BC=(\d+)/)[1]);}
 else {assert(t.q.includes('A і D, B і E, C і F'));const b=read('BC');expected=level==='A'?k*b:level==='B'?a*read('DF')/read('AC'):level==='C'?read('EF')*(a+b)/b:(a+b)*Number(t.q.match(/дорівнює (\d+)/)[1])/Math.abs(a-b);}
 assert.equal(Number(t.a),expected);count++;}}

assert.equal(count,120);console.log({conditions:changes.length,generatedTasks:count});
