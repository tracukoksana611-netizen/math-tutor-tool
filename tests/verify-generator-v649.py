"""Independent exact calculation from V649 question strings, not generator check fields."""
from fractions import Fraction as F
from math import comb,perm,isqrt
import json,re,sys
from collections import Counter

def calc(r):
 k,l,q=r['template'],r['level'],r['q']; ns=list(map(int,re.findall(r'\d+',q)))
 if k=='ua11-integralprops:0':
  b,z,a=ns;assert z==0;return -F(a*b*b,2)
 if k=='ua10-continuity:0' or 'onesided' in k:
  if 'onesided' in k: p,b,pow,c,d=ns;assert p==d and pow==2
  else: b,pow,c,p,d,e=ns;assert p==d==e and pow==2
  assert c==p*p;return 2*b*p
 if 'arcs' in k:
  a=ns[0];b=ns[1];den=ns[2] if '\\frac' in q else 1
  return F(a*b,2*den)
 if 'regular:' in k:
  a,=ns;return {'A':(a-2)*180,'B':F((a-2)*180,a),'C':a*(a-3)//2}[l]
 if 'seqmono' in k:
  a,p,b,*_=ns;assert p==2 and b%(2*a)==0
  return sum(a*(2*n+1)<b for n in range(1,100))
 if 'cyclicquad' in k:
  a,b=ns;return F(180*a,a+b)
 if 'sections' in k:
  a,h,_=ns;return a*h
 if k=='quadratic8:4':
  a,b=map(int,re.search(r'(-?\d+)x\^2=(-?\d+)',q).groups());assert a>0;return 2 if b>0 else 1 if b==0 else 0
 if k=='ua11-realpower:0':
  a,b,p,d=ns;assert d==2 and isqrt(a)**2==a and isqrt(b)**2==b;return F(isqrt(a),isqrt(b))**p
 if k=='ua11-regularpoly:0':
  m,a=ns;return 6*m*a*a
 if 'optimization' in k:
  a,=ns;return F(a*a,16)
 if 'pascal' in k:
  a,m=ns;return m*sum(comb(a,j) for j in range(1,a))
 if k in ('plsolid4:0','techreviewgeometry:2'):
  a,b,c=ns;d=a*a+b*b+c*c;assert isqrt(d)**2==d;return isqrt(d)
 if 'centers' in k:
  a,=ns;return {'A':F(2*a,3),'B':3*a,'C':2*a}[l]
 if 'combipr' in k:
  a,b=ns
  if l in 'AD':a,b=b,a
  if l=='A':return a**b-(a-1)**b
  if l=='B':return comb(a-2,b-2)
  if l=='C':return comb(a,b)-comb(a-2,b-2)
  return b*perm(a-1,b-1)
 if k=='plalgebra1:1':
  a,b=map(int,re.search(r'\|(-?\d+)-\((-?\d+)\)\|',q).groups());return abs(a-b)
 raise ValueError(k)
rows=json.load(open(sys.argv[1]));counts=Counter()
for r in rows:
 try: v=calc(r); assert F(r['a'])==v,(r['a'],v)
 except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
 counts[r['template']]+=1
print('PASS',len(rows),'independent condition-derived keys;',len(counts),'templates')
for k,v in sorted(counts.items()):print(k,v)
