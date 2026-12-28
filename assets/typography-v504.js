/* V504 — local typography preference; no lesson-content mutations. */
(function(global){'use strict';
const key='mt-typography-v504', modes=['compact','standard','large'];
const valid=v=>modes.includes(v)?v:'standard';
function read(storage){try{return valid(storage.getItem(key))}catch{return 'standard'}}
function scope(path){return /\/(?:school|teacher|theory)\/[^/]+\.html$/.test(path)?'static':/\/nmt-viewer\.html$/.test(path)?'viewer':/\/nmt-2026\.html$/.test(path)?'static':'shell'}
if(typeof module!=='undefined'&&module.exports){module.exports={valid,scope,read,key};return;}
const d=global.document,h=d.documentElement;let storage;try{storage=global.localStorage}catch{}let current=read(storage),bar=null;
h.dataset.mtFontScope=scope(global.location.pathname);h.dataset.mtFont=current;
function lang(){const navLang=d.getElementById('mt-global-nav')?.dataset.lang;if(navLang==='pl'||navLang==='ua')return navLang;return h.lang==='pl'||(h.dataset.mtFontScope==='shell'&&new URLSearchParams(global.location.search).get('lang')==='pl')?'pl':'ua'}
function render(){h.dataset.mtFont=current;if(!bar)return;const pl=lang()==='pl';bar.querySelector('span').textContent=pl?'Rozmiar tekstu:':'Розмір тексту:';bar.setAttribute('aria-label',pl?'Rozmiar tekstu':'Розмір тексту');const labels=pl?['Mniejszy','Standard','Większy']:['Менше','Стандарт','Більше'];for(const [i,b] of [...bar.querySelectorAll('button')].entries()){b.textContent=labels[i];b.setAttribute('aria-pressed',String(modes[i]===current));}}
function set(v){current=valid(v);try{storage.setItem(key,current)}catch{}render()}
function init(){if(global.top!==global.self)return;if(d.getElementById('mt-type504'))return;bar=d.createElement('div');bar.id='mt-type504';bar.setAttribute('role','group');bar.append(d.createElement('span'));for(const mode of modes){const b=d.createElement('button');b.type='button';b.dataset.font=mode;b.addEventListener('click',()=>set(mode));bar.append(b)}const nav=d.getElementById('mt-global-nav');if(nav)nav.after(bar);else d.body.prepend(bar);render();const observer=new MutationObserver(render);observer.observe(h,{attributes:true,attributeFilter:['lang']});if(nav)observer.observe(nav,{attributes:true,attributeFilter:['data-lang']});}
global.addEventListener('storage',e=>{if(e.key===key||e.key===null){current=read(storage);render()}});
if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',init,{once:true});else init();
})(typeof window==='undefined'?globalThis:window);

/* MT-GA4-OPT-IN: shared loader, no remote analytics before consent. */
(function(){
  if(typeof document==='undefined'||typeof window==='undefined'||window.top!==window.self)return;
  if(location.hostname!=='tracukoksana611-netizen.github.io'||!location.pathname.startsWith('/math-tutor-tool/')||location.pathname.startsWith('/math-tutor-tool/teacher/'))return;
  if(document.querySelector('script[data-mt-ga4-loader]'))return;
  const s=document.createElement('script');s.src='/math-tutor-tool/assets/analytics-ga4-optin.js';s.defer=true;s.dataset.mtGa4Loader='1';document.head.append(s);
})();
