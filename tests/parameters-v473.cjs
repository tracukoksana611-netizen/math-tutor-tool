const assert=require('node:assert/strict');
const {models}=require('../assets/parameters-v441.js');
const {models:ineq,exactFormat}=require('../assets/parameter-inequalities-v448.js');
const counts=[a=>a<0?0:a===0?1:2,a=>a<0?0:a===0?1:2,a=>a< -2?0:a===-2?1:2,a=>Math.abs(a)<2?0:Math.abs(a)===2?1:2,...[2,4].map(c=>a=>a<0?0:a===0?2:a<c?4:a===c?3:2),a=>a<2?0:a===2?2:4,a=>a<0?0:a===0?2:a<4?4:a===4?3:2];
let n=0;for(let i=0;i<8;i++)for(const a of [-6,-4.000001,-4,-3.999999,-2.000001,-2,-1.999999,-.000001,0,.000001,1.999999,2,2.000001,3.999999,4,4.000001,6]){let r=models[i].roots(a);assert.equal(r.length,counts[i](a));assert.equal(new Set(r).size,r.length);for(const x of r)assert.ok(Math.abs(models[i].f(x)-a)<1e-8);n++;}
const cases=[[0,-1,'∅'],[0,0,'{0}'],[0,2,'[−√(2); √(2)]'],[1,0,'(−∞; 0) ∪ (0; ∞)'],[1,2,'(−∞; −√(2)) ∪ (√(2); ∞)'],[2,0,'∅'],[2,1.25,'(−0,25; 2,25)'],[3,-3,'ℝ'],[3,-1,'(−∞; 2−√(2)] ∪ [2+√(2); ∞)'],[4,0,'{−2} ∪ {2}'],[4,2,'[−4; 4]'],[5,0,'(0; ∞)'],[5,3,'(0; 1/3)'],[5,-3,'(−∞; −1/3) ∪ (0; ∞)']];for(const [i,a,want] of cases)assert.equal(exactFormat(i,a),want);
for(const a of [-1e9,1e9]){const r=models[3].roots(a);assert(r.every(x=>x!==0));assert(Math.abs(r[0]*r[1]-1)<1e-12);}
console.log(`${n} root-count boundary cases, ${cases.length} exact interval labels, 2 stability cases passed`);
