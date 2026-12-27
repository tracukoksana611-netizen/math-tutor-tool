"""Independent exact computation from rendered question strings (no solution or check metadata)."""
import re, json, sys, collections
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,y,k,b=sp.symbols('x y k b')
def expr(s):
 return parse_expr(s,local_dict={'x':x,'y':y,'k':k,'b':b},transformations=standard_transformations+(convert_xor,implicit_multiplication_application),evaluate=True)
def eq(s):
 a,c=s.split('=');return expr(a)-expr(c)
def rhs(s):return expr(s.split('=')[1])
def coord(s):return tuple(map(int,s.strip('()').split(';')))
def solve(r):
 key=r['template'];j='ABCD'.index(r['level']);t=re.findall(r'\\\((.*?)\\\)',r['q']);i=int(key.split(':')[1]);p=rhs(t[0]) if (i!=2 or j<2) and not (i==3 and j==2) else None
 if i==0:
  if j<2:return p.subs(x,int(re.fullmatch(r'f\((-?\d+)\)',t[1])[1]))
  if j==2:return sp.solve(p-rhs(t[1]),x)[0]
  z=list(map(int,re.findall(r'f\((-?\d+)\)',t[1])));return p.subs(x,z[0])-p.subs(x,z[1])
 if i==1:
  if j==0:return p.subs(x,rhs(t[1]))
  if j==1:return sp.solve(p-rhs(t[1]),x)[0]
  args=[int(s.strip()) for s in t[1].split('=')[1].replace('\\ ','').split(',')];vals=[p.subs(x,z) for z in args];assert len(vals)==3
  return sum(vals) if j==2 else max(vals)-min(vals)
 if i==2:
  if j==0:return p.coeff(x)
  if j==1:
   xx,yy=coord(t[1]);return sp.solve(p.subs(x,xx)-yy,b)[0]
  a1,a2=coord(t[0]),coord(t[1]);sol=sp.solve([k*a1[0]+b-a1[1],k*a2[0]+b-a2[1]],[k,b]);assert set(sol)=={k,b}
  return sol[k] if j==2 else (k*x+b).subs(sol).subs(x,rhs(t[2]))
 if i==3:
  if j==2:
   w,c,u=map(int,t);return sp.Rational(c,w)*u
  if j==0:return p.subs(x,rhs(t[1]))
  coeff=sp.solve(p.subs(x,rhs(t[1]))-rhs(t[2]),k)[0]
  return coeff if j==1 else p.subs(k,coeff).subs(x,rhs(t[3]))
 if i==4:
  if j==0:return p.subs(x,0)
  z=sp.solve(p,x);assert len(z)==1
  return abs(z[0]*p.subs(x,0))/2 if j==3 else z[0]
 if i==5:
  z=sp.solve(eq(t[0])-eq(t[1]),x);assert len(z)==1
  return p.subs(x,z[0]) if j==2 else z[0]
 raise ValueError(key)
if __name__=='__main__':
 c=collections.Counter();rows=json.load(open(sys.argv[1]))
 for r in rows:
  try:
   z=solve(r);assert z==sp.Rational(r['a']),(z,r['a']);c[r['template'],r['level']]+=1
  except Exception as e:print('FAIL',r['q'],r['a'],repr(e),flush=True);raise
 for k,v in sorted(c.items()):print(*k,v,'PASS')
 print('TOTAL',sum(c.values()),'PASS')
