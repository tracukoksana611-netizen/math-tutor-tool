# V466 — математична правильність тренажерів
Джерело: V465-answer-columns.zip.
Виправлено два алгоритми: assets/generator-v452.js (точна перевірка раціональних чисел замість допуску 1e-10) та school/fractions.html (BigInt для порівняння дробів і перевірки нескоротності). Обмеження вводу 256 символів. Десяткові дроби з комою або крапкою підтримуються генератором, а тренажер звичайних дробів зберігає попередній формат вводу. Наближені значення не зараховуються цими алгоритмами. Оновлено кеш v466. Новий тест: 25 граничних випадків.
14/14 сценаріїв пройдено, включно з 12000 згенерованих завдань. Не перевірено всі інші алгоритми незалежно, не виконано браузерне тестування, повна база НМТ відсутня, GitHub не оновлювався. Архів встановлювати поверх чинного сайту.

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
tests/sphere-v455.cjs
1134 configurations passed; 3 controls passed
tests/video-coverage-v462.cjs
UA: 44 / 241, 197 missing; all binding keys reachable
tests/video-coverage-v463.cjs
PL: 24 / 238, 214 missing; all binding keys reachable
{
  "js": 63,
  "tests": 14,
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
