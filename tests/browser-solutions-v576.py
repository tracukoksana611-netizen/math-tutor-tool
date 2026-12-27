from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for l,grade,topic,unit in [('ua','5','fractions','5'),('pl','6','fractions6','5')]:
  for w in [390,1280]:
   for kind in ['generator','games']:
    p=b.new_page(viewport={'width':w,'height':900});p.route('**/*',lambda r:r.abort());err=[];p.on('pageerror',lambda e:err.append(str(e)))
    try:
     p.set_content(prepared('school/'+kind+'.html',f'?lang={l}&grade={grade}&topic={topic}&unit={unit}&level=all&mode=bank&game=quest',{'lang':l, 'grade':grade}),wait_until='domcontentloaded',timeout=20000)
     if kind=='generator':
      p.select_option('#lang',l);p.select_option('#grade',grade);p.select_option('#topic',topic);p.select_option('#unit',unit);p.select_option('#mode','bank');p.fill('#count','4');p.click('#generate');card=p.locator('#tasks > li').first;assert card.count();card.locator('details summary').last.click();area=card.locator('.mt545-worked');assert area.is_visible();assert area.locator('ol li').count()>0
      if w==1280:p.locator('#previewSheet').click();assert p.locator('#sheet .g529keys .mt545-worked').count()>0
     else:
      p.select_option('#game','quest');p.locator('.hint523 summary').first.click();p.locator('.hint523 details summary').first.click();area=p.locator('.hint523 .mt545-worked');assert area.is_visible();assert area.locator('ol li').count()>0
     latex(p);p.wait_for_timeout(350);assert area.locator('.mt551-tex mjx-container svg').count()>0;assert not p.locator('.mt551-tex [data-mml-node="merror"]').count();assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2');assert not err,err
     if kind=='games' or w==390:area.screenshot(path=f'/mnt/data/V576-{kind}-{l}-{w}.png')
     print('PASS',kind,l,w,flush=True);results.append(True)
    except Exception as e:print('FAIL',kind,l,w,repr(e),err[:3],flush=True);results.append(False)
    finally:p.close()
 b.close()
print('TOTAL',sum(results),len(results),flush=True);sys.exit(not all(results))
