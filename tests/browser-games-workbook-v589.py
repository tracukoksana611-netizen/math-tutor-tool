from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-latex-v575.py').read_text().split('\nfixture=')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [390,1280]:
  for mode in ['domino','lotto','quest','memory']:
   c=b.new_context(viewport={'width':w,'height':920},service_workers='block');c.route('**/*',lambda r:r.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
   p.set_content(prepared('school/games.html',f'?lang=ua&grade=9&topic=inequalities9&unit=all&level=all&game={mode}',{'lang':'ua','ua':'9','pl':'5'}),wait_until='domcontentloaded',timeout=20000)
   if mode=='memory':
    p.locator('#board button').first.click();q=p.locator('#board .tile.flipped small').first.inner_text()
    if q!='Завдання':
     # Reset rounds until a question tile is first; random shuffle, max 20 attempts.
     for _ in range(20):
      p.locator('#restart').click();p.locator('#board button').first.click();q=p.locator('#board .tile.flipped small').first.inner_text()
      if q=='Завдання':break
    assert q=='Завдання'
   nb=p.locator('.mt589-game').first;nb.wait_for(timeout=10000);nb.scroll_into_view_if_needed();box=nb.locator('svg').bounding_box();p.mouse.move(box['x']+20,box['y']+20);p.mouse.down();p.mouse.move(box['x']+50,box['y']+50,steps=4);p.mouse.up();assert nb.locator('polyline').count()==1
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not err,err
   if mode=='domino':p.screenshot(path=f'/mnt/data/V589-domino-{w}.png')
   print('PASS',mode,w,flush=True);c.close()
 b.close()
