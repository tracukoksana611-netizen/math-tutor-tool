"""Independent exact calculations from generated V645 statement text only."""
import re, json, math, sys
from fractions import Fraction as Q
from collections import Counter
rows=json.load(open(sys.argv[1])); counts=Counter()
def coord(s):return tuple(map(int,s.split('; ')))
def verify(row):
 key,L,q=row['template'],row['level'],row['q']
 if key=='sphere:0':
  if L=='C':
   C,A=map(coord,re.findall(r'\((-?\d+; -?\d+; -?\d+)\)',q));return sum((a-b)**2 for a,b in zip(C,A))
  m=re.search(r'\(x([+-]\d+)\)²\+\(y([+-]\d+)\)²\+\(z([+-]\d+)\)²=(\d+)',q);assert m,q
  x,y,z,r=map(int,m.groups());C=(-x,-y,-z);assert r>0
  if L=='A':assert math.isqrt(r)**2==r;return math.isqrt(r)
  if L=='B':return sum(C)
  cut=int(re.search(r'Площина z=(-?\d+)',q)[1]);res=r-(cut-C[2])**2;assert res>0;return res
 if key=='plane:0':
  m=re.search(r'([+-]?\d*)x([+-]\d*)y([+-]\d*)z=(d|-?\d+)',q);assert m,q
  A,B,C=[int(s+'1' if s in ('','+','-') else s) for s in m.groups()[:3]];assert A*B*C
  P=re.search(r'P\(([^)]+)\)',q)[1].split('; ')
  if L=='A':return Q(int(m[4])-A*int(P[0])-B*int(P[1]),C)
  if L=='B':return Q(int(m[4])-B*int(P[1])-C*int(P[2]),A)
  val=sum(a*int(b) for a,b in zip((A,B,C),P))
  if L=='C':
   m2=re.search(r'паралельна площині ([+-]?\d*)x([+-]\d*)y([+-]\d*)z=(-?\d+)',q);assert m2 and m.groups()[:3]==m2.groups()[:3] and val!=int(m2[4]);return val
  return Q((val-int(m[4]))**2,A*A+B*B+C*C)
 if key=='stereometry10:0':
  nums=list(map(int,re.findall(r'\d+',q)));n=nums[0];prism='призм' in q.lower();assert n>=3
  if L=='A':return 2*n if prism else n+1
  if L=='B':return 3*(n-2) if prism else 2*(n-1)
  if L=='C':
   assert n%(3 if prism else 2)==0;u=n//(3 if prism else 2);return (2*u if prism else u+1)+(u+2 if prism else u+1)
  w=nums[1];return (3*n+2*w)-(2*n+w+1)
 if key=='linesplanes10:0':
  n=int(re.search(r'\d+-кутн',q)[0].split('-')[0]);prism='призм' in q.lower();assert n>=3
  # model base vertices as z=0, opposite base or apex as z=1
  lower=[(0,i) for i in range(n)];upper=[(1,i) for i in range(n if prism else 1)]
  edges=[(lower[i],lower[(i+1)%n]) for i in range(n)]
  if prism:edges += [(upper[i],upper[(i+1)%n]) for i in range(n)]+list(zip(lower,upper))
  else:edges += [(p,upper[0]) for p in lower]
  if L=='A':return sum(a[0]==b[0]==0 for a,b in edges) if prism else len(lower)
  if L=='B':return sum(a[0]!=b[0] for a,b in edges)
  if L=='C':return sum(not(a[0]==b[0]==0) for a,b in edges)
  e={frozenset(pair) for pair in edges};return sum(frozenset((a,b)) not in e for a in lower for b in upper)
 if key=='linesplanes10:1':
  ns=list(map(int,re.findall(r'\d+',q)));n=ns[0]
  if L=='A':return n
  if L=='B':return math.comb(n,2)
  if L=='C':a,b,h,d=ns;assert 0<d<h;return a*b
  H,S,d=ns;assert 0<d<H;return Q(S*d*d,H*H)
 if key=='pl-curriculum:prism':
  ns=list(map(int,re.findall(r'\d+',q)))
  if L in 'AB':a,b,h=ns;return a*b*h if L=='A' else 2*a*b+2*(a+b)*h
  if L=='C':a,S=ns;return Q(S-2*a*a,4*a)
  a,b,h=ns;c=math.isqrt(a*a+b*b);assert c*c==a*a+b*b;return a*b+(a+b+c)*h
 if key=='pl-curriculum:pyramid':
  ns=list(map(int,re.findall(r'\d+',q)))
  if L=='A':S,h=ns;return Q(S*h,3)
  if L=='B':a,l=ns;assert 2*l>a;return a*a+2*a*l
  if L=='C':a,V=ns;return Q(3*V,a*a)
  a,h,*factor=ns;assert a%2==0;l=math.isqrt((a//2)**2+h*h);assert l*l==(a//2)**2+h*h;return 2*a*l*(factor[0] if factor else 1)
 raise AssertionError(key)
for v in rows:
 try: expected=verify(v);assert Q(v['a'])==expected,(v['a'],expected)
 except Exception as e:raise AssertionError((v['template'],v['level'],v['q'],str(e))) from e
 counts[v['template']]+=1
for key,n in sorted(counts.items()):print(key,n,'PASS')
print('TOTAL',len(rows),'PASS')
