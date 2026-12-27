const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const cases={"17-travnia": {"mc": [3, 3, 1, 2, 0, 2, 4, 0, 0, 2, 3, 1, 4, 0, 0], "match": ["ВАГ", "ВБД", "ДВБ"], "short": [11, 20, 384, 64]}, "24-travnia": {"mc": [1, 2, 2, 1, 0, 3, 3, 0, 3, 1, 4, 1, 0, 2, 4], "match": ["ГБД", "ВДГ", "ДБА"], "short": [-5, 12300, 144, 1152]}, "31-travnia": {"mc": [0, 2, 3, 4, 1, 2, 3, 4, 0, 1, 4, 2, 3, 3, 2], "match": ["ВДА", "ГАБ", "АДГ"], "short": [7, -9, 1350, 920]}, "2-chervnia": {"mc": [0, 0, 3, 3, 1, 0, 2, 2, 1, 4, 1, 3, 4, 2, 3], "match": ["АДБ", "ДБА", "АГБ"], "short": [7.25, -3.5, 30, 1920]}};
let records=0,keys=0,figs=0,norms=0;
for(const [d,k] of Object.entries(cases)){
 const s=fs.readFileSync('past-nmt/2025/'+d+'.html','utf8'),ctx=vm.createContext({});const i=s.indexOf('const tasks');if(d!=='17-travnia'){const start=s.indexOf(d==='31-travnia'?'const figures':'const svg');vm.runInContext(s.slice(start,i),ctx);}
 vm.runInContext('const tasks='+s.match(/const tasks\s*=\s*(\[.*?\]);/s)[1],ctx);
 if(d==='2-chervnia'){const p=s.indexOf('Object.assign(svg,',s.indexOf('const tasks'));const end=s.indexOf('tasks.splice',p);vm.runInContext(s.slice(p,end)+';tasks.splice(0,tasks.length,...t2);',ctx);assert.equal((s.match(/build\(\);/g)||[]).length,1);}
 const a=vm.runInContext('tasks',ctx),f=d==='17-travnia'?{}:vm.runInContext(d==='31-travnia'?'figures':'svg',ctx);assert.equal(a.length,22);records+=a.length;
 for(let i=0;i<15;i++){const t=a[i];assert.equal(t.a,k.mc[i]);assert.equal(new Set(t.o).size,t.o.length);keys++;}
 for(let i=0;i<3;i++){const t=a[15+i];assert.equal(t.a.join(''),k.match[i]);assert(t.a.every(x=>t.opts.some(o=>o[0]===x)));keys+=t.a.length;}
 for(let i=0;i<4;i++){const t=a[18+i];assert.equal(Number(t.input.replace(',','.')),k.short[i]);keys++;}
 for(const t of a){assert(t.q&&t.e);if(t.img){assert(t.img.startsWith('data:image/'));figs++;}if(t.fig){assert(f[t.fig]);figs++;}if(t.q.includes('class="graphset"'))figs+=5;}
 const norm=vm.runInNewContext(s.match(/function norm\(v\)\{[^}]*\}/)[0]+';norm');for(const [x,y] of [['−5,00','-5'],['+0004.0','4'],['.5','0,500']]){assert.equal(norm(x),norm(y));norms++;}for(const [x,y] of [['','0'],['1 2','12'],['4,5,0','4.5'],['0x10','16'],['4.51','4.5'],['4.50000000000000001','4.5']]){assert.notEqual(norm(x),norm(y));norms++;}
 for(const m of s.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)){if(m[1].trim())new vm.Script(m[1],{filename:d});}
 if(d==='24-travnia'){assert.equal(a[17].opts[4][1],String(3**6));assert(a[11].q.includes('належить стороні'));assert(a[15].q.includes('perp'));}
 if(d==='31-travnia'){assert(a[15].q.includes('625'));assert(a[15].q.includes('30'));assert(!s.includes("document.querySelectorAll('input').forEach(x=>{x.checked=false;x.value=''})"));}
 if(d==='2-chervnia'){assert(a[1].q.includes('реконструкція'));assert(a[18].e.includes('29/4'));assert(f.temp.includes('42,170'));assert(f.temp.includes('133,110'));assert(f.temp.includes('328,110'));}
}
assert.equal(records,88);assert.equal(keys,112);assert.equal(figs,26);assert.equal(norms,36);
const h=fs.readFileSync('past-nmt/archive.html','utf8');assert.equal((h.match(/перевірено V627 \(22 завдання\)/g)||[]).length,4);
console.log(`${records} tasks, ${keys} keys, ${figs} figures, ${norms} numeric normalization checks. PASS`);
