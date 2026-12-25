/* V498: Load optional lesson games only on explicit request. */
(()=>{'use strict';
 const host=document.getElementById('game');
 if(!host||host.dataset.mtLazyGames==='1')return;
 const script=document.currentScript;
 const base=new URL('../assets/',document.baseURI);
 const files=['game-quest-v406.js','memory-v411.js','loto-v412.js'];
 if(script?.dataset.geometry==='1')files.push('geometry-game-v413.js');
 host.dataset.mtLazyGames='1';
 const pl=document.documentElement.lang==='pl',T=(a,b)=>pl?b:a;
 const make=(tag,txt)=>{const el=document.createElement(tag);el.textContent=txt;return el;};
 const title=make('h2',T('3. Математичні ігри','3. Gry matematyczne'));
 const desc=make('p',T('Відкрий квест, меморі та лото, коли будеш готовий грати.','Otwórz wyprawę, memory i lotto, kiedy chcesz zagrać.'));
 const start=make('button',T('Відкрити ігри','Otwórz gry'));start.type='button';start.id='mt-load-games';
 const status=make('p','');status.id='mt-game-load-status';status.setAttribute('role','status');status.hidden=true;
 const retry=make('button',T('Повторити завантаження','Ponów ładowanie'));retry.type='button';retry.hidden=true;
 const notice=document.createElement('div');notice.id='mt-game-load-notice';notice.hidden=true;notice.append(status,retry);host.before(notice);
 const originals=[...host.childNodes];host.replaceChildren(title,desc,start);
 let next=0,busy=false;
 function load(file){return new Promise((resolve,reject)=>{const el=document.createElement('script');el.src=new URL(file,base).href;el.async=false;el.onload=resolve;el.onerror=()=>{el.remove();reject(new Error(file));};document.head.append(el);});}
 async function open(){
  if(busy||next===files.length)return;busy=true;start.disabled=true;retry.hidden=true;notice.hidden=false;status.hidden=false;
  host.setAttribute('aria-busy','true');status.textContent=T('Завантажуємо ігри…','Ładowanie gier…');
  try{
   while(next<files.length){await load(files[next]);next++;}
   if(!host.classList.contains('quest406'))throw new Error('quest not initialized');
   notice.remove();host.dataset.mtGamesReady='1';
   const heading=host.querySelector('h2');if(heading){heading.tabIndex=-1;heading.focus({preventScroll:true});}
  }catch(err){
   status.textContent=T('Не вдалося завантажити всі ігри. Спробуй ще раз.','Nie udało się załadować wszystkich gier. Spróbuj ponownie.');
   if(next===files.length){host.replaceChildren(...originals);status.textContent=T('Доступна базова гра уроку.','Podstawowa gra jest dostępna.');}
   else{retry.hidden=false;start.disabled=false;}
  }finally{busy=false;host.removeAttribute('aria-busy');}
 }
 start.addEventListener('click',open);retry.addEventListener('click',open);
})();
