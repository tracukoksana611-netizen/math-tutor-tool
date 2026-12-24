const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
process.chdir(path.resolve(__dirname,'..'));
const required=['manifest.json','favicon.svg','icons/apple-touch-icon.png','assets/index-v325-layout.js','assets/index-v324-layout.css','assets/lesson-v325.css','assets/lesson-v325.js'];
for(const f of required) assert(fs.statSync(f).isFile(),f);
const base='/math-tutor-tool/';
const manifest=JSON.parse(fs.readFileSync('manifest.json','utf8'));
assert.equal(manifest.start_url,base);assert.equal(manifest.scope,base);
for(const icon of manifest.icons){assert(icon.src.startsWith(base),icon.src);assert(fs.statSync(icon.src.slice(base.length)).isFile(),icon.src);}
const sw=fs.readFileSync('sw.js','utf8');const version=sw.match(/CACHE_VERSION = 'v(\d+)'/);assert(version&&Number(version[1])>=492);
const entries=[...sw.split('self.addEventListener')[0].matchAll(/BASE\s*\+\s*'([^']*)'/g)].map(m=>m[1]);
assert.equal(entries.length,new Set(entries).size);assert(fs.statSync('index.html').isFile());
for(const f of entries) assert(fs.statSync(f).isFile(),f);
for(const entry of ['index.html','404.html']){const html=fs.readFileSync(entry,'utf8');for(const match of html.matchAll(/(?:src|href)=["']\/math-tutor-tool\/([^"']+)["']/g)){const resource=match[1].split(/[?#]/)[0]||"index.html";assert(fs.statSync(resource).isFile(),`${entry}: ${match[1]}`);}}
console.log(`${required.length} restored dependencies; ${manifest.icons.length} manifest icons; ${entries.length} explicit precache files + site root; both entry pages checked`);
