const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
process.chdir(path.resolve(__dirname,'..'));
const games=['game-quest-v406','memory-v411','loto-v412','geometry-game-v413'];
let pages=0,geometry=0;
for(const f of fs.readdirSync('school').filter(x=>x.endsWith('.html'))){const html=fs.readFileSync('school/'+f,'utf8');if(!html.includes('lazy-games-v498.js'))continue;pages++;assert.equal((html.match(/lazy-games-v498\.js/g)||[]).length,1);for(const g of games)assert(!html.includes(g+'.js'),`${f}: eager ${g}`);if(html.includes('data-geometry="1"'))geometry++;}
assert.equal(pages,38);assert.equal(geometry,9);
const loader=fs.readFileSync('assets/lazy-games-v498.js','utf8');new vm.Script(loader);
for(const g of games)assert(loader.includes(g+'.js'));
const sw=fs.readFileSync('sw.js','utf8');assert(Number(sw.match(/CACHE_VERSION = 'v(\d+)'/)?.[1])>=498);assert(sw.includes("BASE + 'assets/lazy-games-v498.js'"));for(const g of games)assert(sw.includes(`BASE + 'assets/${g}.js'`));
console.log(`V498: ${pages} lazy lesson pages, ${geometry} geometry game bundles, no eager optional game scripts, cache coverage and syntax OK`);
