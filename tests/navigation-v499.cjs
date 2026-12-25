const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),vm=require('node:vm');
process.chdir(path.resolve(__dirname,'..'));
const {resolve,destination,valid}=require('../assets/navigation-v499.js');
const b='https://test.invalid/math-tutor-tool/';
const cases=[['?mode=school&lang=pl&grade=L2',{},'pl','L2'],['?mode=school',{lang:'ua',ua:'9'},'ua','9'],['school/divisibility.html?lang=ua',{lang:'ua',ua:'9'},'ua','6'],['school/quadraticfn9.html?lang=pl',{},'pl','L1'],['school/generator.html?lang=pl&grade=T4',{},'pl','T4'],['?mode=school&lang=ua&grade=L1',{ua:'7'},'ua','7'],['?mode=games&lang=pl',{pl:'L3'},'pl','L3'],['school/natural.html?lang=ua&grade=5',{ua:'8'},'ua','5']];
for(const [p,s,lang,grade] of cases)assert.deepEqual(resolve(new URL(p,b),s),{lang,grade},p);
for(const [lang,grade] of [['ua','11'],['pl','T5']])for(const mode of ['home','school','nmt','games','generator','teacher']){const u=new URL(destination(mode,{lang,grade}),b);assert.equal(u.searchParams.get('lang'),lang);assert.equal(u.searchParams.get('grade'),grade);assert(u.pathname.startsWith('/math-tutor-tool/'));}
assert(!valid('ua','T5'));assert(!valid('pl','11'));
const pages=['index.html','404.html','nmt-2026.html','nmt-viewer.html',...['school','teacher'].flatMap(d=>fs.readdirSync(d).filter(f=>f.endsWith('.html')).map(f=>d+'/'+f))];
for(const p of pages){const s=fs.readFileSync(p,'utf8');assert.equal((s.match(/navigation-v499\.js/g)||[]).length,1,p);assert(s.includes('navigation-v496.css'),p);}
const portal=fs.readFileSync('assets/portal-v417.js','utf8');new vm.Script(portal);assert(portal.includes('new URLSearchParams({lang,grade,topic:m.id,unit:u.id})'));assert(require('../assets/catalog-v551-data.js').ua['9'].every(m=>m.units.every(u=>new URL(u.href,b).searchParams.get('grade')==='9')));assert(portal.includes('window.MTNavigation?.set(lang,grade)'));
const sw=fs.readFileSync('sw.js','utf8');assert(Number(sw.match(/CACHE_VERSION = 'v(\d+)'/)[1])>=499);assert(sw.includes("BASE + 'assets/navigation-v499.js'"));
console.log(`V499: ${pages.length} pages, ${cases.length} context cases, 12 destination tests, cache and portal integration`);
