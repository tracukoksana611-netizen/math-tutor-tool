"""Independent exact calculation from question text; never uses solution/check."""
import re, json, sys, collections, math
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,y=sp.symbols('x y')
def braces(s,i):
 assert s[i]=='{',(s,i)
 depth=1;j=i+1
 while depth:
  depth+=(s[j]=='{')-(s[j]=='}');j+=1
 return s[i+1:j-1],j
def tex(s):
 while '\\frac' in s:
  i=s.index('\\frac');a,j=braces(s,i+5);b,k=braces(s,j);s=s[:i]+'(('+str(tex(a))+')/('+str(tex(b))+'))'+s[k:]
 s=s.replace(r'\cdot','*').replace('{','(').replace('}',')')
 return parse_expr(s,local_dict={'x':x,'y':y},transformations=standard_transformations+(convert_xor,implicit_multiplication_application),evaluate=True)
def equation(s):
 a,b=s.split('=');return tex(a)-tex(b)
def solve(r):
 key,l=r['template'],r['level'];t=re.findall(r'\\\((.*?)\\\)',r['q']);e=t[0];j= 'ABCD'.index(l)
 if key=='algebra7:1':
  # For positive integer bases >1, compare exact prime valuations of the powers.
  if l=='D':
   a,c,b=re.findall(r'\^\{([^}]+)\}',e);assert a=='x';return int(b)-int(c)
  b=int(t[1]);value=tex(e);p=next(iter(sp.factorint(b)));power=sp.factorint(value)[p];return sp.Rational(power,sp.factorint(b)[p])
 if key=='algebra7:0':
  p=tex(e)
  if j<2:return p.subs(x,int(t[1].split('=')[1]))
  return sp.expand(p).coeff(x,1) if j==2 else sp.expand(p)
 if key=='algebra7:2':
  p=sp.Poly(sp.cancel(tex(e)),x,y)
  return p.coeff_monomial(x**5) if j==1 else p.total_degree()
 if key in ['algebra7:3','algebra7:4','algebra7:5']:
  p=sp.Poly(tex(e),x)
  deg={'algebra7:3':[2,2,1,1],'algebra7:4':[0,1,1,0],'algebra7:5':[1,1,0,1]}[key][j]
  return p.nth(deg)
 if key in ['equations7:2','equations7:3']:
  res=sp.solve(equation(e),x);assert len(res)==1;return res[0]
 if key=='equations7:4':
  es=e.split(r';\quad ');res=sp.solve([equation(s) for s in es],[x,y]);assert set(res)=={x,y};return res[x]+res[y] if j==3 else res[x]
 if key=='equations7:5':
  a=list(map(int,t))
  if j==0:return sp.Rational(a[2]-a[1],a[0])
  if j==1:return sp.Rational(a[0]-a[1],2)
  if j==2:return sp.Rational(a[0]-2*a[1],4)
  return sp.Rational(a[0]-a[1],a[2]+1)
 if key=='ua-curriculum:factor':
  p=tex(e)
  if j==0:return sp.cancel(p/x).subs(x,int(t[1].split('=')[1]))
  if j==1:return math.gcd(*map(int,sp.Poly(p,x).all_coeffs()))
  roots=sp.solve(p,x);assert len(roots)==2
  return max(roots) if j==2 else math.prod(roots)
 raise ValueError(key)
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));c=collections.Counter();
 for r in rows:
  try:
   v=solve(r);assert v==sp.Rational(r['a']),(v,r['a']);c[r['template'],r['level']]+=1
  except Exception as e: print('FAIL',r['q'],r['a'],repr(e),flush=True);raise
 for k,v in sorted(c.items()):print(*k,v,'PASS')
 print('TOTAL',sum(c.values()),'PASS')
