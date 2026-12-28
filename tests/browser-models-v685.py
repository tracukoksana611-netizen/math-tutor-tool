from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,sys
root=Path(__file__).resolve().parents[1]
math=Path(os.environ.get('MT_MATH_FILE',str(root/'assets/math-format-v401.js')))
preview=Path(os.environ.get('MT_PREVIEW_DIR','/tmp/v685'));preview.mkdir(parents=True,exist_ok=True)
keys=['geometry:2','area','proportions:4','percent','quadratic','pyramid','cone','cylinder','sphere']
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
   model=p.locator('.mt685-model');assert model.count()==1,k
   initial=model.get_attribute('data-values');inputs=model.locator('input[type=range]');assert inputs.count()>=2
   assert model.locator('.mt685-value math').count()==model.locator('.mt685-value').count(),(k,model.inner_text())
   for j in range(inputs.count()):
    inp=inputs.nth(j)
    for attr in (['min','max','zero'] if k=='quadratic' and j==0 else ['min','max']):
     inp.evaluate('(e,attr)=>{e.value=attr==="zero"?0:e[attr];e.dispatchEvent(new Event("input",{bubbles:true}))}',attr)
     assert model.locator('.mt685-value math').count()==model.locator('.mt685-value').count(),(k,model.inner_text())
     assert 'NaN' not in model.locator('svg').inner_html()
     bounds=model.locator('svg text').evaluate_all('(nodes)=>nodes.map(n=>{const b=n.getBBox();return [n.textContent,b.x,b.y,b.x+b.width,b.y+b.height]})')
     assert all(x>=-1 and y>=-1 and r<=361 and b<=237 for _,x,y,r,b in bounds),(k,bounds)
     if attr=='zero':assert json.loads(model.get_attribute('data-values'))['constant']
     if k=='sphere' and j==1 and attr=='max':assert json.loads(model.get_attribute('data-values'))['section']==0 and model.locator('.mt685-note').last.is_visible()
   assert model.get_attribute('data-values')!=initial,k
   model.locator('button').click();assert model.get_attribute('data-values')==initial,k
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),k
   assert not errors,errors
   # Test SVG labels fit in its coordinate system at initial values.
   bounds=model.locator('svg text').evaluate_all('(nodes)=>nodes.map(n=>{const b=n.getBBox();return [n.textContent,b.x,b.y,b.x+b.width,b.y+b.height]})')
   assert all(x>=-1 and y>=-1 and r<=361 and b<=237 for _,x,y,r,b in bounds),(k,bounds)
   if k in ['pyramid','sphere','quadratic'] and w==390:model.screenshot(path=str(preview/f'{k}-{lang}-{w}.png'))
   p.emulate_media(media='print');assert not model.locator('.mt685-controls').is_visible();p.close();n+=1;print('PASS',k,lang,w,flush=True)
 b.close()
print('TOTAL',n,flush=True)
