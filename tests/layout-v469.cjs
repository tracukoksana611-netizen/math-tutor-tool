const fs=require('node:fs'),assert=require('node:assert/strict');
const css=fs.readFileSync('assets/readability-v451.css','utf8');const patch=css.split('/* V469:')[1];assert(patch);
const pages=['school','teacher'].flatMap(d=>fs.readdirSync(d).filter(f=>f.endsWith('.html')).map(f=>d+'/'+f));
for(const p of pages){const s=fs.readFileSync(p,'utf8');assert(/name=["']viewport["']/i.test(s),p);assert(s.includes('readability-v451.css'),p);}
assert.match(patch,/min-height:44px/);assert.match(patch,/grid-template-columns:minmax\(0,1fr\)/);assert.match(patch,/overflow-x:auto/);assert.match(patch,/@page\{size:A4;margin:13mm\}/);assert.match(patch,/break-inside:auto!important/);assert.match(patch,/#sheet\{padding:0!important\}/);assert(fs.readFileSync('school/generator.html','utf8').includes("a.dataset.mtGeneratorNav='true'"));const cacheVersion=fs.readFileSync('sw.js','utf8').match(/CACHE_VERSION = 'v(\d+)'/);assert(cacheVersion&&Number(cacheVersion[1])>=469);
console.log(`${pages.length} school/teacher pages: viewport and shared CSS; mobile and print rules checked statically`);
