"""Independent checks of new questions (numeric keys parsed from the wording)."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import re, json, os, subprocess, tempfile
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'samples.json'
 subprocess.run(['node','tests/lessons-v558.cjs'],cwd=root,env={**os.environ,'V558_SAMPLES':str(p)},check=True)
 samples=json.loads(p.read_text())
def num(q,p):
 m=re.search(p,q);assert m,(q,p);return tuple(map(int,m.groups()))
def coeff(s):
 if s.startswith(r'\frac'):
  a,b=num(s,r'\\frac\{(\d+)\}\{(\d+)\}');return F(a,b)
 return F(s)
for v in samples:
 q=v['q'].replace(r'\(','').replace(r'\)','');k=v['level'];t=v['topic'];a=F(str(v['a']));
 if t=='ua6-sector':
  if k in 'AB':
   r,ang=num(q,r'(\d+) см, центральний кут(?: сектора)? (\d+)°');z=F(ang,360)*(r*r if k=='A' else 2*r)
  elif k=='C':
   m=re.search(r'Площа круга (\d+)\\pi см², площа сектора (.*?)\\pi',q);assert m,q;z=360*coeff(m[2])/F(m[1])
  else:
   m=re.search(r'Довжина дуги сектора (.*?)\\pi см, центральний кут (\d+)°',q);assert m,q;z=180*coeff(m[1])/int(m[2])
 elif t=='ua6-lines':
  if k=='A':x,y=num(q,r'ординатами (\d+) і (\d+)');z=abs(y-x)
  elif k=='B':x,y=num(q,r'абсцисами (-?\d+) та (\d+)');z=abs(y-x)
  elif k=='C':x,=num(q,r'стороною кут (\d+)°');z=90-x
  else:x,y=num(q,r'прямими (\d+) см і (\d+) см');z=x+y
 elif t=='ua10-continuity':
  if k=='A':b,c,x=num(q,r'f\(x\)=(\d+)x\+(\d+).*?x\\to (\d+)');z=b*x+c
  elif k=='B':b,c,x=num(q,r'f\(x\)=(\d+)x\+(\d+).*?x\\ne (\d+)');z=b*x+c
  elif k=='C':b,c,x,y=num(q,r'f\(x\)=(\d+)x\+(\d+).*?x<(\d+).*?x\\ge (\d+)');assert x==y;z=b*x+c-x
  else:
   s,x,y=num(q,r'\\frac\{x\^2-(\d+)\}\{x-(\d+)\}.*?x\\ne (\d+)');assert s==x*x and x==y;z=x+y
 elif t=='ua10-stereoaxioms':
  x,=num(q,r'(\d+) (?:різних )?точок');z=comb(x,2) if k in 'AD' else comb(x,3) if k=='B' else x
 elif t.endswith('vieteparam'):
  if k=='A':s,x=num(q,r'x\^2-(\d+)x\+m=0 ma pierwiastek (\d+)');z=x*(s-x)
  elif k=='B':p,x,y=num(q,r'x\^2-mx\+(\d+)=0 ma pierwiastki (\d+) i (\d+)');assert p==x*y;z=x+y
  else:
   s,=num(q,r'x\^2-(\d+)x\+m=0');z=F(s*s,4) if k=='C' else sum(s*s>4*m and m>0 for m in range(1,s*s+1))
 else:raise AssertionError(t)
 assert a==z,(q,a,z)
print(f'PASS: {len(samples)} keys independently recomputed from question wording, including rational answers.')
