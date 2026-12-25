from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse
import json,re,os,mimetypes
root=Path(__file__).resolve().parents[1]
# reuse established fixture preparation (without executing its old scenarios)
exec((root/'tests/browser-navigation-v499.py').read_text().split('\ncases=')[0])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [320,390,1280]:
  for filename,query,selector in [('index.html','?mode=school&lang=ua&grade=6','#mt-portal'),('index.html','?mode=school&lang=pl&grade=L2','#mt-portal'),('school/divisibility.html','?lang=ua&unit=0','main')]:
   ctx=browser.new_context(viewport={'width':width,'height':844},service_workers='block');page=ctx.new_page();errors=[];req=[]
   page.on('pageerror',lambda e: errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
   def route(r):
    p=urlparse(r.request.url);f=root/p.path.removeprefix('/math-tutor-tool/')
    if p.hostname=='example.com' and f.is_file():r.fulfill(status=200,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream',body=f.read_bytes())
    else:r.abort()
   ctx.route('**/*',route)
   html=prepared(filename,query,{})
   if filename=='index.html':
    # provide deterministic isolated registration/messaging fixture; actual SW tested in Node VM.
    html=html.replace('<base href=', '''<script>Object.defineProperty(navigator,'serviceWorker',{configurable:true,value:{register:async()=>({}),ready:Promise.resolve({active:{postMessage:(m,ports)=>{ports[0].postMessage({type:'OFFLINE_PROGRESS',done:23,total:683,failed:0});ports[0].postMessage({type:'OFFLINE_DONE',done:683,total:683,failed:0})}}})}});</script><base href=''',1)
   try:
    page.set_content(html,wait_until='domcontentloaded',timeout=12000);page.locator(selector).first.wait_for(timeout=5000);page.wait_for_timeout(200)
    state=page.evaluate('''() => ({width:innerWidth,scroll:document.documentElement.scrollWidth,text:document.body.innerText.trim().length})''')
    assert state['text']>100 and state['width']==state['scroll'] and not errors
    if filename=='index.html':
     assert not any('index-v325-layout.js' in r for r in req)
     btn=page.locator('#mt-offline536 button');btn.click(timeout=3000);page.wait_for_timeout(200);assert 'завантажено' in page.locator('#mt-offline536').inner_text() or 'pobrany' in page.locator('#mt-offline536').inner_text()
    print('PASS',width,filename,query,state,'errors',errors,flush=True)
    if width==390 and 'grade=6' in query:page.screenshot(path='/mnt/data/V536-school-mobile.png',timeout=5000)
    if width==390 and filename.startswith('school/'):page.screenshot(path='/mnt/data/V536-lesson-mobile.png',timeout=5000)
   except Exception as e: print('FAIL',width,filename,query,str(e),errors,flush=True)
   finally:ctx.close()
 browser.close()
