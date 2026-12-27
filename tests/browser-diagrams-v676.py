from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
scenarios=[('ua','8','quadrilaterals8','1','A',390,'parallelogram'),('ua','8','quadrilaterals8','3','A',390,'rhombusSide'),('ua','8','quadrilaterals8','3','C',390,'rhombus'),('ua','11','prisms11','1','B',390,'cuboid'),('ua','11','pyramids11','0','B',1280,'pyramid'),('ua','11','cones11','0','C',390,'cone'),('ua','11','sections11','1','A',390,'sphereSection'),('ua','11','sections11','1','C',390,'coneSection'),('pl','L4','pll4-dihedral','0','A',390,'pyramid'),('pl','T4','plt4-spheres','0','D',390,'sphereSection'),('pl','L4','pll4-cones','0','D',390,'coneSection')]

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang,grade,topic,unit,level,w,kind in scenarios:
  c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level={level}&mode=new';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
  for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level',level),('mode','new')]:p.select_option('#'+field,v)
  p.evaluate('''()=>{const g=window.MTGenerator527,build=g.build;let seed=676;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);g.build=(f,n,_r,ex)=>{const z=build(f,n,rng,ex);window.__tasks675=z.tasks;return z}}''')
  p.fill('#count','3');p.click('#generate');p.locator('#tasks .mt589-notebook').first.wait_for();assert p.locator('#tasks .mt675-diagram').count()==3
  assert p.locator('#tasks .g526question + .mt675-diagram + .mt589-notebook').count()==3
  assert p.locator(f'#tasks [data-diagram-type="{kind}"]').count()==3
  assert p.locator('#sheet .mt675-diagram').count()==3
  p.click('#variantB');assert p.locator('#sheet .mt675-diagram').count()==6
  p.click('#previewSheet');assert p.locator('#sheet .mt675-diagram').first.is_visible()
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
  assert p.evaluate("Array.from(document.querySelectorAll('#tasks .mt675-diagram svg text')).every(e=>{const b=e.getBBox();return b.x>=-1 && b.x+b.width<=361 && b.y>=-1 && b.y+b.height<=251})")
  p.locator('#tasks .mt675-diagram').first.screenshot(path=f'/tmp/v676/{lang}-{topic}-{level}-{w}.png')
  print('PASS',lang,grade,topic,unit,level,w,kind,flush=True);c.close()
 b.close()
