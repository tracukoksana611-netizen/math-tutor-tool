# V470 — підсумковий аудит
Дата: 24.12.2026. Джерело: V469-mobile-print.zip.

Змінено лише версію кешу у sw.js на v470 (навчальні файли побайтово збережено). Повторно запущено 17 сценаріїв і синтаксичний аудит 66 JS/CJS. Перевірено XML усіх 300 SVG і 822 локальні посилання на ресурси у 55 HTML (script/link/img/source/iframe): 808 наявні, 14 посилань на сім відсутніх базових файлів.

## Невирішені проблеми
- Потрібні manifest.json, favicon.svg, icons/apple-touch-icon.png, assets/index-v325-layout.js, assets/index-v324-layout.css, assets/lesson-v325.js, assets/lesson-v325.css. П'ять із них потрібні для атомарного precache addAll; без них автономна установка пакета не працюватиме належно. Встановлювати лише поверх базового проєкту.
- UA: 44/241 підтем, PL: 24/238; 411 підтем без основного відео. Відтворення і доступність не підтверджено.
- Chromium: timeout (124), DOM порожній навіть для about:blank. Візуальна, мобільна, друкована і реальна офлайн-перевірки не завершені.
- Повна база НМТ відсутня. Незалежний доказ усіх статичних відповідей, розв'язань і рисунків не виконано.
- GitHub не оновлювався.

## Вивід тестів після зміни кешу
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
node:assert:801
    throw err;
    ^

AssertionError [ERR_ASSERTION]: The input did not match the regular expression /CACHE_VERSION = 'v469'/. Input:

'/* Math Tutor Service Worker */\n' +
  "const CACHE_VERSION = 'v470';\n" +
  "const BASE = '/math-tutor-tool/';\n" +
  'const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;\n' +
  'const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;\n' +
  'const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;\n' +
  '\n' +
  'const STATIC_ASSETS = [\n' +
  "  BASE + 'school/games.html',\n" +
  "  BASE + 'assets/games-v458.js',\n" +
  "  BASE + 'assets/games-v458.css',\n" +
  "  BASE + 'school/distances.html',\n" +
  "  BASE + 'assets/distance-v456.js',\n" +
  "  BASE + 'school/sphere.html',\n" +
  "  BASE + 'assets/sphere-v455.js',\n" +
  "  BASE + 'school/plane.html',\n" +
  "  BASE + 'assets/plane-v454.js',\n" +
  "  BASE + 'school/generator.html',\n" +
  "  BASE + 'assets/generator-v452.js',\n" +
  "  BASE + 'assets/readability-v451.css',\n" +
  "  BASE + 'assets/readability-v451.js',\n" +
  "  BASE + 'school/parameter-inequalities.html',\n" +
  "  BASE + 'assets/parameter-inequalities-v448.js',\n" +
  "  BASE + 'assets/dependence-v447.js',\n" +
  "  BASE + 'assets/angle-v446.js',\n" +
  "  BASE + 'assets/dot-v445.js',\n" +
  "  BASE + 'assets/vectors-v440.js',\n" +
  "  BASE + 'assets/coordinates-v439.js',\n" +
  "  BASE + 'assets/dihedral-v438.js',\n" +
  "  BASE + 'assets/oblique-v437.js',\n" +
  "  BASE + 'school/parameters.html',\n" +
  "  BASE + 'assets/parameters-v441.js',\n" +
  "  BASE + 'school/olympiad.html',\n" +
  "  BASE + 'assets/olympiad-v457.js',\n" +
  "  BASE + 'school/stereometry10.html',\n" +
  "  BASE + 'assets/stereometry-v435.js',\n" +
  "  BASE + 'assets/sections-v431.js',\n" +
  "  BASE + 'assets/trig-inequalities-v435.js',\n" +
  "  BASE + 'assets/nets-v426.js',\n" +
  "  BASE + 'assets/revolution-v425.js',\n" +
  "  BASE + 'assets/trig-equations-v424.js',\n" +
  "  BASE + 'assets/trig-graphs-v423.js',\n" +
  "  BASE + 'assets/solids-v419.js',\n" +
  "  BASE + 'assets/solids-v419.css',\n" +
  "  BASE + 'assets/trig-games-v418.js',\n" +
  "  BASE + 'assets/trig-games-v418.css',\n" +
  "  BASE + 'school/trigcircle10.html',\n" +
  "  BASE + 'assets/trig-circle-v421.js',\n" +
  "  BASE + 'assets/lesson-art/trigcircle10.svg',\n" +
  "  BASE + 'assets/lesson-art/card-trigcircle10-0.svg',\n" +
  "  BASE + 'assets/geometry-game-v413.js',\n" +
  "  BASE + 'assets/geometry-game-v413.css',\n" +
  "  BASE + 'assets/loto-v412.js',\n" +
  "  BASE + 'assets/loto-v412.css',\n" +
  "  BASE + 'assets/memory-v411.js',\n" +
  "  BASE + 'assets/memory-v411.css',\n" +
  "  BASE + 'assets/dynamic-v410.js',\n" +
  "  BASE + 'assets/dynamic-v410.css',\n" +
  "  BASE + 'assets/game-quest-v406.js',\n" +
  "  BASE + 'assets/game-quest-v406.css',\n" +
  "  BASE + 'assets/problem-art-v405.js',\n" +
  "  BASE + 'assets/problem-art-v405.css',\n" +
  "  BASE + 'assets/lesson-art/problem-pencils.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-marbles.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-container.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-shop.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-frame.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-aquarium.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-seats.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-price.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-books.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-map.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-gift.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-travel.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-paper.svg',\n" +
  '\n' +
  "  BASE + 'assets/new-bank-v407.js',\n" +
  "  BASE + 'assets/variety-v428.js',\n" +
  "  BASE + 'assets/unit-bank-v428.js',\n" +
  "  BASE + 'assets/lesson-art/natural-0.webp',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-7.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-8.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-7.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-8.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-7.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-5.svg',\n" +
  "  BASE + 'asse"... 14816 more characters

    at Object.<anonymous> (/mnt/data/v470-work/tests/layout-v469.cjs:5:397)
    at Module._compile (node:internal/modules/cjs/loader:1730:14)
    at Object..js (node:internal/modules/cjs/loader:1895:10)
    at Module.load (node:internal/modules/cjs/loader:1465:32)
    at Function._load (node:internal/modules/cjs/loader:1282:12)
    at TracingChannel.traceSync (node:diagnostics_channel:322:14)
    at wrapModuleLoad (node:internal/modules/cjs/loader:235:24)
    at Function.executeUserEntryPoint [as runMain] (node:internal/modules/run_main:171:5)
    at node:internal/main/run_main_module:36:49 {
  generatedMessage: true,
  code: 'ERR_ASSERTION',
  actual: '/* Math Tutor Service Worker */\n' +
    "const CACHE_VERSION = 'v470';\n" +
    "const BASE = '/math-tutor-tool/';\n" +
    'const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;\n' +
    'const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;\n' +
    'const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;\n' +
    '\n' +
    'const STATIC_ASSETS = [\n' +
    "  BASE + 'school/games.html',\n" +
    "  BASE + 'assets/games-v458.js',\n" +
    "  BASE + 'assets/games-v458.css',\n" +
    "  BASE + 'school/distances.html',\n" +
    "  BASE + 'assets/distance-v456.js',\n" +
    "  BASE + 'school/sphere.html',\n" +
    "  BASE + 'assets/sphere-v455.js',\n" +
    "  BASE + 'school/plane.html',\n" +
    "  BASE + 'assets/plane-v454.js',\n" +
    "  BASE + 'school/generator.html',\n" +
    "  BASE + 'assets/generator-v452.js',\n" +
    "  BASE + 'assets/readability-v451.css',\n" +
    "  BASE + 'assets/readability-v451.js',\n" +
    "  BASE + 'school/parameter-inequalities.html',\n" +
    "  BASE + 'assets/parameter-inequalities-v448.js',\n" +
    "  BASE + 'assets/dependence-v447.js',\n" +
    "  BASE + 'assets/angle-v446.js',\n" +
    "  BASE + 'assets/dot-v445.js',\n" +
    "  BASE + 'assets/vectors-v440.js',\n" +
    "  BASE + 'assets/coordinates-v439.js',\n" +
    "  BASE + 'assets/dihedral-v438.js',\n" +
    "  BASE + 'assets/oblique-v437.js',\n" +
    "  BASE + 'school/parameters.html',\n" +
    "  BASE + 'assets/parameters-v441.js',\n" +
    "  BASE + 'school/olympiad.html',\n" +
    "  BASE + 'assets/olympiad-v457.js',\n" +
    "  BASE + 'school/stereometry10.html',\n" +
    "  BASE + 'assets/stereometry-v435.js',\n" +
    "  BASE + 'assets/sections-v431.js',\n" +
    "  BASE + 'assets/trig-inequalities-v435.js',\n" +
    "  BASE + 'assets/nets-v426.js',\n" +
    "  BASE + 'assets/revolution-v425.js',\n" +
    "  BASE + 'assets/trig-equations-v424.js',\n" +
    "  BASE + 'assets/trig-graphs-v423.js',\n" +
    "  BASE + 'assets/solids-v419.js',\n" +
    "  BASE + 'assets/solids-v419.css',\n" +
    "  BASE + 'assets/trig-games-v418.js',\n" +
    "  BASE + 'assets/trig-games-v418.css',\n" +
    "  BASE + 'school/trigcircle10.html',\n" +
    "  BASE + 'assets/trig-circle-v421.js',\n" +
    "  BASE + 'assets/lesson-art/trigcircle10.svg',\n" +
    "  BASE + 'assets/lesson-art/card-trigcircle10-0.svg',\n" +
    "  BASE + 'assets/geometry-game-v413.js',\n" +
    "  BASE + 'assets/geometry-game-v413.css',\n" +
    "  BASE + 'assets/loto-v412.js',\n" +
    "  BASE + 'assets/loto-v412.css',\n" +
    "  BASE + 'assets/memory-v411.js',\n" +
    "  BASE + 'assets/memory-v411.css',\n" +
    "  BASE + 'assets/dynamic-v410.js',\n" +
    "  BASE + 'assets/dynamic-v410.css',\n" +
    "  BASE + 'assets/game-quest-v406.js',\n" +
    "  BASE + 'assets/game-quest-v406.css',\n" +
    "  BASE + 'assets/problem-art-v405.js',\n" +
    "  BASE + 'assets/problem-art-v405.css',\n" +
    "  BASE + 'assets/lesson-art/problem-pencils.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-marbles.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-container.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-shop.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-frame.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-aquarium.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-seats.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-price.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-books.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-map.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-gift.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-travel.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-paper.svg',\n" +
    '\n' +
    "  BASE + 'assets/new-bank-v407.js',\n" +
    "  BASE + 'assets/variety-v428.js',\n" +
    "  BASE + 'assets/unit-bank-v428.js',\n" +
    "  BASE + 'assets/lesson-art/natural-0.webp',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-7.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-8.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-7.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-8.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-7.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-5.svg',\n" +
    "  BASE + 'asse"... 14816 more characters,
  expected: /CACHE_VERSION = 'v469'/,
  operator: 'match'
}

Node.js v22.16.0
node:child_process:921
    throw err;
    ^

Error: Command failed: /opt/nvm/versions/node/v22.16.0/bin/node tests/layout-v469.cjs
node:assert:801
    throw err;
    ^

AssertionError [ERR_ASSERTION]: The input did not match the regular expression /CACHE_VERSION = 'v469'/. Input:

'/* Math Tutor Service Worker */\n' +
  "const CACHE_VERSION = 'v470';\n" +
  "const BASE = '/math-tutor-tool/';\n" +
  'const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;\n' +
  'const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;\n' +
  'const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;\n' +
  '\n' +
  'const STATIC_ASSETS = [\n' +
  "  BASE + 'school/games.html',\n" +
  "  BASE + 'assets/games-v458.js',\n" +
  "  BASE + 'assets/games-v458.css',\n" +
  "  BASE + 'school/distances.html',\n" +
  "  BASE + 'assets/distance-v456.js',\n" +
  "  BASE + 'school/sphere.html',\n" +
  "  BASE + 'assets/sphere-v455.js',\n" +
  "  BASE + 'school/plane.html',\n" +
  "  BASE + 'assets/plane-v454.js',\n" +
  "  BASE + 'school/generator.html',\n" +
  "  BASE + 'assets/generator-v452.js',\n" +
  "  BASE + 'assets/readability-v451.css',\n" +
  "  BASE + 'assets/readability-v451.js',\n" +
  "  BASE + 'school/parameter-inequalities.html',\n" +
  "  BASE + 'assets/parameter-inequalities-v448.js',\n" +
  "  BASE + 'assets/dependence-v447.js',\n" +
  "  BASE + 'assets/angle-v446.js',\n" +
  "  BASE + 'assets/dot-v445.js',\n" +
  "  BASE + 'assets/vectors-v440.js',\n" +
  "  BASE + 'assets/coordinates-v439.js',\n" +
  "  BASE + 'assets/dihedral-v438.js',\n" +
  "  BASE + 'assets/oblique-v437.js',\n" +
  "  BASE + 'school/parameters.html',\n" +
  "  BASE + 'assets/parameters-v441.js',\n" +
  "  BASE + 'school/olympiad.html',\n" +
  "  BASE + 'assets/olympiad-v457.js',\n" +
  "  BASE + 'school/stereometry10.html',\n" +
  "  BASE + 'assets/stereometry-v435.js',\n" +
  "  BASE + 'assets/sections-v431.js',\n" +
  "  BASE + 'assets/trig-inequalities-v435.js',\n" +
  "  BASE + 'assets/nets-v426.js',\n" +
  "  BASE + 'assets/revolution-v425.js',\n" +
  "  BASE + 'assets/trig-equations-v424.js',\n" +
  "  BASE + 'assets/trig-graphs-v423.js',\n" +
  "  BASE + 'assets/solids-v419.js',\n" +
  "  BASE + 'assets/solids-v419.css',\n" +
  "  BASE + 'assets/trig-games-v418.js',\n" +
  "  BASE + 'assets/trig-games-v418.css',\n" +
  "  BASE + 'school/trigcircle10.html',\n" +
  "  BASE + 'assets/trig-circle-v421.js',\n" +
  "  BASE + 'assets/lesson-art/trigcircle10.svg',\n" +
  "  BASE + 'assets/lesson-art/card-trigcircle10-0.svg',\n" +
  "  BASE + 'assets/geometry-game-v413.js',\n" +
  "  BASE + 'assets/geometry-game-v413.css',\n" +
  "  BASE + 'assets/loto-v412.js',\n" +
  "  BASE + 'assets/loto-v412.css',\n" +
  "  BASE + 'assets/memory-v411.js',\n" +
  "  BASE + 'assets/memory-v411.css',\n" +
  "  BASE + 'assets/dynamic-v410.js',\n" +
  "  BASE + 'assets/dynamic-v410.css',\n" +
  "  BASE + 'assets/game-quest-v406.js',\n" +
  "  BASE + 'assets/game-quest-v406.css',\n" +
  "  BASE + 'assets/problem-art-v405.js',\n" +
  "  BASE + 'assets/problem-art-v405.css',\n" +
  "  BASE + 'assets/lesson-art/problem-pencils.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-marbles.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-container.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-shop.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-frame.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-aquarium.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-seats.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-price.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-books.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-map.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-gift.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-travel.svg',\n" +
  "  BASE + 'assets/lesson-art/problem-paper.svg',\n" +
  '\n' +
  "  BASE + 'assets/new-bank-v407.js',\n" +
  "  BASE + 'assets/variety-v428.js',\n" +
  "  BASE + 'assets/unit-bank-v428.js',\n" +
  "  BASE + 'assets/lesson-art/natural-0.webp',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-algebra7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-areas8-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-coordinates9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-decimals-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-divisibility-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-equations7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-7.svg',\n" +
  "  BASE + 'assets/lesson-art/card-fractions6-8.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions10-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-functions7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometricprogression9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-7.svg',\n" +
  "  BASE + 'assets/lesson-art/card-geometry7-8.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-inequalities9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-linearineq9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-polygons9-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-power10-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-5.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-6.svg',\n" +
  "  BASE + 'assets/lesson-art/card-proportions-7.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-0.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-1.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-2.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-3.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-4.svg',\n" +
  "  BASE + 'assets/lesson-art/card-pythagoras8-5.svg',\n" +
  "  BASE + 'asse"... 14816 more characters

    at Object.<anonymous> (/mnt/data/v470-work/tests/layout-v469.cjs:5:397)
    at Module._compile (node:internal/modules/cjs/loader:1730:14)
    at Object..js (node:internal/modules/cjs/loader:1895:10)
    at Module.load (node:internal/modules/cjs/loader:1465:32)
    at Function._load (node:internal/modules/cjs/loader:1282:12)
    at TracingChannel.traceSync (node:diagnostics_channel:322:14)
    at wrapModuleLoad (node:internal/modules/cjs/loader:235:24)
    at Function.executeUserEntryPoint [as runMain] (node:internal/modules/run_main:171:5)
    at node:internal/main/run_main_module:36:49 {
  generatedMessage: true,
  code: 'ERR_ASSERTION',
  actual: '/* Math Tutor Service Worker */\n' +
    "const CACHE_VERSION = 'v470';\n" +
    "const BASE = '/math-tutor-tool/';\n" +
    'const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;\n' +
    'const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;\n' +
    'const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;\n' +
    '\n' +
    'const STATIC_ASSETS = [\n' +
    "  BASE + 'school/games.html',\n" +
    "  BASE + 'assets/games-v458.js',\n" +
    "  BASE + 'assets/games-v458.css',\n" +
    "  BASE + 'school/distances.html',\n" +
    "  BASE + 'assets/distance-v456.js',\n" +
    "  BASE + 'school/sphere.html',\n" +
    "  BASE + 'assets/sphere-v455.js',\n" +
    "  BASE + 'school/plane.html',\n" +
    "  BASE + 'assets/plane-v454.js',\n" +
    "  BASE + 'school/generator.html',\n" +
    "  BASE + 'assets/generator-v452.js',\n" +
    "  BASE + 'assets/readability-v451.css',\n" +
    "  BASE + 'assets/readability-v451.js',\n" +
    "  BASE + 'school/parameter-inequalities.html',\n" +
    "  BASE + 'assets/parameter-inequalities-v448.js',\n" +
    "  BASE + 'assets/dependence-v447.js',\n" +
    "  BASE + 'assets/angle-v446.js',\n" +
    "  BASE + 'assets/dot-v445.js',\n" +
    "  BASE + 'assets/vectors-v440.js',\n" +
    "  BASE + 'assets/coordinates-v439.js',\n" +
    "  BASE + 'assets/dihedral-v438.js',\n" +
    "  BASE + 'assets/oblique-v437.js',\n" +
    "  BASE + 'school/parameters.html',\n" +
    "  BASE + 'assets/parameters-v441.js',\n" +
    "  BASE + 'school/olympiad.html',\n" +
    "  BASE + 'assets/olympiad-v457.js',\n" +
    "  BASE + 'school/stereometry10.html',\n" +
    "  BASE + 'assets/stereometry-v435.js',\n" +
    "  BASE + 'assets/sections-v431.js',\n" +
    "  BASE + 'assets/trig-inequalities-v435.js',\n" +
    "  BASE + 'assets/nets-v426.js',\n" +
    "  BASE + 'assets/revolution-v425.js',\n" +
    "  BASE + 'assets/trig-equations-v424.js',\n" +
    "  BASE + 'assets/trig-graphs-v423.js',\n" +
    "  BASE + 'assets/solids-v419.js',\n" +
    "  BASE + 'assets/solids-v419.css',\n" +
    "  BASE + 'assets/trig-games-v418.js',\n" +
    "  BASE + 'assets/trig-games-v418.css',\n" +
    "  BASE + 'school/trigcircle10.html',\n" +
    "  BASE + 'assets/trig-circle-v421.js',\n" +
    "  BASE + 'assets/lesson-art/trigcircle10.svg',\n" +
    "  BASE + 'assets/lesson-art/card-trigcircle10-0.svg',\n" +
    "  BASE + 'assets/geometry-game-v413.js',\n" +
    "  BASE + 'assets/geometry-game-v413.css',\n" +
    "  BASE + 'assets/loto-v412.js',\n" +
    "  BASE + 'assets/loto-v412.css',\n" +
    "  BASE + 'assets/memory-v411.js',\n" +
    "  BASE + 'assets/memory-v411.css',\n" +
    "  BASE + 'assets/dynamic-v410.js',\n" +
    "  BASE + 'assets/dynamic-v410.css',\n" +
    "  BASE + 'assets/game-quest-v406.js',\n" +
    "  BASE + 'assets/game-quest-v406.css',\n" +
    "  BASE + 'assets/problem-art-v405.js',\n" +
    "  BASE + 'assets/problem-art-v405.css',\n" +
    "  BASE + 'assets/lesson-art/problem-pencils.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-marbles.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-container.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-shop.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-frame.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-aquarium.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-seats.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-price.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-books.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-map.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-gift.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-travel.svg',\n" +
    "  BASE + 'assets/lesson-art/problem-paper.svg',\n" +
    '\n' +
    "  BASE + 'assets/new-bank-v407.js',\n" +
    "  BASE + 'assets/variety-v428.js',\n" +
    "  BASE + 'assets/unit-bank-v428.js',\n" +
    "  BASE + 'assets/lesson-art/natural-0.webp',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-algebra7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-areas8-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-arithmeticprogression9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-coordinates9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-decimals-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-divisibility-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-equations7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-7.svg',\n" +
    "  BASE + 'assets/lesson-art/card-fractions6-8.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions10-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-functions7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometricprogression9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-7.svg',\n" +
    "  BASE + 'assets/lesson-art/card-geometry7-8.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-inequalities9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-linearineq9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-polygons9-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-power10-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-5.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-6.svg',\n" +
    "  BASE + 'assets/lesson-art/card-proportions-7.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-0.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-1.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-2.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-3.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-4.svg',\n" +
    "  BASE + 'assets/lesson-art/card-pythagoras8-5.svg',\n" +
    "  BASE + 'asse"... 14816 more characters,
  expected: /CACHE_VERSION = 'v469'/,
  operator: 'match'
}

Node.js v22.16.0

    at genericNodeError (node:internal/errors:983:15)
    at wrappedFn (node:internal/errors:537:14)
    at checkExecSyncError (node:child_process:882:11)
    at Object.execFileSync (node:child_process:918:15)
    at Object.<anonymous> (/mnt/data/v470-work/tests/audit-v460.cjs:5:122)
    at Module._compile (node:internal/modules/cjs/loader:1730:14)
    at Object..js (node:internal/modules/cjs/loader:1895:10)
    at Module.load (node:internal/modules/cjs/loader:1465:32)
    at Function._load (node:internal/modules/cjs/loader:1282:12)
    at TracingChannel.traceSync (node:diagnostics_channel:322:14) {
  status: 1,
  signal: null,
  output: [
    null,
    '',
    'node:assert:801\n' +
      '    throw err;\n' +
      '    ^\n' +
      '\n' +
      "AssertionError [ERR_ASSERTION]: The input did not match the regular expression /CACHE_VERSION = 'v469'/. Input:\n" +
      '\n' +
      "'/* Math Tutor Service Worker */\\n' +\n" +
      `  "const CACHE_VERSION = 'v470';\\n" +\n` +
      `  "const BASE = '/math-tutor-tool/';\\n" +\n` +
      "  'const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;\\n' +\n" +
      "  'const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;\\n' +\n" +
      "  'const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;\\n' +\n" +
      "  '\\n' +\n" +
      "  'const STATIC_ASSETS = [\\n' +\n" +
      `  "  BASE + 'school/games.html',\\n" +\n` +
      `  "  BASE + 'assets/games-v458.js',\\n" +\n` +
      `  "  BASE + 'assets/games-v458.css',\\n" +\n` +
      `  "  BASE + 'school/distances.html',\\n" +\n` +
      `  "  BASE + 'assets/distance-v456.js',\\n" +\n` +
      `  "  BASE + 'school/sphere.html',\\n" +\n` +
      `  "  BASE + 'assets/sphere-v455.js',\\n" +\n` +
      `  "  BASE + 'school/plane.html',\\n" +\n` +
      `  "  BASE + 'assets/plane-v454.js',\\n" +\n` +
      `  "  BASE + 'school/generator.html',\\n" +\n` +
      `  "  BASE + 'assets/generator-v452.js',\\n" +\n` +
      `  "  BASE + 'assets/readability-v451.css',\\n" +\n` +
      `  "  BASE + 'assets/readability-v451.js',\\n" +\n` +
      `  "  BASE + 'school/parameter-inequalities.html',\\n" +\n` +
      `  "  BASE + 'assets/parameter-inequalities-v448.js',\\n" +\n` +
      `  "  BASE + 'assets/dependence-v447.js',\\n" +\n` +
      `  "  BASE + 'assets/angle-v446.js',\\n" +\n` +
      `  "  BASE + 'assets/dot-v445.js',\\n" +\n` +
      `  "  BASE + 'assets/vectors-v440.js',\\n" +\n` +
      `  "  BASE + 'assets/coordinates-v439.js',\\n" +\n` +
      `  "  BASE + 'assets/dihedral-v438.js',\\n" +\n` +
      `  "  BASE + 'assets/oblique-v437.js',\\n" +\n` +
      `  "  BASE + 'school/parameters.html',\\n" +\n` +
      `  "  BASE + 'assets/parameters-v441.js',\\n" +\n` +
      `  "  BASE + 'school/olympiad.html',\\n" +\n` +
      `  "  BASE + 'assets/olympiad-v457.js',\\n" +\n` +
      `  "  BASE + 'school/stereometry10.html',\\n" +\n` +
      `  "  BASE + 'assets/stereometry-v435.js',\\n" +\n` +
      `  "  BASE + 'assets/sections-v431.js',\\n" +\n` +
      `  "  BASE + 'assets/trig-inequalities-v435.js',\\n" +\n` +
      `  "  BASE + 'assets/nets-v426.js',\\n" +\n` +
      `  "  BASE + 'assets/revolution-v425.js',\\n" +\n` +
      `  "  BASE + 'assets/trig-equations-v424.js',\\n" +\n` +
      `  "  BASE + 'assets/trig-graphs-v423.js',\\n" +\n` +
      `  "  BASE + 'assets/solids-v419.js',\\n" +\n` +
      `  "  BASE + 'assets/solids-v419.css',\\n" +\n` +
      `  "  BASE + 'assets/trig-games-v418.js',\\n" +\n` +
      `  "  BASE + 'assets/trig-games-v418.css',\\n" +\n` +
      `  "  BASE + 'school/trigcircle10.html',\\n" +\n` +
      `  "  BASE + 'assets/trig-circle-v421.js',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/trigcircle10.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-trigcircle10-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/geometry-game-v413.js',\\n" +\n` +
      `  "  BASE + 'assets/geometry-game-v413.css',\\n" +\n` +
      `  "  BASE + 'assets/loto-v412.js',\\n" +\n` +
      `  "  BASE + 'assets/loto-v412.css',\\n" +\n` +
      `  "  BASE + 'assets/memory-v411.js',\\n" +\n` +
      `  "  BASE + 'assets/memory-v411.css',\\n" +\n` +
      `  "  BASE + 'assets/dynamic-v410.js',\\n" +\n` +
      `  "  BASE + 'assets/dynamic-v410.css',\\n" +\n` +
      `  "  BASE + 'assets/game-quest-v406.js',\\n" +\n` +
      `  "  BASE + 'assets/game-quest-v406.css',\\n" +\n` +
      `  "  BASE + 'assets/problem-art-v405.js',\\n" +\n` +
      `  "  BASE + 'assets/problem-art-v405.css',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-pencils.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-marbles.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-container.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-shop.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-frame.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-aquarium.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-seats.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-price.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-books.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-map.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-gift.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-travel.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/problem-paper.svg',\\n" +\n` +
      "  '\\n' +\n" +
      `  "  BASE + 'assets/new-bank-v407.js',\\n" +\n` +
      `  "  BASE + 'assets/variety-v428.js',\\n" +\n` +
      `  "  BASE + 'assets/unit-bank-v428.js',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/natural-0.webp',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-algebra7-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-algebra7-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-algebra7-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-algebra7-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-algebra7-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-algebra7-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-areas8-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-areas8-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-areas8-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-areas8-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-areas8-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-areas8-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-areas8-6.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates9-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates9-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates9-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates9-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates9-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-coordinates9-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-decimals-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-decimals-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-decimals-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-decimals-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-decimals-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-decimals-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-divisibility-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-divisibility-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-divisibility-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-divisibility-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-divisibility-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-equations7-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-equations7-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-equations7-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-equations7-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-equations7-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-equations7-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-6.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-7.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-fractions6-8.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions10-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions10-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions10-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions10-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions10-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions10-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions7-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions7-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions7-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions7-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions7-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-functions7-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometricprogression9-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometricprogression9-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometricprogression9-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometricprogression9-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometricprogression9-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometricprogression9-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-5.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-6.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-7.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-geometry7-8.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-inequalities9-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-inequalities9-1.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-inequalities9-2.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-inequalities9-3.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-inequalities9-4.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/card-linearineq9-0.svg',\\n" +\n` +
      `  "  BASE + 'assets/lesson-art/c`... 14746 more characters
  ],
  pid: 9735,
  stdout: '',
  stderr: 'node:assert:801\n' +
    '    throw err;\n' +
    '    ^\n' +
    '\n' +
    "AssertionError [ERR_ASSERTION]: The input did not match the regular expression /CACHE_VERSION = 'v469'/. Input:\n" +
    '\n' +
    "'/* Math Tutor Service Worker */\\n' +\n" +
    `  "const CACHE_VERSION = 'v470';\\n" +\n` +
    `  "const BASE = '/math-tutor-tool/';\\n" +\n` +
    "  'const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;\\n' +\n" +
    "  'const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;\\n' +\n" +
    "  'const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;\\n' +\n" +
    "  '\\n' +\n" +
    "  'const STATIC_ASSETS = [\\n' +\n" +
    `  "  BASE + 'school/games.html',\\n" +\n` +
    `  "  BASE + 'assets/games-v458.js',\\n" +\n` +
    `  "  BASE + 'assets/games-v458.css',\\n" +\n` +
    `  "  BASE + 'school/distances.html',\\n" +\n` +
    `  "  BASE + 'assets/distance-v456.js',\\n" +\n` +
    `  "  BASE + 'school/sphere.html',\\n" +\n` +
    `  "  BASE + 'assets/sphere-v455.js',\\n" +\n` +
    `  "  BASE + 'school/plane.html',\\n" +\n` +
    `  "  BASE + 'assets/plane-v454.js',\\n" +\n` +
    `  "  BASE + 'school/generator.html',\\n" +\n` +
    `  "  BASE + 'assets/generator-v452.js',\\n" +\n` +
    `  "  BASE + 'assets/readability-v451.css',\\n" +\n` +
    `  "  BASE + 'assets/readability-v451.js',\\n" +\n` +
    `  "  BASE + 'school/parameter-inequalities.html',\\n" +\n` +
    `  "  BASE + 'assets/parameter-inequalities-v448.js',\\n" +\n` +
    `  "  BASE + 'assets/dependence-v447.js',\\n" +\n` +
    `  "  BASE + 'assets/angle-v446.js',\\n" +\n` +
    `  "  BASE + 'assets/dot-v445.js',\\n" +\n` +
    `  "  BASE + 'assets/vectors-v440.js',\\n" +\n` +
    `  "  BASE + 'assets/coordinates-v439.js',\\n" +\n` +
    `  "  BASE + 'assets/dihedral-v438.js',\\n" +\n` +
    `  "  BASE + 'assets/oblique-v437.js',\\n" +\n` +
    `  "  BASE + 'school/parameters.html',\\n" +\n` +
    `  "  BASE + 'assets/parameters-v441.js',\\n" +\n` +
    `  "  BASE + 'school/olympiad.html',\\n" +\n` +
    `  "  BASE + 'assets/olympiad-v457.js',\\n" +\n` +
    `  "  BASE + 'school/stereometry10.html',\\n" +\n` +
    `  "  BASE + 'assets/stereometry-v435.js',\\n" +\n` +
    `  "  BASE + 'assets/sections-v431.js',\\n" +\n` +
    `  "  BASE + 'assets/trig-inequalities-v435.js',\\n" +\n` +
    `  "  BASE + 'assets/nets-v426.js',\\n" +\n` +
    `  "  BASE + 'assets/revolution-v425.js',\\n" +\n` +
    `  "  BASE + 'assets/trig-equations-v424.js',\\n" +\n` +
    `  "  BASE + 'assets/trig-graphs-v423.js',\\n" +\n` +
    `  "  BASE + 'assets/solids-v419.js',\\n" +\n` +
    `  "  BASE + 'assets/solids-v419.css',\\n" +\n` +
    `  "  BASE + 'assets/trig-games-v418.js',\\n" +\n` +
    `  "  BASE + 'assets/trig-games-v418.css',\\n" +\n` +
    `  "  BASE + 'school/trigcircle10.html',\\n" +\n` +
    `  "  BASE + 'assets/trig-circle-v421.js',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/trigcircle10.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-trigcircle10-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/geometry-game-v413.js',\\n" +\n` +
    `  "  BASE + 'assets/geometry-game-v413.css',\\n" +\n` +
    `  "  BASE + 'assets/loto-v412.js',\\n" +\n` +
    `  "  BASE + 'assets/loto-v412.css',\\n" +\n` +
    `  "  BASE + 'assets/memory-v411.js',\\n" +\n` +
    `  "  BASE + 'assets/memory-v411.css',\\n" +\n` +
    `  "  BASE + 'assets/dynamic-v410.js',\\n" +\n` +
    `  "  BASE + 'assets/dynamic-v410.css',\\n" +\n` +
    `  "  BASE + 'assets/game-quest-v406.js',\\n" +\n` +
    `  "  BASE + 'assets/game-quest-v406.css',\\n" +\n` +
    `  "  BASE + 'assets/problem-art-v405.js',\\n" +\n` +
    `  "  BASE + 'assets/problem-art-v405.css',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-pencils.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-marbles.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-container.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-shop.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-frame.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-aquarium.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-seats.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-price.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-books.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-map.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-gift.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-travel.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/problem-paper.svg',\\n" +\n` +
    "  '\\n' +\n" +
    `  "  BASE + 'assets/new-bank-v407.js',\\n" +\n` +
    `  "  BASE + 'assets/variety-v428.js',\\n" +\n` +
    `  "  BASE + 'assets/unit-bank-v428.js',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/natural-0.webp',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-algebra7-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-algebra7-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-algebra7-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-algebra7-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-algebra7-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-algebra7-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-areas8-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-areas8-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-areas8-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-areas8-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-areas8-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-areas8-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-areas8-6.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-arithmeticprogression9-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates9-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates9-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates9-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates9-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates9-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-coordinates9-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-decimals-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-decimals-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-decimals-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-decimals-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-decimals-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-decimals-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-divisibility-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-divisibility-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-divisibility-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-divisibility-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-divisibility-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-equations7-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-equations7-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-equations7-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-equations7-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-equations7-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-equations7-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-6.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-7.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-fractions6-8.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions10-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions10-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions10-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions10-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions10-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions10-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions7-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions7-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions7-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions7-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions7-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-functions7-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometricprogression9-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometricprogression9-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometricprogression9-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometricprogression9-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometricprogression9-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometricprogression9-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-5.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-6.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-7.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-geometry7-8.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-inequalities9-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-inequalities9-1.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-inequalities9-2.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-inequalities9-3.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-inequalities9-4.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/card-linearineq9-0.svg',\\n" +\n` +
    `  "  BASE + 'assets/lesson-art/c`... 14746 more characters
}

Node.js v22.16.0

```
