from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
from playwright.sync_api import sync_playwright
import tempfile, os, json
root=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
with tempfile.TemporaryDirectory() as tmp:
 os.symlink(root,Path(tmp)/'math-tutor-tool',target_is_directory=True)
 server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=tmp));Thread(target=server.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{server.server_port}/math-tutor-tool/'
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-proxy-server'])
  ctx=browser.new_context(viewport={'width':390,'height':844},service_workers='allow')
  page=ctx.new_page(); requests=[];errors=[];page.on('request',lambda r:requests.append(r.url));page.on('pageerror',lambda e:errors.append(str(e)))
  try:
   page.goto(base+'?mode=school&lang=ua&grade=6',wait_until='domcontentloaded',timeout=12000)
   page.locator('#mt-portal').wait_for(timeout=10000)
   page.wait_for_timeout(500)
   print('route',page.url,'bundle requested',any('index-v325-layout.js' in r for r in requests),'errors',errors,flush=True)
   assert not any('index-v325-layout.js' in r for r in requests)
   assert page.locator('#mt-portal').inner_text().strip()
   page.screenshot(path='/mnt/data/V536-school-mobile.png',timeout=5000)
   print('width',page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth})'),flush=True)
   print('worker',page.evaluate('navigator.serviceWorker.ready.then(async r=>({scope:r.scope, keys:(await (await caches.open("mt-static-v536")).keys()).length}))'),flush=True)
   page.goto(base+'school/divisibility.html?lang=ua&unit=0',wait_until='domcontentloaded',timeout=15000)
   page.wait_for_timeout(600);print('lesson',page.title(), 'width',page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth})'),'errors',errors,flush=True)
   page.screenshot(path='/mnt/data/V536-lesson-mobile.png',timeout=5000)
   print('PASS local navigation',flush=True)
  finally:
   browser.close();server.shutdown()
