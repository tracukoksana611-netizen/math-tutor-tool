from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-navigation-v499.py').read_text().split('\ncases=')[0])
cases=[('natural','ua','5','4','natural:4',390),('fractions','ua','5','4','fractions:5',390),('fractions','pl','5','1','fractions:1',320),('decimals','pl','5','1','decimals:2',390),('geometry','ua','5','2','geometry:2',390),('divisibility','pl','6','4','divisibility:4',390),('fractions6','ua','6','5','fractions6:5',320),('fractions6','pl','6','5','fractions6:5',1280),('proportions','pl','6','7','proportions:7',390),('rational','ua','6','4','rational:4',390),('coordinates','pl','6','3','coordinates:3',390),('ua-curriculum','ua','5','remainder','ua:remainder',390),('ua-curriculum','ua','6','circle','ua:circle',1280),('pl-curriculum','pl','6','speed','pl:speed',390),('pl-curriculum','pl','5','roman','pl:roman',320)]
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
   if mod in ['fractions','fractions6','proportions']:
    assert x.locator('mfrac').count()>0
   if mod in ['fractions6','proportions','ua-curriculum'] and (mod!='ua-curriculum' or unit=='circle'):
    p.add_style_tag(content='#mt-global-nav{position:static!important}');x.screenshot(path=f'/mnt/data/V541-{mod}-{lang}-{w}.png',animations='disabled')
   assert not errors,errors
   res.append(True);print('PASS',mod,lang,unit,w,flush=True)
  except Exception as e:
   res.append(False);print('FAIL',mod,lang,unit,w,str(e)[:800],errors,flush=True)
  finally:p.close()
 b.close()
print(f'PASS {sum(res)}/{len(res)}',flush=True);sys.exit(not all(res))
