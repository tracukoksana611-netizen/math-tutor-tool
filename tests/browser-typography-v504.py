"""Chromium checks for V504, via intercepted project URLs; no external network."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse,unquote
import json, mimetypes,os,sys,re,base64
root=Path(__file__).resolve().parents[1]
base='https://example.com/math-tutor-tool/'
mods={'natural':5,'quadraticfn9':9,'functions10':10,'stereometry10':10}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage']);results=[]
 for w in [390,1280]:
  ctx=b.new_context(viewport={'width':w,'height':900},service_workers='block')
  def local(r):
   u=urlparse(r.request.url)
   if u.hostname!='example.com' or not u.path.startswith('/math-tutor-tool/'):r.abort();return
   f=(root/unquote(u.path[len('/math-tutor-tool/'):])).resolve()
   if f.is_file() and f.is_relative_to(root):r.fulfill(status=200,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream',body=f.read_bytes())
   else:r.fulfill(status=404,body='not found')
  ctx.route('**/*',local)
  for n,g in mods.items():
   if os.environ.get("V504_MODULE") and n != os.environ["V504_MODULE"]: continue
   for lang in ['ua','pl']:
    if int(os.environ.get("V504_START", "0")) > ([390,1280].index(w)*len(mods)*2 + list(mods).index(n)*2 + ["ua","pl"].index(lang)): continue
    page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    try:
     f=root/'school'/f'{n}.html';url=base+f'school/{n}.html?lang={lang}&unit=0';html=f.read_text();deferred=[]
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
     page.wait_for_selector('#mt-type504',timeout=4000)
     def measure(): return page.evaluate("""()=>({body:parseFloat(getComputedStyle(document.body).fontSize), title:parseFloat(getComputedStyle(document.querySelector('h1')).fontSize),width:document.documentElement.scrollWidth,mode:document.documentElement.dataset.mtFont,stored:localStorage.getItem('mt-typography-v504')})""")
     state=measure();assert state['body']==17,state
     page.locator('#mt-type504 [data-font=compact]').click(timeout=3000);compact=measure();assert abs(compact['body']-15.3)<.03 and compact['stored']=='compact',compact
     page.locator('#mt-type504 [data-font=large]').click(timeout=3000);large=measure();assert abs(large['body']-19.55)<.03 and large['stored']=='large',large
     assert compact['title']<state['title']<large['title'],(compact,state,large)
     assert max(compact['width'],state['width'],large['width'])<=w+1,(compact,state,large)
     page.locator('#mt-type504 [data-font=standard]').click();assert measure()['body']==17
     page.emulate_media(media='print');assert page.locator('#mt-type504').is_hidden();page.emulate_media(media='screen')
     assert not errors,errors
     if n=='natural' and lang=='ua' and w==1280:page.screenshot(path='/mnt/data/V504-font-preview.png',animations='disabled')
     state.update({'compact':compact,'large':large,'printHidden':True})
     rec={'page':n,'lang':lang,'width':w,'status':'pass','measurements':state}
    except Exception as e:rec={'page':n,'lang':lang,'width':w,'status':'fail','error':str(e)[:350],'js':errors}
    results.append(rec);print(json.dumps(rec,ensure_ascii=False),flush=True);page.close()
  ctx.close()
 b.close();print(json.dumps({'total':len(results),'pass':sum(r['status']=='pass' for r in results)}),flush=True);sys.exit(any(r['status']!='pass' for r in results))
