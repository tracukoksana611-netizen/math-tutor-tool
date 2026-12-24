# V469 — мобільна адаптація та друк
Дата: 24.12.2026. Джерело: V468-geometry-audit.zip.

Змінено assets/readability-v451.css: додано правила для екранів до 600 px незалежно від ініціалізації JavaScript, мінімальну висоту кнопок 44 px, поля від 16 px, одноколонкові сітки, перенесення контролів, локальне прокручування формул, обмеження ширини медіа. Для друку: A4, поля 13 мм, 12 pt, дозвіл переносу великих секцій, приховування відео та службового посилання генератора, усунення подвійних полів аркуша генератора. school/generator.html: службове посилання позначено data-mt-generator-nav. sw.js: кеш v469. Навчальні дані не змінено.

Тест layout-v469.cjs статично перевіряє 52 сторінки school/teacher та правила CSS. Chromium не повернув DOM навіть для about:blank за 8 секунд. Фактичні розміри, відсутність перекриттів, друк та робота на пристроях не підтверджені. Не здійснювався деплой. Архів накопичувальний, не повний сайт; базові файли та повна база НМТ потрібні окремо. Формат A4 і 13 мм обрані для узгодження з попереднім стилем teacher/homework.html. Довгі формули у друці можуть потребувати ручного коригування.

## Вивід повторного запуску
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
tests/layout-v469.cjs
52 school/teacher pages: viewport and shared CSS; mobile and print rules checked statically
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
  "js": 66,
  "tests": 17,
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
