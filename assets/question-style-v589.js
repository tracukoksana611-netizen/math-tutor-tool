/* V589: direct, impersonal mathematical prompts. Source keys stay unchanged. */
(function(g){'use strict';
const ua={
 'зробив таке перетворення':'виконано перетворення','зробив':'виконано','обчислив':'обчислено','записав':'записано','додав':'додано','помножив':'помножено','поділив':'поділено','відняв':'віднято','перемножив':'перемножено','залишив':'залишено','розкрив':'розкрито','скоротив':'скорочено','прирівняв':'прирівняно','вибрав':'вибрано','узяв':'узято','взяв':'взято','використав':'використано','застосував':'застосовано','підставив':'підставлено','знайшов':'знайдено','врахував':'враховано','порахував':'пораховано','змінив':'змінено','прочитав':'прочитано','поміняв':'поміняно','виконав':'виконано','дозволив':'допущено','виніс':'винесено','підніс':'піднесено','об’єднав':'об’єднано','замінив':'замінено','прийняв':'прийнято','включив':'включено','написав':'написано','назвав':'названо','розв’язав':'розв’язано', 'переплутав':'переплутано', 'забув':'забуто', 'додає':'додають','визначає':'визначають','допускає':'допускають'};
const pl={'dodał':'dodano','zapisał':'zapisano','pomnożył':'pomnożono','pozostawił':'pozostawiono','rozwinął':'rozwinięto','podzielił':'podzielono','dopuszcza':'dopuszczono','zamienił':'zamieniono','rozwiązał':'rozwiązano','stwierdził':'stwierdzono','obliczył':'obliczono','wykonał':'wykonano','zrobił':'wykonano','przyjął':'przyjęto','pominął':'pominięto'};
const uaRx=new RegExp('(^|[.!?]\\s+|\\n\\s*)Учень\\s+((?:не |помилково )?)('+Object.keys(ua).sort((a,b)=>b.length-a.length).join('|')+')(?=\\s|[:.,;]|$)','gu');
const plRx=new RegExp('(^|[.!?]\\s+|\\n\\s*)Uczeń\\s+((?:nie |błędnie )?)('+Object.keys(pl).join('|')+')(?=\\s|[:.,;]|$)','gu');
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
function direct(raw){let s=String(raw),before=s;
 // Remove only redundant introductions with no task data; comparisons with a specified erroneous method stay intact.
 s=s.replace(/^(?:Учень (?:не змінив напрям нерівності після ділення на від’ємний коефіцієнт|переплутав чисельник і знаменник|поміняв місцями катети|використав обернене відношення синусів|забув піднести всю дужку до квадрата|помилково взяв протилежний знак абсциси вершини|не врахував дужки в основі степеня|не врахував порядок дій|переплутав чисельник і знаменник показника|дозволив нуль у знаменнику|підніс обидві частини до квадрата, але забув про знак правої частини|не змінив напрям нерівності для спадної функції|об’єднав логарифми й не перевірив ОДЗ|обчислив середнє замість медіани|не врахував обидві основи|замінив твірну висотою|знайшов лише бічну площу|не врахував бічні ребра|прийняв радіус кулі за радіус перерізу|переплутав синус і косинус кута між прямою та площиною)|Uczeń zamienił licznik z mianownikiem)\.\s+/u,'');
 s=s.replace(/Розглянь розв[’']язання нерівності, яке запропонував учень:/gu,'Перевір наведене розв’язання нерівності:')
 .replace(/(?:Знайди|Знайдіть|Перевір) помилку учня/giu,'Перевір обчислення').replace(/помилка учня/giu,'типова помилка')
 .replace(/Błąd ucznia/gu,'Typowy błąd').replace(/Znajdź błąd ucznia/giu,'Sprawdź obliczenia')
 .replace(/(^|[.!?]\s+|\n\s*)Учень:\s*/gu,'$1Перевір твердження: ')
 .replace(/(^|[.!?]\s+|\n\s*)Uczeń:\s*/gu,'$1Sprawdź stwierdzenie: ')
 .replace(/(^|[.!?]\s+|\n\s*)Учень (?:вважає|стверджує|каже), що\s+/gu,'$1Перевір твердження: ')
 .replace(/(^|[.!?]\s+|\n\s*)Uczeń (?:uważa|twierdzi|stwierdził), że\s+/gu,'$1Sprawdź stwierdzenie: ')
 .replace(/Учень після заміни змінної врахував/gu,'Після заміни змінної враховано')
 .replace(/Учень у формулі відстані забув/gu,'У формулі відстані пропущено')
 .replace(/Учень у формулі Герона взяв/gu,'У формулі Герона використано')
 .replace(/Учень при перенесенні графіка/gu,'При перенесенні графіка')
 .replace(/Учень вважає похилу відстанню до площини/gu,'Похила не дорівнює відстані до площини')
 .replace(/Uczeń uważa trójkąt o bokach (.+?) za rozwartokątny\./gu,'Sprawdź, czy trójkąt o bokach $1 jest rozwartokątny.')
 .replace(/Учень вважає трикутник зі сторонами (.+?) тупокутним\./gu,'Перевір, чи трикутник зі сторонами $1 є тупокутним.')
 .replace(/Учень вважає праву частину рівняння радіусом\. /gu,'')
 .replace(uaRx,(_,prefix,modifier,verb)=>prefix+cap(modifier+ua[verb]))
 .replace(plRx,(_,prefix,modifier,verb)=>prefix+cap(modifier+pl[verb]));
 if(s!==before)s=s.replace(/(і |й |але |а |не |)отримав(?=\s|[.,;]|$)/gu,'$1отримано').replace(/(і |й |але )забув/gu,'$1забуто').replace(/(і |й |але )записав/gu,'$1записано').replace(/(і |й |але )втратив/gu,'$1втрачено').replace(/(і |й |але )не врахував/gu,'$1не враховано').replace(/(і |й |але )не перевірив/gu,'$1не перевірено').replace(/а 5 залишив незмінним/gu,'а 5 залишено незмінним').replace(/праворуч додав число/gu,'праворуч додано число').replace(/ale pozostawił/gu,'ale pozostawiono').replace(/його результат/gu,'отриманий результат').replace(/його відповідь/gu,'наведену відповідь').replace(/його міркування/gu,'наведене міркування').replace(/його розумування/gu,'наведене міркування').replace(/Перевір його/gu,'Перевір цей').replace(/jego wynik/gu,'otrzymany wynik').replace(/jego odpowiedź/gu,'podaną odpowiedź').replace(/jego rozumowanie/gu,'podane rozumowanie');
 return s;
}
const api={direct};if(typeof module!=='undefined'&&module.exports)module.exports=api;else g.MTQuestion589=api;
})(typeof window==='undefined'?globalThis:window);
