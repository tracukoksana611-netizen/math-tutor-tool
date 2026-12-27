from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse,unquote
import mimetypes,json
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
key='mt-generator-session-v681'
def route(r):r.abort()
def reopen(p,q=None,saved=None):
 if q is None:q=p.evaluate('window.__mtLocation.search')
 if saved is None:saved=p.evaluate('window.__mem')
 html=prepared('school/generator.html',q,{'lang':'ua','ua':'8','pl':'7'})
 # Inject persisted storage before any application code; fresh document, same saved data.
 import re
 html=re.sub(r'window.__mem=\{.*?\};Object.defineProperty',lambda m:'window.__mem='+json.dumps(saved,ensure_ascii=True).replace('</','<\\/')+';Object.defineProperty',html,count=1)
 p.goto('about:blank');p.set_content(html,wait_until='domcontentloaded',timeout=40000)
def state(p):return p.evaluate('(k)=>JSON.parse(localStorage.getItem(k))',key)
def draw(p,box):
 svg=box.locator('svg');svg.scroll_into_view_if_needed();r=svg.bounding_box();p.mouse.move(r['x']+32,r['y']+30);p.mouse.down();p.mouse.move(r['x']+80,r['y']+55,steps=6);p.mouse.up();assert svg.locator('polyline').count()==1
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,w,mode in [('ua','8','pythagoras8','0',390,'new'),('pl','7','geometry7','5',1280,'new'),('ua','8','all','all',1280,'bank')]:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',route);p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));reopen(p,f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level=A&count=3&mode={mode}',{})
  p.click('#generate');boxes=p.locator('#tasks .mt589-notebook');boxes.first.wait_for();assert boxes.count()==3
  old=state(p);assert len(old['tasks'])==3;first=boxes.nth(0);second=boxes.nth(1);draw(p,first);first.locator('.mt589-button').nth(4).click();second.locator('.mt589-button').nth(1).click();second.locator('textarea').fill('x = 7\n2x = 14');p.locator('#tasks input').first.fill(str(old['tasks'][0]['a']));p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='yes';p.click('#variantB');saved=state(p);assert saved['notes']['0']['strokes'];assert saved['notes']['1']['text']=='x = 7\n2x = 14';assert saved['answers']['0']['solved'];assert len(saved['variant'])==3 or mode=='bank' and len(saved['variant'])==0
  reopen(p);boxes.first.wait_for();assert state(p)==saved;assert first.locator('svg polyline').count()==1;assert first.locator('.mt589-button').nth(4).get_attribute('aria-expanded')=='true';assert second.locator('textarea').input_value()=='x = 7\n2x = 14';assert second.locator('textarea').is_visible();assert boxes.nth(2).locator('svg polyline').count()==0;assert p.locator('#tasks input').first.get_attribute('readonly') is not None;assert p.locator('#sheet .sheetquestion').count()==3+len(saved['variant'])
  # Clearing, undoing, persistence, no cross-assignment to a newly generated set.
  first.locator('.mt589-button').nth(3).click();assert state(p)['notes']['0']['strokes']==[];first.locator('.mt589-button').nth(2).click();assert state(p)['notes']['0']['strokes']==saved['notes']['0']['strokes'];second.locator('.mt589-button').nth(3).click();reopen(p);boxes.first.wait_for();assert second.locator('textarea').input_value()=='';assert first.locator('svg polyline').count()==1
  first.screenshot(path=f'/tmp/v681/{lang}-{mode}-{w}.png');assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');p.click('#generate');boxes.first.wait_for();assert state(p)['id']!=old['id'];assert state(p)['notes']=={};assert first.locator('svg polyline').count()==0;assert second.locator('textarea').input_value()=='';assert not err,err
  print('PASS reload, stroke, text, isolation, undo, answers, variant',lang,mode,w,flush=True);c.close()
 # malformed record and blocked writes do not break generation
 c=b.new_context(service_workers='block');c.route('**/*',route);p=c.new_page();reopen(p,'?lang=ua&grade=8&topic=pythagoras8&unit=0&level=A&count=3&mode=new',{});p.evaluate('(k)=>localStorage.setItem(k,"{invalid")',key);reopen(p);assert p.locator('#result').is_hidden();p.evaluate('()=>{localStorage.setItem=function(){throw new DOMException("full","QuotaExceededError")}}');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for();assert 'Не вдалося' in p.locator('#session681Notice').text_content();print('PASS corrupt record and quota failure',flush=True);c.close();b.close()
