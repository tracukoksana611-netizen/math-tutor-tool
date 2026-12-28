from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('out=Path("/mnt/data")')[0])
scenarios=[('fractions6','ua','6',5,'5/6'),('fractions6','pl','6',4,'1/6'),('proportions','ua','6',4,'12'),('proportions','pl','6',7,'120'),('pyramids11','ua','11',0,'60'),('plsolid4','pl','L4',1,'60'),('logarithm11','ua','11',0,'4'),('plquadratic2','pl','L2',0,'-5')]
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for name,lang,grade,unit,answer in scenarios:
  w=390 if len(results)%2==0 else 1280
  c=b.new_context(viewport={'width':w,'height':900},service_workers='block');c.route('**/*',lambda route:route.abort());p=c.new_page();p.set_default_timeout(3500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  try:
   p.set_content(prepared('school/'+name+'.html',f'?lang={lang}&grade={grade}&unit={unit}',{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
   q=p.locator('.mt684-quick').first
   assert q.count()==1, 'no quick'; assert p.locator('.mt684-equation math').count()>0
   q.locator('input').fill('99999');q.locator('button').click();assert q.locator('.mt684-feedback').get_attribute('data-result')=='retry'
   q.locator('input').fill(answer);q.locator('button').click();assert q.locator('.mt684-feedback').get_attribute('data-result')=='correct'
   q.locator('input').fill('1/0');q.locator('button').click();assert q.locator('.mt684-feedback').get_attribute('data-result')=='retry'
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),p.evaluate('[document.documentElement.scrollWidth,innerWidth]')
   assert not errors,errors
   images(p);p.locator('.mt541').first.screenshot(path=f'/tmp/v684/{lang}-{name}-{w}.png')
   print('PASS',name,lang,w,flush=True);results.append(True)
  except Exception as e:print('FAIL',name,lang,w,repr(e),errors[:3],flush=True);results.append(False)
  c.close()
 b.close()
print('TOTAL',sum(results),len(results),flush=True);sys.exit(not all(results))
