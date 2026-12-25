from pathlib import Path
from playwright.sync_api import sync_playwright
import json
r=Path(__file__).resolve().parents[1]; a=r/'assets'; data=(a/'video-v535-data.js').read_text(); code=(a/'video-v535.js').read_text(); css=(a/'video-v535.css').read_text()
scenarios=[(320,'ua','ua-curriculum','midline','Wc3_53Ng9B8'),(390,'pl','pl-curriculum','speed','Bn6FDgI7lWE'),(1280,'pl','logarithm11','0','OiLh9Gb2YIQ'),(390,'ua','logarithm11','0',None),(320,'pl','fractions','4','cjKHa2CG6vM')]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);
 for w,lang,page,unit,vid in scenarios:
  p=b.new_page(viewport={'width':w,'height':900}); errors=[]; req=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('request',lambda e:req.append(e.url));p.route('https://www.youtube-nocookie.com/**',lambda route:route.fulfill(status=200,content_type='text/html',body='<html><body>Isolated player test</body></html>'))
  p.set_content('<html><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{font-family:Arial,sans-serif;margin:20px}main{max-width:1000px;margin:auto}'+css+'</style><main><h1>Math Tutor Tool</h1><section id="practice"><p>Practice</p></section></main></html>');p.add_script_tag(content=data);p.add_script_tag(content=code);p.evaluate('(x)=>window.MTVideo535.mount({...x,before:document.querySelector("#practice")})',dict(page=page,unit=unit,lang=lang));
  assert p.locator('.v535-video').count()==1;assert p.locator('iframe').count()==0;assert not req
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2')
  if vid:
   assert p.locator('.v535-card a').first.get_attribute('href').endswith(vid)
   p.locator('.v535-play').first.click();f=p.locator('iframe');assert f.count()==1 and f.get_attribute('src').endswith(vid);p.locator('.v535-play').first.click();assert f.count()==0
  else:
   assert p.locator('.v535-play').count()==0;assert p.locator('a[href*="search_query"]').count()==1
  if page=='ua-curriculum':p.screenshot(path='/mnt/data/V535-video-mobile.png')
  assert not errors,errors;p.close();print('PASS',w,lang,page,unit,'lazy load, language, fallback, no overflow (player mocked)')
 b.close()
