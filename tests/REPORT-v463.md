# V463 — польські відеоуроки
24.12.2026. Джерело: V462-video-audit.zip.
Польський порядок: 238 підтем; було 21, стало 24 (10,1%); 214 без основної прив’язки. 17 унікальних ID. Українська версія без змін: 44/241. Додано 2 відео до 3 підтем: fractions6:5 — https://www.youtube.com/watch?v=EMxRAA1awuY; areas8:2 та areas8:6 — https://www.youtube.com/watch?v=nKANScnGk44 (для практичних задач приклад лише з трикутником). Автор Pi-stacja Matematyka підтверджений пошуковими результатами; відповідність за описом, відтворення iframe не перевірено. Старі відео повторно онлайн не перевірялися. Кеш v463, новий тест польського порядку. Архів накопичувальний, встановлювати поверх бази; GitHub не оновлено.

## Вивід тестів
```text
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
tests/distance-v456.cjs
4056 configurations, 9 reference cases, zero-direction test passed
tests/games-v458.cjs
Passed: 436 bank entries and domino cycles
tests/generator-v452.cjs
12000 generated tasks passed
tests/offline-v461.cjs
6 simulated offline navigation cases passed
tests/olympiad-v457.cjs
84 tasks; 12 per grade; unique UA/PL statements; 28 new keys match.
tests/plane-v454.cjs
3348 point-plane configurations passed; 1116 sections checked
tests/sphere-v455.cjs
1134 configurations passed; 3 controls passed
tests/video-coverage-v462.cjs
UA: 44 / 241, 197 missing; all binding keys reachable
tests/video-coverage-v463.cjs
PL: 24 / 238, 214 missing; all binding keys reachable
{
  "js": 60,
  "tests": 11,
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
