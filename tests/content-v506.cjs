const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');process.chdir(path.resolve(__dirname,'..'));const data=require('../assets/grade6-v506-data.js'),m=require('../assets/grade6-v506.js');let units=0,questions=0,routes=0;for(const [name,lang] of Object.entries(m.orders)){const h=fs.readFileSync('school/'+name+'.html','utf8');for(const f of ['grade6-v506.css','grade6-v506-data.js','grade6-v506.js'])assert(h.includes(f));for(const [language,order] of Object.entries(lang)){order.forEach((v,i)=>{assert.equal(m.unit(name,language,i),v);assert(data[name][v]);routes++})}for(const [i,d] of Object.entries(data[name])){units++;assert.equal(d.rule.length,2);assert.equal(d.mistake.length,2);assert.equal(d.tasks.length,4);assert.equal(d.homework.length,2);for(const q of [...d.tasks,...d.homework]){assert(q.question.every(Boolean));assert(m.equal(q.answer,q.answer));questions++}}}assert.equal(units,36);assert.equal(questions,216);assert.equal(routes,72);assert(m.equal('4,50','4.5'));assert(m.equal('2 1/4','9/4'));assert(m.equal('6/9','2/3'));assert(!m.equal('6/9','2/3',true));assert(m.equal('2/3','2/3',true));for(const x of ['','0/0','Infinity','2+2','1e2','6/0','0.6666'])assert(!m.equal(x,'2/3'),x);assert(!m.equal('0.6666666666666666666666666666666667','2/3'));const sw=fs.readFileSync('sw.js','utf8');assert(Number(sw.match(/CACHE_VERSION = 'v(\d+)'/)[1])>=506);for(const f of ['grade6-v506.css','grade6-v506-data.js','grade6-v506.js'])assert(sw.includes(`BASE + 'assets/${f}'`));console.log(`${units} topics; ${questions} new exercises; ${routes} language routes; exact rational comparison checked`);
// Reviewed arithmetic/logic keys in unit order; independent of the runtime checker.
const expected={
 divisibility:[
 '35 6 42 12 72 9','3 3 108 990 1 1','2 3 37 120 4 8','3 2 5 30 7 5','6 60 12 36 14 56'],
 fractions6:[
 '8 18 56 49 28 60','2/3 5/7 2/3 2/3 3/5 7/11','12 24 8 180 42 25','5/12 13/24 25/6 13/30 29/36 17/12','2/7 3/10 4 1 1/6 1','3/2 3/8 3/2 9/4 3/4 3','14 49 100 90 42 60','45 72 147 180 81 77','3/5 4 30 49 3/4 16'],
 proportions:[
 '15 36 15 10 27 28','15 2 7 20000 60 7/2','30 57 75 1050 117 225','6 15 2 9 4 12','35 84 48 45 81 60','90 240 450 240 220 300','25 45/2 25 24 40 175/2','120 276 162 480 270 135'],
 rational:[
 '-4 3 -6 -2 -6 6','-9 3/5 12 7/4 0 11/4','8 3/4 7 9 4 8','-3 -7/10 -3/4 8 -1/4 9','-3 -23/10 1/6 -14 -11 -5/8','13 -11 1/10 -11/10 -7 -13/18','-42 72 -2/3 -120 3/10 -2/3','-8 8 -3/4 4 -4 5/8','11 -1 4/15 13 19 -14'],
 coordinates:[
 '-4 -3 3 0 0 -4','1 2 3 4 4 2','0 0 0 -3 4 0','6 5 5 -15 -7 8','7 8 24 28 9 25']
};
let reviewed=0;for(const [name,rows] of Object.entries(expected))rows.forEach((row,i)=>{const d=data[name][i];assert.equal(d.example.length,2);assert(d.example.every(Boolean));const vals=[...d.tasks,...d.homework].map(q=>q.answer);assert.deepEqual(vals,row.split(' '),`${name}/${i}`);reviewed+=vals.length});assert.equal(reviewed,216);
assert(m.equal('-2,30','-23/10'));assert(m.equal('−2 3/10','-23/10'));assert(m.equal('22.50','45/2'));assert(m.equal('0','0'));assert(!m.equal('','0'));assert(!m.equal('22.5001','45/2'));
console.log(`${reviewed} expected keys matched; bilingual worked examples and negative/zero/decimal edge cases checked`);
