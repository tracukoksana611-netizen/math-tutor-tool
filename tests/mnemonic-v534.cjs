const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const base=path.join(__dirname,'..'),a=path.join(base,'assets'),load=n=>require(path.join(a,n+'-data.js'));
const core=load('mnemonics-v516'),l=load('liceum-v517').mnemonics,t=load('technikum-v518').mnemonics;
assert.equal(core.length,101);assert.equal(l.length,27);assert.equal(t.length,72);
for(const c of [...core,...l,...t]){assert.ok(fs.existsSync(path.join(base,'school',c.module+'.html')),c.module);assert.equal(c.title.length,2);assert.equal(c.phrase.length,2);assert.ok(c.example);}
assert.match(core[12].phrase[0],/ненульовий/);assert.match(core[12].phrase[1],/niezerowy/);assert.match(core[79].phrase[0],/круг/);assert.match(core[28].phrase[0],/a≠0/);
for(const data of [l,t]){assert.match(data.find(c=>c.module.endsWith('limits3')&&c.unit===1).phrase[1],/\|q\|<1/);assert.match(data.find(c=>c.module.endsWith('exp3')&&c.unit===0).phrase[1],/między 0 a 1/);}
const files=fs.readdirSync(path.join(a,'mnemonic-art-v534'));assert.equal(files.length,12);for(const file of files){assert.ok(fs.readFileSync(path.join(base,'sw.js'),'utf8').includes('assets/mnemonic-art-v534/'+file));assert.ok(fs.readFileSync(path.join(a,'mnemonic-art-v534',file),'utf8').startsWith('<svg'));}
assert.equal(Math.hypot(108,144),180);assert.equal(6/8,3/4);assert.equal(1/3+1/6,3/6);assert.ok(Math.abs((2/3)*(4/3)-8/9)<1e-12);assert.equal(Math.log2(1),0);assert.equal(2**0,1);assert.equal(2**(-0),1);assert.equal(110*110+2*110*60+60*60,170*170);
console.log('200 mnemonic records, 12 art files, targeted conditions and 8 numeric checks passed');
