const fs=require('node:fs'),assert=require('node:assert/strict');
const read=f=>fs.readFileSync(f,'utf8');
let count=0;
for(const f of fs.readdirSync('school').filter(f=>f.endsWith('.html'))){const s=read('school/'+f);if(!s.includes("T('Відповіді','Odpowiedzi')"))continue;assert(s.includes("<summary>${T('Відповіді','Odpowiedzi')}</summary><ol class=\"mt-answer-column\">"),f);assert(s.includes('readability-v451.css'),f);count++;}
assert.equal(count,38);
for(const f of ['teacher/homework.html','teacher/expert-homework.html']){assert(read(f).includes('id="answers" class="mt-answer-column"'));assert(read(f).includes('readability-v451.css'));}
assert(read('assets/expert-v401.js').includes('answerColumn.append(el)'));
assert(read('assets/generator-v452.js').includes("key.className='key mt-answer-column'"));
assert(read('school/generator.html').includes('readability-v451.css'));
assert(read('school/games.html').includes('id="key" class="mt-answer-column"'));
assert(read('school/games.html').includes('readability-v451.css'));
const css=read('assets/readability-v451.css');assert(css.includes('ol.mt-answer-column>li{display:list-item!important}'));assert(css.includes('column-count:1!important'));assert(css.includes('break-inside:avoid'));
console.log(`${count} bilingual homework templates; teacher, expert, generator and game keys; column and marker rules verified (static)`);
