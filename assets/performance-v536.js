/* V536: route-specific SPA startup, optional offline package. */
(function(global){'use strict';
const base='/math-tutor-tool/';
function needsBundle(url){const p=url.pathname,mode=url.searchParams.get('mode')||'home';return ![base,base.slice(0,-1),base+'index.html'].includes(p)||!['home','school','games'].includes(mode);}
if(typeof module!=='undefined'&&module.exports){module.exports={needsBundle};return;}
const d=global.document,url=new URL(global.location.href),pl=url.searchParams.get('lang')==='pl';
const tr=(ua,pol)=>pl?pol:ua;
if(needsBundle(url)){
 const s=d.createElement('script');s.type='module';s.crossOrigin='anonymous';s.src=base+'assets/index-v325-layout.js';
 s.onerror=()=>{const r=d.getElementById('root');if(r){const p=d.createElement('p');p.textContent=tr('Не вдалося завантажити НМТ. Перевірте з’єднання й оновіть сторінку.','Nie udało się załadować NMT. Sprawdź połączenie i odśwież stronę.');r.append(p);}};d.head.append(s);
}
if(needsBundle(url)||!('serviceWorker' in navigator))return;
let registration;
function register(){if(!registration)registration=navigator.serviceWorker.register(base+'sw.js',{scope:base,updateViaCache:'none'}).catch(()=>null);return registration;}
if(d.readyState==='complete')register();else global.addEventListener('load',register,{once:true});
function init(){if(needsBundle(url)||url.searchParams.get('mode')==='games'&&url.searchParams.get('legacy')!=='1')return;const panel=d.createElement('div');panel.id='mt-offline536';panel.style.cssText='max-width:1080px;margin:12px auto;padding:10px 16px;box-sizing:border-box;font:14px/1.5 system-ui;display:flex;flex-wrap:wrap;gap:8px;align-items:center';const button=d.createElement('button');button.type='button';button.textContent=tr('Завантажити офлайн-пакет','Pobierz pakiet offline');button.style.cssText='font:inherit;padding:9px 14px;min-height:44px;border:1px solid #769e96;border-radius:10px;background:#fff;color:#245e50;cursor:pointer';const status=d.createElement('span');status.setAttribute('role','status');status.textContent=tr('Уроки кешуються під час відвідування; пакет матеріалів — за бажанням.','Lekcje są zapisywane podczas odwiedzin; pakiet materiałów jest opcjonalny.');panel.append(button,status);d.body.append(panel);
 button.onclick=async()=>{button.disabled=true;status.textContent=tr('Підготовка…','Przygotowanie…');try{const reg=await register();if(!reg)throw Error('registration');const ready=await Promise.race([navigator.serviceWorker.ready,new Promise((_,reject)=>setTimeout(()=>reject(Error('timeout')),15000))]);const worker=ready.active;if(!worker)throw Error('worker');const channel=new MessageChannel();let timer;const finish=()=>{clearTimeout(timer);channel.port1.close();button.disabled=false;};const reset=()=>{clearTimeout(timer);timer=setTimeout(()=>{status.textContent=tr('Немає відповіді. Спробуйте повторно.','Brak odpowiedzi. Spróbuj ponownie.');finish()},45000)};channel.port1.onmessage=e=>{const m=e.data;if(m.type==='OFFLINE_PROGRESS'){status.textContent=`${m.done}/${m.total} · ${tr('помилки','błędy')}: ${m.failed}`;reset();}else if(m.type==='OFFLINE_DONE'){status.textContent=m.failed?tr(`Завантажено ${m.total-m.failed}/${m.total}. Повторіть для решти.`,`Pobrano ${m.total-m.failed}/${m.total}. Ponów dla pozostałych.`):tr('Офлайн-пакет завантажено. Зовнішні відео потребують інтернету.','Pakiet offline pobrany. Filmy zewnętrzne wymagają internetu.');finish();}else{status.textContent=tr('Завантаження недоступне або вже триває.','Pobieranie niedostępne lub już trwa.');finish();}};reset();worker.postMessage({type:'DOWNLOAD_OFFLINE'},[channel.port2]);}catch(_){status.textContent=tr('Не вдалося підключити офлайн-режим.','Nie udało się uruchomić trybu offline.');button.disabled=false;}};
}
if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',init,{once:true});else init();
})(typeof window==='undefined'?globalThis:window);
