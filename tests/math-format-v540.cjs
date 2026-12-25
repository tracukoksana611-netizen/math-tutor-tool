const assert=require('node:assert/strict'),fs=require('node:fs');const f=require('../assets/math-format-v401.js');
for(const [raw,expected] of [
 ['−b/a','<mfrac><mi>b</mi><mi>a</mi>'],['to −b/a (a≠0)','<mfrac><mi>b</mi><mi>a</mi>'],['1+p/100','<mfrac><mi>p</mi><mn>100</mn>'],['1−p/100','<mfrac><mi>p</mi><mn>100</mn>'],['a^(−n)=1/a^n','<mfrac><mn>1</mn><msup><mi>a</mi><mi>n</mi>'],['y=a(x−p)^2+q','<msup>'],['x_0=-b/a','<msub><mi>x</mi><mn>0</mn>'],['log_(1/2) x','<msub><mi mathvariant="normal">log</mi><mrow><mfrac>'],['a^(3/2)','<msup><mi>a</mi><mrow><mfrac>'],['y=ax+b','<mi>x</mi>']])assert(f.format(raw).includes(expected),raw);
for(const raw of ['PP/PR','A/B/C/D','1/2x','3/4/5','1/2 / 3/4','Zadanie tekstowe','10/12/2026'])assert.equal(f.format(raw),raw);
assert(!f.format('<img src=x onerror=alert(1)>').includes('<img'));
const data=require('../assets/matura-pp-v519-data.js');const pp=fs.readFileSync('assets/matura-pp-v519-data.js','utf8');assert(pp.includes('\\nPo spadku'));assert(pp.includes('x₀=−b/a'));
assert(fs.existsSync('assets/logarithms-guide-v540.webp'));assert(fs.readFileSync('sw.js','utf8').includes('logarithms-guide-v540.webp'));
console.log('PASS 20 mathematical rendering, text preservation, and integration checks');
