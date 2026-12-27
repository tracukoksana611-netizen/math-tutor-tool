from pathlib import Path
import re,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
# Isolated inline HTML; use an in-memory localStorage stand-in on about:blank.
def load(page,n,stored=None):
 html=(root/'theory'/f'geometry{n}.html').read_text();html=re.sub(r'<script\b[^>]*\bsrc=[^>]+>\s*</script>','',html);html=re.sub(r'<link\b[^>]*href=[^>]+>','',html)
 inject='<script>window.__auditStore='+json.dumps(stored or {},ensure_ascii=False)+';Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.__auditStore[k]??null,setItem:(k,v)=>window.__auditStore[k]=String(v),removeItem:k=>delete window.__auditStore[k]}});</script>'
 html=html.replace('<head>','<head>'+inject,1) if '<head>' in html else inject+html
 page.set_content(html,wait_until='domcontentloaded',timeout=20000)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for n in range(14,22):
  for width in [390,1280]:
   p=b.new_page(viewport={'width':width,'height':920});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.route('http**',lambda route:route.abort());load(p,n)
   res=p.evaluate('''()=>{document.querySelector('[data-tab=practice]').click();const $=id=>document.getElementById(id);let count=0;for(const level of ['A','B','C']){$('level').value=level;$('level').dispatchEvent(new Event('change'));DATA.forEach((d,i)=>{if(d[0]!==level)return;const input=$('ans'+i);input.value=Array.isArray(d[2])?`(${d[2].join(";")})`:String(d[2]);input.dispatchEvent(new Event('input'));document.querySelector('[data-check="'+i+'"]').click();if(!$('feedback'+i).classList.contains('good'))throw Error('wrong '+i);count++})}if($('progress').textContent!==`Правильно: ${count} / ${count}`)throw Error('score');$('level').value='A';$('level').dispatchEvent(new Event('change'));$('ans0').value='9999';$('ans0').dispatchEvent(new Event('input'));if($('feedback0').textContent||$('progress').textContent!==`Правильно: ${count-1} / ${count}`)throw Error('stale grade');return {count,store:window.__auditStore}}''')
   p.close();q=b.new_page(viewport={'width':width,'height':920});q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**',lambda route:route.abort());load(q,n,res['store']);q.evaluate('''count=>{const $=id=>document.getElementById(id);document.querySelector('[data-tab=practice]').click();if($('ans0').value!=='9999'||$('feedback0').textContent||$('progress').textContent!==`Правильно: ${count-1} / ${count}`)throw Error('restore failed');document.querySelector('[data-check="0"]').click();if(!$('feedback0').classList.contains('bad'))throw Error('wrong answer accepted');$('reset').click();if($('ans0').value||$('progress').textContent!==`Правильно: 0 / ${count}`)throw Error('reset');document.querySelector('[data-tab=home]').click();if($('home').hidden)throw Error('home hidden')}''',res['count']);assert not errors,(n,width,errors);q.close()
   print(f'PASS geometry{n} {width}px: {res["count"]} trainer answers, edit, simulated storage restore, wrong answer, reset and homework tab',flush=True)
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':920});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.route('http**',lambda route:route.abort());load(p,13)
  p.evaluate("""()=>{const v=[7*Math.PI,25*Math.PI,2*Math.PI,15*Math.PI,50*(Math.PI/3-Math.sqrt(3)/2),8*(5*Math.PI/3+Math.sqrt(3)/2)];v.forEach((x,i)=>{const a=document.getElementById('ans-'+i);a.value=x.toFixed(2);document.getElementById('chk-'+i).click();if(!document.getElementById('fb-'+i).classList.contains('good'))throw Error('wrong '+i)});const a=document.getElementById('ans-0');a.value='9999';a.dispatchEvent(new Event('input'));if(document.getElementById('fb-0').textContent)throw Error('stale grade');document.getElementById('chk-0').click();if(!document.getElementById('fb-0').classList.contains('err'))throw Error('wrong accepted')}""");assert not errors,errors;p.close();print(f'PASS geometry13 {width}px: 6 practice answers and stale-feedback check',flush=True)
 b.close()
