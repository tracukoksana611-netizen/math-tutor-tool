"""Isolated Chromium regression for V544 presentation-only task prompts."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
root=Path(__file__).resolve().parents[1]
exec((root/'tests/browser-navigation-v499.py').read_text().split('\ncases=')[0])
res=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def run(label,path,lang,grade,q,width,fn):
  p=b.new_page(viewport={'width':width,'height':1000});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.route('**/*',lambda r:r.abort())
  try:
   p.set_content(prepared(path,f'?lang={lang}&grade={grade}&'+q,{'lang':lang,'grade':grade}),wait_until='domcontentloaded',timeout=12000)
   fn(p)
   assert not errors,errors
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),p.evaluate('document.documentElement.scrollWidth')
   print('PASS',label,lang,width,flush=True);res.append(True)
  except Exception as e:
   print('FAIL',label,lang,width,repr(e)[:800],errors,flush=True);res.append(False)
  finally:p.close()
 def lesson(p,sel,expected,answer,screen=None):
  card=p.locator(sel).first;assert card.count()==1,sel
  assert expected in card.inner_text(),card.inner_text()
  inp=card.locator('input').first;inp.fill(answer);card.locator('button').first.click()
  assert ('Правильно' in card.inner_text() or 'Poprawnie' in card.inner_text() or 'Brawo' in card.inner_text()),card.inner_text()
  if screen:card.screenshot(path='/mnt/data/'+screen,animations='disabled')
 for l,w in [('ua',390),('pl',320)]:
  run('natural','school/natural.html',l,'5','unit=0',w,lambda p,l=l:lesson(p,'.mt505-card','Дано число' if l=='ua' else 'Która cyfra','8','V544-natural-ua.png' if l=='ua' else None))
  run('inequality','school/inequalities9.html',l,'9','unit=1',w,lambda p,l=l:lesson(p,'.mt509-card','Дано нерівність' if l=='ua' else 'Dana jest nierówność','-3','V544-inequality-pl.png' if l=='pl' else None))
 def senior(p,l):
  p.select_option('#mode','detective')
  # Select the statistics topic by its visible label; one problem only.
  topic=p.locator('#topic option').evaluate_all('(xs)=>xs.map(x=>[x.value,x.textContent])')
  v=next(x[0] for x in topic if 'Статист' in x[1] or 'Statyst' in x[1]);p.select_option('#topic',v)
  h=p.locator('#board h2');assert ('результати вимірювань' if l=='ua' else 'wyniki pomiarów') in h.inner_text(),h.inner_text()
  p.locator('#board .choice').filter(has_text='6').click();assert '10' in p.locator('#score').inner_text()
  if l=='ua':p.locator('#board').screenshot(path='/mnt/data/V544-detective-ua.png',animations='disabled')
 run('senior','school/senior-games.html','ua','9','',390,lambda p:senior(p,'ua'))
 run('senior','school/senior-games.html','pl','PR','',1280,lambda p:senior(p,'pl'))
 def game(p,l,mode):
  p.select_option('#game',mode);assert p.locator('#board .target').count()>0 or mode=='memory'
  if mode=='memory':
   # Every flipped card is valid; look at all cards over new rounds, using deterministic order from Math.random not required.
   tiles=p.locator('#board .tile');assert tiles.count()>=2
   tiles.first.click();assert '◆' not in tiles.first.inner_text()
  elif mode=='domino':
   assert p.locator('#board .dominoRight').count()>0
   assert any(('числ' if l=='ua' else 'liczb') in x or ('Обчисли' if l=='ua' else 'Oblicz') in x for x in p.locator('#board .dominoRight').all_inner_texts())
  else:
   assert any(x in p.locator('#board .target').inner_text() for x in (['Обчисли значення виразу','Знайди x:'] if l=='ua' else ['Oblicz wartość wyrażenia','Oblicz x:']))
  if l=='pl' and mode=='quest':p.locator('#board .target').screenshot(path='/mnt/data/V544-game-pl.png',animations='disabled')
 for l in ['ua','pl']:
  for m in ['memory','domino','lotto','quest']:
   run('game-'+m,'school/games.html',l,'5','topic=natural&unit=2&level=all',390,lambda p,l=l,m=m:game(p,l,m))
 def generator(p,l):
  p.fill('#count','3');p.click('#generate');q=p.locator('#tasks .g526question');assert q.count()==3
  assert all(('Обчисли значення виразу' if l=='ua' else 'Oblicz wartość wyrażenia') in s for s in q.all_inner_texts()),q.all_inner_texts()
  p.locator('#previewSheet').click();assert p.locator('#sheet .g529q').count()==3
  assert ('Обчисли значення виразу' if l=='ua' else 'Oblicz wartość wyrażenia') in p.locator('#sheet .g529q').first.inner_text()
  if l=='ua':p.locator('#sheet .g529student').first.screenshot(path='/mnt/data/V544-worksheet-ua.png',animations='disabled')
 for l in ['ua','pl']:
  run('generator-print','school/generator.html',l,'5','topic=natural&unit=2&level=all',1280,lambda p,l=l:generator(p,l))
 # For varied markup in older courses just assert that an active new block and existing practice are rendered.
 for path,l,g,unit in [('school/logarithm11.html','ua','11','0'),('school/derivative10.html','pl','L2','0'),('school/matura-pp.html','pl','L3','0'),('school/matura-pr.html','pl','L3','0')]:
  def check(p):
   assert p.locator('.mt543 .mt541').count()>=1
  run('senior-lesson-'+Path(path).stem,path,l,g,'unit='+unit,390,check)
 b.close()
print(f'PASS {sum(res)}/{len(res)}',flush=True);sys.exit(not all(res))
