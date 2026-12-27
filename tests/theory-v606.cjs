const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const r=Math.sqrt,p=Math.PI,heron=(a,b,c)=>{let s=(a+b+c)/2;return r(s*(s-a)*(s-b)*(s-c))};
// Independently derived keys in visible test order. The data are read from the actual HTML.
const expected={
algebra4:[0,-1,4,1/2+1/4,3*4/(3*2*2),4*4*(8-7)/(3*4),5**3,-2,9/4,6/4],
algebra5:[6,6,8*9,3,r(8),2,2**3,2-r(3),3-2,2],
algebra6:[32,3,0,-3,5/2,3,4,-3,4,7*4],
algebra7:[1/2,1/2,-1,1/2,-1,1/2,1/2,1-2*(3/5)**2,-3/5,2-r(3)],
algebra8:[[-4],[11],'none','all',[2,3],[-1/2,3],[-6/5],'none',[-r(7),r(7)],[-2,-1,1,2]],
algebra9:['(-inf;15/2)','(-inf;-1/2]','[-2;5)','[2;3]','(-inf;2) U (3;inf)','(2;3)','(-inf;2) U (2;inf)','{2}','all','[-sqrt(2);sqrt(2)]'],
algebra10:[[0],[-2,0],[1/2],'none',[-3],[2],[-2/3,1],'none',[1/2,2],[(3-r(5))/2,(3+r(5))/2]],
algebra11:['(-inf;-2) U (5;inf)','(-2;5)','(-inf;-2] U (5;inf)','[-2;5)','(-inf;0] U (2;inf)','(-1;2) U (4;inf)','[1;2) U (3;inf)','none','(-inf;0]','(-inf;1) U (1;3)'],
algebra12:[[9],'none',[-8],[4],[-1,2],[2+r(2)],[0,1],[-3,3],'none',[4]],
algebra13:['[0;9]','(4;inf)','[1;5)','[7;inf)','[5;inf)','(24/19;inf)','[(1+sqrt(17))/2;inf)','[-2;2)','(-1;3)','none'],
algebra14:[-5/2,15/3,-3/2,2,3,1,1,2,7/3,2],
algebra15:['(3;inf)','(-inf;3)','(-inf;-2)','[-4;0)','(3;inf)','[0;1]','[0;3)','[-1/2;inf)','(0;2)','[-1;1]'],
algebra16:[[256],[64-5],[2],[2],[4],[2],[4],[4],[1/3,9],[3]],
algebra17:['(5;inf)','(3/2;5)','(1/2;inf)','(3;inf)','(0;4)','[4;inf)','[1;inf)','(1;3)','(3;5]','none'],
algebra18:[30,60,45,210,135,135,2,0,45/2,2],
algebra19:['(0;180)','[0;180]','(30;150)','[0;30] U [150;360)','(45;90) U (225;270)','{0} U (90;180] U (270;360)','(0;45) U (180;225)','[90;180) U [270;360)','[45;90) U [225;270)','(0;360)'],
algebra20:[[-3,3],[1,3],[4,3],[4,3],[2,-1],[-1,2],[-1,3],[5,-2],[11/3,5/3],[22/7,9/7]],
algebra21:[3,2+4*3,2*3**3,-5+5*(-2),3,3**5/81,r(2),2*r(2)+4+4*r(2)+8,3*(2**5-1),5*7],
algebra22:[5,2,9,4,-5,3,1/4,3,p,-2],
algebra24:[0,6,35,9+10-4,(6*11-2*5)/121,16,2,3,12-3,4+4],
algebra25:[4,-4,4,-3,50,-58,-27,3*16-27,2,2],
algebra26:[4,1/3,-1,4+4,9-1,1/3,-1,1+2,1,5+1-2+2],
algebra27:[3+2,3*2,1,6*5*4*3*2,10*9*8/6,8*7,8*7/2,10**4,4*3*2*2,7*6/2*5],
algebra28:[20/1000,8/20,3/6,7,(7+5+2+3+5+4+7+7+2+3+5+9+7)/13,(3+6)/2,5,2/6,(8/20)**2,4/13],
algebra29:[4,2,1,7,6,3,3,4,2,[-4,-3,2,3,4].length],
geometry6:[70,50,60,r(25-9),10*12/2,3*r(3),9*r(3),8,6,r(64+36)],
geometry7:[105,1/2,5,6,5*r(3),r(75),4*r(2),1/7,30,1/2],
geometry8:[8*5/2,12*7/2,9,6*10/4,heron(13,14,15),heron(5,5,6),3*4*5/10,30/15,84/21,9],
geometry9:[110,115,11,108,13,5*r(2),5,7+5-9,r(2*25+2*49-100),2*r(100-36)],
geometry10:[100,50,70,90,(100+40)/2,(140-60)/2,3*8/4,120,2*35+50,8],
geometry11:[8*5,7*4,6*8/2,6*10/2,5*4*2/2,100/4,100/2,10*12/4,12,2*24/100],
geometry12:[540,9,60,135,15,3,4,2*r(3),8,r(3)],
geometry14:[1,1,90,5,17,8,12,30,3*r(3),6/10],
geometry15:[6*9,64,6,14*5,70+24,3*4*5,2*(12+15+20),96/12,20*5,27],
geometry16:[5,12,18*5/3,5,36+4*6*5/2,36*4/3,3*100/25,13,(24+8)*5/2,8],
geometry17:[5,8,2*p*3*5,p*16*3,10,5,10,p*9*6,9,2.5],
geometry18:[5,5,p*9*4/3,12,9,6*3/9,180,3,p*((5+2)*5+25+4),7/8],
geometry19:[5,8,4*p*27/3,16*p,6,2*p*27/3,3*p*9,12,2*p*5*2,2*p*9/3],
geometry20:[5,[1,3],[2,6],5,[1,3,3],[1,-2,3],2,3,5,[2,-8]],
geometry21:[[3,4],[5,3],[6,2],[3,4,-2],[5,-1,-2],[-3,-3,8],[-6,2],[3,-1],[3/5,4/5],3],
};
let total=0,negative=0,extra=0;const rows=['module\tnumber\tdata_index\tcondition\tindependent_key'];
for(const [name,keys] of Object.entries(expected)){
 const s=fs.readFileSync('theory/'+name+'.html','utf8');const data=JSON.parse(s.match(/const DATA=(\[.*?\]);/s)[1]),ids=JSON.parse(s.match(/const testIds=(\[.*?\]);/)[1]);
 assert.equal(ids.length,10);assert.equal(new Set(ids).size,10);assert.equal(keys.length,10);const start=s.indexOf('function parse(s)'),end=s.indexOf('function escape',start);assert(start>=0&&end>start);const ctx=vm.createContext({});vm.runInContext(s.slice(start,end)+';'+s.slice(s.indexOf('function testAnswer606'),s.indexOf('const testIds')),ctx);
 const verify=(a,q,v)=>{ctx.a=a;ctx.q=q;ctx.v=v;return vm.runInContext('correct(testAnswer606(a,q,v),v)',ctx)};
 for(let j=0;j<10;j++){const i=ids[j],d=data[i],key=keys[j];assert(d&&d[1]&&d[3],`${name}/${j+1}`);const val=Array.isArray(key)?key.join(';'):String(key);assert(verify(val,d[1],d[2]),`${name}/${j+1} expected ${val} actual ${JSON.stringify(d[2])}`);assert(!verify('not a valid answer',d[1],d[2]),`${name}/${j+1} malformed accepted`);assert(!verify('',d[1],d[2]),`${name}/${j+1} blank accepted`);total++;negative+=2;rows.push([name,j+1,i,d[1].replace(/\s+/g,' '),val].join('\t'));}
 assert(s.includes("Заповни завдання: ")&&s.includes("$('t'+(missing[0]-1)).focus();return"));
 if(name==='algebra8'){assert(verify('x=±√7',data[16][1],data[16][2]));assert(verify('{3; 2}',data[8][1],data[8][2]));assert(!verify('2;2',data[8][1],data[8][2]));extra+=3;}
 if(name==='algebra9'){assert(!verify('(-inf;7 .5)',data[0][1],data[0][2]));assert(!verify('[-2;5]',data[6][1],data[6][2]));extra+=2;}
 if(name==='algebra18'){assert(verify('30°',data[0][1],data[0][2]));assert(!verify('2°',data[10][1],2));extra+=2;}
 if(name==='algebra19'){assert(verify('(0°;180°)',data[0][1],data[0][2]));assert(!verify('(0;1 80)',data[0][1],data[0][2]));extra+=2;}
 if(name==='geometry20'){assert(verify('(1;3)',data[1][1],data[1][2]));assert(!verify('(1;3',data[1][1],data[1][2]));assert(!verify('1;3)',data[1][1],data[1][2]));extra+=3;}
}
assert.equal(total,400);assert.equal(Object.keys(expected).length,40);console.log(`${total} independent expected answers; ${negative} blank/malformed rejections; ${extra} targeted checks PASS`);if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.join('\n')+'\n');
