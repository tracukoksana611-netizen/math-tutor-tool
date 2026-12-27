from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse,unquote
import re,json,os,sys,base64,mimetypes
root=Path(__file__).resolve().parents[1];base='https://example.com/math-tutor-tool/'
def prepared(path, query, saved):
 f=root/path; html=f.read_text(); url=base+('' if path=='index.html' else path)+query; deferred=[]
 def local(src):
  p=(root/src[len('/math-tutor-tool/'):]) if src.startswith('/math-tutor-tool/') else (f.parent/src)
  return p.resolve() if p.resolve().is_relative_to(root) and p.is_file() else None
 def script(m):
  src=m.group(1);p=local(src)
  if not p or p.name in ('index-v325-layout.js','latex-v551.js'):return ''
  content=p.read_text();tag='<script>'+content.replace('</script','<\\/script')+'\n</script>'
  if 'defer' in m[0] or 'type="module"' in m[0]:deferred.append(tag);return ''
  return tag
 html=re.sub(r'<script\b[^>]*src=["\']([^"\']+)["\'][^>]*>\s*</script>',script,html,flags=re.I)
 def css(m):
  p=local(m.group(1));return '<style>'+p.read_text()+'</style>' if p else ''
 html=re.sub(r'<link\b[^>]*href=["\']([^"\']+\.css)["\'][^>]*>',css,html,flags=re.I)
 html=re.sub(r'\blocation\.(href|search|pathname|origin)',r'window.__mtLocation.\1',html)
 tail=''.join(deferred);tail=re.sub(r'\blocation\.(href|search|pathname|origin)',r'window.__mtLocation.\1',tail)
 setup='<base href="'+url+'"><script>window.__mtLocation=new URL('+json.dumps(url)+');window.__mem='+json.dumps({'mt-navigation-v499':json.dumps(saved),'mt-game-audio-v548':json.dumps({'enabled':False,'volume':.55})})+';Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.__mem[k]??null,setItem:(k,v)=>window.__mem[k]=String(v),removeItem:k=>delete window.__mem[k]}});history.replaceState=(_a,_b,u)=>{window.__mtLocation=new URL(u,window.__mtLocation)};</script>'
 html=re.sub(r'(<html\b[^>]*>)',lambda m:m[0]+setup,html,count=1,flags=re.I)
 return html+tail

def images(page):
 srcs=page.locator('img').evaluate_all('(imgs)=>imgs.map(e=>e.src)')
 images={}
 for src in set(srcs):
  url=urlparse(src);path=unquote(url.path);marker='/math-tutor-tool/'
  if marker not in path:continue
  f=root/path.split(marker,1)[1]
  if f.is_file() and f.stat().st_size<3_000_000:
   images[src]='data:'+str(mimetypes.guess_type(str(f))[0] or 'image/svg+xml')+';base64,'+base64.b64encode(f.read_bytes()).decode()
 page.evaluate('(images)=>{for(const e of document.images){if(images[e.src])e.src=images[e.src];}}',images)

def latex(page):
 page.add_style_tag(content=(root/'assets/latex-v551.css').read_text());page.evaluate("window.MathJax={startup:{typeset:false},svg:{fontCache:'none'},options:{enableMenu:false},tex:{packages:['base','ams']}};")
 page.add_script_tag(content=(root/'assets/vendor/mathjax-tex-svg-v551.js').read_text())
 page.wait_for_function('window.MathJax?.tex2svg !== undefined',timeout=12000)
 s=(root/'assets/latex-v551.js').read_text().replace("const base=new URL('.',script.src);","const base=new URL('./assets/',window.__mtLocation.origin+'/math-tutor-tool/');")
 page.add_script_tag(content=s);page.wait_for_selector('.mt551-tex',state='attached',timeout=15000)

def run(page,path,q,w=1280):
 page.set_viewport_size({'width':w,'height':900 if w>600 else 844});page.set_content(prepared(path,q,{'lang':'ua','ua':'9','pl':'7'}),wait_until='domcontentloaded',timeout=15000);page.wait_for_timeout(200)

def measure(page):return page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth,nav:document.querySelector("#mt-global-nav")?.scrollWidth,navClient:document.querySelector("#mt-global-nav")?.clientWidth})')

out=Path(os.environ.get("V556_OUTPUT", "/tmp"));out.mkdir(parents=True,exist_ok=True)

o=out;data=list(json.loads((root/"assets/lessons-v556-data.js").read_text().split("=",1)[1].strip().rstrip(";")).values());results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);
 for i,d in enumerate(data):
  w=390 if i%2 else 1280;c=b.new_context(viewport={'width':w,'height':900 if w>600 else 844},service_workers='block');c.route('**/*',lambda route:route.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));id=d['id'];name=f'{id}-{w}'
  try:
   p.set_content(prepared('school/'+id+'.html','?lang=ua&grade='+d['grade']+'&unit=0',{'lang':'ua','ua':d['grade'],'pl':'7'}),wait_until='domcontentloaded',timeout=20000);latex(p);images(p)
   p.wait_for_selector('#practice .task',timeout=10000);p.wait_for_selector('#theory .mt551-tex svg',state='attached',timeout=15000)
   assert p.locator('#practice .task').count()==4 and p.locator('#homework .task').count()==4
   assert p.locator('#theory .mt551-tex svg').count()>=1
   # answer text in hidden details may contain MathJax duplicate source; get original accessible text from source or text
   ans=p.locator('#practice .task').first.locator('details').last.locator('p').last.evaluate('e=>{let v=e.querySelector(".mt551-tex");return v?v.getAttribute("aria-label"):e.textContent.replace("Відповідь:","").trim()}');p.locator('#answer0').fill(ans);p.locator('[data-check="0"]').click();assert 'Правильно!' in p.locator('#feedback0').inner_text(),ans
   p.locator('#answer1').fill('wrong');p.locator('[data-check="1"]').click();assert 'Спробуй' in p.locator('#feedback1').inner_text()
   assert p.locator('#game a[target="_blank"]').count()==4
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),p.evaluate('[document.documentElement.scrollWidth,innerWidth]')
   p.wait_for_function('document.querySelector("#hero img").naturalWidth>0',timeout=5000)
   assert not err,err
   if id in ['ua5-ray','ua6-periodic','ua8-squaregraph','ua8-rootgraph','ua9-sets']:p.locator('#hero').scroll_into_view_if_needed();p.screenshot(path=str(o/f'V556-{name}.png'),full_page=False)
   p.locator('#regenerate556').click();assert p.locator('#score556').inner_text()=='Правильно: 0 з 4'
   print('PASS',name,'theory, math, 4+4 tasks, check, regen, games, fit',flush=True);results.append(True)
  except Exception as e:print('FAIL',name,repr(e),err[:3],flush=True);results.append(False)
  c.close()
 # catalog integration on actual navigation
 for grade in ['5','6','7','8','9']:
  c=b.new_context(viewport={'width':1280,'height':900},service_workers='block');c.route('**/*',lambda route:route.abort());p=c.new_page()
  try:
   p.set_content(prepared('index.html','?mode=school&lang=ua&grade='+grade,{'lang':'ua','ua':grade,'pl':'7'}),wait_until='domcontentloaded',timeout=20000);p.wait_for_selector('#mt-portal',timeout=10000)
   for d in data:
    if d['grade']==grade:assert p.locator(f'a[href*="{d["id"]}.html"]').count()>0,d['id']
   print('PASS catalog',grade,flush=True);results.append(True)
  except Exception as e:print('FAIL catalog',grade,repr(e),flush=True);results.append(False)
  c.close()
 b.close()
print('TOTAL',sum(results),len(results),flush=True);sys.exit(not all(results))
