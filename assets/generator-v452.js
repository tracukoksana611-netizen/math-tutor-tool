'use strict';
const Generator452=(()=>{
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const frac=(a,b)=>{const g=gcd(a,b);return [a/g,b/g]};
const fmt=([a,b])=>b===1?String(a):`${a}/${b}`;
const generate=(topic,level,rng=Math.random)=>{
 const n={A:5,B:10,C:18,D:30}[level]||5, r=(lo,hi)=>lo+Math.floor(rng()*(hi-lo+1));
 let a=r(2,n),b=r(2,n),c=r(2,n),x=r(-n,n),q,ans,steps,meta;
 const pair=(ua,pl)=>({ua,pl});
 const f=(v)=>`(${v})`;
 switch(topic){
 case 'fractions': {const sign=level==='A'||r(0,1)?1:-1; const den=b*c; ans=frac(a*c+sign*b,den);q=pair(`Обчисли: ${a}/${b} ${sign===1?'+':'−'} 1/${c}`,`Oblicz: ${a}/${b} ${sign===1?'+':'−'} 1/${c}`);steps=[`${a}/${b} = ${a*c}/${den}`,`1/${c} = ${b}/${den}`,`${a*c}/${den} ${sign===1?'+':'−'} ${b}/${den} = ${a*c+sign*b}/${den}`,fmt(ans)];meta={a,b,c,sign};break;}
 case 'percent': {const p=r(1,n)* (level==='A'?5:1), base=100*b;const inverse=level==='C'||level==='D';ans=[inverse?base:p*b,1];q=inverse?pair(`${p}% числа дорівнює ${p*b}. Знайди число.`,`${p}% liczby to ${p*b}. Oblicz tę liczbę.`):pair(`Знайди ${p}% від ${base}.`,`Oblicz ${p}% z ${base}.`);steps=inverse?[`x · ${p}/100 = ${p*b}`,`x = ${p*b} · 100 / ${p}`,`x = ${fmt(ans)}`]:[`${p}% = ${p}/100`,`${base} · ${p} / 100 = ${fmt(ans)}`];meta={p,base,inverse};break;}
 case 'linear': {const y=a*x+b; const extra=level==='C'||level==='D'?c:0;const rhs=y+extra*x;q=pair(`Розв’яжи: ${a}x + ${b} = ${rhs}${extra?' − '+extra+'x':''}`,`Rozwiąż: ${a}x + ${b} = ${rhs}${extra?' − '+extra+'x':''}`);ans=[x,1];steps=[...(extra?[`${a}x + ${extra}x = ${rhs} − ${b}`]:[]),`${a+extra}x = ${rhs} − ${b}`,`${a+extra}x = ${rhs-b}`,`x = ${rhs-b}/${a+extra}`,`x = ${x}`];meta={a,b,extra,rhs};break;}
 case 'quadratic': {const y=r(-n,n);const sum=x+y,product=x*y;const roots=[...new Set([x,y])].sort((a,b)=>a-b);q=pair(`Знайди суму всіх різних коренів: x² − ${f(sum)}x + ${f(product)} = 0`,`Oblicz sumę wszystkich różnych pierwiastków: x² − ${f(sum)}x + ${f(product)} = 0`);ans=[roots.reduce((s,v)=>s+v,0),1];steps=[`(x − ${f(x)})(x − ${f(y)}) = 0`,`x ∈ {${roots.join('; ')}}`,`${roots.map(f).join(' + ')} = ${fmt(ans)}`];meta={sum,product,roots};break;}
 case 'geometry': {const h=r(2,n),k=r(2,n);const triangle=level==='A'||level==='C';ans=frac((triangle?a:a+b)*h,2);q=triangle?pair(`Знайди площу трикутника з основою ${a} см і висотою ${h} см.`,`Oblicz pole trójkąta o podstawie ${a} cm i wysokości ${h} cm.`):pair(`Знайди площу трапеції з основами ${a} см і ${b} см та висотою ${h} см.`,`Oblicz pole trapezu o podstawach ${a} cm i ${b} cm oraz wysokości ${h} cm.`);steps=[`S = ${triangle?a:`(${a}+${b})`} · ${h} / 2`,`S = ${fmt(ans)} cm²`];meta={a,b,h,triangle};break;}
 case 'vectors': {const u=[x,a,-b],v=[c,-a,b];ans=[u.reduce((s,t,i)=>s+t*v[i],0),1];q=pair(`Знайди скалярний добуток векторів (${u.join('; ')}) і (${v.join('; ')}).`,`Oblicz iloczyn skalarny wektorów (${u.join('; ')}) i (${v.join('; ')}).`);steps=[u.map((t,i)=>`${f(t)} · ${f(v[i])}`).join(' + '),`${u.map((t,i)=>f(t*v[i])).join(' + ')} = ${fmt(ans)}`];meta={u,v};break;}
 default:throw Error('Unknown topic');}
 return {q,ans,steps,meta,topic,level};
};
// Exact rational comparison: avoid floating-point rounding accepting a different answer.
const check=(raw,ans)=>{
 if(typeof raw!=='string'||raw.length>256)return false;
 const s=raw.trim().replace(',','.').replace(/−/g,'-');
 const m=s.match(/^([+-]?)(\d+)(?:\.(\d+))?(?:\s*\/\s*([+-]?\d+))?$/);
 if(!m||!ans.every(Number.isSafeInteger)||ans[1]===0)return false;
 const digits=m[3]||'', a=BigInt((m[1]==='-'?'-':'')+m[2]+digits), b=10n**BigInt(digits.length)*BigInt(m[4]||'1');
 return b!==0n&&a*BigInt(ans[1])===b*BigInt(ans[0]);
};
return {generate,check,fmt};})();
if(typeof module!=='undefined')module.exports=Generator452;
if(typeof document!=='undefined')(()=>{
const $=id=>document.getElementById(id), pl=new URLSearchParams(location.search).get('lang')==='pl', t=(u,p)=>pl?p:u,lang=pl?'pl':'ua';document.documentElement.lang=pl?'pl':'uk';
const labels={title:t('Генератор математичних завдань','Generator zadań matematycznych'),intro:t('Обери тему та рівень. Розв’язуй нові приклади, перевіряй відповіді або друкуй картку.','Wybierz temat i poziom. Rozwiązuj nowe zadania, sprawdzaj odpowiedzi lub drukuj kartę.'),topicLabel:t('Тема','Temat'),levelLabel:t('Рівень','Poziom'),next:t('Нове завдання','Nowe zadanie'),check:t('Перевірити','Sprawdź'),solutionLabel:t('Покрокове розв’язання','Rozwiązanie krok po kroku'),print:t('Друк 10 завдань','Drukuj 10 zadań'),home:t('До каталогу','Do katalogu'),lang:pl?'Українська':'Polski'};
Object.entries(labels).forEach(([id,s])=>$(id).textContent=s);$('lang').href='?lang='+(pl?'ua':'pl');
for(const [v,u,p] of [['fractions','Дроби','Ułamki'],['percent','Відсотки','Procenty'],['linear','Лінійні рівняння','Równania liniowe'],['quadratic','Квадратні рівняння','Równania kwadratowe'],['geometry','Площі фігур','Pola figur'],['vectors','Скалярний добуток','Iloczyn skalarny']])$('topic').add(new Option(t(u,p),v));
const put=(el,text)=>{const fmt=globalThis.MTMath399?.format;if(fmt)el.innerHTML=fmt(text);else el.textContent=text;};
let task,done=0,correct=0,answered=false,previous='';
const make=()=>Generator452.generate($('topic').value,$('level').value);
function render(){for(let i=0;i<20;i++){task=make();if(task.q[lang]!==previous)break;}previous=task.q[lang];answered=false;put($('question'),globalThis.MTMath399?.question?.(previous,lang)??previous);$('answer').value='';$('feedback').textContent='';$('solution').replaceChildren(...task.steps.map(s=>{const p=document.createElement('p');put(p,s);return p}));$('details').open=false;}
$('answer').placeholder=t('Число або дріб (3/5)','Liczba lub ułamek (3/5)');$('form').onsubmit=e=>{e.preventDefault();const ok=Generator452.check($('answer').value,task.ans);$('feedback').textContent=ok?t('Правильно!','Poprawnie!'):t('Спробуй ще раз.','Spróbuj ponownie.');if(!answered){done++;correct+=Number(ok);answered=true;}$('score').textContent=t('Правильно з першої спроби: ','Poprawne za pierwszym razem: ')+correct+' / '+done;};
$('next').onclick=render;$('topic').onchange=render;$('level').onchange=render;
$('print').onclick=()=>{const tasks=Array.from({length:10},make);$('sheet').replaceChildren();const h=document.createElement('h2');h.textContent=$('topic').selectedOptions[0].text+' · '+$('level').value;$('sheet').append(h);for(const [i,t] of tasks.entries()){const p=document.createElement('p');put(p,`${i+1}. ${globalThis.MTMath399?.question?.(t.q[lang],lang)??t.q[lang]} __________________`); $('sheet').append(p);}const key=document.createElement('div');key.className='key mt-answer-column';const title=document.createElement('h2');title.textContent=t('Відповіді','Odpowiedzi');key.append(title);tasks.forEach((v,i)=>{const p=document.createElement('p');put(p,`${i+1}. ${Generator452.fmt(v.ans)}`);key.append(p)});$('sheet').append(key);window.print();};render();})();
