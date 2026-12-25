from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote,parse_qs
import re, json, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
local=external=0; missing=[]; backend=[]; viewer=0
class Parser(HTMLParser):
 def handle_starttag(self,tag,attrs):
  global local,external,viewer
  for a,v in attrs:
   if a not in ['href','src','poster'] or not v or v.startswith(('#','data:','javascript:','mailto:','tel:')):continue
   u=urlsplit(v)
   if u.scheme or u.netloc:external+=1;continue
   if not u.path:continue
   p=unquote(u.path); target=(root/p.removeprefix('/math-tutor-tool/')) if p.startswith('/math-tutor-tool/') else (root/p.lstrip('/') if p.startswith('/') else f.parent/p)
   if target.is_dir():target=target/'index.html'
   local+=1
   if not target.is_file():
    if p.startswith('/api/nmt-archive/') and f.parent.parent.name=='past-nmt' and 'id="server" hidden' in text: backend.append((str(f.relative_to(root)),v))
    else:missing.append((str(f.relative_to(root)),v))
   if target.name=='nmt-viewer.html' and 'src' in parse_qs(u.query):
    viewer+=1;assert (root/parse_qs(u.query)['src'][0]).is_file(),v
pages=list(root.rglob('*.html'))
for f in pages:
 text=f.read_text(errors='replace');Parser().feed(text)
svg=list(root.rglob('*.svg'))
for f in svg:ET.parse(f)
print(json.dumps(dict(html_pages=len(pages),local_references=local,external_references=external,missing_local=missing,conditional_backend_refs=backend,nmt_viewer_src_checks=viewer,svg_xml=len(svg)),ensure_ascii=False,indent=2))
assert not missing,missing
