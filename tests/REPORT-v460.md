# V460 — підсумковий аудит
Дата: 24.12.2026. Джерело: V459-video-expansion.zip.

Виконано 8 попередніх тестових сценаріїв; усі завершилися з кодом 0. Новий агрегатор: `node tests/audit-v460.cjs`. Контроль ключів не є незалежним доведенням кожної відповіді, а числові сітки не є доказом правильності на всій області.

Виправлення: додано двомовну offline.html; оновлено кеш v460; статичні уроки з параметрами URL можуть використовувати кеш тієї самої HTML-сторінки при відсутності мережі. Збережено попередні навчальні файли.

Перевірено синтаксис 57 JS/CJS файлів, 425 унікальних записів попереднього кешування, 59 основних відеоприв’язок (38 UA, 21 PL), 38 динамічних тематичних SVG. 55 HTML, 300 SVG у пакеті. Відео перевірено лише структурно; доступність та відтворення не перевірені.

Архів є накопичувальним оновленням, не повним сайтом. Потрібні файли базового проєкту: manifest.json, favicon.svg, icons/apple-touch-icon.png, assets/index-v325-layout.js, assets/index-v324-layout.css, assets/lesson-v325.js, assets/lesson-v325.css. З них п'ять входять до списку попереднього кешування. Встановлювати поверх чинного проєкту, не видаляючи його. НМТ-база та всі її зображення не пройшли повторного повного аудиту. Запуск Chromium не завершився в межах тесту; браузерний UI, друк та фактична офлайн-робота не підтверджені. Не розгорнуто на GitHub Pages.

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
tests/olympiad-v457.cjs
84 tasks; 12 per grade; unique UA/PL statements; 28 new keys match.
tests/plane-v454.cjs
3348 point-plane configurations passed; 1116 sections checked
tests/sphere-v455.cjs
1134 configurations passed; 3 controls passed
{
  "js": 57,
  "tests": 8,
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
ua 38 video bindings, 22 unique IDs
pl 21 video bindings, 15 unique IDs
Main video bindings: 59
Dynamic lesson illustrations: 38

```
