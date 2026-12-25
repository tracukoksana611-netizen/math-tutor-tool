"""Chromium checks for V509, via intercepted project URLs; no external network."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse,unquote
import json, mimetypes,os,sys,re,base64
root=Path(__file__).resolve().parents[1]
base='https://example.com/math-tutor-tool/'
mods={n:{l:list(range(k)) for l in ['ua','pl']} for n,k in [('inequalities9', 5), ('linearineq9', 6), ('quadraticfn9', 6), ('quadraticineq9', 6), ('systems9', 6), ('arithmeticprogression9', 6), ('geometricprogression9', 6), ('coordinates9', 6), ('vectors9', 7), ('triangles9', 6), ('polygons9', 6), ('statistics9', 6)]}
data=json.loads((root/'assets/grade9-v509-data.js').read_text().split('const data=',1)[1].split(';if(typeof module',1)[0])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage']);results=[]
 for w in [390]:
  ctx=b.new_context(viewport={'width':w,'height':900},service_workers='block')
  def local(r):
   u=urlparse(r.request.url)
   if u.hostname!='example.com' or not u.path.startswith('/math-tutor-tool/'):r.abort();return
   f=(root/unquote(u.path[len('/math-tutor-tool/'):])).resolve()
   if f.is_file() and f.is_relative_to(root):r.fulfill(status=200,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream',body=f.read_bytes())
   else:r.fulfill(status=404,body='not found')
  ctx.route('**/*',local)
  for n,g in mods.items():
   if os.environ.get("MT_MODULE") and n!=os.environ["MT_MODULE"]:continue
   for lang,arr in g.items():
    for unit,k in enumerate(arr):
     if os.environ.get("MT_SAMPLE") and unit != 0:continue
     page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
     try:
      f=root/'school'/f'{n}.html';url=base+f'school/{n}.html?lang={lang}&unit={unit}';html=f.read_text();deferred=[]
      def resolve(src):
       return (root/src.removeprefix('/math-tutor-tool/')) if src.startswith('/math-tutor-tool/') else (f.parent/src).resolve()
      def script(m):
       q=resolve(m[1]);
       if not q.is_file() or not q.is_relative_to(root):return ''
       tag='<script'+(' data-geometry="1"' if 'data-geometry="1"' in m[0] else '')+'>'+q.read_text().replace('</script','<\\/script')+'\n</script>'
       if 'defer' in m[0]:deferred.append(tag);return ''
       return tag
      html=re.sub(r'<script\b[^>]*src=["\']([^"\']+)["\'][^>]*>\s*</script>',script,html,flags=re.I)
      def css(m):
       q=resolve(m[1]);
       if not q.is_file() or not q.is_relative_to(root):return ''
       code=q.read_text()
       def image(m):
        im=(q.parent/m[1].strip('\"\'')).resolve()
        if im.is_file() and im.is_relative_to(root):return 'url(data:'+str(mimetypes.guess_type(str(im))[0])+';base64,'+base64.b64encode(im.read_bytes()).decode()+')'
        return m[0]
       return '<style>'+re.sub(r'url\(([^)]+)\)',image,code)+'</style>'
      html=re.sub(r'<link\b[^>]*href=["\']([^"\']+\.css)["\'][^>]*>',css,html,flags=re.I)
      html=html+''.join(deferred);html=re.sub(r'\blocation\.(href|search|pathname|origin)',r'window.__mtLocation.\1',html)
      setup='<base href="'+url+'"><script>window.__mtLocation=new URL('+json.dumps(url)+');window.__mem={};Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.__mem[k]??null,setItem:(k,v)=>window.__mem[k]=String(v)}});</script>'
      html=re.sub(r'(<html\b[^>]*>)',lambda m:m[0]+setup,html,count=1,flags=re.I)
      page.set_content(html,wait_until='domcontentloaded',timeout=8000)
      page.wait_for_selector('#mt-grade9-v509',timeout=4000)
      workshop=page.locator('#mt-grade9-v509');assert workshop.locator('.mt509-card').count()==4
      for i,q in enumerate(data[n][str(k)]['tasks']):
       field=workshop.locator(f'#mt509-answer-{i}');field.fill(q['answer'].replace('.',','));workshop.locator('.mt509-card').nth(i).locator('button').click(timeout=3000);assert workshop.locator('.mt509-feedback').nth(i).get_attribute('data-ok')=='true',(n,lang,unit,i)
      assert '4 / 4' in workshop.locator('.mt509-score').inner_text();assert workshop.locator('.mt509-homework li').count()==4
      assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not errors,errors
      if n=='quadraticfn9' and lang=='ua' and unit==0:workshop.screenshot(path='/mnt/data/V509-grade9-preview.png',animations='disabled')
      rec={'page':n,'lang':lang,'unit':unit,'width':w,'status':'pass','checked':4}
     except Exception as e:rec={'page':n,'lang':lang,'unit':unit,'width':w,'status':'fail','error':str(e)[:350],'js':errors}
     results.append(rec);print(json.dumps(rec,ensure_ascii=False),flush=True);page.close()
  ctx.close()
 b.close();print(json.dumps({'total':len(results),'pass':sum(r['status']=='pass' for r in results)}),flush=True);sys.exit(any(r['status']!='pass' for r in results))
