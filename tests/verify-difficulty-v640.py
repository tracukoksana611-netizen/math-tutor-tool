"""Independent exact calculations from question text; no use of generated solution/check fields."""
import collections,functools,json,re,sys
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor,rationalize
x=sp.Symbol('x')
def group(s,i):
 assert s[i]=='{',(s,i)
 depth=1;j=i+1
 while depth:
  depth+=(s[j]=='{')-(s[j]=='}');j+=1
 return s[i+1:j-1],j
def convert(s):
 out='';i=0
 while i<len(s):
  if s.startswith(r'\frac',i):
   a,i=group(s,i+5);b,i=group(s,i);out+='(('+convert(a)+')/('+convert(b)+'))'
  elif s.startswith(r'\cdot',i):out+='*';i+=5
  elif s.startswith('{,}',i):out+='.';i+=3
  elif s[i]=='{':
   a,i=group(s,i);out+='('+convert(a)+')'
  elif s[i]==':':out+='/';i+=1
  else:out+=s[i];i+=1
 return out
@functools.lru_cache(maxsize=18000)
def expr(s):
 return parse_expr(re.sub(r"(?<=\d)x", "*x",convert(s)),local_dict={'x':x},transformations=standard_transformations+(convert_xor,implicit_multiplication_application,rationalize))
def domain(s,z):
 for mt in re.finditer(r'\\frac',s):
  a,i=group(s,mt.end());b,i=group(s,i);assert expr(b).subs(x,z)!=0,(s,z,b)
 if ':' in s:
  assert expr(s.split(':')[1]).subs(x,z)!=0,(s,z)
def solve(r):
 key=r['template'];j='ABCD'.index(r['level']);parts=re.findall(r'\\\((.*?)\\\)',r['q']);assert parts
 if key=='rational8:2':
  v=expr(parts[0]);w=expr(parts[1]);den=expr(parts[2]);z=expr(parts[3].split('=')[1]);
  # Both fractions must have polynomial numerators after multiplication by common denominator.
  domain(parts[0],z);domain(parts[1],z);n=sp.cancel(v*den);n2=sp.cancel(w*den);assert n.is_polynomial(x) and n2.is_polynomial(x);assert den.subs(x,z)!=0
  return n.subs(x,z)
 if key in ['rational8:3','rational8:4']:
  z=expr(parts[1].split('=')[1]);domain(parts[0],z);p=expr(parts[0]);v=p.subs(x,z);assert v.is_rational;return v
 if key=='vieta8:1':
  roots=parts[1] if j==3 else parts[0];a,b=map(int,roots.split(';'));m=int(parts[0]) if j==3 else 1
  P=sp.Poly(m*(x-a)*(x-b),x);c=P.all_coeffs();assert len(c)==3
  return [lambda:c[2],lambda:c[1],lambda:P.eval(int(parts[1].split('=')[1])),lambda:c[1]+c[2]][j]()
 if key=='vieta8:3':
  p=expr(parts[0]);roots=sp.solve(p,x);assert roots and all(y.is_integer for y in roots)
  return [lambda:max(roots),lambda:min(roots),lambda:p.subs(x,int(parts[1].split('=')[1])),lambda:max(roots)-min(roots)][j]()
 if key=='ua-curriculum:integerpower':return expr(parts[0])
 if key.endswith(':scientific'):
  v=expr(parts[0]);assert v.is_Rational and v>0;e=0
  while v>=10:v/=10;e+=1
  while v<1:v*=10;e-=1
  assert 1<=v<10;return e
 raise ValueError(key)
if __name__=='__main__':
 counts=collections.Counter();rows=json.load(open(sys.argv[1]))
 for r in rows:
  try:
   z=solve(r);assert z==sp.Rational(r['a']),(z,r['a']);counts[r['template'],r['level']]+=1
  except Exception as e:print('FAIL',r['q'],r['a'],repr(e),flush=True);raise
 for k,v in sorted(counts.items()):print(*k,v,'PASS')
 print('TOTAL',sum(counts.values()),'PASS')
