# V477 — українські відеоуроки Pi-stacja
Джерело: V476-illustrations-audit.zip (робоча копія v476-work).

Додано 5 прив'язок до 4 відео офіційного каналу Pi-stacja UA, перевірених за назвою, авторством та описом:
- areas8:1 — https://www.youtube.com/watch?v=8wcIlAxPK-k
- areas8:2 — https://www.youtube.com/watch?v=UpO-quaACJU
- fractions6:0 і fractions6:1 — https://www.youtube.com/watch?v=ZER63m_I1u4
- fractions6:4 — https://www.youtube.com/watch?v=K3CJhLa_fmU

UA: 49/241 (192 без прив'язки), PL: 24/238 (214 без прив'язки). 73 основні прив'язки, 30 унікальних UA і 17 PL ID. Оновлено кеш V477, тест покриття та додано тест конкретних нових прив'язок. Всі 24 сценарії агрегатора пройдено, 73 JS/CJS пройшли перевірку синтаксису. 55 HTML, 300 SVG, 425 ресурсів кешування.

Відтворення в iframe не перевірено. Старі відео не пройшли повторної онлайн-перевірки. Архів накопичувальний, встановлювати поверх базового проєкту; повна база НМТ, реальний браузер, друк та GitHub deployment не перевірені.

## Вивід тестів

```text
tests/answers-v465.cjs
38 bilingual homework templates; teacher, expert, generator and game keys; column and marker rules verified (static)
tests/assessment-v474.cjs
64 trigonometric keys independently checked; expert quiz lifecycle and scoring passed in UA and PL (mock DOM).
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
tests/consistency-v475.cjs
{"tasks":138,"bilingualPairs":360,"numericTokenDifferences":["olympiad/18 question"]}
tests/distance-v456.cjs
4056 configurations, 9 reference cases, zero-direction test passed
tests/games-v458.cjs
Passed: 436 bank entries and domino cycles
tests/generator-v452.cjs
12000 generated tasks passed
tests/graphs-v468.cjs
16 trigonometric keys, 3 exact pi labels, 6 parabola cards, 667 curve points verified
tests/illustrations-v476.cjs
17 updated diagrams; shape and label regressions passed
tests/layout-v469.cjs
52 school/teacher pages: viewport and shared CSS; mobile and print rules checked statically
tests/math-format-v464.cjs
20 formatting and safety checks passed
tests/offline-v461.cjs
6 simulated offline navigation cases passed
tests/olympiad-v457.cjs
84 tasks; 12 per grade; unique UA/PL statements; 28 new keys match.
tests/parameters-v473.cjs
136 root-count boundary cases, 14 exact interval labels, 2 stability cases passed
tests/plane-v454.cjs
3348 point-plane configurations passed; 1116 sections checked
tests/solutions-v467.cjs
6000 generated solution sequences checked across 6 topics and 4 levels
tests/sphere-v455.cjs
1134 configurations passed; 3 controls passed
tests/static-algebra-v471.cjs
37 static algebra and arithmetic keys checked against independent computations (UA/PL shared keys).
tests/static-geometry-v472.cjs
17 static geometry keys checked independently (shared UA/PL).
tests/video-coverage-v462.cjs
UA: 49 / 241, 192 missing; all binding keys reachable
tests/video-coverage-v463.cjs
PL: 24 / 238, 214 missing; all binding keys reachable
tests/video-sources-v477.cjs
5 new UA bindings, 4 distinct source IDs; PL unchanged in count
{
  "js": 73,
  "tests": 24,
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
ua 49 video bindings, 30 unique IDs
pl 24 video bindings, 17 unique IDs
Main video bindings: 73
Dynamic lesson illustrations: 38

```
