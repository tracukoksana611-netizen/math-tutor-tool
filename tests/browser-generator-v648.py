"""Local Chromium: repaired routes and explicit shortage in real UI."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
scenarios=[('ua','6','divisibility','3','A',390,True),('pl','8','statistics9','1','D',1280,True),('pl','L2','pll2-radians','0','C',390,True),('ua','10','ua10-stereoaxioms','0','B',1280,True),('ua','8','quadratic8','4','A',390,False)]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w,capacity in ([scenarios[int(sys.argv[1])]] if len(sys.argv)>1 else scenarios):
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  assert 'A/B/C/D' in p.locator('#availability').inner_text()
  p.evaluate("""()=>{const g=window.MTGenerator527,build=g.build;let seed=648;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);g.build=(f,n,_r,ex)=>{const z=build(f,n,rng,ex);window.__v648Tasks=z.tasks;return z};window.__v648Pair=(f,a)=>{const b=build(f,40,rng,a.map(x=>x.q)).tasks;return b.length};}""")
  p.fill('#count','4' if capacity else '40');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for()
  n=p.locator('#tasks > li').count();assert n==4 if capacity else 0<n<40,(topic,n)
  if capacity:
   answer=p.evaluate('String(window.__v648Tasks[0].a)');p.locator('#tasks input').first.fill('garbage');p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='no'
   p.locator('#tasks input').first.fill(answer);p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='yes'
   p.locator('#tasks details').nth(1).evaluate('(el)=>el.open=true');latex(p);p.wait_for_timeout(200);assert p.locator('#tasks .mt551-tex mjx-container svg').count()>0
   p.click('#variantB');assert ('готовий' if lang=='ua' else 'gotowa') in p.locator('#variantStatus').inner_text();assert p.locator('#tasks .mt589-notebook').count()==4
  else:
   assert 'Запитано 40' in p.locator('#notice').inner_text();p.click('#variantB');assert 'Варіант A збережено' in p.locator('#variantStatus').inner_text();assert 'ширший' in p.locator('#variantStatus').inner_text();assert p.locator('#tasks > li').count()==n
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  p.locator('#result').scroll_into_view_if_needed();p.screenshot(path=f'/mnt/data/V648-{topic}-{unit}-{w}.png');print('PASS',grade,topic,unit,level,w,'tasks',n,'capacity',capacity,flush=True);c.close()
 b.close()
