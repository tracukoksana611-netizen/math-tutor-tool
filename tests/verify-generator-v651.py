"""Independent exact calculations from generated V651 condition strings, not generator checks."""
import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def calc(r):
 k,l,q=r['template'],r['level'],r['q']; ns=list(map(int,re.findall(r'\d+',q)))
 if k=='coordinates:2':
  x,y=map(int,re.search(r'A\((-?\d+);(-?\d+)\)',q).groups());assert x==0 or y==0;return abs(x+y)
 if k=='ua6-volume:0':a,=ns;return a**3
 if k=='geometry7:2':a,=ns;assert 0<a<180;return F(180-a,2)
 if k=='ua7-righttriangle:0':
  if l=='A':a,b=ns;assert b==30;return F(a,2)
  a,=ns;assert 0<a<90;return 90-a
 if k=='ua8-squaregraph:0':
  a,=ns
  if l=='A':return a*a
  assert isqrt(a)**2==a;return isqrt(a)
 if k=='ua8-rootgraph:0':
  a,=ns
  if l=='B':return a*a
  assert isqrt(a)**2==a;return isqrt(a)
 if k=='geometricprogression9:3':
  a,b,n=ns;return sum(a*b**i for i in range(n))
 if k=='triangles9:1':
  a,b,c=ns;assert b==90 and a==(45 if l=='C' else 30)
  return F(c,2) if l=='B' else 2*c*c if l=='C' else 2*c
 if k=='polygons9:0':a,=ns;return a*(a-3)//2
 if k=='polygons9:1':
  if l=='D':a,b=ns;assert a==180;return F(360,b)
  a,=ns
  return 180*(a-2) if l=='A' else F(a,180)+2 if l=='B' else F(180*(a-2),a)
 if k=='polygons9:4':a,=ns;return 2*a if l=='A' else F(a,2)**2
 if k=='ua11-antirules:0':a,b,c,d=ns;assert b==c==0;return a*d
 if k in ('pl-curriculum:circle','plgeo2:1'):
  a,=ns
  if l=='A':return a*a
  if l=='B' or k=='plgeo2:1':return F(a,2)
  assert isqrt(a)**2==a;return 2*isqrt(a)
 if k in ('plrotate4:1','techrotate4:1'):
  a,=ns;return 4*a*a if l=='A' else F(4,3)*F(a,2)**3
 if 'trigobtuse' in k:a,b=ns;assert b==120;return -F(a,2)
 raise ValueError(k)
counts=collections.Counter();rows=json.load(open(sys.argv[1]))
for r in rows:
 try:v=calc(r);assert F(r['a'])==v,(v,r['a'])
 except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
 counts[r['template']]+=1
print('PASS',len(rows),'exact independently calculated keys;',len(counts),'templates')
for k,v in sorted(counts.items()):print(k,v)
