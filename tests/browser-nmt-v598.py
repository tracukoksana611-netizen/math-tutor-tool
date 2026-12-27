"""Local isolated Chromium fixture for the actual geometry 1 HTML, without network."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re
root=Path(__file__).resolve().parents[1]
html=(root/'theory/geometry1.html').read_text()
# Keep inline page code; external scripts are not necessary for the embedded test.
html=re.sub(r'<script\b[^>]*\bsrc=[^>]+>\s*</script>','',html)
html=re.sub(r'<link\b[^>]*href=[^>]+>','',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [390,1280]:
  p=b.new_page(viewport={'width':w,'height':920});p.route('**/*',lambda r:r.abort());errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.set_content(html,wait_until='domcontentloaded',timeout=20000)
  p.locator('[data-tab=test]').click();assert p.locator('#testBox .test-card').count()==20
  card=p.locator('#testBox .test-card').nth(15);assert card.locator('svg').count()==1;assert card.locator('svg').is_visible();card.scroll_into_view_if_needed();p.screenshot(path=f'/mnt/data/V598-geometry1-test-{w}.png')
  # Select all correct values, with one deliberate malformed numeric entry first.
  keys=[1,0,0,1,0,0,1,3,1,'180','52',0,'42','90',1,1,1,0,'180',1]
  for i,key in enumerate(keys):
   if isinstance(key,int):p.locator(f'input[name=te{i}][value="{key}"]').check()
   else:p.locator(f'#tei{i}').fill(key)
  p.locator('#tei9').fill('1 8 0');p.get_by_role('button',name='Завершити тест').count() # actual grading function, not a mock
  p.evaluate('gradeTest()');assert '19/20' in p.locator('#finalResult').inner_text();p.locator('#tei9').fill('180°');p.evaluate('gradeTest()');assert '20/20' in p.locator('#finalResult').inner_text()
  p.locator('[data-tab=trainer]').click();assert p.locator('#trainerBox svg').count()==3
  p.locator('[data-tab=games]').click();assert p.locator('#pairDiagram598 svg').is_visible()
  assert not errs,errs
  print('PASS geometry1 embedded test, 20/20 correct, malformed numeric rejected, 4 figures, width',w,flush=True);p.close()
 b.close()
