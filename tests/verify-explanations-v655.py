"""Independent exact calculation from question text; compare equations and inequalities in sampled worked solutions."""
from fractions import Fraction as F
from math import isqrt
import re, json, sys, collections, importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('numeric',Path(__file__).with_name('verify-explanations-v653.py')); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
def calc(s,x=0,y=0):
 s=s.replace(r'x_{\max}','M').replace('²','^2').replace('−','-').replace(':','/');s=re.sub(r'\s+','',s)
 s=re.sub(r'(?<=[0-9xy)])(?=[xy(])','*',s)
 s=s.replace('x',f'({x})').replace('y',f'({y})').replace('M',f'({x})')
 return mod.value(s)
def residual(eq,x=0,y=0):
 a,b=eq.split('=');return calc(a,x,y)-calc(b,x,y)
def affine(eq):
 c=residual(eq);a=residual(eq,1)-c;b=residual(eq,0,1)-c;assert residual(eq,2,3)==2*a+3*b+c;return a,b,c
def linear(eq):
 a,b,c=affine(eq);assert a and b==0;return -c/a
def roots(eq):
 c=residual(eq);p=residual(eq,1);m=residual(eq,-1);a=(p+m)/2-c;b=(p-m)/2;assert a and residual(eq,2)==4*a+2*b+c
 D=b*b-4*a*c;d=F(isqrt(D.numerator),isqrt(D.denominator));assert d*d==D
 return sorted([(-b-d)/(2*a),(-b+d)/(2*a)])
def ine(eq):
 l,op,r=re.split(r'(\\le|\\ge|<|>)',eq);a,b,c=affine(l+'='+r);assert a and not b
 return -c/a, (op in ('<',r'\le'))==(a>0),op in (r'\le',r'\ge')
def checkeq(step,x,y=0):
 vals=[calc(t,x,y) for t in step.split('=')];assert len(vals)>1 and all(v==vals[0] for v in vals),(step,vals);return len(vals)-1
def check(row):
 k,l,q,sol=row['template'],row['level'],row['q'],row['solution'];qs=mod.math_segments(q);ss=mod.math_segments(sol);n=0
 if k.startswith('equations7'):
  eq=qs[-1] if qs else q.split(': ')[-1].rstrip('.');x=linear(eq);v=x
  for step in ss[0].split(r';\quad'):
   n+=checkeq(step,x)
   parts=step.split('=');assert all(linear(a+'='+b)==x if affine(a+'='+b)[0] else residual(a+'='+b,x)==0 for a,b in zip(parts,parts[1:]))
 elif k.startswith('linearineq9'):
  eq=qs[-1];z,left,inc=ine(eq);v=z
  if l=='D':
   lo,hi=map(int,re.findall(r'-?\d+',qs[0]));v=sum((i<z or inc and i==z) if left else (i>z or inc and i==z) for i in range(lo,hi+1))
  for step in ss:
   if re.search(r'\\le|\\ge|<|>',step):assert ine(step)==(z,left,inc);n+=1
   elif '=' in step:n+=checkeq(step,z);assert calc(step.split('=')[-1])==v
   else:assert calc(step)==z;n+=1
 elif k.startswith('systems9'):
  e1,e2=qs[0].replace(r'\begin{cases}','').replace(r'\end{cases}','').split(r',\\');e2=e2.rstrip('.')
  a,b,c=affine(e1);d,e,f=affine(e2);det=a*e-b*d;assert det
  x=(b*f-c*e)/det;y=(c*d-a*f)/det
  assert residual(e1,x,y)==residual(e2,x,y)==0
  v= (x+y if l=='C' else y if l=='D' else x) if k.endswith(':1') else (x*y if l=='C' else y if l=='D' else x) if k.endswith(':2') else (y if l=='A' else x+y if l=='C' else x)
  for step in ss[0].split(r';\quad'):n+=checkeq(step.strip(),x,y)
 else:
  eq=q.split(': ')[-1].rstrip('.');rr=roots(eq);assert rr[0]!=rr[1];v=rr[-1];offset=int(re.search(r'\(x\+(\d+)\)',eq).group(1)) if l=='D' else 0
  for step in ss[0].split(r';\quad'):
   step=step.strip()
   if step.startswith(r'x_{\max}'):
    n+=checkeq(step,v);continue
   if r'\lor ' in step:
    for t,x in zip(step.split(r'\lor '),rr):n+=checkeq(t,x,x+offset)
   else:
    for x in rr:n+=checkeq(step,x,x+offset)
 assert F(row['a'])==v,(row['a'],v)
 return n
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));c=collections.Counter();n=0
 for row in rows:
  try:n+=check(row)
  except Exception as e:raise AssertionError((row['template'],row['level'],row['q'],row['solution'],str(e))) from e
  c[(row['template'],row['level'])]+=1
 print(f'PASS {len(rows)} exact answers, {n} verified equality/inequality relations, {len(c)} template/level combinations')
 for k,v in sorted(c.items()):print(*k,v)
