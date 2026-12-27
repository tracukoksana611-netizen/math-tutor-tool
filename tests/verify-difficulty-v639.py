"""Independent exact calculations from question text only."""
import collections,functools,json,re,sys
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
m,n=sp.symbols('m n',real=True)
def group(s,i):
 assert s[i]=='{',(s,i)
 depth=1;j=i+1
 while depth:
  depth+=(s[j]=='{')-(s[j]=='}');j+=1
 return s[i+1:j-1],j
def convert(s):
 out='';i=0
 while i<len(s):
  if s.startswith(r'\sqrt',i):
   i+=5;cube=s.startswith('[3]',i)
   if cube:i+=3
   g,i=group(s,i);out+='('+('real_root('+convert(g)+',3)' if cube else 'sqrt('+convert(g)+')')+')'
  elif s.startswith(r'\frac',i):
   a,i=group(s,i+5);b,i=group(s,i);out+='(('+convert(a)+')/('+convert(b)+'))'
  elif s.startswith(r'\cdot',i):out+='*';i+=5
  else:out+=s[i];i+=1
 return out
@functools.lru_cache(maxsize=18000)
def expr(s):
 return parse_expr(convert(s),local_dict={'m':m,'n':n,'sqrt':sp.sqrt,'real_root':sp.real_root},transformations=standard_transformations+(convert_xor,implicit_multiplication_application))
def solve(r):
 key=r['template'];j='ABCD'.index(r['level']);parts=re.findall(r'\\\((.*?)\\\)',r['q']);assert parts
 if key in ['roots8:0','roots8:2','pl-curriculum:roots']:return expr(parts[0])
 if key=='roots8:1':
  vals=[expr(p) for p in parts]
  if j==2:
   assert vals[0].is_integer is False;return sp.floor(vals[0])
  assert all(x.is_rational is not None for x in vals)
  return sum(int(x.is_rational) for x in vals)
 a,b=parts[0].split('=');l=expr(a);rr=expr(b)
 if key=='roots8:3':
  z=sp.cancel(l/rr.coeff(m));assert z.is_integer;return z
 if key=='roots8:4':
  z=sp.expand(l**2);assert z.is_integer and z>=0
  assert (l-rr.subs(m,z)).expand()==0;return z
 if key=='roots8:5':
  if j<3:
   z=sp.expand(sp.radsimp(rr.subs(m,1)/l));assert z.is_integer and z!=0
   return z
  rad=sp.sqrt(int(re.search(r'\\sqrt\{(\d+)\}',b)[1]));den=sp.denom(sp.together(rr))
  z=sp.expand(sp.radsimp(l*den));v=z.coeff(rad);u=sp.expand(z-v*rad)
  assert u.is_integer and v.is_integer and rad.is_rational is False
  assert sp.expand(rr.subs({m:u,n:v})*den-z)==0
  return u+v
 raise ValueError(key)
if __name__=='__main__':
 counts=collections.Counter();rows=json.load(open(sys.argv[1]))
 for r in rows:
  try:
   z=solve(r);assert z==sp.Rational(r['a']),(z,r['a']);counts[r['template'],r['level']]+=1
  except Exception as e:print('FAIL',r['q'],r['a'],repr(e),flush=True);raise
 for k,v in sorted(counts.items()):print(*k,v,'PASS')
 print('TOTAL',sum(counts.values()),'PASS')
