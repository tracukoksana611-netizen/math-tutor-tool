/* V680: diagrams from explicit givens only, never from answer/solution. */
(function(g){'use strict';
const num=m=>m.slice(1).map(Number),positive=a=>a.every(x=>Number.isSafeInteger(x)&&x>0);
// V677: strict grammar for complete explicit linear/quadratic functions.
const coef=s=>s===''||s==='+'?1:s==='-'?-1:Number(s);
function polynomial(s){
 let m;const t=s.replace(/\s+/g,'');
 if((m=t.match(/^([+-]?\d*)\(x([+-]\d+)\)\^2([+-]\d+)?$/))){const a=coef(m[1]),h=Number(m[2]),c=Number(m[3]||0);return [a,2*a*h,a*h*h+c];}
 if((m=t.match(/^([+-]?\d*)\(x([+-]\d+)\)\(x([+-]\d+)\)$/))){const a=coef(m[1]),h=Number(m[2]),j=Number(m[3]);return [a,a*(h+j),a*h*j];}
 if((m=t.match(/^([+-]?\d*)x\^2([+-]\d*x)?([+-]\d+)?$/))){return [coef(m[1]),m[2]?coef(m[2].slice(0,-1)):0,Number(m[3]||0)];}
 if((m=t.match(/^([+-]?\d*)x([+-]\d+)?$/)))return [0,coef(m[1]),Number(m[2]||0)];
 return null;
}
const graphKeys=new Set('quadraticfn9:0 quadraticfn9:1 quadraticfn9:2 quadraticfn9:3 quadraticfn9:5 functions10:0 functions10:2 functions10:3 functions10:4 functions10:5 plfunctions1:0 plfunctions1:1 plquadratic2:0 techreviewfunctions:0'.split(' '));
function graphModel(q,key,pl){
 if(!graphKeys.has(key)||/перенес|відбитт|відобраз|на відрізку|przedziale|przecięcia prostych/i.test(q))return null;
 const matches=[...q.matchAll(/\\\((?:f\(x\)|y)=([^]*?)\\\)/g)];
 if(matches.length!==1)return null;
 const coeffs=polynomial(matches[0][1]);if(!coeffs||!coeffs.every(Number.isSafeInteger)||!coeffs.slice(0,2).some(Boolean))return null;
 return {type:coeffs[0]?'quadraticGraph':'linearGraph',values:coeffs,pl};
}
function niceStep(span){const raw=span/5,p=10**Math.floor(Math.log10(raw));return [1,2,5,10].map(v=>v*p).find(v=>v>=raw);}
function graphWindow([a,b,c]){
 const f=x=>(a*x+b)*x+c;let lo,hi;
 if(a){const h=-b/(2*a),k=f(h),d=-k/a,rad=d>0?Math.sqrt(d):0,w=Math.max(4,rad*1.35);lo=h-w;hi=h+w;if(Math.abs(h)<=w*1.3){lo=Math.min(lo,0);hi=Math.max(hi,0);}}
 else{const root=-c/b;lo=Math.min(0,root)-Math.max(2,Math.abs(root)*.15);hi=Math.max(0,root)+Math.max(2,Math.abs(root)*.15);}
 const stepX=niceStep(hi-lo);lo=Math.floor(lo/stepX)*stepX;hi=Math.ceil(hi/stepX)*stepX;
 const ys=[f(lo),f(hi)];if(a)ys.push(f(-b/(2*a)));let bottom=Math.min(...ys),top=Math.max(...ys),span=top-bottom; if(bottom>0&&bottom<span*.2)bottom=0;if(top<0&&-top<span*.2)top=0;const stepY=niceStep(top-bottom);bottom=Math.floor((bottom-span*.05)/stepY)*stepY;top=Math.ceil((top+span*.05)/stepY)*stepY;
 return {lo,hi,bottom,top,stepX,stepY};
}

// V678: explicit period tasks, and a separate general-purpose explorer.
function trigModel(q,key,pl){
 if(key!=='trigfunctions10:2')return null;
 const m=q.match(/\by=(sin|cos²|tg)\((-?\d+)x([+-]\d+)?\)\./u);
 if(!m)return null;
 const a=Number(m[2]),b=Number(m[3]||0);
 if(!Number.isSafeInteger(a)||!a||Math.abs(a)>150||Math.abs(b)>150)return null;
 return {type:'trigGraph',values:[a,b],fn:({sin:'sin','cos²':'cos2',tg:'tan'})[m[1]],pl};
}
function trigValue(fn,t){const s=Math.sin(t),c=Math.cos(t);if(fn==='sin')return s;if(fn==='cos')return c;if(fn==='cos2')return c*c;if(fn==='tan')return Math.abs(c)<1e-10?null:s/c;if(fn==='cot')return Math.abs(s)<1e-10?null:c/s;return null;}
function trigSegments(fn,lo,hi,sign=1){
 const poles=fn==='tan'||fn==='cot',offset=fn==='tan'?Math.PI/2:0,cap=poles?3:1.2,segments=[];let seg=[],previous=null;
 for(let i=0;i<=720;i++){const t=lo+(hi-lo)*i/720,y=trigValue(fn,sign*t),branch=poles?Math.floor((sign*t-offset)/Math.PI):0;
  if(y===null||Math.abs(y)>cap||branch!==previous){if(seg.length>1)segments.push(seg);seg=[];}
  if(y!==null&&Math.abs(y)<=cap)seg.push([t,y]);previous=branch;
 }if(seg.length>1)segments.push(seg);return {segments,cap};
}
const trigName=(fn,pl)=>({sin:'sin',cos:'cos',cos2:'cos²',tan:'tg',cot:pl?'ctg':'ctg'})[fn];
function drawTrig(doc,svg,fn,a=1,b=0,marker=null){
 const add=(tag,attrs,txt)=>{const e=doc.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(txt!==undefined)e.textContent=txt;svg.append(e);return e;};
 const left=49,right=337,top=23,bottom=203,lo=-2*Math.PI,hi=2*Math.PI,sign=Math.sign(a),{segments,cap}=trigSegments(fn,lo,hi,sign),X=t=>left+(t-lo)/(hi-lo)*(right-left),Y=y=>bottom-(y+cap)/(2*cap)*(bottom-top);
 const line=(x1,y1,x2,y2,stroke,dash)=>add('line',{x1,y1,x2,y2,stroke,'stroke-width':1,...(dash?{'stroke-dasharray':dash}:{})});
 const text=(x,y,t,anchor='middle')=>add('text',{x,y,fill:'#29465e','font-size':11,'text-anchor':anchor,'font-family':'system-ui,sans-serif'},t);
 const fmt=x=>String(Number(x.toPrecision(4))).replace('-','−');
 add('rect',{x:left,y:top,width:right-left,height:bottom-top,fill:'#f7faff',stroke:'#c3cfda'});
 for(let j=-2;j<=2;j++){let t=j*Math.PI,x=X(t);line(x,top,x,bottom,'#d6e0e9');text(x,bottom+17,fmt((t-sign*b)/(Math.abs(a)*Math.PI)));}
 for(const y of cap===3?[-3,-2,-1,0,1,2,3]:[-1,0,1]){line(left,Y(y),right,Y(y),y===0?'#29465e':'#d6e0e9');text(left-5,Y(y)+4,String(y),'end');}
 const zero=sign*b;if(zero>=lo&&zero<=hi)line(X(zero),top,X(zero),bottom,'#29465e');
 if(fn==='tan'||fn==='cot'){for(let j=-5;j<=5;j++){const t=sign*((fn==='tan'?Math.PI/2:0)+j*Math.PI);if(t>lo+1e-8&&t<hi-1e-8)line(X(t),top,X(t),bottom,'#bd8245','4 4');}}
 for(const seg of segments)add('polyline',{points:seg.map(([t,y])=>`${X(t)},${Y(y)}`).join(' '),fill:'none',stroke:'#315e9d','stroke-width':2.2,'stroke-linejoin':'round','data-function-curve':''});
 if(marker!==null){const y=trigValue(fn,marker);if(y!==null&&Math.abs(y)<=cap)add('circle',{cx:X(marker),cy:Y(y),r:4,fill:'#16754a','data-trig-marker':''});}
 text(right,243,'x/π','end');text(left-8,12,'y');text(193,12,`y = ${trigName(fn)}(${a===1?'x':a===-1?'−x':a+'x'}${b?(b>0?'+':'')+b:''})`);
}
function explorer(v,doc=g.document){
 if(doc&&growthKeys.has(v?.template))return growthExplorer(v,doc);
 if(!doc||!/^(?:trig(?:circle10|functions10|eq10|8):|pl[lt][23]-(?:radians|trigreduce|trigeqpr|trigparam|trigobtuse):)/.test(v?.template||''))return null;
 const pl=v.lang==='pl',tr=(u,p)=>pl?p:u,details=doc.createElement('details');details.className='mt678-explorer';details.dataset.mtNoMath='';
 const summary=doc.createElement('summary');summary.textContent=tr('Дослідити тригонометричне коло','Zbadaj okrąg jednostkowy');details.append(summary);
 details.addEventListener('toggle',()=>{if(!details.open||details.dataset.ready)return;details.dataset.ready='1';
 const note=doc.createElement('p');note.textContent=tr('Незалежна демонстрація: змінюй кут. Радіанний графік показує вибрану функцію; значення округлено.','Niezależna demonstracja: zmieniaj kąt. Wykres w radianach przedstawia wybraną funkcję; wartości są zaokrąglone.');details.append(note);
 const circle=doc.createElementNS(NS,'svg');circle.setAttribute('viewBox','0 0 360 250');circle.setAttribute('role','img');circle.setAttribute('aria-label',tr('Одиничне коло','Okrąg jednostkowy'));
 const graph=doc.createElementNS(NS,'svg');graph.setAttribute('viewBox','0 0 360 250');graph.setAttribute('role','img');graph.setAttribute('aria-label',tr('Графік функції','Wykres funkcji'));
 const lab=doc.createElement('label'),range=doc.createElement('input');range.type='range';range.min='-360';range.max='360';range.step='1';range.value='0';lab.textContent=tr('Кут α (градуси)','Kąt α (stopnie)');lab.append(range);details.append(lab);
 const lab2=doc.createElement('label'),select=doc.createElement('select');lab2.textContent=tr('Функція','Funkcja');for(const fn of ['sin','cos','tan','cot']){const o=doc.createElement('option');o.value=fn;o.textContent=trigName(fn);select.append(o);}lab2.append(select);details.append(lab2,circle);
 const status=doc.createElement('p');status.className='mt678-values';status.setAttribute('aria-live','polite');details.append(status,graph);
 function update(){const deg=Number(range.value),t=deg*Math.PI/180,c=Math.cos(t),s=Math.sin(t),x=180+91*c,y=122-91*s;circle.replaceChildren();graph.replaceChildren();
  const add=(tag,attrs,txt)=>{const e=doc.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(txt!==undefined)e.textContent=txt;circle.append(e);};
  const line=(x1,y1,x2,y2,stroke,w=1.5,dash='')=>add('line',{x1,y1,x2,y2,stroke,'stroke-width':w,...(dash?{'stroke-dasharray':dash}:{})});
  const text=(x,y,t,anchor='middle')=>add('text',{x,y,'text-anchor':anchor,fill:'#29465e','font-size':13,'font-family':'system-ui,sans-serif'},t);
  add('circle',{cx:180,cy:122,r:91,fill:'#f2f7fc',stroke:'#315e9d','stroke-width':1.8});line(58,122,302,122,'#29465e');line(180,9,180,235,'#29465e');line(180,122,x,y,'#315e9d',2.4);line(x,y,x,122,'#7898bc',1.3,'4 3');line(x,y,180,y,'#7898bc',1.3,'4 3');line(180,122,x,122,'#c45b42',3);line(180,122,180,y,'#16754a',3);add('circle',{cx:x,cy:y,r:4.5,fill:'#315e9d','data-circle-point':''});text(310,116,'x');text(190,19,'y');text(281,139,'1');text(79,139,'−1');text(165,34,'1');text(163,218,'−1');text(180,241,`α = ${deg}°`);
  const fmt=z=>z===null?tr('не існує','nie istnieje'):Math.abs(z)<1e-10?'0':Number(z.toFixed(4)).toString().replace('.',',');status.textContent=`α = ${deg}° · sin = ${fmt(s)} · cos = ${fmt(c)} · tg = ${fmt(trigValue('tan',t))} · ctg = ${fmt(trigValue('cot',t))}`;drawTrig(doc,graph,select.value,1,0,t);
 }
 range.addEventListener('input',update);select.addEventListener('change',update);update();
 });return details;
}


// V679: exact grammar for explicit exponential/logarithmic functions only.
const growthKeys=new Set(['exponential11:0','logarithm11:0','plexp3:0','plexp3:1','techreviewfunctions:2']);
function growthModel(q,key,pl){
 if(!growthKeys.has(key)||/на відрізку|na przedziale/i.test(q))return null;
 const expressions=[...q.matchAll(/\\\((?:f\(x\)|y)=([^]*?)\\\)/g)].map(m=>m[1]);
 const clean=t=>t.replace(/\\left|\\right|\s/g,'').replace(/\\frac\{?1\}?\{(\d+)\}/g,'1/$1');
 const base=t=>t.startsWith('1/')?1/Number(t.slice(2)):Number(t);
 const out=[];
 for(const expr of expressions){const t=clean(expr);let m,a,h,k,type;
  if((m=t.match(/^(\d+|\(1\/\d+\))\^(?:\{x([+-]\d+)?\}|x)([+-]\d+)?$/))){a=base(m[1].replace(/[()]/g,''));h=-Number(m[2]||0);k=Number(m[3]||0);type='exponentialGraph';}
  else if((m=t.match(/^\\log_\{(\d+|1\/\d+)\}(?:\(x([+-]\d+)\)|x)([+-]\d+)?$/))){a=base(m[1]);h=-Number(m[2]||0);k=Number(m[3]||0);type='logarithmicGraph';}
  else continue;
  if(a<1/20||a>20||a===1||!Number.isFinite(a)||Math.abs(h)>200||Math.abs(k)>200)return null;
  out.push({type,values:[a,h,k],pl});
 }
 return out.length===1?out[0]:null;
}
function growthValue(type,a,h,k,x){return type==='exponentialGraph'?Math.pow(a,x-h)+k:x>h?Math.log(x-h)/Math.log(a)+k:null;}
function growthWindow(type,a,h,k){
 const exp=type==='exponentialGraph',lo=h-(exp?3:1),hi=h+(exp?3:8),bottom=k-(exp?1:3),top=k+(exp?8:3),pts=[];
 if(exp){const edge=h+Math.log(8)/Math.log(a),l=a>1?lo:Math.max(lo,edge),r=a>1?Math.min(hi,edge):hi;for(let i=0;i<=200;i++){const x=l+(r-l)*i/200;pts.push([x,growthValue(type,a,h,k,x)]);}}
 else{const yl=a>1?bottom:Math.max(bottom,k+Math.log(8)/Math.log(a)),yr=a>1?Math.min(top,k+Math.log(8)/Math.log(a)):top;for(let i=0;i<=200;i++){const y=yl+(yr-yl)*i/200;pts.push([h+Math.pow(a,y-k),y]);}pts.sort((p,q)=>p[0]-q[0]);}
 return {lo,hi,bottom,top,pts,asymptote:exp?{axis:'y',value:k}:{axis:'x',value:h}};
}
function drawGrowth(doc,svg,type,a,h,k){
 const w=growthWindow(type,a,h,k),{lo,hi,bottom,top,pts,asymptote}=w,left=55,right=329,upper=22,lower=205;
 const X=x=>left+(x-lo)/(hi-lo)*(right-left),Y=y=>lower-(y-bottom)/(top-bottom)*(lower-upper);
 const add=(tag,attrs,txt)=>{const e=doc.createElementNS(NS,tag);for(const [key,v] of Object.entries(attrs))e.setAttribute(key,String(v));if(txt!==undefined)e.textContent=txt;svg.append(e);return e;};
 const line=(x1,y1,x2,y2,stroke,dash)=>add('line',{x1,y1,x2,y2,stroke,'stroke-width':dash?1.6:1,...(dash?{'stroke-dasharray':'5 3','data-asymptote':asymptote.axis}:{})});
 const txt=(x,y,t,anchor='middle')=>add('text',{x,y,fill:'#29465e','font-size':11,'font-family':'system-ui,sans-serif','text-anchor':anchor},t);
 add('rect',{x:left,y:upper,width:right-left,height:lower-upper,fill:'#f7faff',stroke:'#c3cfda'});
 for(let x=lo;x<=hi;x++){line(X(x),upper,X(x),lower,'#d6e0e9');txt(X(x),lower+16,String(x));}
 for(let y=bottom;y<=top;y++){line(left,Y(y),right,Y(y),'#d6e0e9');txt(left-6,Y(y)+4,String(y),'end');}
 if(lo<=0&&hi>=0)line(X(0),upper,X(0),lower,'#29465e');if(bottom<=0&&top>=0)line(left,Y(0),right,Y(0),'#29465e');
 if(asymptote.axis==='x')line(X(h),upper,X(h),lower,'#bd8245',true);else line(left,Y(k),right,Y(k),'#bd8245',true);
 add('polyline',{points:pts.map(([x,y])=>`${X(x)},${Y(y)}`).join(' '),fill:'none',stroke:'#315e9d','stroke-width':2.4,'stroke-linejoin':'round','data-function-curve':''});
 txt(right,244,'x');txt(left-7,13,'y');txt(192,13,`${asymptote.axis} = ${asymptote.value}  ·  - - -`);
}
function growthExplorer(v,doc){
 if(!doc||!growthKeys.has(v?.template))return null;
 const pl=v.lang==='pl',tr=(u,p)=>pl?p:u,details=doc.createElement('details');details.className='mt678-explorer mt679-explorer';details.dataset.mtNoMath='';
 const summary=doc.createElement('summary');summary.textContent=tr('Дослідити показникову та логарифмічну функції','Zbadaj funkcję wykładniczą i logarytmiczną');details.append(summary);
 details.addEventListener('toggle',()=>{if(!details.open||details.dataset.ready)return;details.dataset.ready='1';
 const note=doc.createElement('p');note.textContent=tr('Окрема демонстрація базових функцій, не розв’язання завдання. Змінюй основу.','Niezależna demonstracja funkcji podstawowych, nie rozwiązanie zadania. Zmieniaj podstawę.');details.append(note);
 function select(label,opts){const l=doc.createElement('label'),s=doc.createElement('select');l.textContent=label;for(const [val,name] of opts){const o=doc.createElement('option');o.value=val;o.textContent=name;s.append(o);}l.append(s);details.append(l);return s;}
 const fn=select(tr('Функція','Funkcja'),[['exponentialGraph','y = aˣ'],['logarithmicGraph','y = logₐ x']]);const bs=select(tr('Основа a','Podstawa a'),[['0.2','1/5'],['0.3333333333333333','1/3'],['0.5','1/2'],['2','2'],['3','3'],['5','5']]);bs.value='2';
 const graph=doc.createElementNS(NS,'svg');graph.setAttribute('viewBox','0 0 360 250');graph.setAttribute('role','img');graph.setAttribute('aria-label',tr('Графік та асимптота','Wykres i asymptota'));const status=doc.createElement('p');status.className='mt678-values';status.setAttribute('aria-live','polite');details.append(graph,status);
 function update(){const a=Number(bs.value),exp=fn.value==='exponentialGraph';graph.replaceChildren();drawGrowth(doc,graph,fn.value,a,0,0);status.textContent=tr('ОДЗ: ','Dziedzina: ')+(exp?'ℝ':'(0; +∞)')+tr(' · Область значень: ',' · Zbiór wartości: ')+(exp?'(0; +∞)':'ℝ')+tr(' · Функція ',' · Funkcja ')+(a>1?tr('зростає','rosnąca'):tr('спадає','malejąca'))+tr(' · Асимптота: ',' · Asymptota: ')+(exp?'y = 0':'x = 0');}
 fn.addEventListener('change',update);bs.addEventListener('change',update);update();});return details;
}

// V680: discrete statistical data, strictly matched to known question wording.
function statisticsModel(q,key,pl){
 const t=q.replace(/\\\(|\\\)/g,'').replace(/\^\\circ/g,'°').replace(/−/g,'-');let m;
 const obj=(type,values,labels,extra={})=>values.every(Number.isSafeInteger)?{type,values,labels,pl,...extra}:null;
 const nums=m=>m.slice(1).map(Number), nonneg=a=>a.every(x=>Number.isSafeInteger(x)&&x>=0);
 const bars=(v,extra={})=>nonneg(v)&&v.some(Boolean)?obj('statisticsBars',v,v.map((_,i)=>String(i+1)),extra):null;
 const pie=(v,labels,extra={})=>nonneg(v)&&v.reduce((a,b)=>a+b,0)>0?obj('statisticsPie',v,labels,extra):null;
 if(key==='ua-curriculum:bars'){
  if((m=t.match(/^Одна поділка стовпчастої діаграми відповідає (\d+) учням\. Стовпчик має (\d+) поділок\./)))return bars([+m[2]],{scale:+m[1],divisions:true});
  if((m=t.match(/^Одна поділка діаграми відповідає (\d+) учням\. Висоти двох стовпчиків — (\d+) і (\d+) поділок\./)))return bars(nums(m).slice(1),{scale:+m[1],divisions:true});
  if((m=t.match(/^На діаграмі (\d+) учнів відповідають одній поділці\. Три стовпчики мають (\d+), (\d+) і (\d+) поділок\./)))return bars(nums(m).slice(1),{scale:+m[1],divisions:true});
  if((m=t.match(/^Три стовпчики діаграми мають (\d+), (\d+) і (\d+) поділок\. Разом вони показують (\d+) учнів\./)))return bars(nums(m).slice(0,3),{total:+m[4],divisions:true});
 }
 if(key==='ua-curriculum:pie'){
  if((m=t.match(/^У школі опитали (\d+) учнів, з них (\d+) обрали футбол\./))&&+m[2]<+m[1])return pie([+m[2],+m[1]-+m[2]],['Футбол','Інші'],{givenLabels:[m[2]+' учн.',''],total:+m[1]});
  if((m=t.match(/^На круговій діаграмі сектор футболу має кут (\d+)°\. Усього (\d+) учнів\./))&&+m[1]<360)return pie([+m[1],360-+m[1]],['Футбол','Інші'],{givenLabels:[m[1]+'°',''],total:+m[2]});
  if((m=t.match(/^Сектор кругової діаграми (\d+)° відповідає (\d+) учням\./))&&+m[1]<360)return pie([+m[1],360-+m[1]],['Сектор','Інші'],{givenLabels:[m[1]+'°; '+m[2]+' учн.','']});
  if((m=t.match(/^У круговій діаграмі для (\d+) учнів перший сектор має кут (\d+)°, другий — (\d+)°\./))&&+m[2]+ +m[3]<360)return pie([+m[2],+m[3],360-+m[2]-+m[3]],['Сектор 1','Сектор 2','Інші'],{givenLabels:[m[2]+'°',m[3]+'°',''],total:+m[1]});
 }
 if(key==='pl-curriculum:charts'){
  if((m=t.match(/^Na wykresie jedna działka odpowiada (\d+) uczniom\. Słupek ma (\d+) działek\./)))return bars([+m[2]],{scale:+m[1],divisions:true});
  if((m=t.match(/^W tabeli podano liczbę książek: poniedziałek (\d+), wtorek (\d+), środa (\d+)\./)))return obj('statisticsBars',nums(m),['Pon.','Wt.','Śr.'],{unit:'Książki'});
  if((m=t.match(/^W tabeli zapisano temperatury: rano (-?\d+) °C, w południe (-?\d+) °C, wieczorem (-?\d+) °C\./)))return obj('statisticsLine',nums(m),['Rano','Południe','Wieczór'],{unit:'°C'});
  if((m=t.match(/^Z tabeli odczytano liczbę sprzedanych książek w czterech dniach: (\d+), (\d+), (\d+), (\d+)\./)))return obj('statisticsBars',nums(m),['1','2','3','4'],{unit:'Książki'});
 }
 if(key==='statistics9:5'){
  if((m=t.match(/^Ankietowano trzy grupy: (\d+), (\d+) i (\d+) osób\./)))return bars(nums(m),{unit:'Osoby'});
  if((m=t.match(/^W próbie jest (\d+) czerwonych, (\d+) niebieskich i (\d+) zielonych przedmiotów\./)))return obj('statisticsBars',nums(m),['Czerwone','Niebieskie','Zielone'],{unit:'Przedmioty',palette:['#b94747','#315e9d','#16754a']});
  if((m=t.match(/^Опитано три групи: (\d+), (\d+) і (\d+) осіб\./)))return bars(nums(m),{unit:'Особи'});
  if((m=t.match(/^У вибірці (\d+) червоних, (\d+) синіх і (\d+) зелених предметів\./)))return obj('statisticsBars',nums(m),['Червоні','Сині','Зелені'],{unit:'Предмети',palette:['#b94747','#315e9d','#16754a']});
 }
 if(key==='ua-curriculum:statistics'){
  if((m=t.match(/У вибірці значення (\d+) зустрічається (\d+) разів, значення (\d+) — (\d+) разів, значення (\d+) — (\d+) разів\./)))return obj('statisticsTable',[+m[2],+m[4],+m[6]],[m[1],m[3],m[5]],{frequency:true});
 }
 if(['plstats3:0','techreviewdata:0'].includes(key)){
  if((m=t.match(/^W zbiorze danych liczba (\d+) występuje (\d+) razy, a liczba (\d+) występuje (\d+) razy\./)))return obj('statisticsTable',[+m[2],+m[4]],[m[1],m[3]],{frequency:true});
 }
 // Show complete, unsorted samples only; no computed median, mean or mode.
 if(['statistics9:3','statistics9:4','probability11:2','ua-curriculum:statistics','pl-curriculum:data','plstats3:0','techreviewdata:0'].includes(key)){
  m=t.match(/(?:Знайди (?:середнє арифметичне чисел|медіану (?:чисел|вибірки)|моду вибірки|розмах вибірки)|Oblicz (?:rozstęp danych|średnią arytmetyczną liczb|medianę liczb)|Wyznacz medianę liczb|Wyznacz dominantę danych)[: ]+(-?\d+(?:;\s*-?\d+){1,9})\./);
  if(m){let v=m[1].split(';').map(Number);return obj('statisticsTable',v,v.map((_,i)=>String(i+1)));}
 }
 return null;
}
function statisticsTicks(values,divisions=false){
 const low=Math.min(0,...values),high=Math.max(0,...values),span=Math.max(1,high-low),step=divisions?Math.max(1,niceStep(span)):Math.max(1,niceStep(span));return {bottom:Math.floor(low/step)*step,top:Math.max(step,Math.ceil(high/step)*step),step};
}
function pieSlices(values){let t=values.reduce((a,b)=>a+b,0),start=0;return values.map(v=>{const end=start+v/t*360,r={start,end};start=end;return r;});}

function model(v){if(!v||typeof v.q!=='string')return null;const q=v.q.replace(/−/g,'-'),key=v.template,pl=v.lang==='pl'||/^(Przyprostokątne|Uczeń|Promień|Obwód|Dwa współśrodkowe|Pole koła)/.test(q);let m,a;
const obj=(type,values,extra={})=>({type,values,pl,...extra});
if(/^pythagoras8:[01]$/.test(key||'')){
 m=q.match(/(?:[Кк]атети(?: прямокутного трикутника)?|[Pp]rzyprostokątne(?: trójkąta prostokątnego)?)[ ]+(\d+) (?:і|i) (\d+) (?:см|cm)\b/u)||q.match(/(?:[Кк]атети(?: прямокутного трикутника)?|[Pp]rzyprostokątne(?: trójkąta prostokątnego)?) (\d+) (?:і|i) (\d+) (?:см|cm)(?=[ .,!])/u);
 if(m&&positive(a=num(m)))return obj('rightTriangle',a);
}
if(/^coordinates9:[01]$/.test(key||'')){
 const pt=name=>q.match(new RegExp('\\b'+name+'\\((-?\\d+);\\s*(-?\\d+)\\)'));const A=pt('A'),B=pt('B');if(A&&B){a=[...num(A),...num(B)];if(a.every(Number.isSafeInteger)&&(a[0]!==a[2]||a[1]!==a[3]))return obj('segment',a);}
}
if(key==='quadrilaterals8:2'){
 m=q.match(/(?:Сусідні сторони прямокутника|Вони дорівнюють) (\d+) і (\d+) см/);if(m&&positive(a=num(m)))return obj('rectangle',a);
}
if(key==='quadrilaterals8:5'){
 m=q.match(/Основи трапеції (\d+) і (\d+) см, висота (\d+) см/);if(m&&positive(a=num(m))&&a[0]!==a[1])return obj('trapezoid',a);
}
if(key==='cylinder11:0'){
 m=q.match(/Циліндр має (радіус|діаметр) (\d+) см і висоту (\d+) см/);if(m&&positive(a=m.slice(2).map(Number)))return obj('cylinder',a,{diameter:m[1]==='діаметр'});
}
if(key==='pl-curriculum:circle'){
 m=q.match(/^Promień koła wynosi (\d+) cm/);if(m&&positive(a=num(m)))return obj('disk',a);
 m=q.match(/^Dwa współśrodkowe okręgi mają promienie (\d+) cm i (\d+) cm/);if(m&&positive(a=num(m))&&a[0]!==a[1])return obj('annulus',a);
}
// V676: only explicit, supported givens. Unknown lengths are never labelled numerically.
if(key==='quadrilaterals8:1'){
 m=q.match(/(?:Сусідні сторони паралелограма|Вони дорівнюють) (\d+) і (\d+) см/);if(m&&positive(a=num(m)))return obj('parallelogram',a);
}
if(key==='quadrilaterals8:3'){
 m=q.match(/діагоналі ромба (\d+) і (\d+) см/i);if(m&&positive(a=num(m)))return obj('rhombus',a);
 m=q.match(/^Сторона ромба (\d+) см/);if(m&&positive(a=num(m)))return obj('rhombusSide',a);
}
if(key==='prisms11:1'||/^(?:plsolid4|techreviewgeometry):/.test(key||'')){
 m=q.match(/(?:Прямокутний паралелепіпед має ребра|Prostopadłościan ma krawędzie(?: długości)?) (\d+), (\d+)(?:,| і| i) (\d+) (?:см|cm)/);if(m&&positive(a=num(m)))return obj('cuboid',a);
}
if(key==='pyramids11:0'||/^(?:pll4|plt4)-dihedral:0$/.test(key||'')){
 m=q.match(/Правильна чотирикутна піраміда має сторону основи (\d+) см(?: і|,) апофему (\d+) см/);if(m&&positive(a=num(m))&&a[1]>a[0]/2)return obj('pyramid',a,{slant:true});
 m=q.match(/Ostrosłup prawidłowy czworokątny ma bok podstawy (\d+) i wysokość (\d+)\./);if(m&&positive(a=num(m)))return obj('pyramid',a,{slant:false,noUnit:true});
 m=q.match(/Ostrosłup prawidłowy czworokątny ma wysokość ściany bocznej (\d+) oraz bok podstawy (\d+)\./);if(m&&positive(a=num(m))&&a[0]>a[1]/2)return obj('pyramid',[a[1],a[0]],{slant:true,noUnit:true});
}
if(key==='cones11:0'||key==='sections11:1'||/^(?:pll4|plt4)-cones:0$/.test(key||'')){
 m=q.match(/Конус має радіус основи (\d+) см і висоту (\d+) см\. Паралельний основі переріз віддалений від вершини на (\d+) см/);if(m&&positive(a=num(m))&&a[2]<a[1])return obj('coneSection',a);
 m=q.match(/Stożek ma promień podstawy (\d+) oraz wysokość (\d+)\. Przekrój równoległy do podstawy znajduje się (\d+) od wierzchołka/);if(m&&positive(a=num(m))&&a[2]<a[1])return obj('coneSection',a,{noUnit:true});
 m=q.match(/Конус має радіус (\d+) см (?:і|та) висоту (\d+) см/);if(m&&positive(a=num(m)))return obj('cone',a,{slant:false});
 m=q.match(/Конус має діаметр основи (\d+) см і твірну (\d+) см/);if(m&&positive(a=num(m))&&a[1]>a[0]/2)return obj('cone',a,{slant:true,diameter:true});
 m=q.match(/Stożek ma promień (\d+) i wysokość (\d+)\./);if(m&&positive(a=num(m)))return obj('cone',a,{slant:false,noUnit:true});
}
if(key==='sections11:1'||/^(?:pll4|plt4)-spheres:0$/.test(key||'')){
 m=q.match(/Куля має радіус (\d+) см[.,] [Пп]лощина перерізу віддалена від центра на (\d+) см/);if(m&&positive(a=num(m))&&a[1]<a[0])return obj('sphereSection',a,{given:'distance'});
 m=q.match(/Kula ma promień (\d+), a płaszczyzna przekroju leży (\d+) od środka/);if(m&&positive(a=num(m))&&a[1]<a[0])return obj('sphereSection',a,{given:'distance',noUnit:true});
 m=q.match(/Kula ma promień (\d+), a koło przekroju promień (\d+)\./);if(m&&positive(a=num(m))&&a[1]<a[0])return obj('sphereSection',a,{given:'radius',noUnit:true});
}
return statisticsModel(q,key,pl)||growthModel(q,key,pl)||trigModel(q,key,pl)||graphModel(q,key,pl);
}
const NS='http://www.w3.org/2000/svg';
function render(v,doc=g.document){const m=model(v);if(!m||!doc)return null;const {type,values:a,pl}=m,unit=m.noUnit?'':pl?' cm':' см';const fig=doc.createElement('figure');fig.className='mt675-diagram';fig.dataset.mtNoMath='';fig.dataset.diagramType=type;
const svg=doc.createElementNS(NS,'svg');svg.setAttribute('viewBox','0 0 360 250');svg.setAttribute('role','img');const add=(tag,attrs,txt)=>{const e=doc.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(txt!==undefined)e.textContent=txt;svg.append(e);return e;};
const ink='#29465e',blue='#315e9d',green='#16754a';const line=(x1,y1,x2,y2,stroke=blue,dash='')=>add('line',{x1,y1,x2,y2,stroke,'stroke-width':2.2,...(dash?{'stroke-dasharray':dash}:{})});const poly=(p,fill='#edf4fd')=>add('polygon',{points:p.map(x=>x.join(',')).join(' '),fill,stroke:blue,'stroke-width':2.3,'stroke-linejoin':'round'});const text=(x,y,s,anchor='middle')=>add('text',{x,y,'text-anchor':anchor,fill:ink,'font-size':15,'font-family':'system-ui,sans-serif','font-weight':550},s);const dot=(x,y)=>add('circle',{cx:x,cy:y,r:3.4,fill:green});const right=(x,y,k=1)=>add('path',{d:`M${x} ${y-9*k} h${9*k} v${9*k}`,stroke:ink,'stroke-width':1.4,fill:'none'});
let desc='',notScale=false;
if(type==='rightTriangle'||type==='rectangle'){
 const [a0,b0]=a,s=Math.min(240/a0,158/b0),w=Math.max(42,a0*s),h=Math.max(42,b0*s),x=(360-w)/2,y=207;notScale=w!==a0*s||h!==b0*s;const isTri=type==='rightTriangle';poly(isTri?[[x,y],[x+w,y],[x,y-h]]:[[x,y],[x+w,y],[x+w,y-h],[x,y-h]]);if(w>18&&h>18)right(x,y);text(x+w/2,y+22,a0+unit);text(x-8,y-h/2,b0+unit,'end');desc=(pl?'Dane długości: ':'Дані довжини: ')+a.join(', ')+unit;
}else if(type==='trapezoid'){
 const [small,big,h0]=[Math.min(a[0],a[1]),Math.max(a[0],a[1]),a[2]],s=Math.min(246/big,150/h0),w=big*s,u=small*s,h=Math.max(42,h0*s),x=(360-w)/2,y=207,top=x+(w-u)/2;notScale=h!==h0*s;poly([[x,y],[x+w,y],[top+u,y-h],[top,y-h]]);line(top,y-h,top,y,green,'5 4');if(h>18&&u>18)right(top,y);text(180,y+22,big+unit);text(180,y-h-10,small+unit);text(top+7,y-h/2,h0+unit,'start');desc=(pl?'Podstawy i wysokość: ':'Основи та висота: ')+a.join(', ')+unit;
}else if(type==='segment'){
 const [x1,y1,x2,y2]=a,minx=Math.min(0,x1,x2),maxx=Math.max(0,x1,x2),miny=Math.min(0,y1,y2),maxy=Math.max(0,y1,y2),s=Math.min(240/Math.max(1,maxx-minx),150/Math.max(1,maxy-miny)),X=x=>180+(x-(minx+maxx)/2)*s,Y=y=>125-(y-(miny+maxy)/2)*s;
 line(24,Y(0),336,Y(0),ink);line(X(0),21,X(0),229,ink);text(344,Y(0)-7,'x');text(X(0)+10,16,'y');text(X(0)-7,Y(0)+17,'0','end');line(X(x1),Y(y1),X(x2),Y(y2),green);dot(X(x1),Y(y1));dot(X(x2),Y(y2));const same=Math.abs(Y(y1)-Y(y2))<36;text(X(x1),Math.max(14,Y(y1)-10),`A(${x1}; ${y1})`);text(X(x2),Math.min(243,Y(y2)+(same?22: -10)),`B(${x2}; ${y2})`);desc=`A(${x1}; ${y1}), B(${x2}; ${y2})`;
}else if(type==='cylinder'){
 const [d,h0]=a,rad=m.diameter?d/2:d,s=Math.min(102/rad,145/h0),r=rad*s,h=h0*s,ry=Math.min(24,r*.25),y=202,top=y-h;add('rect',{x:180-r,y:top,width:2*r,height:h,fill:'#edf4fd'});add('ellipse',{cx:180,cy:y,rx:r,ry,fill:'#edf4fd',stroke:blue,'stroke-width':2});line(180-r,top,180-r,y);line(180+r,top,180+r,y);add('ellipse',{cx:180,cy:top,rx:r,ry,fill:'#fff',stroke:blue,'stroke-width':2});line(m.diameter?180-r:180,top,180+r,top,green);dot(180,top);text(180,top-ry-9,(m.diameter?'d = ':'r = ')+d+unit);text(180+r+8,(top+y)/2,'h = '+h0+unit,'start');desc=`${m.diameter?'d':'r'} = ${d}${unit}, h = ${h0}${unit}`;
}else if(type==='disk'||type==='annulus'){
 const R=Math.max(...a),r=type==='annulus'?Math.min(...a):null;add('circle',{cx:180,cy:125,r:88,fill:'#dceafa',stroke:blue,'stroke-width':2});if(r!==null)add('circle',{cx:180,cy:125,r:88*r/R,fill:'white',stroke:blue,'stroke-width':2});line(180,125,268,125,green);text(224,116,`${R}${unit}`);if(r!==null){line(180,125,180,125-88*r/R,green);text(170,125-44*r/R,`${r}${unit}`,'end');}dot(180,125);desc=(pl?'Promienie: ':'Радіуси: ')+a.join(', ')+unit;
 }else if(type==='parallelogram'){
 const [b,c]=a;poly([[70,190],[275,190],[306,65],[101,65]]);text(172,215,b+unit);text(78,123,c+unit,'end');notScale=true;desc=(pl?'Boki: ':'Сторони: ')+a.join(', ')+unit;
 }else if(type==='rhombus'||type==='rhombusSide'){
 const diag=type==='rhombus',rx=diag?Math.max(28,Math.min(115,86*a[0]/a[1])):105,ry=diag?Math.max(28,Math.min(86,115*a[1]/a[0])):78;
 poly([[180-rx,125],[180,125-ry],[180+rx,125],[180,125+ry]]);if(diag){line(180-rx,125,180+rx,125,green);line(180,125-ry,180,125+ry,green);right(180,125);text(180+rx/2,115,'d₁ = '+a[0]+unit);text(169,125-ry/2,'d₂ = '+a[1]+unit,'end');}else{text(70,65,'a = '+a[0]+unit,'start');}notScale=true;desc=(diag?(pl?'Przekątne: ':'Діагоналі: '):(pl?'Bok: ':'Сторона: '))+a.join(', ')+unit;
 }else if(type==='cuboid'){
 const [b,c,h]=a,x=60,y=205,w=168,H=108,dx=62,dy=-42;
 poly([[x,y],[x+w,y],[x+w,y-H],[x,y-H]]);poly([[x+w,y],[x+w+dx,y+dy],[x+w+dx,y+dy-H],[x+w,y-H]],'#deebf8');poly([[x,y-H],[x+w,y-H],[x+w+dx,y-H+dy],[x+dx,y-H+dy]],'#f6f9fd');line(x,y,x+dx,y+dy,blue,'5 4');line(x+dx,y+dy,x+w+dx,y+dy,blue,'5 4');line(x+dx,y+dy,x+dx,y+dy-H,blue,'5 4');text(x+w/2,y+22,b+unit);text(x+w+dx/2+12,y+dy/2+15,c+unit);text(x-8,y-H/2,h+unit,'end');notScale=true;desc=(pl?'Krawędzie: ':'Ребра: ')+a.join(', ')+unit;
 }else if(type==='pyramid'){
 const [b,h]=a,S=[190,25],O=[190,172],M=[160,210],A=[45,210],B=[275,210],C=[335,134],D=[105,134];
 poly([A,B,S]);poly([B,C,S],'#deebf8');line(...A,...D,blue,'5 4');line(...D,...C,blue,'5 4');line(...D,...S,blue,'5 4');line(...S,...O,green,'5 4');line(...O,...M,green);line(...S,...M,green);dot(...O);dot(...M);text(180,233,'a = '+b+unit);text(m.slant?162:201,m.slant?113:100,(m.slant?'l = ':'h = ')+h+unit,m.slant?'end':'start');text(201,167,'O','start');text(150,207,'M','end');text(190,16,'S');notScale=true;desc=(pl?'Bok podstawy: ':'Сторона основи: ')+b+unit+', '+(m.slant?'l':'h')+' = '+h+unit;
 }else if(type==='cone'||type==='coneSection'){
 const [b,c,d]=a,r=m.diameter?b/2:b,h=m.slant?Math.sqrt(c*c-r*r):c,s=Math.min(100/r,150/h),rx=Math.max(42,r*s),H=Math.max(52,h*s),y=202,top=y-H,ry=Math.min(19,rx*.19);notScale=rx!==r*s||H!==h*s;
 add('ellipse',{cx:180,cy:y,rx,ry,fill:'#edf4fd',stroke:blue,'stroke-width':2,'stroke-dasharray':'5 3'});poly([[180,top],[180-rx,y],[180+rx,y]]);add('path',{d:`M${180-rx} ${y} A${rx} ${ry} 0 0 0 ${180+rx} ${y}`,fill:'none',stroke:blue,'stroke-width':2});line(180,top,180,y,green,'5 3');line(m.diameter?180-rx:180,y,180+rx,y,green);right(180,y);text(180,y+ry+18,(m.diameter?'d = ':'r = ')+b+unit);if(m.slant){text(180+rx/2+12,(top+y)/2-6,'l = '+c+unit,'start');}else{text(165,(top+y)/2,'h = '+c+unit,'end');}if(type==='coneSection'){const t=d/c,sy=top+t*H,sr=t*rx;add('ellipse',{cx:180,cy:sy,rx:sr,ry:ry*t,fill:'#c6e7d4','fill-opacity':.6,stroke:green,'stroke-width':1.8});line(180,top,180,sy,green,'4 3');text(190,Math.max(19,(top+sy)/2),'d = '+d+unit,'start');}desc=(pl?'Dane stożka: ':'Дані конуса: ')+a.join(', ')+unit;
 }else if(type==='sphereSection'){
 const [R,given]=a,dist=m.given==='distance'?given:Math.sqrt(R*R-given*given),rr=m.given==='radius'?given:Math.sqrt(R*R-dist*dist),sc=90/R,cy=124,y=cy-dist*sc,rx=rr*sc;
 add('circle',{cx:180,cy,r:90,fill:'#edf4fd',stroke:blue,'stroke-width':2});add('ellipse',{cx:180,cy:y,rx,ry:Math.min(rx*.19,15),fill:'#c6e7d4','fill-opacity':.65,stroke:green,'stroke-width':1.8});line(180,cy,180,y,green,'4 3');line(180,y,180+rx,y,green);line(180,cy,180+rx,y,blue);dot(180,cy);dot(180,y);text(169,cy+17,'O','end');text(180+rx+5,y-7,'A','start');text(180-8,y-7,'H','end');text(180,237,`R = ${R}${unit}; ${m.given==='distance'?'OH':'HA'} = ${given}${unit}`);desc=`R = ${R}${unit}; ${m.given==='distance'?'OH':'HA'} = ${given}${unit}`;
 }else if(type==='statisticsBars'||type==='statisticsLine'){
 const isLine=type==='statisticsLine',{bottom,top,step}=statisticsTicks(a,m.divisions),L=52,R=335,T=43,B=205,X=i=>L+(i+.5)*(R-L)/a.length,Y=v=>B-(v-bottom)/(top-bottom)*(B-T);
 const palette=m.palette||['#315e9d','#16754a','#a46c24','#7954a0'];const heading=m.divisions?(pl?'Działki':'Поділки'):(m.unit||(pl?'Liczba':'Кількість'));
 text(L,16,heading,'start');if(m.divisions&&top<=100){for(let v=bottom;v<=top;v++){if(v%step!==0)add('line',{x1:L,y1:Y(v),x2:R,y2:Y(v),stroke:'#e8edf2','stroke-width':.45});}}for(let v=bottom;v<=top;v+=step){const y=Y(v);add('line',{x1:L,y1:y,x2:R,y2:y,stroke:'#d6e0e9','stroke-width':.8});text(L-6,y+4,String(v),'end');}line(L,T,L,B,ink);line(L,Y(0),R,Y(0),ink);
 if(isLine){add('polyline',{points:a.map((v,i)=>[X(i),Y(v)].join(',')).join(' '),fill:'none',stroke:blue,'stroke-width':2,'stroke-dasharray':'5 3'});a.forEach((v,i)=>{dot(X(i),Y(v));text(X(i),Y(v)-8,String(v));});}
 else{const w=Math.min(64,(R-L)/a.length*.58);a.forEach((v,i)=>{add('rect',{x:X(i)-w/2,y:Y(v),width:w,height:Y(0)-Y(v),fill:palette[i%palette.length],rx:2,'data-stat-value':v});text(X(i),Y(v)-7,String(v));});}
 m.labels.forEach((v,i)=>text(X(i),224,v));
 if(m.scale)text(180,245,(pl?'1 działka = ':'1 поділка = ')+m.scale+(pl?' uczn.':' учн.'));else if(m.total)text(180,245,(pl?'Razem: ':'Разом: ')+m.total);
 desc=isLine?(pl?'Temperatury w kolejnych porach dnia; linia łączy pomiary, nie oznacza przebiegu ciągłego.':'Послідовні вимірювання; лінія з’єднує точки, не задає неперервний перебіг.'):(pl?'Wykres słupkowy z danych zadania.':'Стовпчаста діаграма за даними умови.');
 }else if(type==='statisticsPie'){
 const colors=['#315e9d','#16754a','#d69435'],cx=100,cy=114,r=79,point=deg=>[cx+r*Math.sin(deg*Math.PI/180),cy-r*Math.cos(deg*Math.PI/180)];
 pieSlices(a).forEach(({start,end},i)=>{if(end<=start)return;const p=point(start),q=point(end);if(end-start>=360)add('circle',{cx,cy,r,fill:colors[i]});else add('path',{d:`M${cx} ${cy} L${p.join(' ')} A${r} ${r} 0 ${end-start>180?1:0} 1 ${q.join(' ')} Z`,fill:colors[i],stroke:'white','stroke-width':1.5,'data-sector-index':i});});
 m.labels.forEach((label,i)=>{const y=48+i*51;add('rect',{x:197,y:y-12,width:14,height:14,rx:2,fill:colors[i]});text(218,y,label,'start');if(m.givenLabels[i])text(218,y+18,m.givenLabels[i],'start');});if(m.total)text(180,231,(pl?'Razem: ':'Разом: ')+m.total);
 desc=pl?'Diagram kołowy; podpisano wyłącznie dane z treści.':'Кругова діаграма; підписано лише відомі величини з умови.';
 }else if(type==='statisticsTable'){
 const table=doc.createElement('table');table.className='mt680-data-table';const head=doc.createElement('thead'),body=doc.createElement('tbody');const row=(parent,tag,items)=>{const tr=doc.createElement('tr');items.forEach(v=>{const el=doc.createElement(tag);el.textContent=String(v);if(tag==='th')el.scope='col';tr.append(el);});parent.append(tr);};
 row(head,'th',[m.frequency?(pl?'Wartość':'Значення'):(pl?'Nr':'№'),m.frequency?(pl?'Liczebność':'Частота'):(pl?'Wartość':'Значення')]);a.forEach((v,i)=>row(body,'td',[m.labels[i],v]));table.append(head,body);fig.append(table);const cap=doc.createElement('figcaption');cap.textContent=pl?'Tabela danych z treści zadania.':'Таблиця даних з умови завдання.';fig.append(cap);return fig;
}else if(type==='exponentialGraph'||type==='logarithmicGraph'){
 drawGrowth(doc,svg,type,a[0],a[1],a[2]);desc=pl?'Fragment wykresu; linia przerywana oznacza asymptotę. Skale osi mogą być różne.':'Фрагмент графіка; штрихова лінія — асимптота. Масштаби осей можуть відрізнятися.';
}else if(type==='trigGraph'){
 drawTrig(doc,svg,m.fn,a[0],a[1]);desc=pl?'Fragment wykresu; oś pozioma w jednostkach π, linie przerywane to asymptoty.':'Фрагмент графіка; горизонтальна вісь у частках π, штрихові лінії — асимптоти.';
}else if(type==='quadraticGraph'||type==='linearGraph'){
 const [A,B,C]=a,{lo,hi,bottom,top,stepX,stepY}=graphWindow(a),left=63,rightEdge=340,upper=31,lower=211;
 const X=x=>left+(x-lo)/(hi-lo)*(rightEdge-left),Y=y=>lower-(y-bottom)/(top-bottom)*(lower-upper),f=x=>(A*x+B)*x+C;
 const tick=v=>String(Number(v.toPrecision(10))).replace('-','−');
 add('rect',{x:left,y:upper,width:rightEdge-left,height:lower-upper,fill:'#f7faff',stroke:'#c3cfda'});
 for(let j=Math.round(lo/stepX);j<=Math.round(hi/stepX);j++){const v=j*stepX,x=X(v);add('line',{x1:x,y1:upper,x2:x,y2:lower,stroke:'#d6e0e9','stroke-width':.8});text(x,lower+17,tick(v));}
 for(let j=Math.round(bottom/stepY);j<=Math.round(top/stepY);j++){const v=j*stepY,y=Y(v);add('line',{x1:left,y1:y,x2:rightEdge,y2:y,stroke:'#d6e0e9','stroke-width':.8});text(left-6,y+4,tick(v),'end');}
 if(lo<=0&&hi>=0)line(X(0),upper,X(0),lower,ink);if(bottom<=0&&top>=0)line(left,Y(0),rightEdge,Y(0),ink);
 const pts=Array.from({length:161},(_,i)=>{const x=lo+(hi-lo)*i/160;return [X(x),Y(f(x))];});
 add('polyline',{points:pts.map(p=>p.join(',')).join(' '),fill:'none',stroke:blue,'stroke-width':2.5,'stroke-linejoin':'round','data-function-curve':'',});
 text(rightEdge,244,'x');text(left-6,19,'y');desc=pl?'Fragment wykresu funkcji z treści zadania; skale osi mogą być różne.':'Фрагмент графіка функції з умови; масштаби осей можуть відрізнятися.';
}else return null;
svg.setAttribute('aria-label',desc);add('title',{},desc);fig.append(svg);const cap=doc.createElement('figcaption');cap.textContent=(type.endsWith('Graph')||type.startsWith('statistics'))?desc:notScale?(pl?'Schemat na podstawie danych (nie w skali).':'Схема за даними умови (не в масштабі).'):(pl?'Rysunek do danych z treści (schemat).':'Рисунок за даними умови (схема).');fig.append(cap);return fig;
}
const api={model,render,graphWindow,trigValue,trigSegments,explorer,growthValue,growthWindow,statisticsTicks,pieSlices};if(typeof module!=='undefined'&&module.exports)module.exports=api;else g.MTGeneratorDiagrams675=api;
})(typeof globalThis!=='undefined'?globalThis:this);
