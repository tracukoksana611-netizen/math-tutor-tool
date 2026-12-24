const assert=require('node:assert/strict');
require('../assets/new-bank-v407.js');require('../assets/unit-bank-v428.js');
const n=globalThis.MTBank407,u=globalThis.MTUnitBank420;let count=0;
function check(r,e,id){assert(Math.abs(r[2]-e)<1e-12,id);assert(r[0]&&r[1]&&r[3]&&r[4],id);count++;}
const p=[Math.hypot(6,8),Math.sqrt(13**2-5**2),8*Math.sqrt(17**2-8**2),5*Math.sqrt(13**2-5**2)];
['A','B','C','D'].forEach((l,i)=>check(n.pythagoras8[l][0],p[i],l));
let interior=0;for(let x=0;x<6;x++)for(let y=0;y<6;y++)for(let z=0;z<6;z++)if([x,y,z].every(t=>t>0&&t<5))interior++;
const cases=[['geometry',3,'A',12*7],['geometry',3,'B',2*(8*5+8*3+5*3)],['geometry',4,'C',50*30*40*3/4000],['geometry',4,'D',interior],['trig8',0,'A',6/10],['trig8',1,'B',35*4/5],['trig8',4,'C',Math.sqrt(1-(3/5)**2)],['trig8',6,'D',2+24*3/4],['triangles9',0,'A',Math.hypot(9,12)],['triangles9',1,'B',9/Math.sin(Math.PI/6)],['triangles9',3,'C',Math.sqrt(21*8*7*6)],['triangles9',5,'D', (4-4*Math.cos(2*Math.PI/3))**2+(4*Math.sin(2*Math.PI/3))**2],['pythagoras8',2,'D',7*Math.sqrt(25**2-7**2)]];
for(const [t,s,l,e] of cases)check(u[t][s][l][0],e,`${t}/${s}/${l}`);
console.log(`${count} static geometry keys checked independently (shared UA/PL).`);
