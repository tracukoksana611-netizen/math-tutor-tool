/* V529: match each A task with the same topic, unit and level in B. */
(function(g){'use strict';const node=typeof module!=='undefined'&&module.exports;const base=node?require('./generator-v526-core.js'):g.MTGenerator526;const param=node?require('./generator-v527-core.js'):g.MTGenerator527;
const norm=q=>String(q).normalize('NFC').trim().replace(/\s+/g,' ');
function paired(c,tasks,mode,rng=Math.random){const used=new Set(tasks.map(v=>norm(v.q))), B=[];for(const a of tasks){const filter={...c,topic:a.topic,unit:a.unit,level:a.level};let b;if(mode==='new'){b=param.build(filter,1,rng,[...used]).tasks[0];}else{const pool=base.pool(filter).filter(v=>!used.has(norm(v.q)));if(pool.length)b=pool[Math.floor(rng()*pool.length)];}if(!b)return {tasks:[],missing:{topic:a.topicTitle,unit:a.unitTitle,level:a.level,index:B.length+1}};used.add(norm(b.q));B.push(b);}return {tasks:B,missing:null};}
const api={paired,norm};if(node)module.exports=api;else g.MTWorksheet529=api;
})(typeof window==='undefined'?globalThis:window);
