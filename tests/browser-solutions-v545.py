"""Isolated Chromium tests of V545; external resources blocked."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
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
 def lesson(p,sel,idx,answer,lang,expected=None,screen=None):
  card=p.locator(sel).nth(idx);assert card.count()==1,sel
  assert not card.locator('.mt545-worked').is_visible(),'solution visible before reveal'
  card.locator('input').first.fill(answer);card.locator('button').first.click();assert ('Правильно' if lang=='ua' else 'Poprawnie') in card.inner_text(),card.inner_text()
  card.locator('details > summary').first.click();w=card.locator('.mt545-worked');assert w.is_visible();assert w.locator('.mt545-steps > li').count()>0
  if expected:assert expected in w.inner_text(),w.inner_text()
  if screen:card.screenshot(path='/mnt/data/'+screen,animations='disabled')
 def frac(p,l):
  lesson(p,'.mt505-card',1,'7/12',l,'10','V545-fractions-'+l+'.png')
  hw=p.locator('.mt505-key');hw.locator('summary').first.click();assert hw.locator('.mt545-homework').count()==2;hw.locator('.mt545-homework summary').first.click();assert hw.locator('.mt545-worked').first.is_visible()
 for l,w in [('ua',390),('pl',320)]:
  run('fractions','school/fractions.html',l,'5','unit=4',w,lambda p,l=l:frac(p,l))
  run('linear-equation','school/equations7.html',l,'7','unit=0',w,lambda p,l=l:lesson(p,'.mt507-card',0,'5',l,'20','V545-equation-'+l+'.png'))
  run('percent','school/proportions.html',l,'6','unit=7',w,lambda p,l=l:lesson(p,'.mt506-card',0,'120',l,'120'))
  run('rational','school/rational8.html',l,'8','unit=0',w,lambda p,l=l:lesson(p,'.mt508-card',0,'5',l,'5'))
  run('inequality','school/inequalities9.html',l,'9','unit=0',w,lambda p,l=l:lesson(p,'.mt509-card',0,'10',l,'10'))
 def older(p,sel,lang):
  card=p.locator(sel).first;assert card.count();d=card.locator('details').last;d.locator('summary').first.click();assert d.locator('.mt545-worked').is_visible();assert d.locator('ol li').count()>0
 run('exponential','school/exponential11.html','ua','11','unit=0',390,lambda p:older(p,'.g11-task','ua'))
 run('geometry','school/linesplanes10.html','pl','L2','unit=0',1280,lambda p:older(p,'.g11-task','pl'))
 for l,path,topic in [('ua','ua-curriculum','remainder'),('pl','pl-curriculum','speed')]:
  run('supplement','school/'+path+'.html',l,'5','topic='+topic,390,lambda p,l=l:older(p,'.u531-task',l))
 for path in ['matura-pp','matura-pr']:
  run(path,'school/'+path+'.html','pl','L3','',390,lambda p:older(p,'.task','pl'))
 def game(p,l):
  p.select_option('#game','quest');p.locator('.hint523 summary').first.click();p.locator('.hint523 details summary').first.click();assert p.locator('.hint523 .mt545-worked').is_visible();assert p.locator('.hint523 .mt545-steps li').count()>0
  if l=='ua':p.locator('.hint523').screenshot(path='/mnt/data/V545-game-ua.png',animations='disabled')
 for l in ['ua','pl']:
  run('game','school/games.html',l,'5','topic=natural&unit=2&level=all',390,lambda p,l=l:game(p,l))
 def generator(p,l):
  p.fill('#count','3');p.click('#generate');card=p.locator('#tasks .g526task').first;assert card.count();card.locator('details summary').last.click();assert card.locator('.mt545-worked').is_visible()
  p.locator('#previewSheet').click();assert p.locator('#sheet .g529keys .mt545-worked').count()>0
 for l in ['ua','pl']:
  run('generator','school/generator.html',l,'5','topic=natural&unit=2&level=all',1280,lambda p,l=l:generator(p,l))
 b.close()
print(f'PASS {sum(res)}/{len(res)}',flush=True);sys.exit(not all(res))
