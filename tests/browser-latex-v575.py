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

out=Path("/mnt/data")


fixture=r'''<!doctype html><html lang="uk"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{font:18px/1.7 system-ui;max-width:700px;margin:20px auto;padding:10px;color:#183748}p{margin:12px 0}main{padding:10px}h2{font-size:20px}</style><main id="theory"><h2>Формули — LaTeX</h2><p id="ratio">Тангенс: sin α / cos α.</p><p id="trig">sin² α + cos² α = 1.</p><p id="log">Обчисли log_2(1/16).</p><p id="root">∛27, √3/2.</p><p id="abs">Oblicz |3−10|+|−2|.</p><p id="int">Обчисли ∫ від 0 до 2 (3x²−4x+1) dx.</p><p id="explicit">\(\begin{cases}x+y=3\\x-y=1\end{cases}\)</p><p id="safe" data-mt-no-math>Станція 1/8 · PP/PR · 10/12/2026</p><p id="dynamic"></p><label>Відповідь <input value="1/2"></label><script src="assets/math-format-v401.js"></script><script src="assets/latex-v551.js"></script></main></html>'''
scenarios=[('fixture575.html','',390),('fixture575.html','',1280),('school/trigcircle10.html','?lang=ua&grade=10&unit=0',1280),('school/trigcircle10.html','?lang=ua&grade=10&unit=0',390),('school/logarithm11.html','?lang=ua&grade=11&unit=0',390),('school/fractions6.html','?lang=ua&grade=6&unit=5',390),('school/pll3-logeq.html','?lang=pl&grade=L3&unit=0',1280),('school/ua11-integralprops.html','?lang=ua&grade=11&unit=0',390),('school/generator.html','?lang=pl&grade=L3&topic=pll3-logeq&unit=0&level=A',1280),('school/games.html','?lang=ua&grade=8&topic=roots8&unit=0&game=domino',390)]
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);
 for name,q,w in scenarios:
  c=b.new_context(viewport={'width':w,'height':900 if w>600 else 844},service_workers='block');c.route('**/*',lambda route:route.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  try:
   
   if name=='fixture575.html':
    p.set_content(re.sub(r'<script[^>]+src="[^"]+"[^>]*></script>','',fixture));p.evaluate("window.__mtLocation=new URL('https://example.com/math-tutor-tool/fixture575.html')");p.add_script_tag(content=(root/'assets/math-format-v401.js').read_text())
   else:p.set_content(prepared(name,q,{'lang':'ua','ua':'9','pl':'7'}),wait_until='domcontentloaded',timeout=20000)
   if name=='school/generator.html':
    p.select_option('#lang','pl');p.select_option('#grade','L3');p.select_option('#topic','pll3-logeq');p.select_option('#unit','0');p.select_option('#mode','new');p.fill('#count','8');p.click('#generate');assert p.locator('#tasks > li').count()==8
   latex(p);p.wait_for_timeout(450)
   if name=='fixture575.html':
    for id in ['ratio','trig','log','root','abs','int','explicit']:assert p.locator('#'+id+' .mt551-tex mjx-container svg').count()>0,id
    assert '\\frac' in p.locator('#ratio .mt551-tex').get_attribute('data-latex');assert '\\int' in p.locator('#int .mt551-tex').get_attribute('data-latex');assert p.locator('#safe').inner_text()=='Станція 1/8 · PP/PR · 10/12/2026';assert p.locator('input').input_value()=='1/2';p.locator('#dynamic').evaluate('(e)=>e.textContent="cos α / sin α"');p.wait_for_selector('#dynamic .mt551-tex mjx-container svg',state='attached',timeout=5000)
    assert p.locator('#dynamic .mt551-tex').count()==1
    p.locator('main').screenshot(path=str(out/f'V575-formulas-{w}.png'))
   if name=='school/generator.html':
    assert p.locator('#tasks .mt551-tex').count()>0
   assert p.locator('.mt551-tex [data-mml-node="merror"]').count()==0
   assert p.locator('.mt551-tex .mt551-tex').count()==0
   assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),p.evaluate('[document.documentElement.scrollWidth,innerWidth]')
   print('PASS',name,w,'rendered',p.locator('.mt551-tex').count(),'errors',err[:2],flush=True);results.append(True)
  except Exception as e:print('FAIL',name,w,repr(e),err[:3],flush=True);results.append(False)
  c.close()
 b.close()
print('TOTAL',sum(results),len(results),flush=True);sys.exit(not all(results))
