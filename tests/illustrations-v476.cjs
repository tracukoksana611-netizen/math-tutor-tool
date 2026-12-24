const fs=require('node:fs'),assert=require('node:assert/strict');
const files=["assets/lesson-art/card-quadrilaterals8-0.svg", "assets/lesson-art/card-quadrilaterals8-1.svg", "assets/lesson-art/card-quadrilaterals8-2.svg", "assets/lesson-art/card-quadrilaterals8-3.svg", "assets/lesson-art/card-quadrilaterals8-4.svg", "assets/lesson-art/card-quadrilaterals8-5.svg", "assets/lesson-art/card-quadrilaterals8-6.svg", "assets/lesson-art/card-quadrilaterals8-7.svg", "assets/lesson-art/card-trig8-0.svg", "assets/lesson-art/card-trig8-1.svg", "assets/lesson-art/card-trig8-2.svg", "assets/lesson-art/card-trig8-3.svg", "assets/lesson-art/card-trig8-4.svg", "assets/lesson-art/card-trig8-5.svg", "assets/lesson-art/card-trig8-6.svg", "assets/lesson-art/card-geometry7-5.svg", "assets/lesson-art/card-geometry7-6.svg"];
for(const f of files){const s=fs.readFileSync(f,'utf8');assert(s.includes('<svg'));assert(s.includes('fill="url(#g)"'));assert(!s.includes('M23 118L138 118L23 31Z'));assert(s.includes('<text'));}
const read=n=>fs.readFileSync('assets/lesson-art/card-'+n+'.svg','utf8');
assert(read('quadrilaterals8-5').includes('M20 110L50 35H110L140 110Z'));
assert(read('geometry7-5').includes('M65 30L80 110'));
for(let i=0;i<6;i++)for(const label of ['a','b','c','α'])assert(read('trig8-'+i).includes('>'+label+'</text>'));
console.log(files.length+' updated diagrams; shape and label regressions passed');
