from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re
root=Path(__file__).resolve().parents[1]
raw=(root/'assets/pl-curriculum-v532-data.js').read_text();data=json.JSONDecoder().raw_decode(raw.split('const data=')[1])[0]
base='https://example.com/math-tutor-tool/'
def prepared(lesson, query):
    url=base+('school/pl-curriculum.html' if lesson else 'index.html')+query
    setup='<base href="'+url+'"><script>window.__mtLocation=new URL('+json.dumps(url)+');window.__mem={};Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.__mem[k]??null,setItem:(k,v)=>window.__mem[k]=String(v)}});history.replaceState=(_a,_b,u)=>{window.__mtLocation=new URL(u,window.__mtLocation)};</script>'
    scripts=['navigation-v499.js','ua-curriculum-v531-data.js','pl-curriculum-v532-data.js']+(['typography-v504.js','pl-curriculum-v532.js'] if lesson else ['portal-v417.js'])
    css=['navigation-v496.css','readability-v451.css','typography-v504.css']+(['ua-curriculum-v531.css'] if lesson else ['portal-v401.css'])
    script=''.join('<script>'+re.sub(r'\blocation\.(href|search|pathname|origin)',r'window.__mtLocation.\1',(root/'assets'/f).read_text()).replace('</script','<\\/script')+'</script>' for f in scripts)
    style=''.join('<style>'+(root/'assets'/f).read_text()+'</style>' for f in css)
    return '<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+setup+style+'</head><body>'+('<main class="u531-main"></main>' if lesson else '<div id="root"></div>')+script+'</body></html>'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':390,'height':920});p.route('**/*',lambda r:r.abort());errors=[];p.on('pageerror',lambda e: errors.append(str(e)))
    for r in data:
        p.set_content(prepared(True,'?lang=pl&grade='+r['grade']+'&topic='+r['id']),wait_until='domcontentloaded');assert p.locator('h1').inner_text()==r['title'];assert p.locator('.u531-task').count()==4
        for i,q in enumerate(r['tasks']):
            task=p.locator('.u531-task').nth(i);task.locator('input').fill('bad');task.locator('button').click();assert task.locator('.u531-feedback').get_attribute('data-ok')=='false';task.locator('input').fill(q['answer']);task.locator('button').click();assert task.locator('.u531-feedback').get_attribute('data-ok')=='true'
        assert p.locator('.u531-status').inner_text()=='Poprawnie: 4 / 4';assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not errors,errors
        if r['id']=='speed':p.evaluate('scrollTo(0,0)');p.screenshot(path='/mnt/data/V532-lesson-preview.png',full_page=True)
        print('PASS lesson',r['grade'],r['id'],flush=True)
    for grade in ['5','6','7','8','L1','L2','T1','T2']:
        p.set_content(prepared(False,'?mode=school&lang=pl&grade='+grade),wait_until='domcontentloaded');links=p.locator('#school-results a[href*="pl-curriculum.html"]');exp=[r for r in data if r['grade']==grade or (r['grade'].startswith('L') and 'T'+r['grade'][1:]==grade)];assert links.count()==len(exp),(grade,links.count(),len(exp));assert all('grade='+grade in x and 'lang=pl' in x for x in links.evaluate_all('els=>els.map(e=>e.getAttribute("href"))'));p.locator('[data-filter=ready]').click();assert links.count()==len(exp);p.locator('#school-search').fill(exp[0]['title']);assert links.count()==1;assert not errors,errors;print('PASS catalog',grade,flush=True)
    b.close()
