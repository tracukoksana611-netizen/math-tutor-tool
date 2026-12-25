from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-navigation-v499.py').read_text().split('\ncases=')[0])
cases=[('algebra7', 'ua', '7', '5', 'algebra7:5', 390), ('equations7', 'pl', '7', '2', 'equations7:2', 320), ('functions7', 'pl', '7', '2', 'functions7:2', 1280), ('geometry7', 'ua', '7', '3', 'geometry7:3', 390), ('rational8', 'pl', '8', '3', 'rational8:3', 390), ('roots8', 'ua', '8', '3', 'roots8:3', 320), ('quadratic8', 'ua', '8', '3', 'quadratic8:3', 390), ('pythagoras8', 'pl', '8', '1', 'pythagoras8:1', 1280), ('similarity8', 'pl', '8', '5', 'similarity8:5', 390), ('quadraticfn9', 'ua', '9', '2', 'quadraticfn9:2', 390), ('quadraticineq9', 'pl', '9', '1', 'quadraticineq9:1', 320), ('arithmeticprogression9', 'ua', '9', '4', 'arithmeticprogression9:4', 1280), ('vectors9', 'pl', '9', '6', 'vectors9:6', 390), ('statistics9', 'ua', '9', '4', 'statistics9:4', 390), ('ua-curriculum', 'ua', '8', 'metric', 'ua:metric', 390), ('pl-curriculum', 'pl', '8', 'pyramid', 'pl:pyramid', 320), ('fractions6', 'ua', '6', '5', 'fractions6:5', 320)]
res=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for mod,lang,grade,unit,key,w in cases:
  p=b.new_page(viewport={'width':w,'height':1000});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.route('**/*',lambda r:r.abort())
  try:
   p.set_content(prepared('school/'+mod+'.html',f'?lang={lang}&grade={grade}&unit={unit}',{'lang':lang,'grade':grade}),wait_until='domcontentloaded',timeout=12000)
   x=p.locator('.mt541');assert x.count()==1,('block',x.count());assert x.get_attribute('data-topic')==key;assert x.get_attribute('lang')==('pl' if lang=='pl' else 'uk');assert x.locator('.mt541-steps li').count()>=3;assert x.locator('.mt541-check details').count()==1
   x.locator('.mt541-check summary').click();assert x.locator('.mt541-check details').get_attribute('open') is not None
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),p.evaluate('document.documentElement.scrollWidth')
   assert x.evaluate('e=>[...e.querySelectorAll("p,li,h4")].every(n=>n.scrollWidth<=n.clientWidth+2)')
   if mod in ['equations7','rational8','fractions6']:
    assert x.locator('mfrac').count()>0
   if mod in ['quadratic8','pythagoras8','quadraticfn9']:
    p.add_style_tag(content='#mt-global-nav{position:static!important}');x.screenshot(path=f'/mnt/data/V542-{mod}-{lang}-{w}.png',animations='disabled')
   assert not errors,errors
   res.append(True);print('PASS',mod,lang,unit,w,flush=True)
  except Exception as e:
   res.append(False);print('FAIL',mod,lang,unit,w,str(e)[:800],errors,flush=True)
  finally:p.close()
 b.close()
print(f'PASS {sum(res)}/{len(res)}',flush=True);sys.exit(not all(res))
