/* Math Tutor Service Worker */
const CACHE_VERSION = 'v496';
const BASE = '/math-tutor-tool/';
const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;
const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;
const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;

const STATIC_ASSETS = [
  BASE + 'assets/navigation-v496.css',
  BASE + 'nmt-2026.html',
  BASE + 'nmt-viewer.html',
  BASE + 'school/games.html',
  BASE + 'assets/games-v458.js',
  BASE + 'assets/games-v458.css',
  BASE + 'school/distances.html',
  BASE + 'assets/distance-v456.js',
  BASE + 'school/sphere.html',
  BASE + 'assets/sphere-v455.js',
  BASE + 'school/plane.html',
  BASE + 'assets/plane-v454.js',
  BASE + 'school/generator.html',
  BASE + 'assets/generator-v452.js',
  BASE + 'assets/readability-v451.css',
  BASE + 'assets/readability-v451.js',
  BASE + 'school/parameter-inequalities.html',
  BASE + 'assets/parameter-inequalities-v448.js',
  BASE + 'assets/dependence-v447.js',
  BASE + 'assets/angle-v446.js',
  BASE + 'assets/dot-v445.js',
  BASE + 'assets/vectors-v440.js',
  BASE + 'assets/coordinates-v439.js',
  BASE + 'assets/dihedral-v438.js',
  BASE + 'assets/oblique-v437.js',
  BASE + 'school/parameters.html',
  BASE + 'assets/parameters-v441.js',
  BASE + 'school/olympiad.html',
  BASE + 'assets/olympiad-v457.js',
  BASE + 'school/stereometry10.html',
  BASE + 'assets/stereometry-v435.js',
  BASE + 'assets/sections-v431.js',
  BASE + 'assets/trig-inequalities-v435.js',
  BASE + 'assets/nets-v426.js',
  BASE + 'assets/revolution-v425.js',
  BASE + 'assets/trig-equations-v424.js',
  BASE + 'assets/trig-graphs-v423.js',
  BASE + 'assets/solids-v419.js',
  BASE + 'assets/solids-v419.css',
  BASE + 'assets/trig-games-v418.js',
  BASE + 'assets/trig-games-v418.css',
  BASE + 'school/trigcircle10.html',
  BASE + 'assets/trig-circle-v421.js',
  BASE + 'assets/lesson-art/trigcircle10.svg',
  BASE + 'assets/lesson-art/card-trigcircle10-0.svg',
  BASE + 'assets/geometry-game-v413.js',
  BASE + 'assets/geometry-game-v413.css',
  BASE + 'assets/loto-v412.js',
  BASE + 'assets/loto-v412.css',
  BASE + 'assets/memory-v411.js',
  BASE + 'assets/memory-v411.css',
  BASE + 'assets/dynamic-v410.js',
  BASE + 'assets/dynamic-v410.css',
  BASE + 'assets/game-quest-v406.js',
  BASE + 'assets/game-quest-v406.css',
  BASE + 'assets/problem-art-v405.js',
  BASE + 'assets/problem-art-v405.css',
  BASE + 'assets/lesson-art/problem-pencils.svg',
  BASE + 'assets/lesson-art/problem-marbles.svg',
  BASE + 'assets/lesson-art/problem-container.svg',
  BASE + 'assets/lesson-art/problem-shop.svg',
  BASE + 'assets/lesson-art/problem-frame.svg',
  BASE + 'assets/lesson-art/problem-aquarium.svg',
  BASE + 'assets/lesson-art/problem-seats.svg',
  BASE + 'assets/lesson-art/problem-price.svg',
  BASE + 'assets/lesson-art/problem-books.svg',
  BASE + 'assets/lesson-art/problem-map.svg',
  BASE + 'assets/lesson-art/problem-gift.svg',
  BASE + 'assets/lesson-art/problem-travel.svg',
  BASE + 'assets/lesson-art/problem-paper.svg',

  BASE + 'assets/new-bank-v407.js',
  BASE + 'assets/variety-v428.js',
  BASE + 'assets/unit-bank-v428.js',
  BASE + 'assets/lesson-art/natural-0.webp',
  BASE + 'assets/lesson-art/card-algebra7-0.svg',
  BASE + 'assets/lesson-art/card-algebra7-1.svg',
  BASE + 'assets/lesson-art/card-algebra7-2.svg',
  BASE + 'assets/lesson-art/card-algebra7-3.svg',
  BASE + 'assets/lesson-art/card-algebra7-4.svg',
  BASE + 'assets/lesson-art/card-algebra7-5.svg',
  BASE + 'assets/lesson-art/card-areas8-0.svg',
  BASE + 'assets/lesson-art/card-areas8-1.svg',
  BASE + 'assets/lesson-art/card-areas8-2.svg',
  BASE + 'assets/lesson-art/card-areas8-3.svg',
  BASE + 'assets/lesson-art/card-areas8-4.svg',
  BASE + 'assets/lesson-art/card-areas8-5.svg',
  BASE + 'assets/lesson-art/card-areas8-6.svg',
  BASE + 'assets/lesson-art/card-arithmeticprogression9-0.svg',
  BASE + 'assets/lesson-art/card-arithmeticprogression9-1.svg',
  BASE + 'assets/lesson-art/card-arithmeticprogression9-2.svg',
  BASE + 'assets/lesson-art/card-arithmeticprogression9-3.svg',
  BASE + 'assets/lesson-art/card-arithmeticprogression9-4.svg',
  BASE + 'assets/lesson-art/card-arithmeticprogression9-5.svg',
  BASE + 'assets/lesson-art/card-coordinates-0.svg',
  BASE + 'assets/lesson-art/card-coordinates-1.svg',
  BASE + 'assets/lesson-art/card-coordinates-2.svg',
  BASE + 'assets/lesson-art/card-coordinates-3.svg',
  BASE + 'assets/lesson-art/card-coordinates-4.svg',
  BASE + 'assets/lesson-art/card-coordinates9-0.svg',
  BASE + 'assets/lesson-art/card-coordinates9-1.svg',
  BASE + 'assets/lesson-art/card-coordinates9-2.svg',
  BASE + 'assets/lesson-art/card-coordinates9-3.svg',
  BASE + 'assets/lesson-art/card-coordinates9-4.svg',
  BASE + 'assets/lesson-art/card-coordinates9-5.svg',
  BASE + 'assets/lesson-art/card-decimals-0.svg',
  BASE + 'assets/lesson-art/card-decimals-1.svg',
  BASE + 'assets/lesson-art/card-decimals-2.svg',
  BASE + 'assets/lesson-art/card-decimals-3.svg',
  BASE + 'assets/lesson-art/card-decimals-4.svg',
  BASE + 'assets/lesson-art/card-decimals-5.svg',
  BASE + 'assets/lesson-art/card-divisibility-0.svg',
  BASE + 'assets/lesson-art/card-divisibility-1.svg',
  BASE + 'assets/lesson-art/card-divisibility-2.svg',
  BASE + 'assets/lesson-art/card-divisibility-3.svg',
  BASE + 'assets/lesson-art/card-divisibility-4.svg',
  BASE + 'assets/lesson-art/card-equations7-0.svg',
  BASE + 'assets/lesson-art/card-equations7-1.svg',
  BASE + 'assets/lesson-art/card-equations7-2.svg',
  BASE + 'assets/lesson-art/card-equations7-3.svg',
  BASE + 'assets/lesson-art/card-equations7-4.svg',
  BASE + 'assets/lesson-art/card-equations7-5.svg',
  BASE + 'assets/lesson-art/card-fractions-0.svg',
  BASE + 'assets/lesson-art/card-fractions-1.svg',
  BASE + 'assets/lesson-art/card-fractions-2.svg',
  BASE + 'assets/lesson-art/card-fractions-3.svg',
  BASE + 'assets/lesson-art/card-fractions-4.svg',
  BASE + 'assets/lesson-art/card-fractions-5.svg',
  BASE + 'assets/lesson-art/card-fractions6-0.svg',
  BASE + 'assets/lesson-art/card-fractions6-1.svg',
  BASE + 'assets/lesson-art/card-fractions6-2.svg',
  BASE + 'assets/lesson-art/card-fractions6-3.svg',
  BASE + 'assets/lesson-art/card-fractions6-4.svg',
  BASE + 'assets/lesson-art/card-fractions6-5.svg',
  BASE + 'assets/lesson-art/card-fractions6-6.svg',
  BASE + 'assets/lesson-art/card-fractions6-7.svg',
  BASE + 'assets/lesson-art/card-fractions6-8.svg',
  BASE + 'assets/lesson-art/card-functions10-0.svg',
  BASE + 'assets/lesson-art/card-functions10-1.svg',
  BASE + 'assets/lesson-art/card-functions10-2.svg',
  BASE + 'assets/lesson-art/card-functions10-3.svg',
  BASE + 'assets/lesson-art/card-functions10-4.svg',
  BASE + 'assets/lesson-art/card-functions10-5.svg',
  BASE + 'assets/lesson-art/card-functions7-0.svg',
  BASE + 'assets/lesson-art/card-functions7-1.svg',
  BASE + 'assets/lesson-art/card-functions7-2.svg',
  BASE + 'assets/lesson-art/card-functions7-3.svg',
  BASE + 'assets/lesson-art/card-functions7-4.svg',
  BASE + 'assets/lesson-art/card-functions7-5.svg',
  BASE + 'assets/lesson-art/card-geometricprogression9-0.svg',
  BASE + 'assets/lesson-art/card-geometricprogression9-1.svg',
  BASE + 'assets/lesson-art/card-geometricprogression9-2.svg',
  BASE + 'assets/lesson-art/card-geometricprogression9-3.svg',
  BASE + 'assets/lesson-art/card-geometricprogression9-4.svg',
  BASE + 'assets/lesson-art/card-geometricprogression9-5.svg',
  BASE + 'assets/lesson-art/card-geometry-0.svg',
  BASE + 'assets/lesson-art/card-geometry-1.svg',
  BASE + 'assets/lesson-art/card-geometry-2.svg',
  BASE + 'assets/lesson-art/card-geometry-3.svg',
  BASE + 'assets/lesson-art/card-geometry-4.svg',
  BASE + 'assets/lesson-art/card-geometry7-0.svg',
  BASE + 'assets/lesson-art/card-geometry7-1.svg',
  BASE + 'assets/lesson-art/card-geometry7-2.svg',
  BASE + 'assets/lesson-art/card-geometry7-3.svg',
  BASE + 'assets/lesson-art/card-geometry7-4.svg',
  BASE + 'assets/lesson-art/card-geometry7-5.svg',
  BASE + 'assets/lesson-art/card-geometry7-6.svg',
  BASE + 'assets/lesson-art/card-geometry7-7.svg',
  BASE + 'assets/lesson-art/card-geometry7-8.svg',
  BASE + 'assets/lesson-art/card-inequalities9-0.svg',
  BASE + 'assets/lesson-art/card-inequalities9-1.svg',
  BASE + 'assets/lesson-art/card-inequalities9-2.svg',
  BASE + 'assets/lesson-art/card-inequalities9-3.svg',
  BASE + 'assets/lesson-art/card-inequalities9-4.svg',
  BASE + 'assets/lesson-art/card-linearineq9-0.svg',
  BASE + 'assets/lesson-art/card-linearineq9-1.svg',
  BASE + 'assets/lesson-art/card-linearineq9-2.svg',
  BASE + 'assets/lesson-art/card-linearineq9-3.svg',
  BASE + 'assets/lesson-art/card-linearineq9-4.svg',
  BASE + 'assets/lesson-art/card-linearineq9-5.svg',
  BASE + 'assets/lesson-art/card-polygons9-0.svg',
  BASE + 'assets/lesson-art/card-polygons9-1.svg',
  BASE + 'assets/lesson-art/card-polygons9-2.svg',
  BASE + 'assets/lesson-art/card-polygons9-3.svg',
  BASE + 'assets/lesson-art/card-polygons9-4.svg',
  BASE + 'assets/lesson-art/card-polygons9-5.svg',
  BASE + 'assets/lesson-art/card-power10-0.svg',
  BASE + 'assets/lesson-art/card-power10-1.svg',
  BASE + 'assets/lesson-art/card-power10-2.svg',
  BASE + 'assets/lesson-art/card-power10-3.svg',
  BASE + 'assets/lesson-art/card-power10-4.svg',
  BASE + 'assets/lesson-art/card-power10-5.svg',
  BASE + 'assets/lesson-art/card-proportions-0.svg',
  BASE + 'assets/lesson-art/card-proportions-1.svg',
  BASE + 'assets/lesson-art/card-proportions-2.svg',
  BASE + 'assets/lesson-art/card-proportions-3.svg',
  BASE + 'assets/lesson-art/card-proportions-4.svg',
  BASE + 'assets/lesson-art/card-proportions-5.svg',
  BASE + 'assets/lesson-art/card-proportions-6.svg',
  BASE + 'assets/lesson-art/card-proportions-7.svg',
  BASE + 'assets/lesson-art/card-pythagoras8-0.svg',
  BASE + 'assets/lesson-art/card-pythagoras8-1.svg',
  BASE + 'assets/lesson-art/card-pythagoras8-2.svg',
  BASE + 'assets/lesson-art/card-pythagoras8-3.svg',
  BASE + 'assets/lesson-art/card-pythagoras8-4.svg',
  BASE + 'assets/lesson-art/card-pythagoras8-5.svg',
  BASE + 'assets/lesson-art/card-quadratic8-0.svg',
  BASE + 'assets/lesson-art/card-quadratic8-1.svg',
  BASE + 'assets/lesson-art/card-quadratic8-2.svg',
  BASE + 'assets/lesson-art/card-quadratic8-3.svg',
  BASE + 'assets/lesson-art/card-quadratic8-4.svg',
  BASE + 'assets/lesson-art/card-quadratic8-5.svg',
  BASE + 'assets/lesson-art/card-quadraticfn9-0.svg',
  BASE + 'assets/lesson-art/card-quadraticfn9-1.svg',
  BASE + 'assets/lesson-art/card-quadraticfn9-2.svg',
  BASE + 'assets/lesson-art/card-quadraticfn9-3.svg',
  BASE + 'assets/lesson-art/card-quadraticfn9-4.svg',
  BASE + 'assets/lesson-art/card-quadraticfn9-5.svg',
  BASE + 'assets/lesson-art/card-quadraticineq9-0.svg',
  BASE + 'assets/lesson-art/card-quadraticineq9-1.svg',
  BASE + 'assets/lesson-art/card-quadraticineq9-2.svg',
  BASE + 'assets/lesson-art/card-quadraticineq9-3.svg',
  BASE + 'assets/lesson-art/card-quadraticineq9-4.svg',
  BASE + 'assets/lesson-art/card-quadraticineq9-5.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-0.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-1.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-2.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-3.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-4.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-5.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-6.svg',
  BASE + 'assets/lesson-art/card-quadrilaterals8-7.svg',
  BASE + 'assets/lesson-art/card-rational-0.svg',
  BASE + 'assets/lesson-art/card-rational-1.svg',
  BASE + 'assets/lesson-art/card-rational-2.svg',
  BASE + 'assets/lesson-art/card-rational-3.svg',
  BASE + 'assets/lesson-art/card-rational-4.svg',
  BASE + 'assets/lesson-art/card-rational-5.svg',
  BASE + 'assets/lesson-art/card-rational-6.svg',
  BASE + 'assets/lesson-art/card-rational-7.svg',
  BASE + 'assets/lesson-art/card-rational-8.svg',
  BASE + 'assets/lesson-art/card-rational8-0.svg',
  BASE + 'assets/lesson-art/card-rational8-1.svg',
  BASE + 'assets/lesson-art/card-rational8-2.svg',
  BASE + 'assets/lesson-art/card-rational8-3.svg',
  BASE + 'assets/lesson-art/card-rational8-4.svg',
  BASE + 'assets/lesson-art/card-rational8-5.svg',
  BASE + 'assets/lesson-art/card-rationalpower10-0.svg',
  BASE + 'assets/lesson-art/card-rationalpower10-1.svg',
  BASE + 'assets/lesson-art/card-rationalpower10-2.svg',
  BASE + 'assets/lesson-art/card-rationalpower10-3.svg',
  BASE + 'assets/lesson-art/card-rationalpower10-4.svg',
  BASE + 'assets/lesson-art/card-rationalpower10-5.svg',
  BASE + 'assets/lesson-art/card-roots10-0.svg',
  BASE + 'assets/lesson-art/card-roots10-1.svg',
  BASE + 'assets/lesson-art/card-roots10-2.svg',
  BASE + 'assets/lesson-art/card-roots10-3.svg',
  BASE + 'assets/lesson-art/card-roots10-4.svg',
  BASE + 'assets/lesson-art/card-roots10-5.svg',
  BASE + 'assets/lesson-art/card-roots8-0.svg',
  BASE + 'assets/lesson-art/card-roots8-1.svg',
  BASE + 'assets/lesson-art/card-roots8-2.svg',
  BASE + 'assets/lesson-art/card-roots8-3.svg',
  BASE + 'assets/lesson-art/card-roots8-4.svg',
  BASE + 'assets/lesson-art/card-roots8-5.svg',
  BASE + 'assets/lesson-art/card-similarity8-0.svg',
  BASE + 'assets/lesson-art/card-similarity8-1.svg',
  BASE + 'assets/lesson-art/card-similarity8-2.svg',
  BASE + 'assets/lesson-art/card-similarity8-3.svg',
  BASE + 'assets/lesson-art/card-similarity8-4.svg',
  BASE + 'assets/lesson-art/card-similarity8-5.svg',
  BASE + 'assets/lesson-art/card-similarity8-6.svg',
  BASE + 'assets/lesson-art/card-statistics9-0.svg',
  BASE + 'assets/lesson-art/card-statistics9-1.svg',
  BASE + 'assets/lesson-art/card-statistics9-2.svg',
  BASE + 'assets/lesson-art/card-statistics9-3.svg',
  BASE + 'assets/lesson-art/card-statistics9-4.svg',
  BASE + 'assets/lesson-art/card-statistics9-5.svg',
  BASE + 'assets/lesson-art/card-systems9-0.svg',
  BASE + 'assets/lesson-art/card-systems9-1.svg',
  BASE + 'assets/lesson-art/card-systems9-2.svg',
  BASE + 'assets/lesson-art/card-systems9-3.svg',
  BASE + 'assets/lesson-art/card-systems9-4.svg',
  BASE + 'assets/lesson-art/card-systems9-5.svg',
  BASE + 'assets/lesson-art/card-triangles9-0.svg',
  BASE + 'assets/lesson-art/card-triangles9-1.svg',
  BASE + 'assets/lesson-art/card-triangles9-2.svg',
  BASE + 'assets/lesson-art/card-triangles9-3.svg',
  BASE + 'assets/lesson-art/card-triangles9-4.svg',
  BASE + 'assets/lesson-art/card-triangles9-5.svg',
  BASE + 'assets/lesson-art/card-trig8-0.svg',
  BASE + 'assets/lesson-art/card-trig8-1.svg',
  BASE + 'assets/lesson-art/card-trig8-2.svg',
  BASE + 'assets/lesson-art/card-trig8-3.svg',
  BASE + 'assets/lesson-art/card-trig8-4.svg',
  BASE + 'assets/lesson-art/card-trig8-5.svg',
  BASE + 'assets/lesson-art/card-trig8-6.svg',
  BASE + 'assets/lesson-art/card-vectors9-0.svg',
  BASE + 'assets/lesson-art/card-vectors9-1.svg',
  BASE + 'assets/lesson-art/card-vectors9-2.svg',
  BASE + 'assets/lesson-art/card-vectors9-3.svg',
  BASE + 'assets/lesson-art/card-vectors9-4.svg',
  BASE + 'assets/lesson-art/card-vectors9-5.svg',
  BASE + 'assets/lesson-art/card-vectors9-6.svg',
  BASE + 'assets/lesson-art/card-vieta8-0.svg',
  BASE + 'assets/lesson-art/card-vieta8-1.svg',
  BASE + 'assets/lesson-art/card-vieta8-2.svg',
  BASE + 'assets/lesson-art/card-vieta8-3.svg',
  BASE + 'assets/lesson-art/card-vieta8-4.svg',
  BASE + 'assets/lesson-art/card-vieta8-5.svg',
  BASE + 'assets/lesson-art/natural-1.webp',
  BASE + 'assets/lesson-art/natural-2.webp',
  BASE + 'assets/lesson-art/natural-3.webp',
  BASE + 'assets/lesson-art/natural-4.webp',
  BASE + 'assets/lesson-art/natural-5.webp',
  BASE + 'assets/lesson-art/natural-6.webp',
  BASE + 'assets/lesson-art/fractions-0.webp',
  BASE + 'assets/lesson-art/fractions-1.webp',
  BASE + 'assets/lesson-art/fractions-2.webp',
  BASE + 'assets/lesson-art/fractions-3.webp',

  BASE + 'assets/lesson-art/solid-cube.svg',
  BASE + 'assets/lesson-art/solid-cylinder.svg',
  BASE + 'assets/lesson-art/solid-sphere.svg',
  BASE + 'assets/lesson-art/solid-cone.svg',
  BASE + 'assets/lesson-art/solid-pyramid.svg',
  BASE + 'assets/lesson-art/solid-prism.svg',

  BASE + 'assets/school-design-v401.css',
  BASE + 'assets/school-design-v459.js',
  BASE + 'assets/math-format-v401.js',
  BASE + 'assets/lesson-art/algebra7.svg',
  BASE + 'assets/lesson-art/areas8.svg',
  BASE + 'assets/lesson-art/arithmeticprogression9.svg',
  BASE + 'assets/lesson-art/coordinates.svg',
  BASE + 'assets/lesson-art/coordinates9.svg',
  BASE + 'assets/lesson-art/decimals.svg',
  BASE + 'assets/lesson-art/divisibility.svg',
  BASE + 'assets/lesson-art/equations7.svg',
  BASE + 'assets/lesson-art/fractions.svg',
  BASE + 'assets/lesson-art/fractions6.svg',
  BASE + 'assets/lesson-art/functions10.svg',
  BASE + 'assets/lesson-art/functions7.svg',
  BASE + 'assets/lesson-art/game.svg',
  BASE + 'assets/lesson-art/geometricprogression9.svg',
  BASE + 'assets/lesson-art/geometry.svg',
  BASE + 'assets/lesson-art/geometry7.svg',
  BASE + 'assets/lesson-art/homework.svg',
  BASE + 'assets/lesson-art/inequalities9.svg',
  BASE + 'assets/lesson-art/linearineq9.svg',
  BASE + 'assets/lesson-art/natural.svg',
  BASE + 'assets/lesson-art/polygons9.svg',
  BASE + 'assets/lesson-art/power10.svg',
  BASE + 'assets/lesson-art/practice.svg',
  BASE + 'assets/lesson-art/proportions.svg',
  BASE + 'assets/lesson-art/pythagoras8.svg',
  BASE + 'assets/lesson-art/quadratic8.svg',
  BASE + 'assets/lesson-art/quadraticfn9.svg',
  BASE + 'assets/lesson-art/quadraticineq9.svg',
  BASE + 'assets/lesson-art/quadrilaterals8.svg',
  BASE + 'assets/lesson-art/quiz.svg',
  BASE + 'assets/lesson-art/rational.svg',
  BASE + 'assets/lesson-art/rational8.svg',
  BASE + 'assets/lesson-art/rationalpower10.svg',
  BASE + 'assets/lesson-art/reflection.svg',
  BASE + 'assets/lesson-art/roots10.svg',
  BASE + 'assets/lesson-art/roots8.svg',
  BASE + 'assets/lesson-art/similarity8.svg',
  BASE + 'assets/lesson-art/statistics9.svg',
  BASE + 'assets/lesson-art/systems9.svg',
  BASE + 'assets/lesson-art/theory.svg',
  BASE + 'assets/lesson-art/triangles9.svg',
  BASE + 'assets/lesson-art/trig8.svg',
  BASE + 'assets/lesson-art/vectors9.svg',
  BASE + 'assets/lesson-art/vieta8.svg',

  BASE + 'assets/expert-v401.js',
  BASE,
  BASE + 'offline.html',
  BASE + 'school/natural.html',
  BASE + 'school/fractions.html',
  BASE + 'school/decimals.html',
  BASE + 'school/geometry.html',
  BASE + 'school/divisibility.html',
  BASE + 'school/fractions6.html',
  BASE + 'school/proportions.html',
  BASE + 'school/rational.html',
  BASE + 'school/coordinates.html',
  BASE + 'school/algebra7.html',
  BASE + 'school/equations7.html',
  BASE + 'school/functions7.html',
  BASE + 'school/geometry7.html',
  BASE + 'school/rational8.html',
  BASE + 'school/roots8.html',
  BASE + 'school/quadratic8.html',
  BASE + 'school/vieta8.html',
  BASE + 'school/quadrilaterals8.html',
  BASE + 'school/similarity8.html',
  BASE + 'school/pythagoras8.html',
  BASE + 'school/trig8.html',
  BASE + 'school/areas8.html',
  BASE + 'school/inequalities9.html',
  BASE + 'school/linearineq9.html',
  BASE + 'school/quadraticfn9.html',
  BASE + 'school/quadraticineq9.html',
  BASE + 'school/systems9.html',
  BASE + 'school/arithmeticprogression9.html',
  BASE + 'school/geometricprogression9.html',
  BASE + 'school/coordinates9.html',
  BASE + 'school/vectors9.html',
  BASE + 'school/triangles9.html',
  BASE + 'school/polygons9.html',
  BASE + 'school/statistics9.html',
  BASE + 'school/functions10.html',
  BASE + 'school/power10.html',
  BASE + 'school/roots10.html',
  BASE + 'school/rationalpower10.html',
  BASE + 'teacher/homework.html',
  BASE + 'teacher/expert-homework.html',
  BASE + 'teacher/board.html',
  BASE + 'teacher/index.html',
  BASE + 'manifest.json',
  BASE + 'assets/index-v325-layout.js',
  BASE + 'assets/index-v324-layout.css',
  BASE + 'assets/lesson-v325.js',
  BASE + 'assets/lesson-v325.css',
  BASE + 'assets/portal-v401.css',
  BASE + 'assets/portal-v417.js',
  BASE + 'assets/portal-v328-hero.webp',
  BASE + 'assets/portal-v328-school.webp',
  BASE + 'assets/portal-v328-nmt.webp',
  BASE + 'assets/portal-v328-games.webp',
  BASE + 'assets/portal-v328-teacher.webp',

];

/* ──────────────────────────────────────────── install */
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(STATIC_CACHE).then((cache) =>
      cache.addAll(STATIC_ASSETS.map(path => new Request(path, { cache: "reload" })))
    ).then(() => self.skipWaiting())
  );
});

/* ──────────────────────────────────────────── activate */
self.addEventListener('activate', (event) => {
  const VALID = [STATIC_CACHE, PAGES_CACHE, ASSETS_CACHE];
  event.waitUntil(
    caches.keys()
      .then((keys) =>
        Promise.all(keys.filter((k) => /^mt-(static|pages|assets)-/.test(k) && !VALID.includes(k)).map((k) => caches.delete(k)))
      )
      .then(() => self.clients.claim())
  );
});

/* ──────────────────────────────────────────── helpers */
function isApiRequest(url) {
  return url.pathname.startsWith('/api/') ||
         url.pathname.startsWith('/auth/') ||
         url.pathname.startsWith(BASE + 'api/') ||
         url.pathname.startsWith(BASE + 'auth/') ||
         !url.pathname.startsWith(BASE) ||
         url.origin !== self.location.origin;
}

function isStaticAsset(url) {
  return /\.(js|css|woff2?|ttf|otf|eot|svg|png|jpg|jpeg|gif|ico|webp)(\?.*)?$/.test(url.pathname);
}

function isNavigationRequest(request) {
  return request.mode === 'navigate';
}

/* ──────────────────────────────────────────── fetch */
self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);

  // Never cache API / auth / cross-origin requests
  if (isApiRequest(url)) return;

  // Static assets → Cache First
  if (isStaticAsset(url)) {
    event.respondWith(
      caches.open(ASSETS_CACHE).then(async (cache) => {
        const cached = await cache.match(event.request) || await (await caches.open(STATIC_CACHE)).match(event.request);
        if (cached) return cached;
        const response = await fetch(event.request);
        if (response.ok) {
          try { await cache.put(event.request, response.clone()); } catch (_) { /* cache failure must not block network */ }
        }
        return response;
      })
    );
    return;
  }

  // Navigation → Network First, cache success, fallback to offline
  if (isNavigationRequest(event.request)) {
    event.respondWith(
      fetch(event.request, { cache: "no-cache" })
        .then(async (response) => {
          if (response.ok) {
            try {
              const copy = response.clone();
              const cache = await caches.open(PAGES_CACHE);
              await cache.put(event.request, copy);
            } catch (_) { /* cache failure must not block network */ }
          }
          return response;
        })
        .catch(async () => {
          const pages = await caches.open(PAGES_CACHE);
          const shell = await caches.open(STATIC_CACHE);
          const path = new URL(event.request.url).pathname;
          // Static lesson HTML uses query parameters on the client; reuse its exact path offline.
          const lesson = (path.startsWith(BASE + 'school/') || path.startsWith(BASE + 'teacher/')) && path.endsWith('.html');
          const cached = await pages.match(event.request) || await shell.match(event.request) || (lesson ? (await shell.match(event.request, { ignoreSearch: true }) || await pages.match(event.request, { ignoreSearch: true })) : null);
          // Standalone HTML lessons must not silently become the SPA home page.
          const route = path.slice(BASE.length).replace(/\/$/, '');
          const isPublicRoute = ['', 'index.html', 'algebra', 'geometry', 'past-nmt'].includes(route) || /^topics\/\d+$/.test(route);
          const index = isPublicRoute ? (await shell.match(BASE) || await shell.match(BASE + 'index.html')) : null;
          return cached || index || (await shell.match(BASE + 'offline.html')) || Response.error();
        })
    );
    return;
  }

  // Everything else → Network First, fallback to cache
  event.respondWith(
    fetch(event.request)
      .then(async (response) => {
        if (response.ok) {
          try {
            const copy = response.clone();
            const cache = await caches.open(PAGES_CACHE);
            await cache.put(event.request, copy);
          } catch (_) { /* cache failure must not block network */ }
        }
        return response;
      })
      .catch(async () => (await (await caches.open(PAGES_CACHE)).match(event.request)) || (await (await caches.open(STATIC_CACHE)).match(event.request)) || Response.error())
  );
});

/* ──────────────────────────────────────────── messages */
self.addEventListener('message', (event) => {
  if (event.data?.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});
