"""Local isolated Chromium testing; no public-site navigation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w in [('ua', '10', 'spaceangles10', '1', 'D', 390), ('ua', '10', 'perpendicular10', '0', 'B', 1280), ('ua', '11', 'prisms11', '1', 'D', 390), ('ua', '11', 'pyramids11', '1', 'A', 1280), ('ua', '11', 'cylinder11', '0', 'D', 390), ('ua', '11', 'cones11', '1', 'C', 1280), ('ua', '11', 'balls11', '0', 'A', 390), ('ua', '11', 'sections11', '1', 'C', 1280)]:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.evaluate("""()=>{const g=window.MTGenerator527,build=g.build;g.build=(...args)=>{const z=build(...args);window.__v588Tasks=z.tasks;return z}}""");p.fill('#count','4');p.click('#generate');assert p.locator('#tasks > li').count()==4
  answer=p.evaluate('String(window.__v588Tasks[0].a)');print('key',answer,flush=True)
  # The answer key is a list of bare answer values before the local math renderer runs.
  assert answer,answer
  p.locator('#tasks input').first.fill('garbage');p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='no'
  p.locator('#tasks input').first.fill(answer);p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='yes'
  p.locator('#tasks details').nth(1).evaluate('(el)=>el.open=true');latex(p);p.wait_for_timeout(400);assert p.locator('#tasks .mt551-tex mjx-container svg').count()>0
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  p.locator('#result').scroll_into_view_if_needed();p.screenshot(path=f'/mnt/data/V588-{topic}-{unit}-{w}.png');print('PASS',grade,topic,unit,level,w,flush=True);c.close()
 b.close()
