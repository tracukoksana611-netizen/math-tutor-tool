const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const listeners={};
const base='https://example.test/math-tutor-tool/';
const maps={static:new Map(),pages:new Map(),assets:new Map()};
const context={URL,Response,Request,self:{location:{origin:'https://example.test'},addEventListener:(n,f)=>listeners[n]=f},fetch:async()=>{throw Error('offline')},caches:{open:async n=>({match:async(r,o={})=>{const key=typeof r==='string'?new URL(r,base).href:r.url;const m=maps[n.split('-')[1]];if(!o.ignoreSearch)return m.get(key);return [...m].find(([k])=>k.split('?')[0]===key.split('?')[0])?.[1]}})}};
vm.runInNewContext(fs.readFileSync('sw.js','utf8'),context);
async function navigate(path){let result;listeners.fetch({request:{method:'GET',mode:'navigate',url:base+path},respondWith:p=>result=p});return result;}
(async()=>{
 maps.static.set(base+'offline.html','offline');maps.static.set(base,'index');
 maps.pages.set(base+'school/natural.html?unit=0','visited lesson');
 assert.equal(await navigate('school/natural.html?unit=1&lang=pl'),'visited lesson');
 maps.static.set(base+'school/natural.html','precache lesson');
 assert.equal(await navigate('school/natural.html?unit=2'),'precache lesson');
 assert.equal(await navigate('school/natural.html?unit=0'),'visited lesson');
 assert.equal(await navigate('school/missing.html'),'offline');
 assert.equal(await navigate('topics/12'),'index');
 assert.equal(await navigate('unknown'),'offline');
 maps.static.set(base+'teacher/homework.html','teacher');
 assert.equal(await navigate('teacher/homework.html?lang=pl'),'teacher');
 maps.static.delete(base);maps.static.set(base+'index.html','index file');
 assert.equal(await navigate('topics/12'),'index file');
 console.log('8 simulated offline navigation cases passed');
})().catch(e=>{console.error(e);process.exitCode=1});
