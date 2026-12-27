"""Recalculate numeric keys from Polish condition text, independent of generator JS."""
import re,json,sys,collections
from fractions import Fraction as F
import sympy as S
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x=S.Symbol('x'); trans=standard_transformations+(implicit_multiplication_application,convert_xor)
def expr(s):return parse_expr(s,local_dict={'x':x},transformations=trans)
def nums(s):return list(map(int,re.findall(r'\d+',s)))
def solve(r):
 k,l,q=r['template'],r['level'],r['q'];m=re.findall(r'\\\((.*?)\\\)',q);g=nums(q)
 if k.endswith('limits3:0'):
  if l=='A':a,b,c,d=g;return F(a,c)
  if l=='B':a,_,b,d,c,_,b2=g;assert b==b2;return F(a,c)
  if l=='C':A,_,b,a=g;assert A==a*a;return F(b,a+int(S.sqrt(A)))
  a,b,c,d,a2,c2=g;assert (a,c)==(a2,c2);return F(b,c)-F(a*d,c*c)
 if k.endswith('limits3:1'):
  if l=='C':s,a=g;return 1-F(a,s)
  a,b,d=g;ratio=F(-b if l=='B' else b,d);return F(a,1-ratio)*(ratio**2 if l=='D' else 1)
 if k=='plcalc3:0':
  if l=='A':p,a,_,p2,p3=g;assert p2==p*p and p3==p;return S.cancel(a*(x*x-p2)/(x-p)).subs(x,p)
  if l=='C':f=expr(m[0].split('=',1)[1]);p=int(re.search(r'odciętej (\d+)',q)[1]);return f.subs(x,p)-p*S.diff(f,x).subs(x,p)
  p=int(re.search(r"f'\((\d+)\)",m[0])[1]);return S.diff(expr(m[1].split('=',1)[1]),x).subs(x,p)
 if k=='plcalc3:1':
  if l=='A':f=expr(m[0].split('=',1)[1]);return S.solve(S.diff(f,x),x)[0]
  if l=='B':f=expr(m[0].split('=',1)[1]);h=int(re.search(r'\[0;(\d+)\]',q)[1]);return max(f.subs(x,z) for z in [0,h]+[z for z in S.solve(S.diff(f,x),x) if 0<=z<=h])
  N=g[0];f=x*(S.Rational(N,2)-x) if l=='C' else x*(N-2*x);return f.subs(x,S.solve(S.diff(f,x),x)[0])
 if k=='techpractice5:2':
  if l=='A':f=expr(m[0].split('=',1)[1]);p=int(re.search(r'odciętej (\d+)',q)[1]);return S.diff(f,x).subs(x,p)
  if l=='B':f=expr(m[0].split('=',1)[1]);roots=sorted(S.solve(S.diff(f,x),x));return roots[-1]-roots[0]
  if l=='C':p,a,b,c=g;return S.diff((a*x+b)/(x+c),x).subs(x,p)
  L,L2=g;assert L==L2;f=x*(L-2*x)**2;crit=[z for z in S.solve(S.diff(f,x),x) if 0<z<S.Rational(L,2)];assert len(crit)==1 and S.diff(f,x,2).subs(x,crit[0])<0;return crit[0]
 raise ValueError(k)
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));counts=collections.Counter()
 for r in rows:
  v=solve(r);assert v==S.Rational(r['a']),(r['q'],v,r['a']);counts[r['template']]+=1
 print(dict(counts));print(f'{len(rows)}/{len(rows)} exact independent condition-based checks PASS')
