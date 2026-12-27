"""Independent exact calculations from V644 statements, not solution/check fields."""
import json,sys,re,math
from fractions import Fraction as Q
from collections import Counter
rows=json.load(open(sys.argv[1])); stats=Counter()
def points(q):return [tuple(map(int,m)) for m in re.findall(r'\((-?\d+);\s*(-?\d+)\)',q)]
def dist2(A,B):return sum((a-b)**2 for a,b in zip(A,B))
def mid(A,B):return tuple(Q(a+b,2) for a,b in zip(A,B))
def line(q):
 m=re.search(r'y=([+-]?\d*)x([+-]\d+)?',q);assert m,q
 return int(m[1]+'1' if m[1] in ('','-','+') else m[1]),int(m[2] or 0)
def verify(v):
 key=v['template'];l=v['level'];q=v['q'];ps=points(q)
 if key=='coordinates9:3':
  A,B=ps;slope=Q(B[1]-A[1],B[0]-A[0]);assert slope
  return A[1]-slope*A[0] if l=='B' else -1/slope if l=='D' else slope
 if key=='coordinates9:4':
  if l in 'AB':
   m,b=line(q);assert m
   if l=='A':return m*int(re.search(r'A\((-?\d+); y\)',q)[1])+b
   return Q(int(re.search(r'A\(x; (-?\d+)\)',q)[1])-b,m)
  if l=='C':return dist2(*ps)
  C,=ps;x=int(re.search(r'A\((-?\d+); y\)',q)[1]);r2=int(re.search(r'квадрат радіуса (\d+)',q)[1]);cut=int(re.search(r'y>(-?\d+)',q)[1]);r=r2-(x-C[0])**2;assert r>0 and math.isqrt(r)**2==r
  sols=[C[1]+sign*math.isqrt(r) for sign in (-1,1) if C[1]+sign*math.isqrt(r)>cut];assert len(sols)==1;return sols[0]
 if key=='coordinates9:5':
  if l=='A':return mid(*ps)[0]
  if l=='B':M,A=ps;return 2*M[1]-A[1]
  A,B,C=ps;cross=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]);assert cross
  return Q(abs(cross),2) if l=='C' else dist2(A,mid(B,C))
 if key.startswith('polygons9:'):
  ns=list(map(int,re.findall(r'\d+(?= (?:мм|см|дм)\b)',q)));assert all(n>0 for n in ns)
  a=ns[0]
  if key.endswith(':2'):
   if l in 'AB':return Q(a,2)
   if l=='C':return Q(a*a,3)
   a,b=ns;assert a>b;return Q(3*a*a,4)-b*b
  if l=='A':return a*a
  if l=='B':return Q(a*a,4)
  if l=='C':return Q(3,2)*Q(a,6)**2
  a,b=ns;assert a>b;return Q(3,2)*(a*a-b*b)
 if key in ['ua-curriculum:reflection','pl-curriculum:symmetry']:
  A=ps[0]
  if l=='A':return -A[0]
  if l=='B':return -sum(A)
  if l=='C':return 2*ps[1][1]-A[1]
  x=int(re.search(r'x=(-?\d+)',q)[1]);
  if key.startswith('ua'):return 2*x-A[0]-A[1]
  B=ps[1];assert B[1]!=A[1];
  # Solve |P-A|²=|P-B|² for y, then check equidistance.
  y=Q((x-B[0])**2-(x-A[0])**2+B[1]**2-A[1]**2,2*(B[1]-A[1]));assert dist2((x,y),A)==dist2((x,y),B);return y
 if key=='ua-curriculum:motion':
  A=ps[0]
  if l=='A':return A[0]+ps[1][0]
  if l=='B':return A[0]-A[1]
  if l=='C':C=ps[1];return C[0]+A[1]-C[1]
  B=tuple(a+b for a,b in zip(A,ps[1]));return B[0]-B[1]
 if key=='ua-curriculum:homothety':
  C,A=ps;h=int(re.search(r'коефіцієнтом (-?\d+)',q)[1]);B=tuple(c+h*(a-c) for a,c in zip(A,C));return B[0] if l=='A' else sum(B) if l=='B' else B[1] if l=='C' else dist2(B,C)
 raise AssertionError(key)
for v in rows:
 try:
  got=verify(v);assert got==Q(v['a']),(got,v['a']);stats[(v['template'],v['level'])]+=1
 except Exception as e:raise AssertionError((v['template'],v['level'],v['q'],v['a'])) from e
assert len(stats)==36 and len(rows)==3960
print(f'PASS {len(rows)}/{len(rows)} exact independent keys; {len(stats)} template/level pairs')
for (k,l),n in sorted(stats.items()):print(k,l,n,'PASS')
