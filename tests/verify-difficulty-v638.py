"""Recalculate numeric keys from question text only, using exact arithmetic."""
import collections,json,re,sys
from fractions import Fraction

def solve(r):
 key=r['template'];j='ABCD'.index(r['level']);q=r['q'];nums=list(map(int,re.findall(r'\d+',q)))
 def linear():
  pairs=re.findall(r'\\\((\d*)x([+-]\d+)\\\)',q)
  assert len(pairs)==2,(q,pairs)
  (a,b),(c,d)=[(int(m or 1),int(v)) for m,v in pairs]
  return a,b,c,d
 if key=='geometry7:0':
  if j==0:return 180-nums[0]
  if j==1:return nums[0]
  if j==2:return Fraction(180-nums[0],2)
  a,b,c,d=linear();z=Fraction(180-b-d,a+c);assert 0<a*z+b<180 and 0<c*z+d<180;return z
 if key=='geometry7:1':
  if j==0:return nums[0]
  if j==1:return 180-nums[0]
  if j==2:return Fraction(180+nums[0],2)
  a,b,c,d=linear();z=Fraction(d-b,a-c);assert 0<a*z+b<180;return z
 if key=='geometry7:7':
  if j<2:return 90-nums[0]
  a,b=nums;assert 0<a<90 and 0<b<90
  if j==2:return 180-a-b
  assert a!=b;return abs(Fraction(180-a-b,2)-(90-a))
 if key=='ua-curriculum:tangent':
  if j==0:return 90-nums[0]
  if j==1:return nums[0]
  if j==2:
   p,c=nums;z=Fraction(p-c,2);assert 0<c<2*z;return z
  m,d= re.search(r'\\\((\d*)x([+-]\d+)\\\)',q).groups();e=nums[-1];z=Fraction(180-e-int(d),int(m or 1));assert 0<e<180;return z
 if key=='ua-curriculum:construction':
  if j==0:return Fraction(nums[0],2)
  if j==1:return 2*nums[0]
  if j==2:
   p,c=nums;z=Fraction(p-c,2);assert 0<c<2*z;return z
  a,b,c,d=linear();z=Fraction(d-b,a-c);assert a*z+b>0;return z
 if key=='ua-curriculum:centers':
  if j==0:return Fraction(nums[0],2)
  if j==1:
   p,c=nums;z=Fraction(p-c,2);assert 0<c<2*z;return z
  if j==2:return 180-Fraction(180-nums[0],2)
  angle,diff=nums;total=2*(180-angle);B=Fraction(total+diff,2);C=total-B;assert B>0 and C>0 and B+C<180;return B
 raise ValueError(key)
if __name__=='__main__':
 c=collections.Counter();rows=json.load(open(sys.argv[1]))
 for r in rows:
  try:
   z=solve(r);assert z==Fraction(str(r['a'])),(z,r['a']);c[r['template'],r['level']]+=1
  except Exception as e: print('FAIL',r['q'],r['a'],repr(e),flush=True);raise
 for k,v in sorted(c.items()):print(*k,v,'PASS')
 print('TOTAL',sum(c.values()),'PASS')
