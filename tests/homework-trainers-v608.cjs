const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const r=Math.sqrt,h=(a,b,c)=>{const s=(a+b+c)/2;return r(s*(s-a)*(s-b)*(s-c))};
// Independently evaluated from the displayed data, in actual trainer order.
const expected={
6:[(180-40)/2,180-2*65,2*7+10,180/3,18/2,80/2,r(25-9),r(169-25),10*12/2,6*r(3)/2,36*r(3)/4,2*4,12*r(3)/6,12*r(3)/3,3*2,18/r(3),108*r(3)/4,r(64+36)],
7:[180-30-45,1/2,1/2,r(9+16),6/(2*0.5),r(50-25),6*r(2)*.5/(r(2)/2),r(36+144-72),5*r(3),r(75),8/r(2),(25+49-64)/70,(49+64-169)/112,120,30,2,16+49-28,10/20],
8:[8*5/2,12*7/2,48/8,(5+6+7)/2,12*2,3*4/2,6*10/4,8*8*r(3)/4,h(13,14,15),h(5,5,6),3*4*5/(4*2.5),30/15,h(10,10,12),5*12*13/(4*6.5),h(13,14,15)/21,13*14*15/(4*h(13,14,15)),6*8*r(3)/4,3**2],
9:[360-80-100-70,3+5+6+8,180-65,70,2*(6+9),4*7,2*(4+9),4*6,(8+14)/2,180-72,2*7,r(25+144),r(169-25),8*r(2),10/r(2),r(9+16),7+5-9,4+9-7,10/r(2),8+14+2*5,r(2*25+2*49-100),24/10,2*r(100-36),10*3/5,180/5,180-55,6**2,90,2*8*.5,2*12-9],
10:[100,100/2,2*35,120/2,90,360-80,42,(100+40)/2,2*80-90,(140-60)/2,3*8/4,3+5*6/3,240/2,180-65,2*35+50,36/4,r(100-36),180-70],
11:[8*5,7*4,6**2,6*8/2,(8+14)*5/2,11*5,6*10/2,8**2/2,2*5*2,100/4,100/2,10*12/4,8*12*r(3)/2,10*16/4,r(2*72),48/(2*8),2*60/(8+12),2*24/100],
12:[180*(5-2),6*(6-3)/2,8*3,360/6,90,10-3,180-360/8,10*7/2,360/24,6/2,4,6*r(3)/3,360/(180-150),1260/180+2,8,6*r(2)/2,4*r(3)/2,6*r(3)/6]};
let count=0,neg=0,round=0,degree=0;const rows=['module\tnumber\tlevel\tcondition\tindependent_answer\tshown_explanation'];
for(const [n,keys] of Object.entries(expected)){
 const s=fs.readFileSync(`theory/geometry${n}.html`,'utf8'),data=JSON.parse(s.match(/const DATA=(\[.*?\]);/s)[1]);assert.equal(data.length,keys.length);
 const start=s.indexOf('function parse(s)'),end=s.indexOf('function escape',start),sanitize=s.slice(s.indexOf('function sanitizeLessonState'),s.indexOf('let state='));
 const c=vm.createContext({DATA:data});vm.runInContext(s.slice(start,end)+';'+sanitize,c);
 for(let i=0;i<keys.length;i++){
  const val=keys[i],d=data[i];assert(Math.abs(val-d[2])<1e-10,`${n}/${i+1}: ${val} vs ${d[2]}`);assert(d[1]&&d[3]);c.i=i;c.a=String(val);assert(vm.runInContext('practiceAnswer608(a,i)',c));
  for(const a of ['', 'not a number', '1/0', String(val)+'junk',String(val+1), '1 5']){c.a=a;assert(!vm.runInContext('practiceAnswer608(a,i)',c),`${n}/${i+1}: ${a}`);neg++;}
  if(Number.isInteger(val)){c.a=String(val+.001);assert(!vm.runInContext('practiceAnswer608(a,i)',c));neg++;}
  else{c.a=val.toFixed(3).replace('.',',');assert(vm.runInContext('practiceAnswer608(a,i)',c));round++;}
  c.a=String(val)+'°';if(vm.runInContext('practiceAnswer608(a,i)',c))degree++;
  rows.push([`geometry${n}`,i+1,d[0],d[1].replace(/\s+/g,' '),val,d[3].replace(/\s+/g,' ')].join('\t'));count++;
 }
 c.raw={'0':{answer:String(keys[0]),ok:true},'1':{answer:String(keys[1]+1),ok:true},'2':{answer:'draft',ok:null}};
 const cleaned=vm.runInContext('sanitizeLessonState(raw)',c);assert.equal(cleaned[0].ok,true);assert.equal(cleaned[1].ok,null);assert.equal(cleaned[2].answer,'draft');assert.equal(cleaned[2].ok,null);
 if(n==='8'){assert.equal(data[4][2],h(6,8,10));assert.equal(data[11][2],h(5,12,13)/15);assert(20>100/(3*r(3))&&30>100/(3*r(3)));}
}
assert.equal(count,138);console.log(`${count} trainer answers; ${neg} invalid/wrong inputs rejected; ${round} rounded decimal answers; ${degree} degree-suffix answers; 7 stored-state checks PASS`);if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.join('\n')+'\n');
