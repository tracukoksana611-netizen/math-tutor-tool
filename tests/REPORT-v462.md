# V462 — аудит українських відео

38 модулів, 241 підтема. Було 38 прив’язок (15,8%), стало 44 (18,3%), 197 без відео. 26 унікальних основних UA ID. Додано 4 відео для 6 підтем; джерела: https://www.youtube.com/watch?v=0eUdMNriXSI, https://www.youtube.com/watch?v=cluDyvKaCwE, https://www.youtube.com/watch?v=pVX4jLdn06k, https://www.youtube.com/watch?v=wQaREQKZ-c4. Відповідність оцінено за заголовками та доступними описами; відтворення в iframe не перевірено. Старі 38 прив’язок не підтверджено онлайн повторно. Польські прив’язки не змінено. Тест покриття використовує списки units та order із HTML; не є браузерним тестом. Оновлено кеш v462. 10 сценаріїв пройдено, 59 JS/CJS, 425 ресурсів кешу. Архів накопичувальний, встановлювати поверх бази; GitHub не оновлено.

## Результати тестів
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
{
  "js": 59,
  "tests": 10,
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
pl 21 video bindings, 15 unique IDs
Main video bindings: 65
Dynamic lesson illustrations: 38

```
