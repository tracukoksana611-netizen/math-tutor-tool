const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const olympiad=require('../assets/olympiad-v457.js');
require('../assets/new-bank-v407.js');require('../assets/unit-bank-v428.js');
const rows=[];const counts={main:0,unit:0,olympiad:0};
function add(bank,id,r){assert(Array.isArray(r)&&r.length===5,id);for(const j of [0,1,3,4])assert(typeof r[j]==='string'&&r[j].trim(),id+' missing field '+j);assert(Number.isFinite(r[2]),id+' missing numeric key');rows.push({id,r});counts[bank]++;}
function level(l,id){assert(/^[ABCD]$/.test(l),id);}
function topic(t){assert(fs.existsSync(path.join(__dirname,'../school',t+'.html')),t);}
for(const [t,o] of Object.entries(globalThis.MTBank407)){topic(t);for(const [l,rs] of Object.entries(o)){level(l,t);assert(rs.length);rs.forEach((r,i)=>add('main',`main/${t}/${l}/${i}`,r));}}
for(const [t,o] of Object.entries(globalThis.MTUnitBank420)){topic(t);for(const [s,ls] of Object.entries(o)){assert(/^\d+$/.test(s));for(const [l,rs] of Object.entries(ls)){level(l,t);assert(rs.length);rs.forEach((r,i)=>add('unit',`unit/${t}/${s}/${l}/${i}`,r));}}}
for(let g=5;g<=11;g++)assert.equal(olympiad.filter(r=>r[0]===g).length,12);
olympiad.forEach((r,i)=>{for(const j of [1,2,6,7])assert(typeof r[j]==='string'&&r[j].trim());for(const j of [8,9])assert(Array.isArray(r[j])&&r[j].length&&r[j].every(s=>typeof s==='string'&&s.trim()));add('olympiad',`olympiad/${i}`,[r[3],r[4],r[5],r[8].join('\n'),r[9].join('\n')]);});
const norm=s=>s.normalize('NFKC').toLowerCase().replace(/\s+/gu,' ').trim();
for(const j of [0,1]){const seen=new Map();for(const {id,r} of rows){const key=norm(r[j]);assert(!seen.has(key),`${id} duplicate of ${seen.get(key)}`);seen.set(key,id);}}
assert.equal(new Set(rows.map(r=>r.id)).size,rows.length);
assert.deepEqual(counts,{main:20,unit:34,olympiad:84});
console.log(JSON.stringify({counts,total:rows.length,uniqueUA:rows.length,uniquePL:rows.length,emptyRequiredFields:0,grades:7,perGrade:12}));
