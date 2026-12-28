const assert=require('node:assert/strict'),math=require('../assets/math-format-v401.js'),{equal684}=require('../assets/simple-theory-v541.js');
const d=require('../assets/simple-theory-v541-data.js'),s=require('../assets/simple-theory-v543-data.js').concepts;
const fixtures={
 'fractions:0':'2/7','fractions:1':'6/10','fractions:5':'1/2','fractions6:3':'7/12','fractions6:4':'1/6','fractions6:5':'5/6','proportions:0':'6','proportions:4':'12','proportions:5':'70','proportions:6':'15','proportions:7':'120',powers:'1/16',roots:'9',quadratic:'-5',quadratic_eq:'1',log:'4',pyramid:'60',cone:'18',sphere:'36'};
let languages=0,formulas=0,checks=0;
for(const [k,answer] of Object.entries(fixtures))for(const lang of ['ua','pl']){const c=(d[k]||s[k])[lang];assert(c.why684&&c.mistake&&c.quick684.question);assert(equal684(answer,c.quick684.answer),k);for(const f of c.formula684){assert(math.parse(f).length>0);formulas++;}for(const bad of ['1/0','NaN','1e2','1/2/3','99999','', 'x=2']){assert(!equal684(bad,c.quick684.answer));checks++;}languages++;}
for(const [x,y,ok] of [['1/2','0,5',true],['2/4','1/2',true],['-5','−5',true],['-0,5','-1/2',true],['1/0','0',false],['5','-5',false],['9'.repeat(81),'1',false]]){assert.equal(equal684(x,y),ok);checks++;}
console.log({concepts:Object.keys(fixtures).length,languages,formulas,checks});
