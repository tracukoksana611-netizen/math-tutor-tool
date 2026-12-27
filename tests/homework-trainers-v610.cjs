const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const r=Math.sqrt,p=Math.PI,deg=x=>x*p/180;
const expected={
4:[0,(5-2)/(2-5),-6/-3,(9-1)/(3-1),(12-0)/(15*0+30),(2/3)**3,1/(2*(2-1))+1/4,(9-2)/(9-1)-3/4,2*9/2*4/(6*3*2),(16*8/15)/(12*2*4/(64-49)),(5*3/3)**3,-2,1/2-1/4,(36-9)/(36-18),(2/3)**-2,((16-1)/(4-1))/((4+1)/(4-2)),(1-5)/(5-1)+(25-1)/(5-1),(4/(4-2))/(16/(16-4))],
5:[r(36),r((-6)**2),Math.cbrt((-6)**3),r(64*81),r(128)/r(2),r(81)**2,Math.cbrt(81)/Math.cbrt(3),r(1024)**(1/5),(8**3)**(1/6),(8**5)**(1/15),32**(3/5),Math.abs(r(3)-2),r(72)+r(18),1/(r(3)+1),r(9)+Math.cbrt(-8),4**(1/6),r(9+16),2097152**(1/21)],
6:[2**5,7**0,2**-3,3,4,0,1,3,-3,5/2,1/3,3+2,Math.log2(40/5),8**(2/3),3/2,5,-3,Math.log2((-4)**2),2**5,Math.log2(r(8)),7*2**2/1**3,2**2+4*5**(2*Math.log(2)/Math.log(5))],
7:[Math.sin(deg(30)),Math.cos(deg(60)),1,-1,1,60/180,Math.sin(deg(150)),Math.cos(deg(120)),-1,Math.sin(deg(390)),Math.cos(deg(-60)),1-2*(3/5)**2,Math.sin(deg(75)),Math.cos(deg(75)),-r(1-(4/5)**2),2*(3/5)*(4/5),30,Math.tan(deg(15))],
8:[[-4],[-2.4/.6],[-5/14*7],[6+5],'none','all',[-3,3],'none',[2,3],[(5-7)/4,(5+7)/4],[-7,2],[4,10],[(13-11)/6,(13+11)/6],[-60/50],'none',[0,5],[-r(7),r(7)],[-2,-1,1,2],[-3,0,3],'none',[-1,1],[(1-17)/24,(1+17)/24],'all','none']};
// 100 independently evaluated task keys. Normalize floating point round-off for exact integer keys.
let count=0,neg=0,round=0;const rows=['module\tnumber\tlevel\tcondition\tindependent_answer\tshown_explanation'];
const fmt=v=>Array.isArray(v)?v.join(';'):String(v);
for(const [n,keys] of Object.entries(expected)){
 const s=fs.readFileSync(`theory/algebra${n}.html`,'utf8'),data=JSON.parse(s.match(/const DATA=(\[.*?\]);/s)[1]);assert.equal(data.length,keys.length);
 const start=s.indexOf('function parse(s)'),end=s.indexOf('function escape',start),sanitize=s.slice(s.indexOf('function sanitizeLessonState'),s.indexOf('let state='));
 const c=vm.createContext({DATA:data});vm.runInContext(s.slice(start,end)+';'+sanitize,c);
 for(let i=0;i<keys.length;i++){
  const val=keys[i],d=data[i];if(Array.isArray(val)){assert(Array.isArray(d[2]));assert.equal(d[2].length,val.length);val.forEach((v,j)=>assert(Math.abs(v-d[2][j])<1e-10));}else if(typeof val==='string')assert.equal(d[2],val);else assert(Math.abs(val-d[2])<1e-10,`${n}/${i+1}: ${val} vs ${d[2]}`);assert(d[1]&&d[3]);c.v=d[2];c.a=fmt(val);assert(vm.runInContext('correct(a,v)',c),`${n}/${i+1} ${c.a}`);
  const wrong=Array.isArray(val)?fmt(val.map((x,j)=>j===0?x+1:x)):typeof val==='string'?(val==='none'?'all':'none'):String(val+1);
  for(const a of ['', 'not a number', '1/0', fmt(val)+'junk',wrong,'1 5']){c.a=a;assert(!vm.runInContext('correct(a,v)',c),`${n}/${i+1}: ${a}`);neg++;}
  if(Array.isArray(val)){for(const a of [fmt([...val,9]),fmt(val.map((x,j)=>j===0?x+.001:x))]){c.a=a;assert(!vm.runInContext('correct(a,v)',c),`${n}/${i+1}: ${a}`);neg++;}if(val.length>1){c.a=fmt(val.slice(0,-1));assert(!vm.runInContext('correct(a,v)',c));neg++;}}
  else if(typeof val==='number'&&Number.isInteger(d[2])){c.a=String(val+.001);assert(!vm.runInContext('correct(a,v)',c));neg++;}
  if(typeof val==='number'&&!Number.isInteger(d[2])){c.a=val.toFixed(3).replace('.',',');assert(vm.runInContext('correct(a,v)',c));round++;}
  if(Array.isArray(val)&&val.some(x=>!Number.isInteger(x))){c.a=val.map(x=>Number(x.toFixed(3))).join(';');assert(vm.runInContext('correct(a,v)',c));round++;}
  rows.push([`algebra${n}`,i+1,d[0],d[1].replace(/\s+/g,' '),fmt(val),d[3].replace(/\s+/g,' ')].join('\t'));count++;
 }
 c.raw={'0':{answer:fmt(keys[0]),ok:true},'1':{answer:'not a number',ok:true},'2':{answer:'draft',ok:null}};
 const cleaned=vm.runInContext('sanitizeLessonState(raw)',c);assert.equal(cleaned[0].ok,true);assert.equal(cleaned[1].ok,null);assert.equal(cleaned[2].answer,'draft');assert.equal(cleaned[2].ok,null);
 if(n==='5')for(const [i,a] of [[15,'∛2'],[15,'cbrt(2)'],[2,'∛(-216)'],[8,'2√2'],[12,'9√2'],[11,'2-√3']]){c.a=a;c.v=data[i][2];assert(vm.runInContext('correct(a,v)',c),`${i+1} ${a}`);}
 if(n==='8')for(const [i,a] of [[5,'x∈ℝ'],[5,'усі дійсні числа'],[16,'x=±√7'],[16,'{√7;−√7}'],[7,'∅']]){c.a=a;c.v=data[i][2];assert(vm.runInContext('correct(a,v)',c),`${i+1} ${a}`);}
}
assert.equal(count,100);console.log(`${count} trainer answers; ${neg} invalid/wrong inputs rejected; ${round} rounded decimal answers; 11 equivalent notation checks; 5 stored-state checks PASS`);if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.join('\n')+'\n');
