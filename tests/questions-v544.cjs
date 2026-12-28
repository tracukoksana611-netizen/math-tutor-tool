const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');process.chdir(path.join(__dirname,'..'));
const {question,format}=require('../assets/math-format-v401.js');
for(const [raw,lang,expected] of [
 ['Цифра сотень у 5836?','ua','Дано число 5836. Яка цифра стоїть у розряді сотень?'],
 ['Cyfra setek w 5836?','pl','Która cyfra w liczbie 5836 znajduje się w rzędzie setek?'],
 ['До обох частин 3 < 7 додали −10. Запиши праву частину.','ua','Дано нерівність 3 < 7. До обох її частин додали число −10. Обчисли та запиши праву частину отриманої нерівності.'],
 ['57 + 36','pl','Oblicz wartość wyrażenia: 57 + 36.'],
 ['Знайди область значень y=3−2x.','ua','Дано функцію y=3−2x. Знайди її область значень.'],
 ['Середнє чотирьох чисел 15. Яка їх сума?','ua','Середнє арифметичне чотирьох чисел дорівнює 15. Знайди суму цих чисел.'],
 ['Średnia 5 liczb to 12. Jaka jest ich suma?','pl','Średnia arytmetyczna 5 liczb wynosi 12. Oblicz sumę tych liczb.'],
 ['Площа прямокутника 12 × 8 см без квадрата 3 × 3 см.','ua','З прямокутника розміром 12 см на 8 см вилучили квадрат розміром 3 см на 3 см. Обчисли площу решти фігури.']])assert.equal(question(raw,lang),expected);
for(const [s,l] of [['1 2/5 = ?','ua'],['Rozwiąż nierówność (x−3)/(x+1)≥0.','pl'],['Знайди найменше натуральне число, що ділиться на 3 і 5.','ua'],['','pl'],['<img src=x onerror=alert(1)>','ua']])assert.equal(question(s,l),s);
assert(!format(question('<img src=x onerror=alert(1)>')).includes('<img'));
const files=fs.readdirSync('assets').filter(x=>/^(grade\d+|advanced11|geometry\d+|liceum|technikum|matura-pp|matura-pr|ua-curriculum|pl-curriculum)-v\d+-data\.js$/.test(x));
let total=0,expanded=0,unique=new Set(),perLanguage={ua:0,pl:0},inventory=[];
function record(raw,l,source){assert.equal(typeof raw,'string');total++;const s=question(raw,l);if(s!==raw){expanded++;perLanguage[l]++;unique.add(l+'|'+raw);const numbers=new Set(s.match(/\d+/g)||[]);for(const n of raw.match(/\d+/g)||[])assert(numbers.has(n),[raw,s,n]);assert(!/\$[1-9]|undefined|\.\./.test(s),s);inventory.push({source,lang:l,original:raw,display:s});}}
function visit(o,n){if(!o||typeof o!=='object')return;if(Array.isArray(o)){o.forEach(x=>visit(x,n));return;}if(Array.isArray(o.question)&&typeof o.question[0]==='string'){record(o.question[0],'ua',n);record(o.question[1],'pl',n);}else if(typeof o.question==='string'&&/curriculum/.test(n)){record(o.question,n.startsWith('ua')?'ua':'pl',n);}else if(typeof o.q==='string'&&n.startsWith('matura'))record(o.q,'pl',n);Object.values(o).forEach(x=>visit(x,n));}
for(const n of files)visit(require('../assets/'+n),n);
const bank=require('../assets/game-bank-v521.js'),game=require('../assets/games-v521.js');let gameExpanded=0;for(const l of ['ua','pl'])for(const ms of Object.values(bank[l]))for(const m of ms)for(const u of m.units)for(const i of u.items){const before=expanded;record(i.q,l,'game-bank');gameExpanded+=expanded-before;assert(game.accepts(i.a,i),i.q);}
assert(total===8560&&expanded>=1600&&gameExpanded>=600);const senior=require('../assets/senior-v524-data.js');const js=fs.readFileSync('assets/senior-v524.js','utf8');const prompts=JSON.parse(js.match(/const prompts544=(\{[^\n]+\});/)[1]);assert.equal(Object.keys(prompts).length,24);let seniorVersions=0;for(const r of senior)for(const [i,l] of ['ua','pl'].entries()){assert.equal(!!r[l].q,!!prompts[r.id][i]);if(r[l].q){assert(prompts[r.id][i].length>r[l].q.length);seniorVersions++;}}
assert(fs.readFileSync('sw.js','utf8').match(/CACHE_VERSION = 'v(544|545|546|547|548|549|550|551|552|553|554|556|557|558|559|560|561|562|563|564|565|566|567|568|569|570|572|573|574|575|576|577|578|579|580|581|582|583|584|585|586|587|588|589|590|591|592|593|594|595|596|597|598|599|600|601|602|603|604|605|606|607|608|609|610|611|612|613|614|615|616|617|618|619|620|621|622|623|624|625|626|627|628|629|630|631|632|633|634|635|636|637|638|639|640|641|642|643|644|645|646|647|648|649|650|651|652|653|654|655|656|657|658|659|660|661|662|663|664|665|666|667|668|669|670|671|672|673|674|675|676|677|678|679|680|681|682|683|684|685|686)'/));
if(process.env.V544_INVENTORY)fs.writeFileSync(process.env.V544_INVENTORY,JSON.stringify(inventory,null,2));
console.log(JSON.stringify({scanned:total,expanded,uniqueLanguagePrompts:unique.size,gameExpanded,perLanguage,seniorVersions,seniorMissions:24}));
