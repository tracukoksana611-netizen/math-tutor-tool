const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const r=Math.sqrt;
const keys={17:['(5;inf)','(3/2;5)','(0;1]','(1/2;inf)','[9;inf)','(1;2)','(3;inf)','(1/5;1)','(0;4)','[4;inf)','[1;inf)','(1;3)','[1/16;256]','(0;1/2) U (4;inf)','(3;5]','(-2;1]','(-inf;-1]','none'],18:[30,60,45,45,90,180,210,240,135,135,2,0,15,120,45/2,4,30,2],19:['(0;180)','[0;180]','(90;270)','(30;150)','[90;270]','none','[0;30] U [150;360)','[0;60) U (300;360)','(45;90) U (225;270)','{0} U (90;180] U (270;360)','(0;45) U (180;225)','[90;180) U [270;360)','[15;75] U [195;255]','(45;135) U (225;315)','[45;90) U [225;270)','(0;45] U (180;225]','{90}','(0;360)'],20:[[-3,3],[1,3],[2,-5],[4,3],[3,6],[2,4],[4,3],[4,2],[2,-1],[-1,2],[-1,3],[5,-2],[6,3],[4,2],[11/3,5/3],[4,6],[2,-1],[22/7,9/7]],21:[3,14,3,54,-2,-3,-15,-57,3,3,Math.sqrt(2),12+6*Math.sqrt(2),1,14,93,12,2/3,35],22:[5,2,7,9,5,4,4,-3,-5,3,1/4,3,3,16,Math.PI,5,-4,-2]};
let count=0,neg=0,exact=0;const rows=['module\tnumber\tlevel\tcondition\tindependent_answer\tshown_explanation'];
const fmt=v=>Array.isArray(v)?v.join(';'):String(v);
for(const [n,vals] of Object.entries(keys)){
 const s=fs.readFileSync(`theory/algebra${n}.html`,'utf8'),data=JSON.parse(s.match(/const DATA=(\[.*?\]);/s)[1]);assert.equal(data.length,vals.length);
 const start=s.indexOf('function parse(s)'),end=s.indexOf('function escape',start),sanitize=s.slice(s.indexOf('function sanitizeLessonState'),s.indexOf('let state='));
 const c=vm.createContext({DATA:data});vm.runInContext(s.slice(start,end)+';'+sanitize,c);
 for(let i=0;i<vals.length;i++){
  const val=vals[i],d=data[i];c.v=d[2];c.a=fmt(val);const interval=[17,19].includes(+n);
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
 if(+n===19){for(const [a,v,ok] of [['{90°}','{90}',true],['[0°;180°]','[0;180]',true],['{90.0004}','{90}',false],['(0;180]','[0;180]',false]]){c.a=a;c.v=v;assert.equal(vm.runInContext('correct(a,v)',c),ok);}}
 if(+n===18){c.a='30°';c.v=30;assert(vm.runInContext('correct(a,v)',c));c.a='2°';c.v=2;assert(!vm.runInContext('correct(a,v)',c));}

}
assert.equal(count,108);console.log(`${count} trainer answers; ${neg} invalid/wrong inputs rejected; ${exact} integer tolerance checks; 6 stored-state checks PASS`);if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.join('\n')+'\n');
