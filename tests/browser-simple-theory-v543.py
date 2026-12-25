from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-navigation-v499.py').read_text().split('\ncases=')[0])
cases=[('school/functions10.html','ua','10','1','domain',390),('school/roots10.html','pl','L2','4','domain',320),('school/trigfunctions10.html','ua','10','2','period',390),('school/logarithm11.html','ua','11','0','log',390),('school/logeq11.html','ua','11','1','logineq',320),('school/integral11.html','ua','11','0','integral',390),('school/derivative10.html','pl','L3','0','derivative',1280),('school/cones11.html','ua','11','1','frustum',390),('school/plprobpr4.html','pl','L4','1','conditional',390),('school/techpractice4.html','pl','T4','0','units',320),('school/matura-pp.html','pl','L4','0','percent',1280),('school/matura-pr.html','pl','L4','0','proof',390),('school/ua-curriculum.html','ua','11','counting','combinations',390),('school/pl-curriculum.html','pl','L2','sinecosine','cosine',390),('theory/algebra17.html','ua','11','0','logineq',390),('theory/geometry18.html','ua','11','0','cone',1280),('theory/geometry2.html','ua','11','0','triangle',390),('theory/algebra3.html','ua','11','0','polynomial',320)]
res=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for path,lang,grade,unit,key,w in cases:
  page=b.new_page(viewport={'width':w,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('**/*',lambda r:r.abort())
  try:
   page.set_content(prepared(path,f'?lang={lang}&grade={grade}&unit={unit}',{'lang':lang,'grade':grade}),wait_until='domcontentloaded',timeout=12000)
   x=page.locator('.mt543 .mt541[data-topic="v543:'+key+'"]').first;assert x.count()==1,('missing',key);assert x.get_attribute('lang')==('pl' if lang=='pl' else 'uk');assert x.locator('.mt541-steps li').count()>=3;assert x.locator('.mt541-check summary').count()==1
   x.locator('.mt541-check summary').click(timeout=3000);assert x.locator('.mt541-check details').get_attribute('open') is not None
   assert x.evaluate('e=>[...e.querySelectorAll("p,li,h4")].every(n=>n.scrollWidth<=n.clientWidth+2)'),x.evaluate('e=>[...e.querySelectorAll("p,li,h4")].filter(n=>n.scrollWidth>n.clientWidth+2).map(n=>[n.textContent,n.scrollWidth,n.clientWidth])')
   assert not errors,errors
   if path in ['school/logeq11.html','school/derivative10.html','school/matura-pr.html']:
    page.add_style_tag(content='#mt-global-nav{position:static!important}');x.screenshot(path='/mnt/data/V543-'+Path(path).stem+'-'+lang+'.png',animations='disabled')
   res.append(True);print('PASS',path,lang,unit,w,flush=True)
  except Exception as e:
   res.append(False);print('FAIL',path,lang,unit,w,str(e)[:800],errors,flush=True)
  finally:page.close()
 b.close()
print(f'PASS {sum(res)}/{len(res)}',flush=True);sys.exit(not all(res))
