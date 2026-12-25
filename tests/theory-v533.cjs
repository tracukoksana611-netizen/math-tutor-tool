const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const base=path.join(__dirname,'..');
const data=(name)=>require(path.join(base,'assets',name+'-data.js'));
const tests=[
 [data('grade5-v505').natural[4].rule,/степені/,/potęgowanie/],
 [data('grade6-v506').rational[4].rule,/модулі рівні, сума дорівнює нулю/,/moduły są równe, suma wynosi zero/],
 [data('grade7-v507').equations7[1].rule,/ненульовий множник/,/czynnik różny od zera/],
 [data('grade10-v510').functions10[1].rule,/Аргумент логарифма > 0/,/Argument logarytmu > 0/],
 [data('grade10-v512').derivative10[0].rule,/прямує до нуля/,/dążącym do zera/],
 [data('grade11-v511').probability11[0].rule,/для кожного з них рівно n/,/dla każdego pierwszego wyboru/],
 [data('grade11-v511').integral11[1].rule,/неперервних f,g/,/f,g ciągłych/],
 [data('geometry11-v515').pyramids11[1].rule,/перерізом піраміди/,/płaszczyzną równoległą/],
 [data('liceum-v516').data.plnumbers1[2].rule,/Dla x>0, y>0/,/Dla x>0, y>0/],
 [data('liceum-v516').data.plquadratic2[0].rule,/Dla a≠0/,/Dla a≠0/],
 [data('grade9-v509').coordinates9[2].rule,/r>0/,/r>0/],
];
for(const [r,a,b] of tests){assert.match(r[0],a);assert.match(r[1],b)}
const bank=require('../assets/game-bank-v521');
const find=(lang,grade,mod,unit)=>bank[lang][grade].find(x=>x.id===mod).units.find(x=>x.id===String(unit)).hint;
assert.match(find('ua','5','natural',4),/степені/);assert.match(find('pl','5','natural',4),/potęgowanie/);
assert.match(find('ua','6','rational',4),/модулі рівні/);
assert.match(fs.readFileSync(path.join(base,'school','natural.html'),'utf8'),/потім степені/);
assert.match(fs.readFileSync(path.join(base,'school','equations7.html'),'utf8'),/те саме ненульове число/);
assert.match(data('pl-curriculum-v532').find(x=>x.id==='speed').rule,/t>0/);
assert.match(data('ua-curriculum-v531').find(x=>x.id==='remainder').rule,/додатного цілого дільника/);
assert.equal(24-3*2**2,12);assert.equal(-7+7,0);assert.equal(29,6*4+5);assert.ok(5<6);
assert.ok(Number.isNaN(Math.log(-2)));assert.ok(Number.isFinite(Math.log(4)));assert.equal(2**0,1);
console.log('11 bilingual rule pairs, 7 cross-source checks, 7 mathematical edge checks passed');
