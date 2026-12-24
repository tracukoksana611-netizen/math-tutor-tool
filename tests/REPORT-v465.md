# V465 — відповіді в стовпчик
Джерело: V464-math-format.zip. Змінено 38 двомовних шаблонів ДЗ, два шаблони вчителя, генератор і студію ігор. Окремий клас mt-answer-column встановлено лише на блоках ключів. Експертні відповіді обгорнуто в окремий контейнер. CSS забезпечує одну колонку, нумерацію ol, розділювачі, перенесення довгих рядків та правила друку. Вміст відповідей, алгоритми генерації та перевірки не змінено. Вибір відповідей та сітки завдань не переформатовано. Оновлено кеш v465.
13/13 автоматизованих сценаріїв пройдено; новий тест перевіряє наявність класу й CSS статично, не вимірює фактичну геометрію DOM. Синтаксис 62 JS/CJS, 425 ресурсів кешу, 55 HTML, 300 SVG. Chromium завершено за тайм-аутом 8 секунд (124, DOM порожній). Реальний вигляд, друк та мобільна версія не підтверджені. Архів накопичувальний, не містить повного базового сайту та бази НМТ; встановлювати поверх чинного проєкту. GitHub не оновлювався.

## Вивід тестів
```text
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
tests/sphere-v455.cjs
1134 configurations passed; 3 controls passed
tests/video-coverage-v462.cjs
UA: 44 / 241, 197 missing; all binding keys reachable
tests/video-coverage-v463.cjs
PL: 24 / 238, 214 missing; all binding keys reachable
{
  "js": 62,
  "tests": 13,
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
