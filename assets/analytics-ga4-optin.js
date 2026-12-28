/* Math Tutor Tool: opt-in GA4, no Google analytics requests before consent. */
(() => {
  'use strict';
  const ID = 'G-1JRS6V6X86';
  const BASE = '/math-tutor-tool/';
  const KEY = 'math-tutor-tool:analytics-consent:v1';
  const PREFIX = 'mt683';
  const TTL = 180 * 86400000;
  if (window.__mtGA4Initialized || window.top !== window.self ||
      location.hostname !== 'tracukoksana611-netizen.github.io' ||
      !location.pathname.startsWith(BASE) ||
      location.pathname.startsWith(BASE + 'teacher/') ||
      location.pathname === BASE + 'analytics-privacy.html') return;
  window.__mtGA4Initialized = true;
  const disable = 'ga-disable-' + ID;
  window[disable] = true;
  let started = false, panel, settings;
  const read = () => {
    try {
      const v = JSON.parse(localStorage.getItem(KEY));
      return v && ['yes', 'no'].includes(v.choice) && Number.isFinite(v.at) &&
        Date.now() >= v.at && Date.now() - v.at < TTL ? v.choice : null;
    } catch { return null; }
  };
  const save = choice => { try { localStorage.setItem(KEY, JSON.stringify({choice, at: Date.now()})); return true; } catch { return false; } };
  const cleanCookies = () => {
    try {
      for (const part of document.cookie.split(';')) {
        const name = part.split('=')[0].trim();
        if (name.startsWith(PREFIX + '_ga')) {
          for (const path of [BASE, '/']) {
            document.cookie = name + '=; Max-Age=0; Path=' + path + '; SameSite=Lax; Secure';
          }
        }
      }
    } catch {}
  };
  // Only public lesson paths and explicitly allowed navigation values, never free-text input.
  const safePage = () => {
    const path = location.pathname;
    const rel = path.slice(BASE.length);
    const known = /^(?:index\.html|algebra|geometry|past-nmt(?:\/|$)|topics\/\d+|(?:school|theory)\/[a-zA-Z0-9_-]+\.html|nmt-2026\.html|nmt-viewer\.html)$/.test(rel) || !rel;
    const url = new URL(known ? path : BASE, location.origin);
    const q = new URLSearchParams(location.search);
    const mode = q.get('mode');
    const lang = q.get('lang');
    const grade = q.get('grade');
    if (['home','school','nmt','games'].includes(mode)) url.searchParams.set('mode',mode);
    if (['ua','pl'].includes(lang)) url.searchParams.set('lang',lang);
    if (/^(?:[5-9]|10|11|L[1-4]|T[1-5])$/.test(grade || '')) url.searchParams.set('grade',grade);
    return {page_location: url.href, page_title: 'Math Tutor Tool — ' + (mode && ['home','school','nmt','games'].includes(mode) ? mode : (known ? rel || 'home' : 'home')), page_referrer: ''};
  };
  function start() {
    if (started || window[disable] === false) return;
    started = true;
    window[disable] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function(){window.dataLayer.push(arguments);};
    window.gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    window.gtag('consent','update',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    window.gtag('js',new Date());
    window.gtag('config',ID,{...safePage(),send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false,cookie_prefix:PREFIX,cookie_path:BASE,cookie_domain:'none',cookie_expires:7776000,cookie_update:false});
    window.gtag('event','page_view',{...safePage(),send_to:ID});
    const tag = document.createElement('script');
    tag.async = true;
    tag.referrerPolicy = 'no-referrer';
    tag.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.append(tag);
  }
  function stop() {
    window[disable] = true;
    cleanCookies();
  }
  function choose(choice) {
    const persisted = save(choice);
    if (choice === 'yes') { if (started && window[disable] && persisted) { location.reload(); return; } start(); }
    else { stop(); if (started && persisted) { location.reload(); return; } }
    panel.hidden = true;
    settings.focus();
  }
  const words = {
    ua: {title:'Необов’язкова статистика', body:'Дозволити Google Analytics вимірювати відвідування та популярність навчальних сторінок? Google отримуватиме дані про перегляди, пристрій і cookie-ідентифікатори. Рекламні сигнали вимкнено. Без згоди аналітика не завантажується, а всі уроки залишаються доступними. Якщо ти неповнолітній, обери «Не дозволяти» або звернись до батьків чи опікуна.', yes:'Дозволити', no:'Не дозволяти', settings:'Налаштування аналітики', policy:'Про конфіденційність Google'},
    pl: {title:'Opcjonalne statystyki', body:'Czy zezwalasz Google Analytics na pomiar odwiedzin i popularności materiałów? Google otrzyma dane o odsłonach, urządzeniu i identyfikatorach cookies. Sygnały reklamowe są wyłączone. Bez zgody analityka się nie ładuje, a wszystkie lekcje pozostają dostępne. Jeśli jesteś osobą niepełnoletnią, wybierz „Nie zezwalam” lub zwróć się do rodzica albo opiekuna.', yes:'Zezwalam', no:'Nie zezwalam', settings:'Ustawienia analityki', policy:'Prywatność Google'}
  };
  const language = () => document.documentElement.lang === 'pl' || new URLSearchParams(location.search).get('lang') === 'pl' || document.getElementById('mt-global-nav')?.dataset.lang === 'pl' ? 'pl' : 'ua';
  function mount() {
    if (!document.body || document.getElementById('mt-ga4-consent')) return;
    const host = document.createElement('div'); host.id = 'mt-ga4-consent';
    const shadow = host.attachShadow({mode:'open'});
    shadow.innerHTML = `<style>
      :host{all:initial;position:fixed;bottom:12px;left:12px;z-index:2147483000;color:#17233b;font:14px/1.5 system-ui,sans-serif;max-width:calc(100vw - 24px)}
      [hidden]{display:none!important} button,a{font:inherit} button{cursor:pointer;color:#17233b;background:#fff;border:1px solid #8794aa;border-radius:8px;padding:8px 12px;min-height:40px} button:focus-visible,a:focus-visible{outline:3px solid #2563eb;outline-offset:3px} .settings{font-size:12px;min-height:34px;box-shadow:0 2px 8px #0002} section{width:min(390px,calc(100vw - 56px));max-height:calc(100dvh - 70px);overflow:auto;background:#fff;border:1px solid #cbd5e1;border-radius:14px;padding:16px;margin-bottom:8px;box-shadow:0 6px 26px #0003} h2{margin:0 0 6px;font-size:17px} p{margin:0 0 10px} a{color:#174ea6} .buttons{display:flex;gap:8px;margin-top:12px} .buttons button{flex:1;background:#f8fafc;font-weight:600} @media print{:host{display:none!important}}
      </style><section role="region" aria-labelledby="mt-ga4-title"><h2 id="mt-ga4-title"></h2><p></p><a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer"></a><div class="buttons"><button type="button" class="no"></button><button type="button" class="yes"></button></div></section><button type="button" class="settings" aria-expanded="false"></button>`;
    panel = shadow.querySelector('section'); settings = shadow.querySelector('.settings');
    function labels(){const w=words[language()];shadow.querySelector('h2').textContent=w.title;shadow.querySelector('p').textContent=w.body;shadow.querySelector('a').textContent=w.policy;shadow.querySelector('.yes').textContent=w.yes;shadow.querySelector('.no').textContent=w.no;settings.textContent=w.settings;}
    labels();
    const choice = read(); panel.hidden = choice !== null;
    settings.setAttribute('aria-expanded',String(!panel.hidden));
    settings.addEventListener('click',()=>{labels();panel.hidden=!panel.hidden;settings.setAttribute('aria-expanded',String(!panel.hidden));});
    for (const v of ['yes','no']) shadow.querySelector('.'+v).addEventListener('click',()=>{choose(v);settings.setAttribute('aria-expanded','false');});
    document.body.append(host);
    if (choice === 'yes') start(); else stop();
    window.addEventListener('storage',e=>{if(e.key!==KEY&&e.key!==null)return;const next=read();if(next!=='yes'){stop();if(started){location.reload();return;}}else if(!started){start();}panel.hidden=next!==null;settings.setAttribute('aria-expanded',String(!panel.hidden));});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded',mount,{once:true}); else mount();
})();
