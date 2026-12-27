import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt,comb

def root(x):
 r=isqrt(x);assert r*r==x,x;return r

def verify(t):
 key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l)
 nums=[int(n) for n in re.findall(r'(?<![\w])-?\d+',q)]
 pts=[tuple(int(x) if x not in ('x','z') else x for x in p) for p in re.findall(r'\((-?\d+|x|z);(-?\d+|x|z);(-?\d+|x|z)\)',q)]
 if key in ('distances:0','spacevectors10:0'):
  a,b=pts
  if i==2:
   length=int(re.search(r'AB дорівнює (\d+)',q)[1]);v=a[2]+root(length**2-sum((x-y)**2 for x,y in zip(a[:2],b[:2])))
  else:
   d2=sum((x-y)**2 for x,y in zip(a,b));v=root(d2) if i==0 else d2 if i==3 else F(root(d2),2) if key=='distances:0' else F(a[2]+b[2],2)
 elif key=='spacevectors10:1':
  a,b=pts
  if i==1:v=F(-a[1]*b[1]-a[2]*b[2],a[0]);assert a[0]*v+a[1]*b[1]+a[2]*b[2]==0
  elif i==2:v=sum((x+y)**2 for x,y in zip(a,b))
  else:v=sum(x*y for x,y in zip(a,b))
 elif key=='ua10-stereoaxioms:0':
  n=nums[0];v=n if i==2 else comb(n,3 if i==1 else 2)
 elif key=='perpendicular10:0':
  a,b=nums;v=[lambda:root(a*a+b*b),lambda:root(a*a-b*b),lambda:a*a+b*b,lambda:a-root(a*a-b*b)][i]()
 elif key=='perpendicular10:1':
  a,b=nums;v=[lambda:root(a*a-b*b),lambda:a*a+b*b,lambda:b*b-a*a,lambda:a+b-root(a*a+b*b)][i]()
 elif key in ('spaceangles10:0','spaceangles10:1'):
  a,b=nums
  if i==2:assert a==30;v=F(b,2)
  elif key=='spaceangles10:0':v=[lambda:F(b,a),lambda:F(b,root(a*a-b*b)),lambda:None,lambda:F(root(a*a-b*b),a)][i]()
  else:v=F(-b if i==3 else b,a)
 elif key.endswith('-lineplane:0'):
  a,b=nums;v=[lambda:root(a*a-b*b),lambda:F(b,a),lambda:F(a,b),lambda:F(a,2)][i]()
  if i==3:assert b==30
 elif key.endswith('-perpendiculars:0'):
  if i==3:v=sum(n*n for n in nums);assert len(nums)==3
  else:
   a,b=nums;v=root(a*a+b*b) if i==0 else root(a*a-b*b)
 else:raise ValueError(key)
 assert v==F(t['a']),(key,l,q,v,t['a'])
 assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
 return key,l
if __name__=='__main__':
 counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
