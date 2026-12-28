const assert=require('node:assert/strict'),fs=require('node:fs');
const m=require('../assets/math-format-v401.js');
assert.deepEqual(m.steps545('unknown','123','ua',''),[]);
assert.deepEqual(m.steps545('5/6 − 1/4','8/12','ua',''),[]);
assert(m.steps545('5/6 − 1/4','7/12','ua').some(x=>x[1].includes('10/12')));
assert(m.steps545('5/6 − 1/4','7/12','ua').some(x=>x[0].includes('знаменника')));
assert.deepEqual(m.steps545('unknown','123','pl','x=2 ⇒ y=5'),[['','x=2'],['','⇒ y=5']]);
assert(m.steps545('unknown','123','ua','a; b').length===1);
let records=0,langs=0,missing=0,gameNew=0,gameExisting=0;
for(const f of ['grade5-v505','grade6-v506','grade7-v507'])for(const units of Object.values(require('../assets/'+f+'-data.js')))for(const u of Object.values(units))for(const q of [...u.tasks,...u.homework]){
 records++;let found=[];for(const [i,l] of ['ua','pl'].entries()){const s=m.steps545(q.question[i],q.answer,l);found.push(!!s.length);if(s.length){langs++;assert(s.every(x=>typeof x[0]==='string'&&typeof x[1]==='string'&&x[1].length));assert(!m.steps545(q.question[i],q.answer+'bad',l).length);}}
 assert.equal(found[0],found[1],q.question);if(!found[0])missing++;
}
const bank=require('../assets/game-bank-v521.js');for(const l of ['ua','pl'])for(const ms of Object.values(bank[l]))for(const mod of ms)for(const u of mod.units)for(const q of u.items){if(m.has545(q.q,q.a,l,''))gameNew++;if(m.has545(q.q,q.a,l,q.solution))gameExisting++;}
assert(langs>=960&&gameNew>400);assert(fs.readFileSync(require('node:path').join(__dirname,'../sw.js'),'utf8').match(/CACHE_VERSION = 'v(545|546|547|548|549|550|551|552|553|554|556|557|558|559|560|561|562|563|564|565|566|567|568|569|570|572|573|574|575|576|577|578|579|580|581|582|583|584|585|586|587|588|589|590|591|592|593|594|595|596|597|598|599|600|601|602|603|604|605|606|607|608|609|610|611|612|613|614|615|616|617|618|619|620|621|622|623|624|625|626|627|628|629|630|631|632|633|634|635|636|637|638|639|640|641|642|643|644|645|646|647|648|649|650|651|652|653|654|655|656|657|658|659|660|661|662|663|664|665|666|667|668|669|670|671|672|673|674|675|676|677|678|679|680|681|682|683|684|685|686)'/));console.log({records,languageBindings:langs,missingRecords:missing,gameNew,gameExisting});
