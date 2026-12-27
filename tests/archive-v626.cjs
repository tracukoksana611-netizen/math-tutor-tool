const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const cases={"23-travnia": {"mc": [2, 3, 2, 0, 4, 4, 0, 1, 2, 1, 4, 2, 3, 1, 1], "match": ["ВБА", "ДБГ", "ВГБ"], "short": [64, 90, 5120, 0.25]}, "30-travnia": {"mc": [4, 0, 0, 1, 3, 2, 0, 1, 1, 2, 3, 4, 1, 2, 1], "match": ["ДБГ", "АДБ", "БДВ"], "short": [1.5, 128, 1664, 13]}, "10-chervnia": {"mc": [3, 0, 4, 4, 3, 0, 1, 3, 2, 0, 3, 1, 0, 3, 4], "match": ["ГАВ", "ДАВ", "БВД"], "short": [118.5, 7.44, 243, 26]}, "11-chervnia": {"mc": [0, 2, 3, 2, 0, 1, 2, 0, 4, 2, 3, 1, 0, 3, 2], "match": ["ВБА", "ВБД", "ВГА"], "short": [-14, 5040, 3.75, 8.5]}};
let records=0,keys=0,figs=0;
for(const [d,k] of Object.entries(cases)){
 const f=d+'.html',s=fs.readFileSync('past-nmt/2026/'+f,'utf8'),a=vm.runInNewContext(s.match(/const tasks\s*=\s*(\[.*?\]);/s)[1]);assert.equal(a.length,22);records+=a.length;
 if(d==='23-travnia'){const active=vm.runInNewContext(s.match(/const correctTasks\s*=\s*(\[.*?\]);/s)[1],{tasks:a});const solutions=vm.runInNewContext(s.match(/const fullSolutions\s*=\s*(\[.*?\]);/s)[1]);assert.equal(solutions.length,22);for(let i=0;i<22;i++){assert.equal(JSON.stringify(active[i]),JSON.stringify(Object.fromEntries(Object.entries(a[i]).filter(([k])=>k!=='e'))));assert.equal(solutions[i].html,a[i].e);}assert(a[17].q.includes('CK\\) є бісектрисою'));}
 for(let i=0;i<15;i++){const t=a[i];assert.equal(t.a,k.mc[i],`${f}/${i+1}`);assert.equal(new Set(t.o).size,t.o.length);keys++;}
 for(let i=0;i<3;i++){const t=a[15+i];assert.equal(t.a.join(''),k.match[i],`${f}/${16+i}`);keys+=t.a.length;}
 for(let i=0;i<4;i++){const t=a[18+i];assert.equal(Number(String(t.input).replace(',','.')),k.short[i],`${f}/${19+i}`);keys++;}
 for(const t of a){for(const [key,value] of Object.entries(t)){if(/^img\d*$/.test(key)&&typeof value==='string'){assert(value.startsWith('data:image/'));assert(Buffer.from(value.split(',')[1],'base64').length>100);figs++;}}assert(t.e?.length>5);}
 for(const m of s.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)){if(m[1].trim())new vm.Script(m[1],{filename:f});}
 if(d==='30-travnia'){assert(a[7].q.includes('тетраедр')&&a[7].a===1);assert(a[20].q.includes('16 см')&&!a[20].img);assert(!s.includes("document.querySelectorAll('input').forEach(x=>{x.checked=false;x.value=''})"));}
 if(d==='10-chervnia'){assert(a[7].q.includes('реконструкція')&&a[16].q.includes('реконструкція'));assert(a[17].e.includes('360'));}
}
assert.equal(records,88);assert.equal(keys,112);assert.equal(figs,26);
const h=fs.readFileSync('past-nmt/archive.html','utf8');assert.equal((h.match(/перевірено V626 \(22 завдання;/g)||[]).length,4);
console.log(`${records} tasks, ${keys} keys, ${figs} linked images. PASS`);
