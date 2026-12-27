"""Independent exact calculations from generated condition text, never from JS check fields."""
import collections,json,re,sys,math
from fractions import Fraction as F
import sympy as S
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x=S.Symbol('x'); m=S.Symbol('m');trans=standard_transformations+(implicit_multiplication_application,convert_xor)
def expr(s):return parse_expr(s,local_dict={'x':x,'m':m},transformations=trans)
def solve(r):
 k,l,q=r['template'],r['level'],r['q'];tex=re.findall(r'\\\((.*?)\\\)',q);g=list(map(int,re.findall(r'\d+',re.sub(r'\^[234]','',q))))
 if k=='plalgebra1:2':
  p=S.expand(expr(tex[0].replace('\\cdot','*')));return p if l=='B' else p.coeff(x,0 if l=='D' else 1)
 if 'abspr' in k:
  if l=='A':a,b,c=g;return max(F(b+c,a),F(b-c,a))
  if l=='B':d,a,b=g;return sum(abs(d*z-a)<=b for z in range(-100,101))
  if l=='C':a,b,c=g;roots=set(z for z in range(-100,101) if abs(abs(z-a)-b)==c);assert len(roots)==4;return sum(z*z for z in roots)
  a,b,c=g;return sum(abs(z-a)+abs(z-b)<=c for z in range(-150,151))
 if 'vieteparam' in k:
  p=expr(tex[0].split('=')[0]);A=p.coeff(x,2);B=p.coeff(x,1);C=p.coeff(x,0);D=B*B-4*A*C
  if l=='A':return S.solve(D,m)[0]
  if l=='C':threshold=S.solve(C,m)[0];assert A>0;return S.ceiling(threshold)-1
  # Independently enumerate feasible integer parameters using both roots' sum/product after translation.
  t=g[-1] if l=='D' else 0;shift=S.expand(p.subs(x,x+t));bb=int(shift.coeff(x,1));cc=shift.coeff(x,0);c0=int(cc.subs(m,0));assert cc==m+c0 and A==1
  return sum(bb*bb-4*(z+c0)>0 and z+c0>0 and bb<0 for z in range(-5000,5001))
 if 'polyineq' in k:
  if l=='A':return sum(z for z in S.solve(expr(tex[0].split('=')[0]),x) if z>0)
  if l=='C':return sum(z*z for z in S.solve(expr(tex[0].split('=')[0]),x) if z.is_real)
  if l=='B':lo,hi,a,b,c,zero=g;return sum((z-a)*(z-b)*(z-c)<0 for z in range(hi+1))
  a,b,c,zero=g;return sum((z-a)**2*(z-b)*(z-c)<=0 for z in range(-150,151))
 if 'rationalineq' in k:
  if l=='A':a,b,d=g;roots=S.solve((x-a)-d*(x-b),x);assert len(roots)==1 and roots[0]!=b;return roots[0]
  if l=='B':a,c,b,zero=g;return sum(z!=b and F((z-a)*(z-c),(z-b)**2)<0 for z in range(-150,151))
  if l=='C':a,b,a2,zero,lo,hi=g;assert a==a2;return sum(z!=a and F((z-a)*(z-b),z-a)<=0 for z in range(lo,hi+1))
  lo,hi,b,a,c,zero=g;return sum(z not in (a,c) and F(z-b,(z-a)*(z-c))>=0 for z in range(hi+1))
 if 'nonlinear' in k:
  a,b=tex[0].removeprefix('\\begin{cases}').removesuffix('\\end{cases}').split('\\\\');
  if l=='C':s,p=g;roots=S.solve(x*x-s*x+p,x);assert len(roots)==2;return sum(z**3 for z in roots)
  f=expr(a.split('=')[1]);h=expr(b.split('=')[1]);p=S.expand(f-h)
  if l=='D':return S.solve(S.discriminant(p,x),m)[0]
  roots=S.solve(p,x);assert len(roots)==2
  if l=='A':return max(roots)
  u,v=roots;return S.sqrt((u-v)**2+(f.subs(x,u)-f.subs(x,v))**2)
 if 'absgraph' in k:
  if l=='A':a,b=g;return max(S.solve((x-a)**2-b,x))
  if l=='B':a,b,c,t=g;return a*abs(-t-b)+c
  if l=='C':a,b,c=g;return sum(abs((z-a)**2-b)<=c for z in range(-150,151))
  a,b=g;return max(v for v in range(0,2*b+1) if b+v>0 and b-v>0 and v!=0)
 raise ValueError(k)
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));counts=collections.Counter()
 for r in rows:
  v=solve(r);assert v==S.Rational(r['a']),(r['q'],v,r['a']);counts[r['template']]+=1
 print(dict(counts));print(f'{len(rows)}/{len(rows)} exact independent condition-based checks PASS')
