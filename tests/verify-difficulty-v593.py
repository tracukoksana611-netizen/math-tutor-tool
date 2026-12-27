import json,re,sys,collections
from fractions import Fraction as F
from math import isqrt

def nums(s):return list(map(int,re.findall(r'-?\d+',s)))
def root(n):
 r=isqrt(n);assert r*r==n,n;return r

def solve(r):
 q=r['q'];k=r['template'];l=r['level'];g=nums(q)
 if k in ['plsolid4:0','techreviewgeometry:2']:
  if l=='A':a,h=g;return a*h
  if l=='B':a,b,c=g;return root(a*a+b*b+c*c)
  if l=='C':V,a,b=g;h=F(V,a*b);return 2*(a*b+a*h+b*h)
  a,P=g;h=F(P-2*a*a,4*a);assert h>0;return a*a*h
 if k=='plsolid4:1':
  a,b=g
  if l=='A':return F(a*b,3)
  if l=='B':return F(3*a,b)
  if l=='C':return 2*a*root((a//2)**2+b*b)
  return F(a*a*root(b*b-(a//2)**2),3)
 if k=='plsolid4:2':
  a,b=g
  if l=='A':assert a>b>0;return F(b,a)
  if l=='B':assert b>a>0;return F(root(b*b-a*a),a)
  if l=='C':return b*a*a
  assert b>a>0;z=F(b,a);assert z.denominator==1
  return next(j for j in range(1,100) if j**3==z)
 if k in ['plrotate4:0','techreviewgeometry:3']:
  a,b=g
  if l=='A':return a*a*b
  if l=='B':return F(a*a*b,3)
  if l=='C':return a*(a+root(a*a+b*b))
  return F(2*b,a)
 if k in ['plrotate4:1','techrotate4:1']:
  if l=='A':return 4*g[0]**2
  if l=='B':return F(4,3)*F(g[0],2)**3
  R,d=g;assert 0<d<R
  return root(R*R-d*d) if l=='C' else R*R-d*d
 if k=='techpractice4:0':
  if l=='A':a,b,c=g;return a*b*c
  if l=='B':return F(g[0],1000)
  if l=='C':a,b,c,p=g;assert 0<p<100;return F(a*b*c*p,100)
  V,a,b=g;return F(V*1000,a*b)
 raise ValueError(k)
rows=json.load(open(sys.argv[1]));counts=collections.Counter()
for r in rows:
 v=solve(r);assert F(r['a'])==v,(r,v);counts[r['template']]+=1
print(dict(counts));print(f'{len(rows)}/{len(rows)} exact independent condition-based checks PASS')
