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

import json,subprocess,sys
root=Path(__file__).resolve().parents[1];out=Path('/mnt/data');routes=json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(require('./assets/models-v573.js').routes))"],cwd=root));results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);
 for id,model in routes.items():
  for w in [390,1280]:
   c=b.new_context(viewport={'width':w,'height':844 if w==390 else 900},service_workers='block');c.route('**/*',lambda route:route.abort());p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
   try:
    p.set_content(prepared('school/'+id+'.html','',{'lang':'ua','ua':'9','pl':'7'}),wait_until='domcontentloaded',timeout=15000);latex(p);images(p)
    panel=p.locator('.mt573');panel.wait_for(timeout=5000);p.wait_for_function("document.querySelector('.mt573-formula mjx-container svg')",timeout=12000)
    assert panel.locator('[data-mml-node="merror"]').count()==0;assert panel.locator('mjx-assistive-mml').count()==0
    old=panel.get_attribute('data-values');inp=panel.locator('input').first;inp.evaluate("e=>{e.value=e.min;e.dispatchEvent(new Event('input',{bubbles:true}))}");assert panel.get_attribute('data-values')!=old,(old,panel.get_attribute('data-values'))
    panel.locator('button').click();assert panel.get_attribute('data-values')==old
    if model=='circles':
     for a,bb,d,n in [(5,5,0,'inf'),(5,4,1,1),(5,4,9,1),(5,4,7,2),(5,4,10,0)]:
      for key,val in [('r',a),('s',bb),('d',d)]:panel.locator('[data-param='+key+']').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}',val)
      assert json.loads(panel.get_attribute('data-values'))['count']==n
     panel.locator('button').click()
    if model=='sphere':
     panel.locator('[data-param=d]').evaluate('e=>{e.value=e.max;e.dispatchEvent(new Event("input",{bubbles:true}))}');assert json.loads(panel.get_attribute('data-values'))['r']==0;panel.locator('button').click()
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),p.evaluate('[document.documentElement.scrollWidth,innerWidth]')
    assert panel.locator('[data-mml-node="merror"]').count()==0;assert panel.locator('mjx-assistive-mml').count()==0
    assert p.locator('#practice .task').count()==4
    assert not err,err
    if id in ['ua6-sector','ua8-rootgraph','pll3-twocircles','pll4-spheres','pll3-weightedmean','pll2-thales','ua5-anglebisector']:
     panel.screenshot(path=str(out/f'V573-{id}-{w}.png'))
    print('PASS',id,w,'slider reset, model, LaTeX, fit, practice',flush=True);results.append(True)
   except Exception as e:print('FAIL',id,w,repr(e),err[:3],flush=True);results.append(False)
   c.close()
 b.close()
print('TOTAL',sum(results),len(results),flush=True);sys.exit(not all(results))
