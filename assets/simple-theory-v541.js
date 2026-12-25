/* V541: local, scoped lesson expansion; no observer or network. */
(function(g){'use strict';
function render(parent,key,lang,check,mnemonic){const data=g.MTSimpleTheory541Data?.[key]?.[lang];if(!data||!parent||parent.querySelector('.mt541'))return false;
const d=parent.ownerDocument,pl=lang==='pl',T=(a,b)=>pl?b:a;
function el(tag,cls,text){const n=d.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;}
function math(tag,cls,text){const n=el(tag,cls);if(g.MTMath399?.append)g.MTMath399.append(n,String(text));else n.textContent=text;return n;}
const root=el('div','mt541');root.dataset.topic=key;root.setAttribute('lang',pl?'pl':'uk');
root.append(el('h4','mt541-heading',T('Пояснення простими словами','Wyjaśnienie prostymi słowami')),math('p','mt541-intro',data.intro));
mnemonic=data.mnemonic||mnemonic;if(mnemonic){const mem=el('div','mt541-memory');mem.append(el('strong','',T('Запам’ятай','Zapamiętaj')),math('p','',mnemonic));root.append(mem);}
const example=el('div','mt541-worked');example.append(el('h4','',T('Розберімо приклад крок за кроком','Rozwiążmy przykład krok po kroku')),math('p','mt541-question',data.question));
const steps=el('ol','mt541-steps');for(const s of data.steps)steps.append(math('li','',s));example.append(steps);root.append(example);
if(data.mistake){const mistake=el('div','mt541-mistake');mistake.append(el('strong','',T('Не переплутай','Uważaj na błąd')),math('p','',data.mistake));root.append(mistake);}
if(check){const quiz=el('div','mt541-check');quiz.append(el('h4','',T('Перевір себе','Sprawdź się')),math('p','',g.MTMath399?.question?.(check.question,lang)??check.question));const answer=el('details');answer.append(el('summary','',T('Показати відповідь','Pokaż odpowiedź')),math('p','',check.answer));if(check.solution)answer.append(math('p','',check.solution));quiz.append(answer);root.append(quiz);}
parent.append(root);return true;}
g.MTSimpleTheory541={render};
})(typeof window!=='undefined'?window:globalThis);
