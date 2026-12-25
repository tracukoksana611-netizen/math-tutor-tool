const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync('assets/school-design-v459.js','utf8');new vm.Script(src);
const block=src.split('/* V401: enhance regenerated exercise cards')[1];assert(block);
// Emulate the nested quest heading and the actual observer callback.
let callback,insertions=0,box=null;
const heading={after(el){insertions++;box=el;}};
const section={querySelector(q){if(q==='h2')return heading;if(q==='.mt-exercise-intro')return box;return null;},querySelectorAll(){return[];}};
function el(){return {append(){},addEventListener(){},setAttribute(){},dataset:{}};}
vm.runInNewContext(block.slice(block.indexOf('(()=>')),{
 document:{querySelector(){return {};},getElementById(id){return id==='game'?section:null;},createElement:el},
 location:{search:'?lang=ua&unit=0',pathname:'/math-tutor-tool/school/natural.html'},URLSearchParams,
 MutationObserver:class{constructor(cb){callback=cb;}observe(){}},
});
assert.equal(insertions,1);for(let n=0;n<100;n++)callback();assert.equal(insertions,1,'nested heading must not create duplicate intro');
box=null;callback();assert.equal(insertions,2,'game rerender must restore exactly one intro');for(let n=0;n<100;n++)callback();assert.equal(insertions,2);
assert(Number(fs.readFileSync('sw.js','utf8').match(/CACHE_VERSION = 'v(\d+)'/)?.[1])>=497);
console.log('V497: nested quest heading + 200 observer notifications + rerender + cache version passed');
