const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const dir='past-nmt/2026/', range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i), sum=x=>x.reduce((a,b)=>a+b,0), sq=x=>x*x;
const data={}, norms={};let numeric=0,structure=0,normalTests=0;
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.html'))){
 const s=fs.readFileSync(dir+f,'utf8');const arr=vm.runInNewContext(s.match(/const (?:tasks|TASKS)\s*=\s*(\[.*?\]);/s)[1]);data[f]=arr;assert.equal(arr.length,22,f);
 const start=s.indexOf('function norm('), end=s.indexOf("+(frac?'.'+frac:'')}",start)+"+(frac?'.'+frac:'')}".length;
 const norm=vm.runInNewContext(s.slice(start,end)+';norm');norms[f]=norm;
 for(const [a,b] of [['4,50','4.5'],['−05,000','-5'],['+0004.0','4'],['.5','0,500'],['-0','0']]){assert.equal(norm(a),norm(b),f);normalTests++;}
 for(const [a,b] of [['','0'],['1 2','12'],['4,5,0','4.5'],['0x10','16'],['4.51','4.5']]){assert.notEqual(norm(a),norm(b),f);normalTests++;}
 for(const [i,t] of arr.entries()){
  assert(t.q&&t.e,`${f}/${i+1}`);structure++;
  if(t.type==='match'){assert.equal(t.a.length,3);if(t.opts)assert(t.a.every(x=>t.opts.some(o=>o[0]===x)));else assert(t.a.every(x=>Number.isInteger(x)&&x>=0&&x<5));}
  else if(t.o){assert(Number.isInteger(t.a)&&t.a>=0&&t.a<t.o.length);}
  else {const k=t.input??t.a;assert.match(norm(k),/^-?\d+(?:\.\d+)?$/);const key=norm(k),alt=key.includes('.')?key+'0':key+'.0';assert.equal(norm(alt),key);numeric++;}
 }
 for(const m of s.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)){if(m[1].trim())new vm.Script(m[1],{filename:f});}
}
const R=Math.sqrt;const d=4*R(3), side=2*R(3)*d, slant=288/(3*side/2);
const expected={
 '1-chervnia.html':[Math.log(Math.sqrt(Math.E))-Math.log(1/Math.E),162*.85/(1+2*.85),d*d*R(slant*slant-d*d)/3,sum(range(1,6).filter(a=>{let r=[1,2-a];return r[0]!==r[1]&&r.every(x=>2*x-3*a+6!==0)}))],
 '2-chervnia.html':[( -1/4+2*4)-(-1+2),2*2780*(1.2+1.3),2*R(243/3)**3/(9**2*R(15**2-9**2)),Math.max(...[-.5,2].map(x=>-2*x/5))],
 '3-chervnia.html':[(42+R(42**2+4*12*90))/(2*12),800*(1+.8+.75),sq(Math.hypot(9,12)/2)*R(39**2-9**2-12**2)*2/3, (8+14)/5],
 '4-chervnia.html':[3**2/2,132*1.2/2.2,6**2*(13-R((3*R(2))**2-3**2)),range(-20,20).find(a=>18-2*a-a*a>0)],
 '5-chervnia.html':[(1/(2*R(4))*(3*4-2)-3*R(4))/sq(3*4-2),1056/(1+.8+.6),2*216+4*15*144/(216/15/2),range(-100,100).find(a=>sq(39+2*a)<sq(a))],
 '8-chervnia.html':[3*9-2/3*9**1.5,8000*.85+600*.8,12*R(3)*80/(12*R(3)/(3*R(3)))*R(3),sum(range(-20,20).filter(a=>2*a+5>0&&2*a+5<=19))],
 '9-chervnia.html':[(-18-R(18**2+4*12*30))/(2*12),150-150*.4*(1+.8),20*(2*R(100-(26**2-25**2)))*680/(2*(20+2*R(100-(26**2-25**2)))),range(-20,40).filter(a=>a>8&&a<26).length],
 '10-chervnia.html':[(2*4**3-4**2/2)-(2-1/2),sum([6.4,5.6,7,5.8,6.2,6.4,6])/7*1.2, (3*R(108)/2)**2*R(3)/4*R(108)/2/3*4/3,sum(range(-20,20).filter(a=>2*a-8>0&&2*a-8<10))],
 '11-chervnia.html':[2*1.5**2-5*1.5-11,900*(3+.9+2*.85),3*(150/(2*5))/R(13**2-5**2),(4*3+5)/2],
 '23-travnia.html':[4*(10+2*3)],
 '30-travnia.html':[R(18/8),208*1.6/2.6,null,sum(range(-20,20).filter(a=>2*a>0&&6-a>0&&2*a!==6-a))]
};
// Equilateral triangle from circumradius R: S=3sqrt(3)R²/4, pyramid h=R/2.
expected['10-chervnia.html'][2]=3*R(3)*108/4*R(108)/2/3;
let independently=0;for(const [f,keys] of Object.entries(expected))keys.forEach((v,j)=>{if(v===null)return;const t=data[f][18+j];assert(Math.abs(Number(norms[f](t.input??t.a))-v)<1e-8,`${f}/${19+j}: ${v}`);independently++});
// cube: count distinct vertex-pair lines parallel to AB1 (direction (1,0,1)).
const vertices=[0,1].flatMap(x=>[0,1].flatMap(y=>[0,1].map(z=>[x,y,z])));const parallel=[];vertices.forEach((p,i)=>vertices.slice(i+1).forEach(q=>{const [x,y,z]=q.map((v,k)=>v-p[k]);if(y===0&&x!==0&&x===z)parallel.push([p,q]);}));
const cube=data['2-chervnia.html'][4];assert.equal(parallel.length-1,1);assert.equal(cube.o[cube.a],'лише одна');assert(cube.e.includes('не зараховуємо'));
const parabola=data['30-travnia.html'][16];assert(parabola.rows[1].includes('зростає'));assert.equal(parabola.a[1],'Д');assert.equal(parabola.opts.find(o=>o[0]==='Д')[1],'(−∞;2]');assert(9-(2-2)**2>9-(1-2)**2);
const temp=data['11-chervnia.html'][1];assert(temp.q.includes('Адаптована умова'));assert.equal(Number(temp.o[temp.a]),6-(-2));
const theory=['2025/17-travnia.html',...['3','4','5','9','10','11'].map(d=>'2026/'+d+'-chervnia.html')];for(const f of theory){const s=fs.readFileSync('past-nmt/'+f,'utf8');assert(s.includes(String.raw`n\ne-1`));assert(s.includes(String.raw`\ln|x|+C`));}
console.log(`${structure} NMT 2026 tasks structurally checked; ${numeric} short keys; ${normalTests} normalization cases; ${independently} independently computed short keys; 3 corrected tasks and 7 theory pages verified.`);
assert(data['23-travnia.html'][18].q.includes(String.raw`\int_0^3`));assert(data['23-travnia.html'][18].e.includes(String.raw`\int_0^3`));console.log('23 May: integral delimiters and commands preserved in runtime strings.');
