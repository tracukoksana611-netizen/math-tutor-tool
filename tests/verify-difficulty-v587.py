"""Independent exact calculation of keys from the displayed questions, not generator data/check fields."""
import collections, itertools, json, re, statistics, sys
from fractions import Fraction
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,m=sp.symbols('x m',real=True)
trans=standard_transformations+(implicit_multiplication_application,convert_xor)
def expr(s):
 return parse_expr(s.replace('{','(').replace('}',')'),local_dict={'x':x,'m':m},transformations=trans)
def polynomial_integral(f,l,u):
 # Integrate by independent polynomial coefficient evaluation.
 return sum(c*sp.Rational(u**(p[0]+1)-l**(p[0]+1),p[0]+1) for p,c in sp.Poly(f,x).terms())
def interval(s):return tuple(map(int,s.strip('[]').split(';')))
def exact_area(f,l,u):
 pts=[sp.Integer(l),*sorted(t for t in sp.solve(f,x) if t.is_real and l<t<u),sp.Integer(u)] if f!=0 else [l,u]
 return sum(abs(polynomial_integral(f,a,b)) for a,b in zip(pts,pts[1:]))
def check(r):
 key=r['template'];lv=r['level'];q=r['q'];s=re.findall(r'\\\((.*?)\\\)',q);z=list(map(int,re.findall(r'\d+',q)))
 if key=='antiderivative11:0':
  if lv=='A':
   f=expr(s[0].split('=')[1]);g=expr(s[1].split('=')[1]);return sp.solve(sp.diff(f,x)-g,m)[0]
  point=int(re.fullmatch(r'F\((-?\d+)\)',s[0])[1]);fp=expr(s[1].split('=')[1]);match=re.fullmatch(r'F\((-?\d+)\)=(-?\d+)',s[2]);l,v=map(int,match.groups());return v+polynomial_integral(fp,l,point)
 if key=='integral11:0':
  mat=re.fullmatch(r'\\int_\{(-?\d+)\}\^\{(-?\d+)\}\((.*)\)\\,dx(?:=(-?\d+))?',s[0]);assert mat,s
  lo,hi=int(mat[1]),int(mat[2]);res=polynomial_integral(expr(mat[3]),lo,hi)
  return sp.solve(res-int(mat[4]),m)[0] if lv=='C' else res
 if key=='integral11:1':
  f=expr(s[0].split('=')[1]);g=expr(s[1].split('=')[1]) if lv in 'BC' else 0
  if lv=='C':
   lo,hi=sorted(sp.solve(f-g,x));assert lo<hi
  else:lo,hi=interval(s[-1]);assert lo<hi
  return exact_area(f-g,lo,hi)
 if key in ['probability11:0','ua-curriculum:counting']:
  if lv=='A':a,b=z;return sum(1 for _ in itertools.product(range(a),range(b)))
  if lv=='B':a,=z;return sum(1 for _ in itertools.permutations(range(a),3))
  if lv=='C':a,b=z;return len(list(itertools.combinations(range(a),2)))*len(list(itertools.combinations(range(b),2)))
  a,c=z;assert 0<c<a;return sum(any(j<c for j in i) for i in itertools.combinations(range(a),3))
 if key=='probability11:1':
  a,b,*c=z;items=list(range(a+b+sum(c)));k=1 if lv in 'AB' else 2
  outcomes=list(itertools.combinations(items,k));condition={'A':lambda t:t[0]<a,'B':lambda t:t[0]>=a,'C':lambda t:all(i<a for i in t),'D':lambda t:any(i<a for i in t)}[lv]
  return Fraction(sum(condition(i) for i in outcomes),len(outcomes))
 if key=='probability11:2':
  if lv=='A':return statistics.mean(map(Fraction,z))
  if lv in 'BD':return statistics.median(list(map(Fraction,z)))
  return 4*z[-1]-sum(z[:-1])
 if key=='ua-curriculum:statistics':
  if lv=='A':return max(z)-min(z)
  if lv=='B':total,value,freq=z;assert 0<freq<=total;return Fraction(freq,total)
  if lv=='C':return statistics.mean([Fraction(z[0])]*z[1]+[Fraction(z[2])]*z[3]+[Fraction(z[4])]*z[5])
  v1,n1,v2,n2,v3,n3,target=z;data=[v1]*n1+[v2]*n2+[v3]*n3;return Fraction(data.count(target),len(data))
 raise ValueError(key)
rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
for row in rows:
 try:
  v=check(row);assert sp.Rational(v)==sp.Rational(row['a']),(v,row['a']);counts[row['template']]+=1
 except Exception as e:errors.append((row['template'],row['level'],row['q'],str(e)))
print('checked',sum(counts.values()),'of',len(rows),'templates',len(counts),'errors',len(errors));print(*sorted(counts.items()),sep='\n');print(*errors[:15],sep='\n');assert not errors
