const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const r=Math.sqrt;
const keys={9:['(-inf;15/2)','(-inf;11)','(-inf;5)','(-inf;-1/2]','(-2;inf)','(-inf;3]','[-2;5)','(1;4]','[-1;1]','[2;3]','(-inf;2) U (3;inf)','(2;3)','(-inf;-2] U [2;inf)','[-2;2]','(-2;2)','[-3;1]','(-inf;2) U (2;inf)','{2}','none','all','none','all','{-1}','[-sqrt(2);sqrt(2)]'],10:[[0],[3],[-2,0],[1/2],[4],[2],[-3],'none',[-3],[2],[2],[2],[4],[-2/3,1],[0],[0],'none','none',[2],[1/2,2],[(3-r(5))/2,(3+r(5))/2],[(-3-r(5))/2,(-3+r(5))/2,(3-r(5))/2,(3+r(5))/2],'none',[-6-r(61),-6+r(61)]],11:['(-inf;-2) U (5;inf)','(-2;5)','(-inf;-2] U (5;inf)','[-2;5)','(-inf;-3) U (1;inf)','(-3;1]','(-inf;0] U (2;inf)','(-1;3)','(-1;2) U (4;inf)','(-inf;-1] U [2;4)','[1;2) U (3;inf)','(1;inf)','none','(-inf;2) U (2;inf)','(-inf;0]','(-inf;-1) U (-1;2) U (2;inf)','(-inf;-3] U (0;1] U (2;inf)','(-inf;1) U (1;3)'],12:[[9],[18],[-1],'none',[-8],[16],[4],[-1,2],[2+r(2)],[0,1],[1],[3],[-3,3],[3],[3],[16**4],'none',[4]],13:['[0;9]','(4;inf)','[1;5)','[7;inf)','none','[0;inf)','[5;inf)','[5/2;3)','(24/19;inf)','(2;inf)','[(1+sqrt(17))/2;inf)','[0;1]','[-2;2)','[-2;2]','(-1;3)','(-inf;-1] U [3;inf)','(-inf;-8)','none'],14:[-5/2,5,3,-3/2,-1,1/4,2,1,3,1,1,2,-1/3,4,7/3,5,0,2],15:['(3;inf)','(-inf;3)','(-inf;3]','(-inf;-2)','[-3/2;inf)','(-inf;2)','[-4;0)','(-inf;0]','(3;inf)','[0;1]','[0;3)','[-1/2;inf)','(-inf;-1) U (0;inf)','(-inf;-2] U [0;inf)','(0;2)','(-inf;0] U [2;inf)','none','[-1;1]'],16:[[2**8],[2**6-5],[3**2],[2],[4],[1/8],[2],[27],[4],[2],[4],[4],[2,3],[1/16,2],[1/3,9],'none',[-1,4],[3]]};
let count=0,neg=0,exact=0;const rows=['module\tnumber\tlevel\tcondition\tindependent_answer\tshown_explanation'];
const fmt=v=>Array.isArray(v)?v.join(';'):String(v);
for(const [n,vals] of Object.entries(keys)){
 const s=fs.readFileSync(`theory/algebra${n}.html`,'utf8'),data=JSON.parse(s.match(/const DATA=(\[.*?\]);/s)[1]);assert.equal(data.length,vals.length);
 const start=s.indexOf('function parse(s)'),end=s.indexOf('function escape',start),sanitize=s.slice(s.indexOf('function sanitizeLessonState'),s.indexOf('let state='));
 const c=vm.createContext({DATA:data});vm.runInContext(s.slice(start,end)+';'+sanitize,c);
 for(let i=0;i<vals.length;i++){
  const val=vals[i],d=data[i];c.v=d[2];c.a=fmt(val);const interval=[9,11,13,15].includes(+n);
  assert(vm.runInContext('correct(a,v)',c),`${n}/${i+1} ${c.a} vs ${JSON.stringify(d[2])}`);
  if(Array.isArray(val)){assert.equal(d[2].length,val.length);val.forEach((v,j)=>assert(Math.abs(v-d[2][j])<1e-10));}else if(typeof val==='number')assert(Math.abs(val-d[2])<1e-10);else if(!interval)assert.equal(val,d[2]);
  const wrong=Array.isArray(val)?fmt(val.map((x,j)=>j===0?x+1:x)):typeof val==='number'?String(val+1):val==='none'?'all':'none';
  for(const a of ['', 'not a number', '1/0', fmt(val)+'junk',wrong,'1 5']){c.a=a;assert(!vm.runInContext('correct(a,v)',c),`${n}/${i+1}: ${a}`);neg++;}
  if(interval){c.a=fmt(val).replace('inf','∞').replaceAll(' U ',' ∪ ');assert(vm.runInContext('correct(a,v)',c)); if(!['none','all'].includes(val)){c.a=fmt(val)+' U [3;2]';assert(!vm.runInContext('correct(a,v)',c));neg++;}}
  if(Array.isArray(val)&&val.every(Number.isInteger)){c.a=fmt(val.map((x,j)=>j===0?x+0.001:x));assert(!vm.runInContext('correct(a,v)',c));exact++;}
  if(typeof val==='number'&&Number.isInteger(val)){c.a=String(val+.001);assert(!vm.runInContext('correct(a,v)',c));exact++;}
  rows.push([`algebra${n}`,i+1,d[0],d[1].replace(/\s+/g,' '),fmt(val),d[3].replace(/\s+/g,' ')].join('\t'));count++;
 }
 c.raw={'0':{answer:fmt(vals[0]),ok:true},'1':{answer:'not a number',ok:true},'2':{answer:'draft',ok:null}};
 const cleaned=vm.runInContext('sanitizeLessonState(raw)',c);assert.equal(cleaned[0].ok,true);assert.equal(cleaned[1].ok,null);assert.equal(cleaned[2].answer,'draft');assert.equal(cleaned[2].ok,null);
 if(+n===9){for(const [a,v,ok] of [['(-inf;5.0004)','(-inf;5)',false],['[-1;1)','[-1;1]',false],['[-1;0] U (0;1]','[-1;1]',true],['[0;1] U (1;2)','[0;2)',true],['(1;2) U (2;3)','(1;3)',false],['x∈ℝ','all',true]]){c.a=a;c.v=v;assert.equal(vm.runInContext('correct(a,v)',c),ok);}}
}
assert.equal(count,156);console.log(`${count} trainer answers; ${neg} invalid/wrong inputs rejected; ${exact} integer tolerance checks; 8 stored-state checks; 6 interval edge cases PASS`);if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.join('\n')+'\n');
