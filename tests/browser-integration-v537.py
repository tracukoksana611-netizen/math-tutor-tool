from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse,parse_qs
import json,re
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-navigation-v499.py').read_text().split('\ncases=')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,lang,grade,unit in [(320,'ua','8','midline'),(390,'pl','6','speed'),(1280,'pl','T2','sinecosine')]:
  p=b.new_page(viewport={'width':w,'height':920});p.route('**/*',lambda r:r.abort());errors=[];p.on('pageerror',lambda e: errors.append(str(e)));topic=lang+'-curriculum';q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}';saved={'lang':lang,'grade':grade}
  p.set_content(prepared('school/generator.html',q,saved),wait_until='domcontentloaded');assert p.locator('#grade').input_value()==grade;assert p.locator('#topic').input_value()==topic;assert p.locator('#unit').input_value()==unit;p.fill('#count','4');p.click('#generate');assert p.locator('#tasks > li').count()==4
  a=p.locator('#key > li').first.evaluate("e=>e.querySelector('math')?.getAttribute('aria-label')||e.textContent");p.locator('#tasks input').first.fill('garbage');p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='no';p.locator('#tasks input').first.fill(a);p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='yes',(a,errors)
  gameurl=p.locator('#gamesLink').get_attribute('href');params=parse_qs(urlparse(gameurl).query);assert params['topic']==[topic] and params['unit']==[unit] and params['grade']==[grade]
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not errors,errors;print('PASS generator',w,lang,grade,unit,flush=True)
  if w==390:p.screenshot(path='/mnt/data/V537-generator-mobile.png')
  p.set_content(prepared('school/games.html',q+'&game=quest',saved),wait_until='domcontentloaded');assert p.locator('#topic').input_value()==topic and p.locator('#unit').input_value()==unit;assert '/4' in p.locator('#progress').inner_text();link=p.locator('.hint523 a').get_attribute('href');assert parse_qs(urlparse(link).query)['unit']==[unit]
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not errors,errors;print('PASS games',w,lang,grade,unit,flush=True)
  p.set_content(prepared('school/'+topic+'.html',f'?lang={lang}&grade={grade}&unit={unit}',saved),wait_until='domcontentloaded');assert p.locator('.u531-task').count()==4;link=p.locator('header a[href^="generator.html"]').get_attribute('href');assert parse_qs(urlparse(link).query)['unit']==[unit];assert p.locator('header a[href^="games.html"]').count()==1
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not errors,errors;print('PASS lesson',w,lang,grade,unit,flush=True)
  if w==390:p.screenshot(path='/mnt/data/V537-lesson-mobile.png')
  p.close()
 b.close()
