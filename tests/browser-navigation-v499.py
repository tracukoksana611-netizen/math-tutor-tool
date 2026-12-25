"""Isolated Chromium DOM/layout tests. No external network or real GitHub navigation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse
import re,json,os,sys
root=Path(__file__).resolve().parents[1]
base='https://example.com/math-tutor-tool/'

def prepared(path, query, saved):
 f=root/path; html=f.read_text(); url=base+('' if path=='index.html' else path)+query; deferred=[]
 def local(src):
  p=(root/src[len('/math-tutor-tool/'):]) if src.startswith('/math-tutor-tool/') else (f.parent/src)
  return p.resolve() if p.resolve().is_relative_to(root) and p.is_file() else None
 def script(m):
  src=m.group(1);p=local(src)
  if not p or p.name=='index-v325-layout.js':return '' # separate React app not tested in this harness
  content=p.read_text();tag='<script>'+content.replace('</script','<\\/script')+'\n</script>'
  if 'defer' in m[0] or 'type="module"' in m[0]:deferred.append(tag);return ''
  return tag
 html=re.sub(r'<script\b[^>]*src=["\']([^"\']+)["\'][^>]*>\s*</script>',script,html,flags=re.I)
 def css(m):
  p=local(m.group(1));return '<style>'+p.read_text()+'</style>' if p else ''
 html=re.sub(r'<link\b[^>]*href=["\']([^"\']+\.css)["\'][^>]*>',css,html,flags=re.I)
 # Replace only location reads in the test copy; simulate replaceState and local storage.
 html=re.sub(r'\blocation\.(href|search|pathname|origin)',r'window.__mtLocation.\1',html)
 tail=''.join(deferred);tail=re.sub(r'\blocation\.(href|search|pathname|origin)',r'window.__mtLocation.\1',tail)
 setup='<base href="'+url+'"><script>window.__mtLocation=new URL('+json.dumps(url)+');window.__mem='+json.dumps({'mt-navigation-v499':json.dumps(saved)})+';Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.__mem[k]??null,setItem:(k,v)=>window.__mem[k]=String(v),removeItem:k=>delete window.__mem[k]}});history.replaceState=(_a,_b,u)=>{window.__mtLocation=new URL(u,window.__mtLocation)};</script>'
 html=re.sub(r'(<html\b[^>]*>)',lambda m:m[0]+setup,html,count=1,flags=re.I)
 return html+tail

cases=[('index.html','?mode=school&lang=ua&grade=9','school','ua','9'),('index.html','?mode=school&lang=pl&grade=L2','school','pl','L2'),('school/games.html','?lang=ua&grade=8','games','ua','8'),('index.html','?mode=nmt&lang=pl&grade=L2','nmt','pl','L2'),('school/natural.html','?lang=ua&unit=0','school','ua','5'),('school/divisibility.html','?lang=pl&unit=0','school','pl','6'),('school/generator.html','?lang=pl&grade=L2','generator','pl','L2'),('school/games.html','?lang=ua&grade=7','games','ua','7'),('teacher/index.html','?lang=ua&grade=9','teacher','ua','9'),('teacher/index.html','?lang=pl&grade=L2','teacher','pl','L2'),('teacher/board.html','?lang=pl&grade=L2','teacher','pl','L2'),('teacher/homework.html','?lang=pl&grade=L2','teacher','pl','L2'),('nmt-2026.html','?lang=ua&grade=11','nmt','ua','11'),('nmt-viewer.html','?src=past-nmt/2026/23-travnia.html&lang=ua&grade=11','nmt','ua','11')]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 results=[]
 for width in [320,1280]:
  for path,q,mode,lang,grade in cases:
   page=browser.new_page(viewport={'width':width,'height':800});page.route('**/*',lambda r:r.abort());errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   try:
    page.set_content(prepared(path,q,{'lang':'ua','ua':'9','pl':'L2'}),wait_until='domcontentloaded',timeout=8000)
    page.wait_for_selector('#mt-global-nav [data-mode=teacher]',timeout=2500)
    nav=page.locator('#mt-global-nav');state=nav.evaluate('''n=>({count:document.querySelectorAll('#mt-global-nav').length,ctx:[n.dataset.lang,n.dataset.grade],current:n.querySelector('[aria-current=page]')?.dataset.mode, height:n.getBoundingClientRect().height,overflow:n.scrollWidth>n.clientWidth+1,links:[...n.querySelectorAll('[data-mode]')].map(a=>({href:a.getAttribute('href'),w:a.getBoundingClientRect().width,h:a.getBoundingClientRect().height,overflow:a.scrollWidth>a.clientWidth+1}))})''')
    assert state['count']==1 and state['ctx']==[lang,grade] and state['current']==mode,state
    assert len(state['links'])==8 and not state['overflow'] and all(a['w']>0 and a['h']>=44 and not a['overflow'] for a in state['links']),state
    for a in state['links']:
     if 'matura-' in a['href']:assert 'lang=pl' in a['href'] and 'grade='+('L4' if lang=='ua' else grade) in a['href'],a
     else:assert 'lang='+lang in a['href'] and 'grade='+grade in a['href'],a
    if path=='index.html' and mode=='school':
     assert page.locator('#mt-portal [data-grade="'+grade+'"]').get_attribute('aria-pressed')=='true'
     page.locator('#mt-portal [data-lang="'+('pl' if lang=='ua' else 'ua')+'"]').click();new=page.evaluate('MTNavigation.get()');assert new==({'lang':'pl','grade':'L2'} if lang=='ua' else {'lang':'ua','grade':'9'}),new
     page.locator('#mt-portal [data-lang="'+lang+'"]').click();assert page.evaluate('MTNavigation.get()')=={'lang':lang,'grade':grade}
    if path=='school/games.html':assert page.locator('#grade').input_value()==grade
    if path.startswith('teacher/'):
     assert page.locator('html').get_attribute('lang')==('pl' if lang=='pl' else 'uk')
    if path=='teacher/index.html':
     page.locator('#language').click();page.wait_for_timeout(30);assert page.evaluate('MTNavigation.get().lang')==('pl' if lang=='ua' else 'ua')
    if path=='nmt-viewer.html':assert page.locator('#test').bounding_box()['y']>=nav.bounding_box()['height']
    assert not errors,errors
    results.append({'width':width,'page':path+q,'status':'pass'})
   except Exception as e:results.append({'width':width,'page':path+q,'status':'fail','error':str(e)[:700],'js':errors})
   finally:page.close()
   print(json.dumps(results[-1],ensure_ascii=False),flush=True)
 browser.close();print(json.dumps({'total':len(results),'pass':sum(r['status']=='pass' for r in results)}),flush=True);sys.exit(any(r['status']!='pass' for r in results))
