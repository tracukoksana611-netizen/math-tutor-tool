"""Independent exact calculation of keys from V652 generated conditions (not generator arithmetic)."""
import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt,comb

def nums(q):
 return list(map(int,re.findall(r'-?\d+',q.replace('−','-'))))

def exact_root(n,d):
 lo,hi=0,max(1,n)
 while lo<=hi:
  m=(lo+hi)//2
  if m**d==n:return m
  if m**d<n:lo=m+1
  else:hi=m-1
 raise ValueError(f'not a perfect {d}th power: {n}')

def calc(r):
 k,l,q=r['template'],r['level'],r['q']; ns=nums(q)
 if k=='quadratic8:5':
  N,=ns; a=isqrt(N);assert a*(a+1)==N;return a+1
 if k in ('power10:1','power10:2','power10:3'):
  a,b,p=ns;assert a>0 and b>0 and p=={'power10:1':2,'power10:2':3,'power10:3':-2}[k];assert '-\\frac' in q;return F(-a,b)**p
 if k=='roots10:1':
  if l=='A':a,b=ns;return F(exact_root(a,2),exact_root(b,2))
  a,b,p=ns;assert p==2 and '-\\frac' in q;return abs(F(-a,b))
 if k in ('rationalpower10:0','rationalpower10:1'):
  a,p,d=ns;return F(exact_root(a,d))**p
 if k=='rationalpower10:3':
  a,b,d,c,e,z=ns;assert z==0 and a>0 and F(b,d)-F(c,e)==1;return a
 if k in ('spaceangles10:0','spaceangles10:1'):
  ang,x=ns;assert ang==30;return F(x,2)
 if k=='pl5-angles:0':
  a,=ns;assert 0<a<(90 if l=='A' else 180);return 90-a if l=='A' else 180-a if l=='B' else F(a,2)
 if k=='pl5-quadrilaterals:0':
  a,=ns;return 4*a if l=='A' else 180-a
 if k=='pl5-measure:0':
  a,=ns;return a*(100 if 'dm²' in q else 10000)
 if k=='pl-curriculum:volume':
  a,=ns;return a*1000
 if k=='pl6-constructions:0':
  a,=ns;return F(a,2) if l=='A' else a if l=='B' else 2*a if l=='C' else a+1
 if k=='pl7-arithproof:0':
  if l=='A':m,a=ns;assert m==2;return 2*a
  a,m=ns;assert m==3;return F(sum(range(a,a+3)),3)
 if k=='pl8-geoproof:0':
  a,=ns;return 180-2*a if l=='A' else 180-a if l=='C' else F(180-a,2)
 if k in ('plnumbers1:1','techreviewalgebra:0'):
  a,b=ns;return F(exact_root(a,2),b)
 if k in ('plnumbers1:2','techreviewalgebra:1'):
  a,*b=ns
  if len(b)==2:assert b[0]==1;arg=F(1,b[1])
  else:arg=F(b[0])
  return next(p for p in range(-10,11) if F(a)**p==arg)
 if k in ('plquadratic2:1','techreviewfunctions:1'):
  a,=ns;return F(a,4)**2
 if k in ('plexp3:0','techreviewfunctions:2'):
  p,one,a=ns;assert one==1;return F(1,a)**p
 if k=='plexp3:1':
  one,a,p=ns;assert one==1 and p<0;return a**(-p)-1
 if k in ('pll3-vectors:0','plt3-vectors:0'):
  a,b=ns;return exact_root(a*a+b*b,2)
 if k in ('plprobpr4:0','techprobpr4:0'):
  if l=='B':b,a=ns;return comb(a,b)
  a,b=ns;return comb(a-1,b-1) if l=='C' else comb(a,b)-comb(a-2,b-2)
 if k in ('pll4-lineplane:0','plt4-lineplane:0'):
  a,p=ns;assert p==30;return F(a,2)
 if k=='planalytic3:2':
  a,b=ns;return exact_root((2*a)**2+(2*b)**2,2)
 if k in ('pll4-totalprob:0','plt4-totalprob:0'):
  a,b=ns;assert 0<a<100 and 0<b<100;return F(a,100)*F(b,100)
 raise ValueError(k)

counts=collections.Counter();rows=json.load(open(sys.argv[1]))
for r in rows:
 try:v=calc(r);assert F(r['a'])==v,(v,r['a'])
 except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
 counts[r['template']]+=1
print('PASS',len(rows),'exact independently calculated keys;',len(counts),'templates')
for k,v in sorted(counts.items()):print(k,v)
