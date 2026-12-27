from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
scenarios=[('ua','10','trigfunctions10','2','A',390,'sin'),('ua','10','trigfunctions10','2','B',1280,'tan'),('ua','10','trigfunctions10','2','D',390,'cos2'),('ua','10','trigcircle10','0','A',390,None),('pl','L2','pll2-trigreduce','0','A',390,None),('pl','T3','plt3-trigparam','0','B',1280,None)]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w,kind in scenarios:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}&mode=new';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.evaluate('''()=>{const g=window.MTGenerator527,build=g.build;let seed=678;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);g.build=(f,n,_r,ex)=>build(f,n,rng,ex)}''')
  p.fill('#count','3');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for();assert p.locator('#tasks .mt678-explorer').count()==3
  if kind:
   assert p.locator('#tasks [data-diagram-type=trigGraph]').count()==3
   assert p.locator('#tasks .g526question + .mt675-diagram + .mt589-notebook').count()==3
   assert p.locator('#sheet [data-diagram-type=trigGraph]').count()==3
   p.click('#variantB');assert p.locator('#sheet [data-diagram-type=trigGraph]').count()==6
  else:assert p.locator('#tasks [data-diagram-type=trigGraph]').count()==0
  assert p.locator('#sheet .mt678-explorer').count()==0
  e=p.locator('#tasks .mt678-explorer').first;e.locator('summary').click();e.locator('input[type=range]').wait_for()
  def set_angle(n):e.locator('input[type=range]').evaluate('(e,n)=>{e.value=n;e.dispatchEvent(new Event("input",{bubbles:true}))}',n)
  for n in [90,-90,0,180,360,45,-45]:
   set_angle(n);txt=e.locator('.mt678-values').inner_text();assert f'α = {n}°' in txt
   if n in [90,-90]:assert ('tg = nie istnieje' if lang=='pl' else 'tg = не існує') in txt
   if n in [0,180,360]:assert ('ctg = nie istnieje' if lang=='pl' else 'ctg = не існує') in txt
  for fn in ['sin','cos','tan','cot']:
   e.locator('select').select_option(fn);assert e.locator('[data-function-curve]').count()>0
   set_angle(90 if fn=='tan' else 0 if fn=='cot' else 45)
   assert e.locator('[data-trig-marker]').count()==(0 if fn in ['tan','cot'] else 1)
  set_angle(135);e.locator('select').select_option('sin');assert e.locator('[data-trig-marker]').count()==1
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  bad=e.evaluate("e=>Array.from(e.querySelectorAll('svg text')).map(e=>{const b=e.getBBox();return {t:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}}).filter(b=>b.x< -1||b.x+b.w>361||b.y< -1||b.y+b.h>251)");assert not bad,bad
  e.screenshot(path=f'/tmp/v678/{lang}-{topic}-{level}-{w}.png')
  print('PASS',lang,grade,topic,unit,level,w,kind,flush=True);c.close()
 b.close()
