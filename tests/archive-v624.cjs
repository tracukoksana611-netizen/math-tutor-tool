const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');process.chdir(path.resolve(__dirname,'..'));
const cases={
 '1-chervnia.html':{mc:[0,4,2,3,2,3,1,4,3,1,3,3,0,4,3],match:['ГАВ','ВГА','ГВА'],short:[1.5,51,64,18]},
 '2-chervnia.html':{mc:[1,2,3,0,1,2,2,4,2,3,0,1,4,1,4],match:['АГВ','ГАД','ДБГ'],short:[6.75,13900,1.5,.2]},
 '3-chervnia.html':{mc:[4,1,0,3,1,3,2,2,3,4,2,3,0,2,4],match:['БГА','БАВ','ГВА'],short:[5,2040,1350,4.4]}
};
let records=0,keys=0,figs=0;
for(const [f,k] of Object.entries(cases)){
 const s=fs.readFileSync('past-nmt/2026/'+f,'utf8'),a=vm.runInNewContext(s.match(/const tasks\s*=\s*(\[.*?\]);/s)[1]);assert.equal(a.length,22);records+=a.length;
 for(let i=0;i<15;i++){const t=a[i];assert.equal(t.a,k.mc[i],`${f}/${i+1}`);assert.equal(new Set(t.o).size,t.o.length);keys++;}
 for(let i=0;i<3;i++){const t=a[15+i];assert.equal(t.a.join(''),k.match[i],`${f}/${16+i}`);keys+=t.a.length;}
 for(let i=0;i<4;i++){const t=a[18+i];assert.equal(Number(String(t.input??t.a).replace(',','.')),k.short[i],`${f}/${19+i}`);keys++;}
 for(const t of a){for(const [key,value] of Object.entries(t)){if(/^img\d*$/.test(key)&&typeof value==='string'&&value.includes('data:image/'))figs++;}}
 for(const m of s.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)){if(m[1].trim())new vm.Script(m[1],{filename:f});}
 if(f==='3-chervnia.html'){assert(a[7].e.includes('(2;2)')&&a[7].e.includes('(-2;-2)'));assert(a[3].e.includes('AKD'));}
 if(f==='2-chervnia.html'){assert(a[12].e.includes('ОДЗ'));assert(a[13].q.includes('прямі кути'));assert(a[21].e.includes('12/5')&&a[21].e.includes('17/5'));}
}
assert.equal(records,66);assert.equal(keys,84);assert.equal(figs,22);
const h=fs.readFileSync('past-nmt/archive.html','utf8');const links=[...h.matchAll(/href="(20\d\d\/[^"#]+\.html)"/g)].map(m=>m[1]);assert.equal(links.length,46);assert.equal(new Set(links).size,46);assert.equal((h.match(/серверний архів, повна версія відсутня/g)||[]).length,10);assert.equal((h.match(/перевірено V624 \(22 завдання\)/g)||[]).length,3);assert(h.includes('21 завдання, неповний комплект'));for(const link of links)assert(fs.existsSync('past-nmt/'+link),link);
console.log(`${records} tasks, ${keys} keys, ${figs} embedded figures in 3 dates; 46 archive links, 10 missing, 1 incomplete, 3 audited. PASS`);
