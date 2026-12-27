const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const cases={4:{mc:[1,2,4,3,3,0,3,2,2,1,3,0,1,0,0],match:['АДБ','БВГ','ГАБ'],short:[4.5,72,360,-5]},5:{mc:[3,1,4,1,4,2,2,0,2,0,3,2,4,4,1],match:['БВД','ВБА','ВДА'],short:[-.035,440,1632,-38]},8:{mc:[4,2,2,0,3,1,4,3,2,1,3,1,0,2,3],match:['БДВ','АБВ','АВГ'],short:[9,7280,720,25]},9:{mc:[1,2,4,0,1,2,1,3,4,4,3,2,0,4,1],match:['ГВА','ДАГ','БАД'],short:[-2.5,42,2800,17]}};
let records=0,keys=0,figs=0;
for(const [d,k] of Object.entries(cases)){
 const f=`${d}-chervnia.html`,s=fs.readFileSync('past-nmt/2026/'+f,'utf8'),a=JSON.parse(s.match(/const (?:tasks|TASKS)\s*=\s*(\[.*?\]);/s)[1]);assert.equal(a.length,22);records+=a.length;
 const map= s.match(/const FIGS\s*=\s*(\{.*?\});/s);const assets=map?JSON.parse(map[1]):null;
 for(let i=0;i<15;i++){const t=a[i];assert.equal(t.a,k.mc[i],`${f}/${i+1}`);assert.equal(new Set(t.o).size,t.o.length);keys++;}
 for(let i=0;i<3;i++){const t=a[15+i];assert.equal(t.a.map(v=>typeof v==='number'?'АБВГД'[v]:v).join(''),k.match[i],`${f}/${16+i}`);keys+=t.a.length;}
 for(let i=0;i<4;i++){const t=a[18+i];assert.equal(Number(String(t.input??t.a).replace(',','.').replace('−','-')),k.short[i],`${f}/${19+i}`);keys++;}
 for(const t of a){for(const [key,value] of Object.entries(t)){if(/^img\d*$/.test(key)&&typeof value==='string'){const v=assets?assets[value]:value;assert(v?.startsWith('data:image/'),`${f}: ${value}`);figs++;}}assert(t.e?.length>5);}
 for(const m of s.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)){if(m[1].trim())new vm.Script(m[1],{filename:f});}
 if(d==='8'){assert(a[2].e.includes('38')&&a[2].a===2);assert(a[13].q.includes('30'));assert(assets.q21);assert(!assets.q5_extra);assert(!s.includes('FIGS.q5_extra'));}
 if(d==='9'){assert(a[7].o[3].includes('2{,}5'));assert(a[7].e.includes('Навчальна редакція'));}
}
assert.equal(records,88);assert.equal(keys,112);assert.equal(figs,30);
const h=fs.readFileSync('past-nmt/archive.html','utf8');assert.equal((h.match(/перевірено V625 \(22 завдання\)/g)||[]).length,4);
console.log(`${records} tasks, ${keys} keys, ${figs} linked images. PASS`);
