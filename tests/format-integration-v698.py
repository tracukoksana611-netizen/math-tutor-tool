from pathlib import Path
import subprocess,re,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
raw=(root/'school/mosaic-generator.html').read_text();js=re.search(r'<script>(.*?)</script>',raw,re.S)[1]
subprocess.run(['node','-e',js+'''\nlet n=0;for(const t of TOPICS)for(const l of ['A','B','C'])for(let i=0;i<100;i++){const a=build(t[0],l,i+1000);if(a.length!==20||new Set(a.map(x=>x.a)).size!==20||a.some(x=>!Number.isInteger(x.a)||!x.ua||!x.pl||!x.hu||!x.hp))throw Error(t[0]);n+=a.length}console.log(n+' structural checks');'''],check=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in [320,390,1280]:
  p=b.new_page(viewport={'width':w,'height':900});p.set_content('<main id="out"></main>');p.add_script_tag(content=(root/'assets/math-format-v401.js').read_text());
  for s,sel,n in [('x/2 = 464','mfrac',1),('√16384 ÷ 8','msqrt',1),('1/(1+2/3)','mfrac',2),('x^(3/2)','msup mfrac',1),('√(25/49)','msqrt mfrac',1),('∜256','mroot',1),('log_2 32','msub',1)]:
   p.evaluate('(s)=>document.querySelector("main").innerHTML=MTMath399.format(s)',s);assert p.locator(sel).count()==n,(s,w);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.close()
 print('21 MathML browser checks passed')
 b.close()
