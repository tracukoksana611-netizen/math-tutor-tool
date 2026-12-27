from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
scenarios=[('ua','11','exponential11','0','A',390,'exponentialGraph'),('ua','11','exponential11','0','B',1280,'exponentialGraph'),('ua','11','logarithm11','0','C',390,'logarithmicGraph'),('pl','L3','plexp3','1','B',1280,'logarithmicGraph'),('pl','T5','techreviewfunctions','2','C',390,'exponentialGraph'),('ua','11','exponential11','0','D',390,None)]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w,kind in scenarios:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}&mode=new';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.evaluate('''()=>{const g=window.MTGenerator527,build=g.build;let seed=679;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);g.build=(f,n,_r,ex)=>build(f,n,rng,ex)}''')
  p.fill('#count','3');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for();assert p.locator('#tasks .mt679-explorer').count()==3
  if kind:
   assert p.locator(f'#tasks [data-diagram-type={kind}]').count()==3
   assert p.locator('#tasks .g526question + .mt675-diagram + .mt589-notebook').count()==3
   assert p.locator(f'#sheet [data-diagram-type={kind}]').count()==3
   p.click('#variantB');assert p.locator(f'#sheet [data-diagram-type={kind}]').count()==6
  else:assert p.locator('#tasks .mt675-diagram').count()==0
  assert p.locator('#sheet .mt679-explorer').count()==0
  e=p.locator('#tasks .mt679-explorer').first;e.locator('summary').click();e.locator('select').first.wait_for();fn=e.locator('select').nth(0);bs=e.locator('select').nth(1)
  for t in ['exponentialGraph','logarithmicGraph']:
   fn.select_option(t)
   for a in ['0.2','0.3333333333333333','0.5','2','3','5']:
    bs.select_option(a);txt=e.locator('.mt678-values').inner_text();assert ('y = 0' if t=='exponentialGraph' else 'x = 0') in txt
    assert ('зростає' if float(a)>1 else 'спадає') in txt if lang=='ua' else ('rosnąca' if float(a)>1 else 'malejąca') in txt
    assert e.locator('[data-function-curve]').count()==1;assert e.locator('[data-asymptote]').get_attribute('data-asymptote')==('y' if t=='exponentialGraph' else 'x')
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  bad=e.evaluate("e=>Array.from(e.querySelectorAll('svg text')).map(e=>{const b=e.getBBox();return {t:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}}).filter(b=>b.x< -1||b.x+b.w>361||b.y< -1||b.y+b.h>251)");assert not bad,bad
  e.screenshot(path=f'/tmp/v679/{lang}-{topic}-{level}-{w}.png');print('PASS',lang,grade,topic,unit,level,w,kind,flush=True);c.close()
 b.close()
