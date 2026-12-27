from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])

def check_board(p, selector, min_count, name, w, text=True):
 boxes=p.locator(selector+' .mt589-notebook');boxes.first.wait_for(timeout=10000);assert boxes.count()>=min_count,(name,boxes.count())
 first=boxes.first;first.scroll_into_view_if_needed();paper=first.locator('svg');r=paper.bounding_box();assert r and r['height']>=130
 # Mouse handwriting and undo, text entry, expand and clear with undo.
 p.mouse.move(r['x']+40,r['y']+30);p.mouse.down();p.mouse.move(r['x']+85,r['y']+65,steps=6);p.mouse.up();assert paper.locator('polyline').count()==1
 if boxes.count()>1:assert boxes.nth(1).locator('polyline').count()==0
 first.locator('.mt589-button').nth(2).click();assert paper.locator('polyline').count()==0
 first.locator('.mt589-button').nth(1).click();first.locator('textarea').fill('x = 7\n2x = 14');assert first.locator('.mt589-printtext').text_content()=='x = 7\n2x = 14'
 first.locator('.mt589-button').nth(0).click();assert first.locator('.mt589-printtext').is_visible();first.locator('.mt589-button').nth(4).click();assert first.locator('.mt589-paper').bounding_box()['height']>r['height'];first.locator('.mt589-button').nth(3).click();assert first.locator('textarea').input_value()=='';first.locator('.mt589-button').nth(2).click();assert first.locator('textarea').input_value()=='x = 7\n2x = 14'
 first.locator('.mt589-button').nth(4).click();assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),name
 first.evaluate('(el)=>el.scrollIntoView({block:"center"})');p.screenshot(path=f'/mnt/data/V589-{name}-{w}.png');print('PASS',name,w,'notebooks',boxes.count(),flush=True)

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [390,1280]:
  for lang,grade,topic,unit in [('ua','10','derivative10','1'),('pl','7','geometry7','5')]:
   c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
   q=f'?lang={lang}&grade={grade}&topic={topic}&unit={unit}&level=D';p.set_content(prepared('school/generator.html',q,{'lang':lang,'ua':grade,'pl':grade}),wait_until='domcontentloaded',timeout=20000)
   for field,v in [('lang',lang),('grade',grade),('topic',topic),('unit',unit),('level','D'),('mode','new')]:p.select_option('#'+field,v)
   p.evaluate("()=>{const g=window.MTGenerator527,build=g.build;g.build=(...args)=>{const z=build(...args);window.__v589Tasks=z.tasks;return z}}")
   p.fill('#count','3');p.click('#generate');assert p.locator('#tasks > li').count()==3
   latex(p);p.wait_for_timeout(300);assert not any('Учень' in s or 'Uczeń' in s for s in p.locator('#tasks .g526question').all_text_contents())
   check_board(p,'#tasks',3,'generator-'+lang,w);answer=p.evaluate('String(window.__v589Tasks[0].a)');p.locator('#tasks input').first.fill(answer);p.locator('#tasks form button').first.click();assert p.locator('#tasks .feedback').first.get_attribute('data-ok')=='yes';assert not err,err;c.close()
  for path,grade,unit,selector,name,expected in [('school/derivative10.html','10','0','#practice','lesson-derivative',4),('school/ua6-sector.html','6','0','#practice','lesson-sector',4),('school/vieta8.html','8','0','#practice','lesson-vieta',1)]:
   c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
   p.set_content(prepared(path,f'?lang=ua&grade={grade}&unit={unit}',{'lang':'ua','ua':grade,'pl':'5'}),wait_until='domcontentloaded',timeout=20000);check_board(p,selector,expected,name,w);assert not err,err;c.close()
 b.close()
