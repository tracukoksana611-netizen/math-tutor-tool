const assert=require('node:assert/strict');const g=require('../assets/generator-v452.js');let seed=467,count=0;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
for(const topic of ['fractions','percent','linear','quadratic','geometry','vectors'])for(const level of 'ABCD')for(let i=0;i<250;i++){
 const t=g.generate(topic,level,rng),m=t.meta,s=t.steps,last=s.at(-1),[a,b]=t.ans;let expected;
 switch(topic){
 case 'fractions':expected=(m.a*m.c+m.sign*m.b)/(m.b*m.c);assert.equal(s[0],`${m.a}/${m.b} = ${m.a*m.c}/${m.b*m.c}`);assert.equal(s[1],`1/${m.c} = ${m.b}/${m.b*m.c}`);assert.equal(s[2],`${m.a*m.c}/${m.b*m.c} ${m.sign===1?'+':'−'} ${m.b}/${m.b*m.c} = ${m.a*m.c+m.sign*m.b}/${m.b*m.c}`);break;
 case 'percent':expected=m.inverse?m.base:m.base*m.p/100;assert.equal(s[0],m.inverse?`x · ${m.p}/100 = ${m.base*m.p/100}`:`${m.p}% = ${m.p}/100`);break;
 case 'linear':expected=(m.rhs-m.b)/(m.a+m.extra);assert.equal(s.at(-2),`x = ${m.rhs-m.b}/${m.a+m.extra}`);if(m.extra)assert.equal(s[0],`${m.a}x + ${m.extra}x = ${m.rhs} − ${m.b}`);break;
 case 'quadratic':{const roots=[];for(let x=-30;x<=30;x++)if(x*x-m.sum*x+m.product===0)roots.push(x);expected=roots.reduce((a,b)=>a+b,0);assert.equal(s[1],`x ∈ {${roots.join('; ')}}`);assert.equal(last,`${roots.map(x=>`(${x})`).join(' + ')} = ${g.fmt(t.ans)}`);break;}
 case 'geometry':expected=(m.triangle?m.a:m.a+m.b)*m.h/2;assert.equal(s[0],`S = ${m.triangle?m.a:`(${m.a}+${m.b})`} · ${m.h} / 2`);break;
 case 'vectors':expected=m.u.reduce((sum,x,j)=>sum+x*m.v[j],0);assert.equal(last,`${m.u.map((x,j)=>`(${x*m.v[j]})`).join(' + ')} = ${g.fmt(t.ans)}`);break;
 }
 assert(Math.abs(a/b-expected)<1e-10);assert(last.endsWith(g.fmt(t.ans)+(topic==='geometry'?' cm²':'')));count++;
}console.log(`${count} generated solution sequences checked across 6 topics and 4 levels`);
