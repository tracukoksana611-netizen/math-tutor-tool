const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),vm=require('node:vm');
process.chdir(path.resolve(__dirname,'..'));
const pages=['index.html','404.html','nmt-2026.html','nmt-viewer.html','school/games.html','teacher/index.html'];
const base='/math-tutor-tool/';
for(const file of pages){
 const html=fs.readFileSync(file,'utf8');
 const nav=html.match(/<nav id="mt-global-nav"[^>]*>([\s\S]*?)<\/nav>/);
 assert(nav,file);assert.equal((html.match(/id="mt-global-nav"/g)||[]).length,1,file);
 assert(html.includes(base+'assets/navigation-v496.css'),file);
 for(const mode of ['home','school','nmt','games']){
  const dest=base+(mode==='home'?'':'?mode='+mode);
  assert(nav[1].includes(`data-mode="${mode}" href="${dest}"`),`${file}: ${mode}`);
 }
 for(const m of html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
}
const css=fs.readFileSync('assets/navigation-v496.css','utf8');
assert(css.includes('position: sticky; top: 0'));assert(css.includes('min-height: 44px'));assert(css.includes('@media print'));assert(css.includes('@media (max-width: 520px)'));
const portal=fs.readFileSync('assets/portal-v417.js','utf8');new vm.Script(portal);assert(portal.includes('base+"index.html"'));
const sw=fs.readFileSync('sw.js','utf8');new vm.Script(sw);assert(Number(sw.match(/CACHE_VERSION = 'v(\d+)'/)?.[1])>=496);
for(const f of ['assets/navigation-v496.css','nmt-2026.html','nmt-viewer.html'])assert(sw.includes(`BASE + '${f}'`));
console.log('V496: 6 navigation entry pages; 24 links; mobile/print styles; service worker; JS syntax OK');
