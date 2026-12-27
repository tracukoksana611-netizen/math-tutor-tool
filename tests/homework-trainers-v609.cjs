const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const r=Math.sqrt,p=Math.PI;
const expected={
14:[1,1,1,90,0,0,r(9+16),r(25+144),r(64+225),r(100-36),r(169-25),30,180-135,4*r(2),3*r(3),45,12/2,6/r(36+64)],
15:[6*9,4**3,4*25,2*3,3*6,5+2,14*5,12*5,70+2*12,3*4*5,2*(12+15+20),96/12,r(9+16+144),r(150/6),20*10/2,12*10,4**2*r(3)/4*6,3**3],
16:[4+1,2*6,5+1,18*5/3,20*6/2,60+25,r(16+9),4*6*5/2,60+36,36*4/3,3*100/25,r(144+25),r(144+25),3/3*(36+12+4),(24+8)*5/2,3*48/96,(144+25)/24,2**3],
17:[10/2,2*4,9*p,2*p*3*5,9*p*5,2*p*3*(5+3),16*p*3,2*3*8,r(36+64),80/16,60/6,9*p*6,2*r(25-9)*7,2500/1000,3**2,2*p*2*5+4*p,r(100/4),r(169-144)/2],
18:[10/2,r(9+16),p*3*5,p*9*4/3,p*3*(5+3),3*4,r(169-25),r(289-225),3*48/16,6*3/9,360*3/6,3,r(16+9),p*(5+2)*5,p*(35+25+4),p*4*(25+10+4)/3,(5+2)*4,1-(1/2)**3],
19:[10/2,2*4,4*p*9,4*p*27/3,25*p,r(25-9),p*(25-9),r(100/4),6,2*p*27/3,3*p*9,r(169-25),2*r(25-9),r(2*5*2-4),2*p*5*2,p*(3-1/3),2**3,2*p*9/3],
20:[r(9+16),[(-2+4)/2,(1+5)/2],r(36+64),[3-1,2+4],[2*3,-1*3],[2,-3],r(25),r(4+9+36),[(0+2)/2,(2+4)/2,(1+5)/2],[1,-2,3],(6-2)/(3-1),5-2,[2*3-1,2*1+2],[-2*2,-2*-1,-2*3],r(9+16),r(4+9+36),2,[-2*(-3+2),-2*(5-1)]],
21:[[4-1,6-2],[3+2,4-1],[-3,2],[2+4,3-1],[2-4,3+1],r(9+16),[4-1,2+2,1-3],r(4+9+36),[1+4,-2+1,3-5],[1-4,-2-1,3+5],[-2*3,-2*-1],[-1+4,2-3],4/2,12/3,[3/5,4/5],[2-3,4+1,-2-2],r(9+16+144),9/3]};
let count=0,neg=0,round=0,degree=0;const rows=['module\tnumber\tlevel\tcondition\tindependent_answer\tshown_explanation'];
const fmt=v=>Array.isArray(v)?'('+v.join(';')+')':String(v);
for(const [n,keys] of Object.entries(expected)){
 const s=fs.readFileSync(`theory/geometry${n}.html`,'utf8'),data=JSON.parse(s.match(/const DATA=(\[.*?\]);/s)[1]);assert.equal(data.length,keys.length);
 const start=s.indexOf('function parse(s)'),end=s.indexOf('function escape',start),sanitize=s.slice(s.indexOf('function sanitizeLessonState'),s.indexOf('let state='));
 const c=vm.createContext({DATA:data});vm.runInContext(s.slice(start,end)+';'+sanitize,c);
 for(let i=0;i<keys.length;i++){
  const val=keys[i],d=data[i];if(Array.isArray(val)){assert(Array.isArray(d[2]));assert.equal(d[2].length,val.length);val.forEach((v,j)=>assert(Math.abs(v-d[2][j])<1e-10));}else assert(Math.abs(val-d[2])<1e-10,`${n}/${i+1}: ${val} vs ${d[2]}`);assert(d[1]&&d[3]);c.i=i;c.a=fmt(val);assert(vm.runInContext('practiceAnswer609(a,i)',c));
  const wrong=Array.isArray(val)?fmt(val.map((x,j)=>j===0?x+1:x)):String(val+1);
  for(const a of ['', 'not a number', '1/0', fmt(val)+'junk',wrong,'1 5']){c.a=a;assert(!vm.runInContext('practiceAnswer609(a,i)',c),`${n}/${i+1}: ${a}`);neg++;}
  if(Array.isArray(val)){for(const a of [fmt(val).slice(1),fmt(val).slice(0,-1),fmt([...val,9]),fmt(val.slice(0,1)),fmt(val.map((x,j)=>j===0?x+.001:x))]){c.a=a;assert(!vm.runInContext('practiceAnswer609(a,i)',c),`${n}/${i+1}: ${a}`);neg++;}}
  else if(Number.isInteger(val)){c.a=String(val+.001);assert(!vm.runInContext('practiceAnswer609(a,i)',c));neg++;}
  else{c.a=val.toFixed(3).replace('.',',');assert(vm.runInContext('practiceAnswer609(a,i)',c));round++;}
  c.a=fmt(val)+'°';if(vm.runInContext('practiceAnswer609(a,i)',c))degree++;
  rows.push([`geometry${n}`,i+1,d[0],d[1].replace(/\s+/g,' '),fmt(val),d[3].replace(/\s+/g,' ')].join('\t'));count++;
 }
 c.raw={'0':{answer:fmt(keys[0]),ok:true},'1':{answer:'not a number',ok:true},'2':{answer:'draft',ok:null}};
 const cleaned=vm.runInContext('sanitizeLessonState(raw)',c);assert.equal(cleaned[0].ok,true);assert.equal(cleaned[1].ok,null);assert.equal(cleaned[2].answer,'draft');assert.equal(cleaned[2].ok,null);
 if(n==='20'){assert(data[8][1].includes('середини відрізка'));assert(data[14][1].includes('Знайди R'));}if(n==='17')assert(data.every(d=>!d[3].includes('\t')));
}
const s=fs.readFileSync('theory/geometry13.html','utf8'),ctx=vm.createContext({window:{}});const script=s.match(/\(function\(\)\{\s*"use strict";[\s\S]*?\/\* UI \*\//)[0];vm.runInContext(script+'})()',ctx);const task=s.match(/var TASKS=\[[\s\S]*?\];/)[0];const lesson=ctx.window.circleLesson,c2=vm.createContext({lesson});vm.runInContext('const {circumference,diskArea,arcLength,sectorArea,segmentArea,toRad}=lesson;'+task,c2);
const circle=[7*p,25*p,2*p,15*p,50*(p/3-r(3)/2),8*(5*p/3+r(3)/2)];circle.forEach((v,i)=>{const t=c2.TASKS[i];assert(Math.abs(t.e()-v)<1e-10);assert(lesson.checkAnswer(v.toFixed(2),v).ok);for(const a of ['', 'NaN','1/0',String(v+1)]){assert(!lesson.checkAnswer(a,v).ok);neg++;}rows.push(['geometry13',i+1,'practice',t.q,v,t.s].join('\t'));count++;});
assert.equal(count,150);console.log(`${count} trainer answers; ${neg} invalid/wrong inputs rejected; ${round} rounded decimal answers; ${degree} degree-suffix answers; 8 stored-state checks PASS`);if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.join('\n')+'\n');
