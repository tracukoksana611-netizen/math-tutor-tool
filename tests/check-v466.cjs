const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const g=require('../assets/generator-v452.js');
const cases=[['0.5',[1,2],true],['0,5',[1,2],true],['−2/4',[-1,2],true],['1/-2',[-1,2],true],['0.5/2',[1,4],true],['2/6',[1,3],true],['0.3333333333333333',[1,3],false],['1.00000000001',[1,1],false],['9007199254740993/9007199254740992',[1,1],false],['9007199254740993/9007199254740993',[1,1],true],['0/0',[0,1],false],['1e0',[1,1],false],['',[0,1],false],['9'.repeat(257),[1,1],false],['-0',[0,1],true]];
for(const [raw,ans,ok] of cases)assert.equal(g.check(raw,ans),ok,raw);
const source=fs.readFileSync('school/fractions.html','utf8');const start=source.indexOf('function fractionGcd'),end=source.indexOf('function esc',start);const judge=vm.runInNewContext(source.slice(start,end)+';judge');
const fc=[['2/4',['','1/2'],true],['2/4',['','1/2','','reduced'],false],['1/2',['','1/2','','reduced'],true],['2/4',['','1/2','','exact'],false],['2/4',['','2/4','','exact'],true],['9007199254740993/9007199254740992',['','1'],false],['9007199254740993/9007199254740993',['','1'],true],['1/0',['','1'],false],['0/3',['','0','','reduced'],false],['0',['','0','','reduced'],true]];
for(const [raw,q,ok] of fc)assert.equal(judge(raw,q),ok,raw);
console.log(`${cases.length+fc.length} exact-answer edge cases passed`);
