"""Independent exact calculations from V650 condition strings."""
from fractions import Fraction as F
from math import comb,perm,isqrt
import re,json,sys,collections

def calc(r):
 k,l,q=r['template'],r['level'],r['q']; ns=list(map(int,re.findall(r'\d+',q)))
 if k=='ua6-lines:0': a,=ns;assert 0<a<90;return 90-a
 if k.startswith('quadrilaterals8:'):
  a,=ns; z=k[-1]
  if z=='1': assert 0<a<90;return 180-a
  if z=='7':return 2*a if l=='A' else F(a,2)
  if l=='A':return 4*a
  if l=='B':return F(a,4)
  if l=='C':return F(a,4)**2
  return a*a
 if k=='trig8:6':
  if l=='A':h,ang=ns;assert ang==30;return F(h,2)
  if l=='B':ang,h=ns;assert ang==30;return 2*h
  if l=='C':h,a,b=ns;return F(h*a,b)
  a,b,h,c=ns;assert a==b==c==60;return F(h,2)
 if 'trigreduce' in k:
  a,b=ns;assert b==2;return F(2*a,1+a*a)
 if 'expreq' in k:
  a,p,b,a2,c,z=ns;assert p==2 and a==a2 and z==0
  disc=b*b-4*c;d=isqrt(disc);assert disc>0 and d*d==disc
  roots=[F(b-d,2),F(b+d,2)];assert roots[0]>0
  exps=[]
  for root in roots:
   x=0
   while root>1:root/=a;x+=1
   assert root==1;exps.append(x)
  return sum(exps)
 if 'binomial' in k:
  b,one,a=ns;assert one==1;return comb(a,b)
 if k in ('plcount4:1','techcount4:1'):
  b,*digits=ns;assert len(set(digits))==len(digits) and all(0<=d<=9 for d in digits)
  rep='nie mogą się powtarzać' not in q;assert rep==(l in 'AC');assert (0 in digits)==(l in 'CD')
  return sum(len(digits)**(b-1) if rep else perm(len(digits)-1,b-1) for d in digits if d)
 raise ValueError(k)
counts=collections.Counter();rows=json.load(open(sys.argv[1]))
for r in rows:
 try: v=calc(r);assert F(r['a'])==v,(v,r['a'])
 except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
 counts[r['template']]+=1
print('PASS',len(rows),'exact independently calculated keys;',len(counts),'templates')
for k,v in sorted(counts.items()):print(k,v)
