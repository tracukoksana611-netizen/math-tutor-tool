"""Local Chromium: changed solution rendering, no production requests."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
scenarios=[('ua','10','power10','2','A',390),('ua','10','roots10','1','B',1280),('pl','L4','pll4-totalprob','0','B',390),('pl','T3','plt3-vectors','0','C',1280)]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w in ([scenarios[int(sys.argv[1])]] if len(sys.argv)>1 else scenarios):
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.fill('#count','4');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for();assert p.locator('#tasks > li').count()==4
  detail=p.locator('#tasks > li').first.locator('details').nth(1);detail.evaluate('(el)=>el.open=true');latex(p);detail.locator('.mt551-tex mjx-container svg').first.wait_for();p.wait_for_timeout(200)
  assert detail.locator('[data-mml-node="merror"]').count()==0
  assert not err,err
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),p.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  detail.screenshot(path=f'/mnt/data/V653-{topic}-{w}.png');print('PASS',topic,level,w,'solution SVGs',detail.locator('mjx-container svg').count(),flush=True);c.close()
 b.close()
