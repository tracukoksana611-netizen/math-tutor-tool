const assert=require('node:assert/strict');
const {section,sphereOutline}=require('../assets/sections-v431.js');
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-8,`${a} != ${b}`);
let count=0;
for(let r=1;r<=10;r++)for(let i=0;i<=100;i++){
 const t=i/100, z=2*r*t-r;
 near(section('sphere',r,3,2*r,t).area,Math.PI*(r*r-z*z));
 near(section('cone',r,3,6,t).area,Math.PI*(r-r*t)**2);
 near(section('pyramid',r,3,6,t).area,(r-r*t)**2);
 count+=3;
}
for(let r=1;r<=10;r++){const o=sphereOutline(r,7);near(o.rx,7*r);near(o.ry,7*r*Math.sqrt(1+.35**2));}
const src=require('node:fs').readFileSync(require('node:path').join(__dirname,'../assets/sections-v431.js'),'utf8');assert(src.includes('if(sec.area===0)'));assert(src.includes('<ellipse cx='));
console.log(`${count} independent section area checks; 10 projection checks; endpoint rendering branch present`);
