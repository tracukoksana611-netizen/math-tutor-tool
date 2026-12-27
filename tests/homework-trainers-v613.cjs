const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i),fact=n=>range(1,n).reduce((a,b)=>a*b,1),choose=(n,k)=>fact(n)/(fact(k)*fact(n-k));
const f=x=>x**3-27*x-4,g=x=>x*x-4*x+1,h=x=>x**3-3*x;const sample=[7,5,2,3,5,4,7,7,2,3,5,9,7],mean=a=>a.reduce((s,x)=>s+x,0)/a.length,med=a=>{let b=[...a].sort((a,b)=>a-b);return (b[Math.floor((b.length-1)/2)]+b[Math.floor(b.length/2)])/2};
const pos=a=>a!==7.5&&(20*a+3)/(15-2*a)>0,logRoots=a=>[...new Set([(a-4)/2,4].filter(x=>x>0&&2*x-a+4>=0))],exp=a=>[...new Set([2,10/(2*a-1)].filter(t=>t>0&&Number.isFinite(t)))];
const keys={24:[0,2*3,3*2**2,5*7,-1/2**2,1/(2*Math.sqrt(4)),9+10-8/2,6+10,(6*(5+6)-2*5)/(5+6)**2,3*4**2/3,2*Math.cos(0),3*Math.exp(0),4*1+5,2+5-3-9,3*2**2-3,6*2,5/(5*0+1),4*(3-2)+2**2],25:[2*2,2*(-2),0,4,0,0,-Math.sqrt(27/3),Math.sqrt(27/3),f(-3),f(3),-27,3*4**2-27,Math.max(f(-1),f(1)),Math.min(f(-1),f(1)),4/2,g(2),2,Math.max(...[-2,-1,1,2].map(h))],26:[4,1/3,4,-1,1,1,2**2+5-1,2**3,3**2-1**2,1/3,-1,1**3+2,1/(4*2),1/2-1/2,2*(1*1/2),Math.sin(Math.PI/2),Math.log(Math.E),1-2+2+5],27:[3+2,3*2,fact(4),fact(0),fact(3),3**2,fact(6),7*6*5*4,choose(10,3),8*7,choose(8,2),10**4,9*9*8*7,fact(3)/fact(2),2*fact(4),10+8-3,choose(12,3),choose(7,2)*5],28:[20/1000,8/(5+8+7),(5+7)/20,3/6,0,Math.max(2,5,9,3)-Math.min(2,5,9,3),[...new Set(sample)].sort((a,b)=>sample.filter(x=>x===b).length-sample.filter(x=>x===a).length)[0],med(sample),mean(sample),med([8,1,3,6]),mean([2,4,6,8]),2/6,2/4,choose(8,2)/choose(20,2),(8/20)**2,4*6-2-5-9,mean([1,2,2,3,12])-med([1,2,2,3,12]),4/13],29:[12/3,6/(5-2),0,1,4/2,7-3,Math.max(...range(-100,100).filter(pos)),range(-11,11).filter(a=>logRoots(a).length===2).length,range(-10,20).find(a=>exp(a).some(t=>t<1)&&exp(a).some(t=>t>1)),(5+1)/(5-3),Math.sqrt(9),16/4,2,range(-3,3).filter(a=>a*a>1).length,range(-10,10).find(a=>a>1),Math.min(...logRoots(8)),(10/2+1)/2,range(-4,4).filter(a=>a!==1&&(a+2)/(a-1)>0).length]};
let count=0,neg=0,exact=0,rounded=0;const rows=['module\tnumber\tlevel\tcondition\tindependent_answer\tshown_explanation'];
for(const [n,vals] of Object.entries(keys)){
 const s=fs.readFileSync(`theory/algebra${n}.html`,'utf8'),data=JSON.parse(s.match(/const DATA=(\[.*?\]);/s)[1]);assert.equal(data.length,vals.length);
 const start=s.indexOf('function parse(s)'),end=s.indexOf('function escape',start),sanitize=s.slice(s.indexOf('function sanitizeLessonState'),s.indexOf('let state='));
 const c=vm.createContext({DATA:data});vm.runInContext(s.slice(start,end)+';'+sanitize,c);
 for(let i=0;i<vals.length;i++){
  const val=vals[i],d=data[i];c.v=d[2];c.a=String(val);assert(Math.abs(val-d[2])<1e-10,`${n}/${i+1}: ${val} vs ${d[2]}`);assert(vm.runInContext('correct(a,v)',c));
  for(const a of ['', 'not a number', '1/0', String(val)+'junk',String(val+1),'1 5','0^0','1/(0^-1)','1/1e309']){c.a=a;assert(!vm.runInContext('correct(a,v)',c),`${n}/${i+1}: ${a}`);neg++;}
  if(Number.isInteger(val)){c.a=String(val+.0001);assert(!vm.runInContext('correct(a,v)',c));exact++;}else{c.a=val.toFixed(3);assert(vm.runInContext('correct(a,v)',c));c.a=String(val+.0001);assert(!vm.runInContext('correct(a,v)',c));rounded++;}
  rows.push([`algebra${n}`,i+1,d[0],d[1].replace(/\s+/g,' '),String(val),d[3].replace(/\s+/g,' ')].join('\t'));count++;
 }
 c.raw={'0':{answer:String(vals[0]),ok:true},'1':{answer:'not a number',ok:true},'2':{answer:'draft',ok:null}};
 const cleaned=vm.runInContext('sanitizeLessonState(raw)',c);assert.equal(cleaned[0].ok,true);assert.equal(cleaned[1].ok,null);assert.equal(cleaned[2].answer,'draft');assert.equal(cleaned[2].ok,null);
}
assert.equal(count,108);console.log(`${count} trainer answers; ${neg} invalid/wrong inputs rejected; ${exact} integer tolerance checks; ${rounded} rounding pairs; 6 stored-state checks PASS`);if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.join('\n')+'\n');
