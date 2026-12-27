import json,re,sys,collections
import sympy as S
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,y,m=S.symbols('x y m');trans=standard_transformations+(implicit_multiplication_application,convert_xor)
def e(s):return parse_expr(s,local_dict={'x':x,'y':y,'m':m},transformations=trans)
def eq(s):a,b=s.split('=');return e(a)-e(b)
def nums(s):return list(map(int,re.findall(r'-?\d+',s)))
def solve(r):
 q=r['q'];k=r['template'];l=r['level'];f=re.findall(r'\\\((.*?)\\\)',q);g=nums(f[0]) if f else [];
 if k in ['plalgebra1:0','techreviewalgebra:2']:
  if l=='A':return len(range(g[0],g[1]+1))
  if l=='B':h=nums(f[1]);return sum(h[0]<i<h[1] for i in range(g[0],g[1]+1))
  if l=='C':a,b=f[0].split(r'\le');return S.ceiling(S.solve(e(a)-e(b),x)[0])
  a,b=f[1].split('>');return sum(int(bool(e(a).subs(x,i)>e(b))) for i in range(g[0],g[1]+1))
 if k=='plfunctions1:0':
  if l=='A':return e(f[1].split('=')[1]).subs(x,g[0])
  if l=='B':return S.solve(e(f[0].split('=')[1]),x)[0]
  if l=='C':rad=e(re.search(r'\\sqrt\{(.*?)\}',f[1])[1]);return sum(int(bool(rad.subs(x,i)>=0)) for i in range(g[0],g[1]+1))
  val=int(re.search(r'wartość (\d+)',q)[1]);return max(S.solve(e(f[0].split('=')[1])-val,x))
 if k in ['plfunctions1:1','techreviewfunctions:0']:
  if l=='A':return S.diff(e(f[0].split('=')[1]),x)
  if l=='B':h=nums(f[1]);return S.Rational(h[1]-g[1],h[0]-g[0])
  if l=='C':h=nums(f[1]);return S.solve(e(f[0].split('=')[1]).subs(x,h[0])-h[1],m)[0]
  return S.solve(e(f[0].split('=')[1])-e(f[1].split('=')[1]),x)[0]
 if k=='plfunctions1:2':
  expr=f[0].removeprefix(r'\begin{cases}').removesuffix(r'\end{cases}').split('\\\\');a,b=map(eq,expr)
  if l=='D':h=nums(f[1]);assert a.subs({x:h[0],y:h[1]})==0;return S.solve(b.subs({x:h[0],y:h[1]}),m)[0]
  return S.solve([a,b],[x,y])[y if l=='C' else x]
 if k=='plquadratic2:0':
  a=e(f[0].split('=')[1]);
  if l!='D':return S.solve(S.diff(a,x),x)[0]
  h=nums(f[1]);return S.solve(a.subs(x,h[0])-h[1],m)[0]
 if k in ['plquadratic2:1','techreviewfunctions:1']:
  if l=='A':return S.discriminant(eq(f[0]),x)
  if l=='B':a,b=f[0].split('<');roots=S.solve(e(a)-e(b),x);return sum(int(bool(e(a).subs(x,i)<e(b))) for i in range(int(min(roots)),int(max(roots))+1))
  if l=='C':p=S.Rational(re.search(r'obwód (\d+)',q)[1]);f=x*(p/2-x);return f.subs(x,S.solve(S.diff(f,x),x)[0])
  return S.solve(S.discriminant(eq(f[0]),x),m)[0]
 if k=='plpoly2:0':
  if l=='A':return e(f[0].split('=')[1]).subs(x,int(re.search(r'dla x=(\d+)',q)[1]))
  if l=='B':return S.expand(e(f[0])).coeff(x)
  if l=='C':return max(S.solve(e(f[0].split('=')[1]),x))
  p=int(re.search(r'liczba (\d+)',q)[1]);return S.solve(e(f[0].split('=')[1]).subs(x,p),m)[0]
 if k in ['plpoly2:1','techreviewalgebra:3']:
  num,den=re.search(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',f[-1]).groups();d=e(den);a=e(num)
  if l=='A':return S.solve(d,x)[0]
  if l=='B':return sum(int(d.subs(x,i)!=0) for i in range(g[0],g[1]+1))
  z=e(f[0].rsplit('=',1)[1]);return next(i for i in S.solve(a-z*d,x) if d.subs(x,i)!=0)
 raise ValueError(k)
rows=json.load(open(sys.argv[1]));c=collections.Counter()
for r in rows:
 v=solve(r);assert v==S.Rational(r['a']),(r['q'],v,r['a']);c[r['template']]+=1
for k,v in sorted(c.items()):print(k,v,'PASS')
print('TOTAL',len(rows),'PASS')
