const assert=require('node:assert/strict'),g=require('../assets/generator-v527-core'),old=process.env.V682_BASELINE?require(process.env.V682_BASELINE):null,d=require('../assets/generator-diagrams-v675');
const rng=seed=>()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const affected={'rational:0':'ABC','pl-curriculum:charts':'C','pl-curriculum:integers':'ABCD','proportions:2':'ABD','equations7:5':'A','pl6-motion:0':'AB','ua5-formulas:0':'B'};
let routes=0,comparisons=0,unchanged=0,changed=0,changedRoutes=0,changedCombos=0,samples=0,diagrams=0,byKey={},observed={};
function between(v,l,h){assert(Number.isFinite(v)&&v>=l&&v<=h,`${v} outside ${l}..${h}`)}
function stats(k,x){const a=observed[k]??=[Infinity,-Infinity];a[0]=Math.min(a[0],x);a[1]=Math.max(a[1],x)}
function verify(v,lang){const k=v.template,l=v.level,ns=(v.q.replace(/−/g,'-').match(/-?\d+/g)||[]).map(Number);let ans;const [a,b,c,e]=ns;
 if(k==='rational:0'){
  if(l==='B'){between(a,-3,-1);between(a+b,1,12);ans=a+b-c;between(ans,-3,11);stats('lift floor',ans)}
  else{between(a,-16,-1);between(b,1,14);ans=l==='A'?a+b:b-a;if(l==='C')between(ans,2,20);stats('temperature initial',a);if(l==='A')stats('temperature final',ans);}
 }else if(k==='pl-curriculum:charts'){between(a,-12,-1);between(b,2,15);between(c,1,b);ans=Math.max(b,c)-a;between(ans,3,20);const m=d.model(v);assert.equal(m.type,'statisticsLine');assert.deepEqual(m.values,ns);diagrams++;stats('chart temperature',a);stats('chart temperature',b);stats('chart temperature',c);}
 else if(k==='pl-curriculum:integers'){
  if(l==='A'){ans=a+b;between(a,-16,-2);between(b,2,12);}
  if(l==='B'){ans=b-a;between(a,-16,-2);between(b,2,12);}
  if(l==='C'){ans=a+b-c;between(a,-16,-2);between(b,2,12);between(c,2,10);}
  if(l==='D'){ans=c-a+b;between(c,-16,-2);between(a,2,12);between(b,2,10);}
  if(l!=='B'){between(ans,-26,10);stats('PL initial or final',ans);}
 }else if(k==='proportions:2'){
  if(l==='A'){const price=b/a;between(price,lang==='pl'?2:10,lang==='pl'?10:35);assert(Number.isInteger(price));ans=c*price;stats(lang+' notebook price',price);}
  if(l==='B'){const price=a/b;between(price,lang==='pl'?2:10,lang==='pl'?10:35);assert(Number.isInteger(price));ans=c/price;stats(lang+' notebook price',price);}
  if(l==='D'){const portion=b/a;between(portion,40,100);assert(Number.isInteger(portion));ans=Math.floor(c/portion);stats('flour per portion',portion);}
 }else if(k==='equations7:5'){between(b,lang==='pl'?2:5,lang==='pl'?10:25);ans=(c-b)/a;between(ans,lang==='pl'?2:10,lang==='pl'?10:35);stats(lang+' notebook price',ans)}
 else if(k==='pl6-motion:0'){if(l==='A'){between(a,30,120);between(b,1,8);ans=a*b;stats('car km/h',a)}else{between(b,1,6);ans=a/b;between(ans,10,30);stats('bike km/h',ans)}}
 else if(k==='ua5-formulas:0'){between(a,2,12);between(b,10,35);between(c,5,25);ans=a*b+c;stats('ua notebook price',b)}
 else throw Error(k);
 assert.equal(Number(v.a),ans,`${v.q}: ${v.a} != ${ans}`);assert(g.accepts(String(ans),v),v.q);assert(!/[\x00-\x09\x0b-\x1f]/.test(v.solution));samples++;byKey[k]=(byKey[k]||0)+1;
}
for(const [lang,grades] of Object.entries(g.grades))for(const grade of grades){const c={lang,grade,scope:'all',topic:'all',unit:'all',level:'all'};for(const m of g.topics(c))for(const u of m.units){routes++;const key=g.keyFor(m.id,u.id);if(affected[key])changedRoutes++;for(const level of 'ABCD'){const f={...c,topic:m.id,unit:u.id,level},target=affected[key]?.includes(level),seed=6822026+routes*4+'ABCD'.indexOf(level),a=g.build(f,10,rng(seed)).tasks,b=old?.build(f,10,rng(seed)).tasks;assert.equal(a.length,10);if(old){assert.equal(b.length,10);a.forEach((v,i)=>{for(const fld of ['template','level','topic','unit'])assert.equal(v[fld],b[i][fld]);comparisons++;if(!target){for(const fld of ['q','a','check','solution'])assert.equal(v[fld],b[i][fld]);unchanged++;}else if(v.q!==b[i].q)changed++;});}if(target){changedCombos++;for(const seed2 of [6822026,6822027,6822028]){const r=rng(seed2+routes),a=g.build(f,40,r).tasks,b=g.build(f,40,r,a.map(v=>v.q)).tasks;assert.equal(a.length,40);assert.equal(b.length,40);assert.equal(new Set([...a,...b].map(v=>v.q)).size,80);[...a,...b].forEach(v=>verify(v,lang));}}}}}
console.log(JSON.stringify({routes,comparisons,unchanged,changed,changedRoutes,changedCombos,samples,diagrams,byKey,observed}));
