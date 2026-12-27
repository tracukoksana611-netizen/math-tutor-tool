import json,re,sys,collections
from fractions import Fraction as F
from math import isqrt

def nums(s):return list(map(int,re.findall(r'-?\d+',s)))
def solve(r):
 q=r['q'];k=r['template'];l=r['level'];g=nums(q)
 if k in ['pl-curriculum:circle','plgeo2:1']:
  if l=='A':return g[0]**2
  if l=='B':return F(g[0],2)
  if l=='C':a,b=g;assert a>b>0;return a*a-b*b
  if k=='plgeo2:1':assert 0<g[0]<180;return F(g[0],2)
  return 2*isqrt(g[0])
 if k=='pl-curriculum:planimetry':
  if l=='A':return F(g[0]*g[1],2)
  if l=='B':assert sum(g)<180;return 180-sum(g)
  if l=='C':a,b,c=g;return c*F(b,a)**2
  a,b,c=g;return F(2*a,b)-c
 if k in ['plgeo2:2','planalytic3:0']:
  a,b,c,d=g
  if l=='A':return isqrt((c-a)**2+(d-b)**2)
  if l=='B':return F(b+d,2)
  m=F(d-b,c-a)
  return m if l=='C' else b-m*a
 if k=='techreviewgeometry:0':
  if l=='A':return F(g[0],g[1])
  if l=='B':assert g[1]==g[2];return F(g[2],g[0])
  a,b=g;assert a>b;return F(isqrt(a*a-b*b),a)
 if k in ['techreviewgeometry:1','planalytic3:1']:
  if l=='C':a,b,c,d=g;return (a-c)**2+(b-d)**2
  a,p,b,z,c,*rest=g;assert p==z==2
  if l=='A':return isqrt(c)
  if l=='B':return -b
  assert rest==[-b];return -a+isqrt(c)
 if k=='planalytic3:2':
  a,b=g
  if l=='A':return -b
  if l=='B':return -a
  if l=='C':return -a-b
  return isqrt((2*a)**2+(2*b)**2)
 raise ValueError(k)
rows=json.load(open(sys.argv[1]));counts=collections.Counter()
for r in rows:
 v=solve(r);assert F(r['a'])==v,(r,v);counts[r['template']]+=1
print(dict(counts));print(f'{len(rows)}/{len(rows)} exact independent condition-based checks PASS')
