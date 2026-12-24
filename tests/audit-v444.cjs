const assert=require('node:assert/strict');
const {models}=require('../assets/parameters-v441.js');
const {mesh,cut}=require('../assets/oblique-v437.js');
const {angle}=require('../assets/dihedral-v438.js');
const {midpoint,distance}=require('../assets/coordinates-v439.js');
const {add,sub,mul,norm}=require('../assets/vectors-v440.js');
const bank=require('../assets/olympiad-v442.js');
let counts={parameters:0,sections:0,angles:0,coordinates:0,vectors:0,olympiad:0};
const expected=(j,a)=>[a<0?0:a===0?1:2,a<0?0:a===0?1:2,a< -2?0:a===-2?1:2,Math.abs(a)<2?0:Math.abs(a)===2?1:2,a<0?0:a===0?2:a<2?4:a===2?3:2,a<0?0:a===0?2:a<4?4:a===4?3:2,a<2?0:a===2?2:4,a<0?0:a===0?2:a<4?4:a===4?3:2][j];
for(let j=0;j<8;j++)for(let i=-24;i<=24;i++){let a=i/4,r=models[j].roots(a);assert.equal(r.length,expected(j,a));assert.equal(new Set(r).size,r.length);for(let x of r)assert.ok(Math.abs(models[j].f(x)-a)<1e-8);counts.parameters++;}
for(let k of ['cube','box','prism','pyramid'])for(let tilt of [0,15,45,75,90])for(let az of [0,45,90,135,180])for(let t of [0,.1,.25,.5,.75,.9,1]){let m=mesh(k,6,4,8),c=cut(m,tilt,az,t);assert.ok(Number.isFinite(c.area)&&c.area>=0);assert.ok(c.pts.length<=6);for(let p of c.pts)assert.ok(Math.abs(p.reduce((s,x,i)=>s+x*c.n[i],0)-c.d)<1e-7);counts.sections++;}
assert.ok(Math.abs(cut(mesh('cube',6,6,6),0,0,.5).area-36)<1e-8);assert.ok(Math.abs(cut(mesh('cube',6,6,6),Math.acos(1/Math.sqrt(3))*180/Math.PI,45,.5).area-27*Math.sqrt(3))<1e-8);
for(let t=1;t<180;t++){assert.ok(Math.abs(angle(t)-t)<1e-8);counts.angles++;}
const pts=[];for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let z=-1;z<=1;z++)pts.push([x,y,z]);for(let a of pts)for(let b of pts){let m=midpoint(a,b);assert.ok(Math.abs(distance(a,m)-distance(a,b)/2)<1e-9);assert.ok(Math.abs(distance(a,b)-distance(b,a))<1e-9);counts.coordinates++;assert.deepEqual(sub(add(a,b),b),a);assert.deepEqual(add(a,b),add(b,a));assert.ok(Math.abs(norm(mul(a,-3))-3*norm(a))<1e-9);counts.vectors++;}
const answers=[7,4,18,15,35,10,73,300,30,336,5,-3,16,96,1050,2,2,10,73,75,14,72,4,7,10,4,8,36];assert.equal(bank.length,answers.length);bank.forEach((q,i)=>{assert.equal(q[5],answers[i]);assert.ok(q[8].length&&q[9].length);counts.olympiad++;});console.log(JSON.stringify(counts,null,2));
