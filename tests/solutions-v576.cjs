const assert=require('node:assert/strict'), crypto=require('node:crypto'),fs=require('node:fs');
const bank=require('../assets/game-bank-v521.js'), fmt=require('../assets/math-format-v401.js');
const changed=require("./condition-changes-v577.json");
const reverse=new Map(changed.map(c=>[c.new,c.old]));
const hash=x=>crypto.createHash('sha256').update(JSON.stringify(x)).digest('hex');
let total=0,restored=0,missing=0,routeCount=0; const snapshot=[]; const filled=[];
for(const [lang,grades] of Object.entries(bank))for(const [grade,mods] of Object.entries(grades))for(const m of mods)for(const u of m.units){routeCount++;for(const q of u.items){total++;snapshot.push([lang,grade,m.id,u.id,reverse.get(q.q)||q.q,q.a,q.level]);if(!q.solution?.trim())missing++;const s=fmt.steps545(reverse.get(q.q)||q.q,q.a,lang,'');if(s.length&&q.solution===s.flatMap(([label,line])=>[label,line].filter(Boolean)).join('\n')){restored++;filled.push([lang,grade,m.id,u.id,q.q,q.a,q.solution]);assert(s.every(x=>x[1].trim()));}}}
assert.equal(routeCount,712);assert.equal(total,3416);assert.equal(missing,0);assert(restored>=728);assert.equal(hash(snapshot),'70917d03a90f47ffc6e6c047641628ccd7f4a58f194203d070fd2f34816a6630');console.log({routeCount,total,missing,restored,taskIdentityHash:hash(snapshot)});
