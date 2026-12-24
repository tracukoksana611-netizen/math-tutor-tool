const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('theory/algebra29.html','utf8');
const data=JSON.parse(html.match(/const DATA=(\[.*?\]);/s)[1]);
const parser=html.slice(html.indexOf('function parse('),html.indexOf('function escape('));
const {parse,correct}=vm.runInNewContext(parser+';({parse,correct})');
const roots=vm.runInNewContext(html.slice(html.indexOf('function parameterRoots('),html.indexOf('function draw()'))+';parameterRoots');
const range=(lo,hi)=>Array.from({length:hi-lo+1},(_,i)=>lo+i),sum=xs=>xs.reduce((a,b)=>a+b,0);
const qroots=(b,c)=>{let d=b*b-4*c;return d<0?[]:d===0?[-b/2]:[(-b-Math.sqrt(d))/2,(-b+Math.sqrt(d))/2]};
// Independent key calculations for every numerical task in theory/algebra29.html.
const posLinear=a=>15!==2*a&&(20*a+3)/(15-2*a)>0;
const rootLog=a=>[...new Set([(a-4)/2,4].filter((x,i)=>x>0&&2*x-a+4>=0&&(i===0?2*x-a+4===0:x===4)))];
const exp=a=>a===.5?[2]:[...new Set([2,10/(2*a-1)].filter(t=>t>0))];
const expected=[12/3,6/(5-2),0,1,4/2,7-3,Math.max(...range(-100,100).filter(posLinear)),range(-11,11).filter(a=>rootLog(a).length===2).length,range(-10,20).find(a=>exp(a).some(t=>t<1)&&exp(a).some(t=>t>1)),(5+1)/(5-3),Math.sqrt(9),4**2/4,2,range(-3,3).filter(a=>qroots(-2*a,1).length===2).length,range(-10,10).find(a=>{let r=qroots(-2*a,1);return r.length===2&&r.every(x=>x>0)}),Math.min(...rootLog(8)),(10/2+1)/2,range(-4,4).filter(a=>a!==1&&(a+2)/(a-1)>0).length];
assert.equal(data.length,18);data.forEach((r,i)=>{assert.equal(r[2],expected[i],r[1]);assert(correct(String(expected[i]),r[2]));assert(!correct(String(expected[i]+.0001),r[2]));});
// Root counts near ±1, including values excluded by the old epsilon condition.
let rootCases=0;for(const a of [-1e9,-3,-1.1,-1-1e-12,-1,-1+1e-12,-.9,0,.9,1-1e-12,1,1+1e-12,1.1,3,1e9]){const r=roots(a);assert.equal(r.length,Math.abs(a)<1?0:Math.abs(a)===1?1:2,`a=${a}`);if(r.length===2){assert(r[0]<r[1]&&r[0]!==0&&r[1]!==0);assert(Math.abs(r[0]*r[1]-1)<1e-12);assert(Math.abs(r[0]+r[1]-2*a)<=1e-12*Math.max(1,Math.abs(a)));}rootCases++;}
let inputCases=0;for(const [s,v] of [['7,000',7],['14/2',7],['sqrt(49)',7],['0.1+0.2+0.7',1],['−2',-2],['2^3',8]]){assert(correct(s,v),s);inputCases++;}for(const [s,v] of [['6.9999',7],['7.0005',7],['',0],['0^0',1],['1/(0^-1)',0],['1/1e309',0],['sqrt(-1)',0],['1/0',0],['1 2',12]]){assert(!correct(s,v),s);inputCases++;}
// All seven regimes of |x²−3|x|−4|=a, independent quadratic enumeration in u=|x|.
function absCount(a){if(a<0)return 0;let u=[...new Set([...qroots(-3,-4-a),...qroots(-3,-4+a)].filter(x=>x>=0))];return u.reduce((n,x)=>n+(x===0?1:2),0);}
const absCases=[[-1,0],[0,2],[.001,4],[2,4],[3.999,4],[4,5],[4.001,6],[5,6],[6.249,6],[6.25,4],[6.251,2],[100,2]];absCases.forEach(([a,n])=>assert.equal(absCount(a),n,`absolute a=${a}`));
// Exponential equation: t positive, distinct; every remaining root must have t>1.
const ts=a=>[...new Set([2*a,15-2*a].filter(t=>t>0))];let expCases=0;for(const a of range(-100,100)){const r=ts(a);assert(r.length>0);assert.equal(r.every(t=>t>1),a!==7);assert.equal(r.length===2&&r.every(t=>t>1),a>=1&&a<=6);expCases++;}assert.equal(sum(range(1,6)),21);
// Logarithmic system in #13: v=-a-5 and u=2a-8; no least integer.
for(const a of range(-100,100))assert.equal(2*a-8<0&&-a-5>0,a<-5);
// Rational and radical domain boundaries; independent membership over the actual slider range.
const {models,contains}=require('../assets/parameter-inequalities-v448.js');let intervalChecks=0;
const direct=[(x,a)=>x*x<=a,(x,a)=>x*x>a,(x,a)=>Math.abs(x-1)<a,(x,a)=>(x-2)**2>=a+3,(x,a)=>Math.abs(Math.abs(x)-2)<=a,(x,a)=>x>0?1>a*x:x<0?1<a*x:false];
for(const i of range(0,5))for(const j of range(-16,24)){let a=j/4;const intervals=models[i].solve(a);for(const k of range(-48,48)){let x=k/4;assert.equal(contains(intervals,x),direct[i](x,a),`i=${i} a=${a} x=${x}`);intervalChecks++;}}
// Two extrema corrections must be present in all three current bundles.
const f=x=>(x*x+8)/(x-1);assert.equal(Math.max(...[-3,-2,0].map(f)),-4);
for(const name of ['index-v325-layout.js','index-v324-layout.js','index-audit-4f078904ed19.js']){const s=fs.readFileSync('assets/'+name,'utf8');assert(s.includes('найб. $-4$, найм. $-8$'));assert(s.includes(String.raw`Найбільше: $\\mathbf{-4}$`));assert.equal(s.split('При $u=0$ маємо лише один $x=0$.').length-1,2);assert(s.includes('їх безліч, скінченної суми немає'));}
assert(html.includes('parameter-boundaries-v494'));for(const m of html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
console.log(`18 theory keys; ${rootCases} quadratic boundaries; ${inputCases} parser cases; ${absCases.length} absolute-value cases; ${expCases} exponential and 201 logarithmic-system cases; ${intervalChecks} interval membership checks; 3 current bundles checked`);
