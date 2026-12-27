"""Independent exact calculation from generated question text, not template check fields."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,prod
import re,json,os,subprocess,tempfile
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'samples.json';subprocess.run(['node','tests/lessons-v559.cjs'],cwd=root,env={**os.environ,'V559_SAMPLES':str(p)},check=True);samples=json.loads(p.read_text())
def num(q,p):
 m=re.search(p,q);assert m,(q,p);return tuple(map(int,m.groups()))
for v in samples:
 q=v['q'].replace(r'\(','').replace(r'\)','');k=v['level'];t=v['topic'];a=F(str(v['a']))
 if t=='ua11-realpower':
  if k in 'AC':
   x,p=num(q,r'(\d+)\^\{\\frac([13])2\}');z=isqrt(x)**p;assert isqrt(x)**2==x
  elif k=='B':
   x,y,b,w,c=num(q,r'(\d+)\^\{x\}\\cdot(\d+)\^\{(\d+)\}=(\d+)\^\{(\d+)\}');assert x==y==w>1;z=c-b
  else:x,y=num(q,r'(\d+)\^\{\\sqrt\{(\d+)\}\}');assert x>1;z=isqrt(y)+1
 elif t=='ua11-integralprops':
  if k=='A':b,c=num(q,r'\\int_0\^\{(\d+)\} (\d+)');z=b*c
  elif k=='B':b,=num(q,r'\\int_(\d+)\^0 2x');z=-b*b
  elif k=='C':b,c=num(q,r'dx=(\d+),\\quad\\int_1\^2 f\(x\)dx=(\d+)');z=b+c
  else:b,c=num(q,r'y=x-(\d+).*?x=0,\\ x=(\d+)');z=F(b*b+(c-b)**2,2)
 elif t=='ua11-regularpoly':
  if k=='A':b,=num(q,r'ребро (\d+) см');z=6*b*b
  elif k in 'BC':
   x,y,z0=num(q,r'ребра (\d+), (\d+) і (\d+) см');z=prod([x,y,z0]) if k=='B' else 2*(x*y+y*z0+x*z0)
  else:
   m,f,p=num(q,r'з (\d+) однакових моделей.*? (\d+) граней.*? (\d+)-кутником');z=m*({(4,3):4,(6,4):8,(8,3):6,(12,5):20,(20,3):12}[(f,p)])
 elif t.endswith('horner'):
  if k in 'AB':
   b,c,x=num(q,r'x\^2\+(\d+)x\+(\d+).*?x-(\d+)');z=x*x+b*x+c if k=='A' else b+x
  elif k=='C':b,c,x=num(q,r'x\^3\+(\d+)x\^2\+(\d+)x\+m.*?x-(\d+)');z=-(x*x*x+b*x*x+c*x)
  else:x,y,w=num(q,r'\(x-(\d+)\)\(x\+(\d+)\)\(x-(\d+)\)');z=x-y+w
 elif t.endswith('polyineq'):
  if k in 'AC':
   b,c=num(q,r'x\^4-(\d+)x\^2\+(\d+)=0');roots=[i for i in range(1,isqrt(b)+1) if i**4-b*i*i+c==0];assert len(roots)==2;z=max(roots) if k=='A' else sum(roots)
  elif k=='B':x,y=num(q,r'\(x-(\d+)\)\(x-(\d+)\)<0');z=sum((i-x)*(i-y)<0 for i in range(-y,y+1))
  else:x,y=num(q,r'\(x\^2-(\d+)\)\(x\^2-(\d+)\)\\le0');z=sum((i*i-x)*(i*i-y)<=0 for i in range(-isqrt(y)-1,isqrt(y)+2))
 else:raise AssertionError(t)
 assert a==z,(q,a,z)
print(f'PASS: {len(samples)} keys independently recomputed from question wording.')
