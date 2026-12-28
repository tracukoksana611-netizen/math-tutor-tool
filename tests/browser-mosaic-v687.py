from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re,os
ROOT=Path(__file__).resolve().parents[1]
URL='https://mosaic.test/math-tutor-tool/school/mosaic.html'
raw=(ROOT/'school/mosaic.html').read_text();tasks=json.loads(re.search(r'const tasks=(\[.*?\]), pixels=',raw,re.S).group(1))
from fractions import Fraction as F
answers=[F(70)*10/100,F(48)*25/100,F(180)*5/100,F(85)*40/100,F(18)*150/100,F(200)*15/100,F(16)/80*100,F(8)/50*100,F(40)*125/100,F(100)*65/100,F('6.4')/F('.2'),F(54)/F('.9'),F(80)*115/100,F(120)*45/100,F(200)*18/100,F('.08')*100,F(50)*F('1.4')*F('.9'),F(21)/F('.3'),F(58-40)/40*100,F(320)*F('.125')]
assert [t['a'] for t in tasks]==answers
assert len(set(answers))==20 and sorted(t['pos'] for t in tasks)==list(range(20))
print('PASS 20 independent arithmetic checks; unique results and tile positions')
def load(page,lang,stored=None,blocked=False):
 boot="<script>window.__store="+json.dumps(stored or {})+";Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>{"+("throw new Error('test blocked storage');" if blocked else "window.__store[k]=String(v);")+"}}});</script>"
 page.set_content(raw.replace('<script>',boot+'<script>',1).replace('new URLSearchParams(location.search)', 'new URLSearchParams('+json.dumps('lang='+lang)+')'),wait_until='load')
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 for lang,w in [('ua',390),('pl',390),('ua',1280),('pl',1280)]:
  ctx=browser.new_context(viewport={'width':w,'height':900},service_workers='block');page=ctx.new_page();err=[];page.on('pageerror',lambda e:err.append(str(e)))
  load(page,lang);assert page.locator('#board .tile').count()==20;assert page.locator('#sample i').count()==25;assert page.locator('#progress').get_attribute('value')=='0';assert page.locator('#art').is_hidden();assert page.locator('html').get_attribute('lang')==('uk' if lang=='ua' else 'pl')
  page.locator('#hintBtn').click();assert page.locator('#hint').is_visible();page.locator('#hintBtn').click();assert page.locator('#hint').is_hidden()
  page.locator(f'#board [data-pos="{tasks[1]["pos"]}"]').click();assert page.locator('#feedback').get_attribute('class')=='feedback err';assert page.locator('#progress').get_attribute('value')=='0'
  for i,t in enumerate(tasks):
   page.locator(f'#board [data-pos="{t["pos"]}"]').click();assert int(page.locator('#progress').get_attribute('value'))==i+1;assert page.locator('#board .tile:disabled').count()==i+1
   if i==4:
    stored=page.evaluate('window.__store');page.close();page=ctx.new_page();page.on('pageerror',lambda e:err.append(str(e)));load(page,lang,stored);assert int(page.locator('#progress').get_attribute('value'))==5;assert page.locator('#board .tile:disabled').count()==5
    page.screenshot(path=f'/tmp/v687/mosaic-{lang}-{w}.png',full_page=True)
  assert page.locator('#art').is_visible();assert page.locator('#board i').count()==500;assert page.locator('#art').evaluate('e=>e.complete && e.naturalWidth>0');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  if lang=='ua' and w==1280:page.screenshot(path='/tmp/v687/complete.png',full_page=True)
  page.locator('#pl' if lang=='ua' else '#ua').click();assert int(page.locator('#progress').get_attribute('value'))==20
  page.locator('#reset').click();assert int(page.locator('#progress').get_attribute('value'))==0;assert page.locator('#art').is_hidden();ctx.close();print(f'PASS {lang} {w}: wrong/correct, hints, reinitialization with emulated storage, 20 tiles, image, language, reset, no overflow')
 # Simulate unavailable storage; link test with actual script and markup.
 ctx=browser.new_context(service_workers='block');page=ctx.new_page();load(page,'ua',blocked=True);assert page.locator('#storageWarn').is_visible();page.locator(f'#board [data-pos="{tasks[0]["pos"]}"]').click();assert int(page.locator('#progress').get_attribute('value'))==1;ctx.close();print('PASS storage blocked: warning and game continues')
 page=browser.new_page();link=re.search(r'<a id="mosaic687".*?</a>',(ROOT/'school/games.html').read_text()).group(0);page.set_content(link+'<select id="lang"><option value="ua">UA</option><option value="pl">PL</option></select>');page.add_script_tag(path=str(ROOT/'assets/mosaic-link-v687.js'));assert page.locator('#mosaic687').get_attribute('href')=='mosaic.html?lang=ua';page.locator('#lang').select_option('pl');assert page.locator('#mosaic687').get_attribute('href')=='mosaic.html?lang=pl';print('PASS navigation link and language selection (isolated markup)');browser.close()
