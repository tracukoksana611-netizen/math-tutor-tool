from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
scenarios=[('ua','5','ua-curriculum','bars','A',390,'statisticsBars'),('ua','5','ua-curriculum','bars','D',1280,'statisticsBars'),('ua','6','ua-curriculum','pie','A',390,'statisticsPie'),('ua','6','ua-curriculum','pie','C',390,'statisticsPie'),('ua','6','ua-curriculum','pie','D',1280,'statisticsPie'),('pl','6','pl-curriculum','charts','C',390,'statisticsLine'),('pl','6','pl-curriculum','charts','B',1280,'statisticsBars'),('ua','9','statistics9','4','C',390,'statisticsTable'),('pl','8','statistics9','5','C',390,'statisticsBars'),('pl','L3','plstats3','0','D',390,'statisticsTable'),('ua','9','statistics9','4','D',390,None)]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w,kind in scenarios:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}&mode=new';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.evaluate('''()=>{const g=window.MTGenerator527,build=g.build;let seed=680;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);g.build=(f,n,_r,ex)=>build(f,n,rng,ex)}''')
  p.fill('#count','3');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for()
  if kind:
   assert p.locator(f'#tasks [data-diagram-type={kind}]').count()==3
   assert p.locator('#tasks .g526question + .mt675-diagram + .mt589-notebook').count()==3
   assert p.locator(f'#sheet [data-diagram-type={kind}]').count()==3
   p.click('#variantB');assert p.locator(f'#sheet [data-diagram-type={kind}]').count()==6
   figures=p.locator(f'#tasks [data-diagram-type={kind}]');f=figures.first
   if kind=='statisticsTable':
    assert f.locator('thead th').count()==2;assert f.locator('tbody tr').count()>=2
   else:
    bad=figures.evaluate_all("es=>es.flatMap(e=>Array.from(e.querySelectorAll('svg text')).map(e=>{const b=e.getBBox();return {t:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}})).filter(b=>b.x< -1||b.x+b.w>361||b.y< -1||b.y+b.h>251)");assert not bad,bad
    if kind=='statisticsPie':assert f.locator('[data-sector-index]').count()>=2
    if kind=='statisticsLine':assert f.locator('polyline').count()==1
    if kind=='statisticsBars':assert f.locator('[data-stat-value]').count()>=1
   f.screenshot(path=f'/tmp/v680/{lang}-{topic}-{unit}-{level}-{w}.png')
  else:assert p.locator('#tasks .mt675-diagram').count()==0
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  print('PASS',lang,grade,topic,unit,level,w,kind,flush=True);c.close()
 b.close()
