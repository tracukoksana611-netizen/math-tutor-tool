from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
math=Path(os.environ.get('MT_MATH_FILE',str(root/'assets/math-format-v401.js')))
preview=Path(os.environ.get('MT_PREVIEW_DIR','/tmp/v686'));preview.mkdir(parents=True,exist_ok=True)
keys=['fractions6:5','fractions:0','proportions:4','percent','geometry:2','area','pyramid','cone','cylinder','sphere']
js=[math,*(root/'assets'/f for f in ['simple-theory-v541-data.js','simple-theory-v543-data.js','simple-theory-v541.js'])]
css=(root/'assets/simple-theory-v541.css').read_text();n=0
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for i,k in enumerate(keys):
  for lang in ['ua','pl']:
   w=390 if (i+(lang=='pl'))%2==0 else 1280
   p=b.new_page(viewport={'width':w,'height':900});p.set_default_timeout(4000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   p.set_content('<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{font-family:system-ui;margin:16px;max-width:980px}'+css+'</style><main></main>')
   for f in js:p.add_script_tag(path=str(f))
   p.evaluate('''([key,lang])=>{if(!MTSimpleTheory541Data[key])MTSimpleTheory541Data[key]=MTSenior543Data.concepts[key];MTSimpleTheory541.render(document.querySelector('main'),key,lang,null,null)}''',[k,lang])
   scene=p.locator('.mt686-scene');assert scene.count()==1,k
   assert scene.locator('math').count()==1,k
   assert scene.locator('svg').get_attribute('aria-label')
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),k
   bounds=scene.locator('svg text').evaluate_all('(nodes)=>nodes.map(n=>{const b=n.getBBox();return [n.textContent,b.x,b.y,b.x+b.width,b.y+b.height]})')
   assert all(x>=-1 and y>=-1 and r<=361 and b<=231 for _,x,y,r,b in bounds),(k,bounds)
   assert scene.locator('svg [fill^="url"]').evaluate_all('(nodes)=>nodes.every(n=>document.getElementById(n.getAttribute("fill").slice(5,-1)))')
   if k in ['fractions6:5','fractions:0','pyramid','sphere','percent'] and w==390:scene.screenshot(path=str(preview/f'{k.replace(":","-")}-{lang}-{w}.png'))
   p.emulate_media(media='print');assert scene.is_visible();assert not errors,errors;p.close();n+=1;print('PASS',k,lang,w,flush=True)
 b.close()
print('TOTAL',n,flush=True)
