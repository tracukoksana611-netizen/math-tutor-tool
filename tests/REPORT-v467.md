# V467 — покрокові розв’язання
Дата: 24.12.2026. Джерело: V466-trainer-audit.zip.

Змінено assets/generator-v452.js: додано рівняння для знаходження числа за відсотком, перетворення відсотка в дріб, проміжний крок перенесення змінних для лінійних рівнянь C/D, явне підсумовування різних коренів, позначення S у фіналі задач на площу, рівність із сумою добутків координат. Логіку генерації та перевірки відповідей не змінено. Формули спільні для UA/PL. Кеш оновлено до v467.

Новий тест tests/solutions-v467.cjs: 6000 послідовностей (6 тем × 4 рівні × 250), перевіряє вибрані проміжні кроки й числовий результат, а не формальну коректність кожного довільного тексту. Усі 15 сценаріїв агрегатора пройдено; 64 JS/CJS, 425 ресурсів, 55 HTML, 300 SVG, 68 відеоприв’язок. 

Обмеження: не перевірено кожне статичне розв’язання у 38 модулях, повна база НМТ і сім базових залежностей відсутні, браузер і друк не тестовано, GitHub не оновлено. Архів встановлювати поверх чинного базового проєкту.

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
  "js": 64,
  "tests": 15,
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
