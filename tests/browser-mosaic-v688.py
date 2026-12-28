from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
ROOT=Path(__file__).resolve().parents[1];raw=(ROOT/'school/mosaic-generator.html').read_text()
def load(p,lang,stored=None,blocked=False):
 boot="<script>window.__store="+json.dumps(stored or {})+";Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>{"+("throw Error('blocked');" if blocked else "window.__store[k]=String(v);")+"}}});</script>"
 p.set_content(raw.replace('<script>',boot+'<script>',1).replace('new URLSearchParams(location.search)','new URLSearchParams('+json.dumps('lang='+lang)+')'),wait_until='load')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 for lang,w,topic,level,picture in [('ua',390,'frac','C',1),('pl',390,'logs','B',2),('ua',1280,'geometry','C',0),('pl',1280,'quadratic','C',1)]:
  p=b.new_page(viewport={'width':w,'height':900});err=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('dialog',lambda d:d.accept());load(p,lang)
  assert p.locator('#topic option').count()==8
  p.locator('#topic').select_option(topic);p.locator('#level').select_option(level);p.locator('#picture').select_option(str(picture));p.locator('#new').click()
  cfg=json.loads(p.evaluate("window.__store['mt-mosaic-v688']"));assert (cfg['topic'],cfg['level'],cfg['picture'])==(topic,level,picture)
  tasks=p.evaluate('(c)=>build(c.topic,c.level,c.seed)',cfg)
  assert p.locator('#board .tile').count()==20
  if topic=='frac':assert p.locator('#question .fraction').count()==2
  p.locator('#hintBtn').click();assert p.locator('#hint').is_visible();p.locator('#hintBtn').click()
  p.locator(f'#board [data-pos="{tasks[1]["pos"]}"]').click();assert p.locator('#feedback').get_attribute('class')=='feedback err'
  for i,t in enumerate(tasks):
   p.locator(f'#board [data-pos="{t["pos"]}"]').click();assert int(p.locator('#progress').get_attribute('value'))==i+1
   if i==4:
    stored=p.evaluate('window.__store');p.close();p=b.new_page(viewport={'width':w,'height':900});p.on('pageerror',lambda e:err.append(str(e)));p.on('dialog',lambda d:d.accept());load(p,lang,stored);assert p.locator('#board .tile:disabled').count()==5
    if lang=='ua' and w==390:p.screenshot(path='/tmp/v688/preview.png',full_page=True)
  assert p.locator('#board i').count()==500 and p.locator('#art').is_visible();assert p.locator('#art').evaluate('e=>e.complete && e.naturalWidth>0');assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not err,err
  if lang=='pl' and w==390:p.screenshot(path='/tmp/v688/complete.png',full_page=True)
  p.locator('#pl' if lang=='ua' else '#ua').click();assert int(p.locator('#progress').get_attribute('value'))==20
  p.locator('#reset').click();assert int(p.locator('#progress').get_attribute('value'))==0;assert p.locator('#art').is_hidden();p.locator('#new').click();new=json.loads(p.evaluate("window.__store['mt-mosaic-v688']"));assert new['seed']!=cfg['seed'];assert p.evaluate('(c)=>build(c.topic,c.level,c.seed)',new)!=tasks;p.close();print(f'PASS {lang} {w} {topic} {level}: choices, wrong/correct, hints, restore, complete, language, repeat, new seed')
 p=b.new_page();load(p,'ua',blocked=True);assert p.locator('#storageWarn').is_visible();cfg={'topic':'percent','level':'A','seed':12345};t=p.evaluate('(c)=>build(c.topic,c.level,c.seed)',cfg);p.locator(f'#board [data-pos="{t[0]["pos"]}"]').click();assert int(p.locator('#progress').get_attribute('value'))==1;print('PASS blocked storage');b.close()
