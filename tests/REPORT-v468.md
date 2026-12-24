# V468 — аудит графіків
Дата: 24.12.2026. Джерело: V467-solutions-audit.zip.

Виправлено 6 SVG-карток quadraticfn9: замість однакового умовного контуру побудовано криві відповідно до шести підписаних квадратичних функцій, з однаковим масштабом осей та обрізанням за межами ділянки графіка. Перевірено 667 точок згенерованих кривих із допуском 0,001. У trig-graphs-v423.js уточнено фазу cπ у загальній формулі, області визначення tg/ctg, точний запис кратних π. Перевірено 16 ключів тригонометричного тренажера та 3 приклади запису π. Кеш v468. XML усіх 300 SVG коректний.

Обмеження: XML-перевірка не підтверджує математичну правильність кожного рисунка; незалежно перевірено лише зазначені графіки та попередні автоматизовані геометричні сценарії. Браузерна візуальна перевірка, друк та повна база НМТ не перевірені. Сім базових залежностей відсутні в накопичувальному архіві. GitHub не оновлювався. Встановлювати поверх базового проєкту.

## Вивід тестів
```
tests/answers-v465.cjs
38 bilingual homework templates; teacher, expert, generator and game keys; column and marker rules verified (static)
tests/audit-v444.cjs
{
  "parameters": 392,
  "sections": 700,
  "angles": 179,
  "coordinates": 729,
  "vectors": 729,
  "olympiad": 28
}
tests/audit-v453.cjs
{"inequalities":19110,"angles":729,"dependence":19683,"olympiad":56,"mathml":3}
tests/check-v466.cjs
25 exact-answer edge cases passed
tests/distance-v456.cjs
4056 configurations, 9 reference cases, zero-direction test passed
tests/games-v458.cjs
Passed: 436 bank entries and domino cycles
tests/generator-v452.cjs
12000 generated tasks passed
tests/graphs-v468.cjs
16 trigonometric keys, 3 exact pi labels, 6 parabola cards, 667 curve points verified
tests/math-format-v464.cjs
20 formatting and safety checks passed
tests/offline-v461.cjs
6 simulated offline navigation cases passed
tests/olympiad-v457.cjs
84 tasks; 12 per grade; unique UA/PL statements; 28 new keys match.
tests/plane-v454.cjs
3348 point-plane configurations passed; 1116 sections checked
tests/solutions-v467.cjs
6000 generated solution sequences checked across 6 topics and 4 levels
tests/sphere-v455.cjs
1134 configurations passed; 3 controls passed
tests/video-coverage-v462.cjs
UA: 44 / 241, 197 missing; all binding keys reachable
tests/video-coverage-v463.cjs
PL: 24 / 238, 214 missing; all binding keys reachable
{
  "js": 65,
  "tests": 16,
  "precache": 425,
  "baseDependencies": [
    "manifest.json",
    "assets/index-v325-layout.js",
    "assets/index-v324-layout.css",
    "assets/lesson-v325.js",
    "assets/lesson-v325.css"
  ],
  "html": 55,
  "svg": 300
}
ua 44 video bindings, 26 unique IDs
pl 24 video bindings, 17 unique IDs
Main video bindings: 68
Dynamic lesson illustrations: 38
```
