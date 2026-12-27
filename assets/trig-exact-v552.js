/* Exact unit-circle values and TeX for integer-degree angles. */
(function(g){'use strict';
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a), frac=(n,d)=>'\\frac{'+n+'}{'+d+'}', root=n=>'\\sqrt{'+n+'}', near=(a,b)=>Math.abs(a-b)<1e-9;
function rad(a){if(a===0)return '0';const k=gcd(a,180),n=Math.abs(a/k),d=180/k,v=(n===1?'':n)+'\\pi';return (a<0?'-':'')+(d===1?v:frac(v,d));}
const known=[[0,'0'],[.5,frac(1,2)],[Math.SQRT1_2,frac(root(2),2)],[Math.sqrt(3)/2,frac(root(3),2)],[1,'1'],[Math.sqrt(3)/3,frac(root(3),3)],[Math.sqrt(3),root(3)]];
function exactValue(a,v){if(v===null)return null;if(a%30!==0&&a%45!==0)return undefined;const item=known.find(([n])=>near(Math.abs(v),n));return item?(v< -1e-9?'-':'')+item[1]:undefined;}
function escape(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function markup(tex,fallback){return '<span class="mt551-explicit" data-tex="'+escape(tex)+'">'+escape(fallback??tex)+'</span>';}
function notation(v){return String(v).replace(/−/g,'-').replace(/([−-]?)(√\d+|\d+)\s*\/\s*(\d+)/g,(_,sg,n,d)=>(sg?'-':'')+frac(n.startsWith('√')?root(n.slice(1)):n,d)).replace(/√(\d+)/g,(_,n)=>root(n)).replace(/\b(sin|cos|tg|ctg)(²)?/g,(_,f,p)=>({tg:'\\operatorname{tg}',ctg:'\\operatorname{ctg}'}[f]||'\\'+f)+(p?'^{2}':'')+' ').replace(/α/g,'\\alpha ').replace(/°/g,'^{\\circ}').replace(/·/g,'\\cdot ');}
const api={rad,exactValue,markup,notation};if(typeof module==='object'&&module.exports)module.exports=api;else g.MTTrigExact552=api;
})(globalThis);
