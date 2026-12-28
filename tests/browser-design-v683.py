from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('out=Path("/mnt/data")')[0])
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang in ['ua','pl']:
  for w in [390,1280]:
   for name in ['mnemonics','trigcircle10']:
    c=b.new_context(viewport={'width':w,'height':900},service_workers='block');c.route('**/*',lambda route:route.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
    try:
     p.set_content(prepared('school/'+name+'.html','?lang='+lang,{'lang':lang,'ua':'10','pl':'L4'}),wait_until='domcontentloaded',timeout=20000)
     if name=='mnemonics':
      p.locator('.mt-memo-controls input').fill('Ostrosłup' if lang=='pl' else 'Пірамід');p.wait_for_timeout(200)
      assert p.locator('.mt-memo-card').count()>0
      if lang=='pl':
       card=p.locator('.mt-memo-card').filter(has_text='Ostrosłup ma 1/3').first
       # Native MathML textContent omits the slash; locate phrase by words.
       card=p.locator('.mt-memo-card').filter(has_text='Ostrosłup ma').first
       assert card.locator('.mt-memo-phrase mfrac').count()>0
      assert p.locator('.mt683-memo-example').count()==p.locator('.mt-memo-card').count()
      target=p.locator('.mt-memo-grid')
     else:
      assert p.locator('#theory .mt683-mathbox').count()==5
      assert p.locator('#theory .mt683-mathbox mfrac').count()==2
      assert p.locator('#ggControls .mt683-ctrl-help').count()==4
      old=p.locator('#ggPlot path').last.get_attribute('d');p.locator('#gga').evaluate('(e)=>{e.value=2;e.dispatchEvent(new Event("input"))}');assert p.locator('#ggOuta').inner_text()=='2';assert p.locator('#ggPlot path').last.get_attribute('d')!=old
      assert p.locator('#tiResult mfrac').count()==2
      p.locator('#tiOp').select_option('≥');assert '[' in p.locator('#tiResult math').get_attribute('aria-label')
      target=p.locator('#theory')
     assert not err,err
     assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),p.evaluate('[document.documentElement.scrollWidth,innerWidth]')
     images(p);target.screenshot(path='/tmp/v683/'+lang+'-'+name+'-'+str(w)+'.png')
     print('PASS',lang,name,w,flush=True);results.append(True)
    except Exception as e:print('FAIL',lang,name,w,repr(e),err[:3],flush=True);results.append(False)
    c.close()
 b.close()
print('TOTAL',sum(results),len(results),flush=True);sys.exit(not all(results))
