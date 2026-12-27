"""Local isolated Chromium testing; no public-site navigation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for grade,topic,unit,level,w in [('9', 'arithmeticprogression9', '4', 'C', 390), ('9', 'geometricprogression9', '5', 'D', 1280), ('9', 'systems9', '2', 'C', 390), ('9', 'systems9', '5', 'C', 1280), ('9', 'quadraticfn9', '1', 'C', 390), ('9', 'quadraticfn9', '5', 'D', 1280)]:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang=ua&grade={grade}&topic={topic}&unit={unit}&level={level}';p.set_content(prepared('school/generator.html',q,{'lang':'ua','ua':grade,'pl':'7'}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang','ua'),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.fill('#count','4');p.click('#generate');assert p.locator('#tasks > li').count()==4
  answer=p.locator('#key > li').first.text_content().strip();print('key',answer,flush=True)
  # The answer key is a list of bare answer values before the local math renderer runs.
  assert answer.lstrip('-−').isdigit(),answer
  p.locator('#tasks input').first.fill('garbage');p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='no'
  p.locator('#tasks input').first.fill(answer);p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='yes'
  latex(p);p.wait_for_timeout(400);assert p.locator('#tasks .mt551-tex mjx-container svg').count()>0
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  p.locator('#result').scroll_into_view_if_needed();p.screenshot(path=f'/mnt/data/V580-{topic}-{unit}-{w}.png');print('PASS',grade,topic,unit,level,w,flush=True);c.close()
 b.close()
