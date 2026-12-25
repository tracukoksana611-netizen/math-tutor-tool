/* V526 — strict, curriculum-bound worksheet selection, without cross-topic fallback. */
(function(g){'use strict';
const node=typeof module!=='undefined'&&module.exports;
const bank=node?require('./game-bank-v521.js'):g.MTGameBank521;
const game=node?require('./games-v521.js'):g.MTGameCore521;
const grades=game.grades;
const valid=(c)=>!!c&&grades[c.lang]?.includes(c.grade)&&['all','PP'].includes(c.scope)&&['all','A','B','C','D'].includes(c.level)&&typeof c.topic==='string'&&typeof c.unit==='string'&&(c.scope==='all'||(c.lang==='pl'&&/^[LT]/.test(c.grade)));
function topics(c){if(!valid(c))return [];return bank[c.lang][c.grade].filter(m=>c.scope==='all'||m.units.some(u=>u.band!=='PR'));}
function units(c){return topics(c).find(m=>m.id===c.topic)?.units.filter(u=>c.scope==='all'||u.band!=='PR')||[];}
function pool(c){if(!valid(c))return [];const ms=topics(c);if(c.topic==='all'&&c.unit!=='all')return [];if(c.topic!=='all'&&!ms.some(m=>m.id===c.topic))return [];if(c.unit!=='all'&&!units(c).some(u=>u.id===c.unit))return [];
 const seen=new Set();return (c.topic==='all'?ms:ms.filter(m=>m.id===c.topic)).flatMap(m=>game.pool({...c,topic:m.id}).map(v=>({...v,topicTitle:m.name,lang:c.lang,grade:c.grade}))).filter(v=>{const key=v.q.normalize('NFC').trim().replace(/\s+/g,' ');if(seen.has(key))return false;seen.add(key);return true;});}
function build(c,count,rng=Math.random){if(!Number.isInteger(count)||count<1||count>40)throw new RangeError('count must be 1–40');const candidates=pool(c);const shuffled=game.shuffle(candidates,rng),tasks=[];if(c.level==='all'){const groups=[...'ABCD'].map(l=>shuffled.filter(v=>v.level===l));while(tasks.length<count&&groups.some(g=>g.length)){for(const group of groups){if(group.length&&tasks.length<count)tasks.push(group.shift());}}}else tasks.push(...shuffled.slice(0,count));return {requested:count,available:candidates.length,tasks};}
function inScope(c,v){return valid(c)&&v.lang===c.lang&&v.grade===c.grade&&(c.topic==='all'||v.topic===c.topic)&&(c.unit==='all'||v.unit===c.unit)&&(c.level==='all'||v.level===c.level)&&(c.scope!=='PP'||v.band!=='PR')&&topics(c).some(m=>m.id===v.topic&&m.units.some(u=>u.id===v.unit));}
const core={grades,valid,topics,units,pool,build,inScope,accepts:game.accepts};if(node)module.exports=core;else g.MTGenerator526=core;
})(typeof window==='undefined'?globalThis:window);
