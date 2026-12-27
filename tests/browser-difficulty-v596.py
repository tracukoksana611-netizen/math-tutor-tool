"""Local isolated Chromium testing; no public-site navigation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 scenarios=[('pl','L1','pll1-abspr','0','C',390),('pl','T2','plt2-vieteparam','0','D',1280),('pl','L2','pll2-polyineq','0','D',390),('pl','T2','plt2-rationalineq','0','C',1280),('pl','L2','pll2-nonlinear','0','D',390),('pl','T3','plt3-absgraph','0','D',1280),('pl','L1','plalgebra1','2','C',390)]
 for lang,grade,topic,unit,level,w in ([scenarios[int(sys.argv[1])]] if len(sys.argv)>1 else scenarios):
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.evaluate("""()=>{const g=window.MTGenerator527,build=g.build;g.build=(...args)=>{const z=build(...args);window.__v596Tasks=z.tasks;return z}}""");p.fill('#count','4');p.click('#generate');assert p.locator('#tasks > li').count()==4; p.locator('#tasks .mt589-notebook').first.wait_for(); assert p.locator('#tasks .mt589-notebook').count()==4
  answer=p.evaluate('String(window.__v596Tasks[0].a)');print('key',answer,flush=True)
  # The answer key is a list of bare answer values before the local math renderer runs.
  assert answer,answer
  p.locator('#tasks input').first.fill('garbage');p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='no'
  p.locator('#tasks input').first.fill(answer);p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='yes'
  p.locator('#tasks details').nth(1).evaluate('(el)=>el.open=true');latex(p);p.wait_for_timeout(400);assert p.locator('#tasks .mt551-tex mjx-container svg').count()>0
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  p.locator('#result').scroll_into_view_if_needed();p.screenshot(path=f'/mnt/data/V596-{topic}-{unit}-{w}.png');print('PASS',grade,topic,unit,level,w,flush=True);c.close()
 b.close()
