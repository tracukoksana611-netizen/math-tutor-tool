from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
scenarios=[('ua','9','quadraticfn9','0','A',390,'quadraticGraph'),('ua','9','quadraticfn9','1','B',1280,'quadraticGraph'),('ua','9','quadraticfn9','2','B',390,'quadraticGraph'),('ua','9','quadraticfn9','5','A',390,'quadraticGraph'),('ua','10','functions10','0','A',390,'linearGraph'),('ua','10','functions10','4','B',390,'quadraticGraph'),('pl','L1','plfunctions1','0','B',390,'linearGraph'),('pl','L2','plquadratic2','0','C',390,'quadraticGraph'),('pl','T5','techreviewfunctions','0','A',1280,'linearGraph')]

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w,kind in scenarios:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}&mode=new';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.evaluate('''()=>{const g=window.MTGenerator527,build=g.build;let seed=677;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);g.build=(f,n,_r,ex)=>{const z=build(f,n,rng,ex);window.__tasks675=z.tasks;return z}}''')
  p.fill('#count','3');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for();assert p.locator('#tasks .mt675-diagram').count()==3
  assert p.locator('#tasks .g526question + .mt675-diagram + .mt589-notebook').count()==3
  assert p.locator(f'#tasks [data-diagram-type="{kind}"]').count()==3
  assert p.locator('#sheet .mt675-diagram').count()==3
  assert p.locator('#tasks [data-function-curve]').count()==3
  assert p.evaluate("Array.from(document.querySelectorAll('#tasks [data-function-curve]')).every(e=>Array.from(e.points).every(p=>p.x>=62.999 && p.x<=340.001 && p.y>=15.999 && p.y<=211.001))")
  p.click('#variantB');assert p.locator('#sheet .mt675-diagram').count()==6
  p.click('#previewSheet');assert p.locator('#sheet .mt675-diagram').first.is_visible()
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  bad=p.evaluate("Array.from(document.querySelectorAll('#tasks .mt675-diagram svg text')).map(e=>{const b=e.getBBox();return {t:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}}).filter(b=>b.x< -1||b.x+b.w>361||b.y< -1||b.y+b.h>251)");assert not bad,bad
  p.locator('#tasks .mt675-diagram').first.screenshot(path=f'/tmp/v677/{lang}-{topic}-{level}-{w}.png')
  print('PASS',lang,grade,topic,unit,level,w,kind,flush=True);c.close()
 b.close()
