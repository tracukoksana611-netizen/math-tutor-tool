from pathlib import Path
import re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
checks={
'algebra8':['-4','11','немає','ℝ','{3;2}','-1/2;3','-6/5','немає','x=±√7','-2;-1;1;2'],
'algebra9':['(-∞;15/2)','(-∞;-1/2]','[-2;5)','[2;3]','(-∞;2) ∪ (3;+∞)','(2;3)','(-∞;2) ∪ (2;+∞)','{2}','ℝ','[-sqrt(2);sqrt(2)]'],
'algebra19':['(0°;180°)','[0;180]','(30;150)','[0;30] U [150;360)','(45;90) U (225;270)','{0} U (90;180] U (270;360)','(0;45) U (180;225)','[90;180) U [270;360)','[45;90) U [225;270)','(0;360)'],
'geometry20':['5','(1;3)','(2;6)','5','(1;3;3)','(1;-2;3)','2','3','5','(2;-8)'],
'geometry6':['70°','50°','60°','4','60','3√3','9√3','8','6','10'],
}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 for name,keys in checks.items():
  for w in [390,1280]:
   page=b.new_page(viewport={'width':w,'height':920});errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.route('http**',lambda route:route.abort());html=(root/'theory'/f'{name}.html').read_text();html=re.sub(r'<script\b[^>]*\bsrc=[^>]+>\s*</script>','',html);html=re.sub(r'<link\b[^>]*href=[^>]+>','',html);page.set_content(html,wait_until='domcontentloaded',timeout=20000)
   page.locator('[data-tab=test]').click();assert page.locator('#testtasks input').count()==10
   page.locator('#finish').click();assert 'Заповни завдання' in page.locator('#testresult').inner_text();assert page.locator('#t0').is_enabled()
   for i,key in enumerate(keys):page.locator('#t'+str(i)).fill(key)
   page.locator('#finish').click();score=page.locator('#testresult h2').inner_text();assert ('10/10' in score or r'\frac{10}{10}' in score),(name,w,score,page.locator('#testresult').inner_text());assert page.locator('#t0').is_disabled()
   assert not errs,errs
   if name in ['algebra8','algebra19','geometry6'] and w==390:
    page.locator('#testresult').scroll_into_view_if_needed();page.screenshot(path=f'/mnt/data/V606-{name}-{w}.png')
   page.locator('#restarttest').click();assert page.locator('#t0').is_enabled() and page.locator('#t0').input_value()==''
   print('PASS',name,w,score,'incomplete warning; restart',flush=True);page.close()
 b.close()
