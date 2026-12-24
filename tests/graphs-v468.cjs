const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const src=fs.readFileSync('assets/trig-graphs-v423.js','utf8');
const start=src.indexOf('const fns='),end=src.indexOf('const formula=');
const {tasks,value,period,pi}=vm.runInNewContext(src.slice(start,end)+';({tasks,value,period,pi})');
for(const [l,f,a,b,c,d,k,ans] of tasks){let actual=k==='period'?period(f,b):k==='max'?d+Math.abs(a):k==='min'?d-Math.abs(a):value(f,a,b,c*Math.PI,d,0);assert(Math.abs(actual-ans)<1e-9);}
assert.equal(pi(1/3),'π/3');assert.equal(pi(-1/2),'−π/2');assert.equal(pi(0),'0');
const coeffs=[[2,-3,1],[1,-4,7],[-1,2,3],[1,-4,4],[1,6,7],[1,0,-4]];let points=0;
for(let i=0;i<6;i++){const [a,b,c]=coeffs[i],vx=-b/(2*a),vy=a*vx*vx+b*vx+c,ox=82-vx*10,oy=81+vy*10;const s=fs.readFileSync(`assets/lesson-art/card-quadraticfn9-${i}.svg`,'utf8');const d=s.match(/<path d="(M[\d. -]+ L[\d. L-]+)"/)[1];for(const m of d.matchAll(/[ML](-?[\d.]+) (-?[\d.]+)/g)){const x=(Number(m[1])-ox)/10,y=(oy-Number(m[2]))/10;assert(Math.abs(y-(a*x*x+b*x+c))<.001);points++;}}
console.log(`16 trigonometric keys, 3 exact pi labels, 6 parabola cards, ${points} curve points verified`);
