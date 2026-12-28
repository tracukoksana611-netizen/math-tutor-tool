from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
css='\n'.join((root/'assets'/f).read_text() for f in ['typography-v504.css','workbook-v589.css'])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in [320,390,1280]:
  for lang in ['ua','pl']:
   p=b.new_page(viewport={'width':w,'height':900});p.set_content('<meta name="viewport" content="width=device-width,initial-scale=1"><style>'+css+'</style><div class="g526question">'+('Обчисли значення виразу' if lang=='ua' else 'Oblicz wartość wyrażenia')+'</div><div class="mt589-notebook"><div class="mt589-tools"><span class="mt589-title">'+('Зошит' if lang=='ua' else 'Zeszyt')+'</span>'+''.join('<button class="mt589-button">'+t+'</button>' for t in (['Перо','Гумка','Очистити','Збільшити'] if lang=='ua' else ['Pióro','Gumka','Wyczyść','Powiększ']))+'</div><div class="mt589-paper"></div></div><div id="studio521"><div id="key"><div>1. 12</div><div>2. 24</div></div><button>OK</button></div>')
   assert p.locator('.mt589-button').evaluate_all('(es)=>es.every(e=>e.getBoundingClientRect().height>=44 && getComputedStyle(e).fontSize==="14px")')
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   assert p.locator('#key > div').first.evaluate('e=>getComputedStyle(e).display')=='block'
   p.emulate_media(media='print');assert not p.locator('.mt589-tools').is_visible();p.close();print('PASS',lang,w)
 b.close()
