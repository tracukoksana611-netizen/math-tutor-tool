"""Local DOM/browser regression; inlines repository scripts because direct URL navigation may be blocked.
No external network; tests real exercise code and DOM mutation behavior, not GitHub Pages delivery.
Requires playwright + Chromium; optional executable via CHROMIUM_PATH.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse, unquote
import sys, re, json, os, mimetypes, time
root=Path(__file__).resolve().parents[1]
query='';path='';href='';failed_once=False
retry_mode=os.environ.get('MT_TEST_RETRY')=='1'
game_scripts={'game-quest-v406.js','memory-v411.js','loto-v412.js','geometry-game-v413.js'}
base='https://example.com/math-tutor-tool/'
selected=[('natural',u,lang) for u in range(7) for lang in ['ua','pl'] if not(lang=='pl' and u==6)]+[('divisibility',u,lang) for u in range(5) for lang in ['ua','pl']]
selected += [(f.stem,0,'ua') for f in sorted((root/'school').glob('*.html')) if f.stem not in ['natural','divisibility']]
if len(sys.argv)>1: selected=[x for x in selected if x[0] in sys.argv[1:]]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    context=browser.new_context(service_workers='block',viewport={'width':1024,'height':768})
    def route_local(route):
        global failed_once
        u=urlparse(route.request.url)
        if u.hostname!='example.com' or not u.path.startswith('/math-tutor-tool/'):
            route.abort();return
        f=(root/unquote(u.path[len('/math-tutor-tool/'):])).resolve()
        if not f.is_relative_to(root) or not f.is_file():route.fulfill(status=404,body='not found');return
        if f.name in game_scripts:
            if retry_mode and f.name=='memory-v411.js' and not failed_once:
                failed_once=True;route.abort();return
            code=f.read_text().replace('location.search',json.dumps(query)).replace('location.pathname',json.dumps(path)).replace('location.href',json.dumps(href))
            route.fulfill(status=200,content_type='application/javascript',body=code)
        else:route.fulfill(status=200,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream',body=f.read_bytes())
    context.route('**/*',route_local)
    results=[]
    for name,unit,lang in selected:
        failed_once=False;start=time.monotonic();page=context.new_page();errors=[];requests=[];page.on('pageerror',lambda e: errors.append(str(e)));page.on('request',lambda r:requests.append(urlparse(r.url).path.split('/')[-1]))
        try:
            f=root/'school'/f'{name}.html';html=f.read_text()
            def inline(m):
                src=m[1];p=(f.parent/src).resolve()
                return '<script'+(' data-geometry="1"' if 'data-geometry="1"' in m[0] else '')+'>'+p.read_text()+'\n</script>' if src.startswith('../') and p.is_relative_to(root) and p.is_file() else ''
            html=re.sub(r'<script\b[^>]*src=["\']([^"\']+)["\'][^>]*>\s*</script>',inline,html,flags=re.I)
            query=f'?lang={lang}&unit={unit}';path=f'/math-tutor-tool/school/{name}.html';href=base+'school/'+name+'.html'+query
            html=html.replace('location.search',json.dumps(query)).replace('location.pathname',json.dumps(path))
            # only change reads of href used for URL construction, not navigation writes
            html=html.replace('new URL(a.href,location.href)',f'new URL(a.href,{json.dumps(href)})')
            html=re.sub(r'(<html\b[^>]*>)',r'\1<base href="'+base+'school/">',html,count=1,flags=re.I)
            page.set_content(html,wait_until='domcontentloaded',timeout=5000)
            page.wait_for_timeout(120)
            state=page.evaluate('''() => ({text:document.body.innerText.trim().length, intro:[...document.querySelectorAll('#practice,#game,#quiz,#expert-d')].map(e=>[e.id,e.querySelectorAll('.mt-exercise-intro').length]), nodes:document.querySelectorAll('*').length})''')
            assert state['text']>0 and all(n<=1 for _,n in state['intro']),state
            before=state['nodes'];initial_ms=round((time.monotonic()-start)*1000);lazy=page.locator('#mt-load-games').count()>0
            if lazy:
                assert not set(requests)&game_scripts,requests
                assert page.locator('.memory411,.loto412,.quest406').count()==0
                page.locator('#mt-load-games').click(timeout=3000)
                if retry_mode:
                    page.wait_for_selector('#mt-game-load-notice button:not([hidden])',timeout=5000)
                    page.locator('#mt-game-load-notice button').click(timeout=3000)
                page.wait_for_selector('#game[data-mt-games-ready="1"]',timeout=5000)
                assert page.locator('.memory411').count()==1 and page.locator('.loto412').count()==1
                assert page.locator('#game.quest406').count()==1
                expected=4 if 'data-geometry="1"' in f.read_text() else 3
                assert len([r for r in requests if r in game_scripts])==expected+int(retry_mode), requests
                assert page.locator('.geo413').count()==int(expected==4)
            # Restart a quest, if present, ensuring recreated nested headings do not trigger runaway observers.
            restart=page.locator('#game .quest406-tools button').first
            if restart.count():
                for _ in range(3):
                    restart.click(timeout=2000);page.wait_for_timeout(50)
                assert page.locator('#game .mt-exercise-intro').count()<=1
            status='pass' if not errors else 'js-error'
            rec=dict(page=name,unit=unit,lang=lang,status=status,ms=round((time.monotonic()-start)*1000),errors=errors,lazy=lazy,initial_nodes=before,initial_ms=initial_ms)
        except Exception as e:
            rec=dict(page=name,unit=unit,lang=lang,status='fail',error=str(e)[:350],errors=errors)
        results.append(rec);print(json.dumps(rec,ensure_ascii=False),flush=True)
        page.close()
    browser.close()
    print(json.dumps({'total':len(results),'pass':sum(r['status']=='pass' for r in results),'fail':sum(r['status']!='pass' for r in results)}),flush=True)
    sys.exit(any(r['status']!='pass' for r in results))
