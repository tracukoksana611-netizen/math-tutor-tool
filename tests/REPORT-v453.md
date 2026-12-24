# V453 audit
- Generator: 12,000 seeded cases passed (existing test).
- Current inequality models: 19,110 sampled memberships; angle: 729 pairs; dependence: 19,683 triples; current olympiad: 56 answer-key checks; MathML: 3 smoke checks.
- Previous audit also rerun (V444 historical bank, not counted as new bank).
- 43 JS files passed node --check; 823 static local HTML references, 7 distinct missing targets (base-site overlay dependencies): assets/index-v324-layout.css, assets/index-v325-layout.js, assets/lesson-v325.css, assets/lesson-v325.js, favicon.svg, icons/apple-touch-icon.png, manifest.json. offline.html is also absent from overlay. API/auth routes are not files. Install over existing site, not standalone.
- Generator now uses existing conservative MathML formatter for questions, steps and print keys; replaced duplicate olympiad task 41; clarified integer in task 39.
- Chromium file navigation blocked by administrator; no browser/print or external video playback confirmation.
