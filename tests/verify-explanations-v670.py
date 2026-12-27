import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def root(n):
 r=isqrt(n);assert r*r==n,n;return r

def cube(n):
 assert n.denominator==1
 lo,hi=0,n.numerator+1
 while hi-lo>1:
  m=(hi+lo)//2
  if m**3<=n:lo=m
  else:hi=m
 assert lo**3==n;return lo

def verify(t):
 key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l)
 nums=[int(n) for n in re.findall(r'(?<![\w√])-?\d+',q)]
 if key=='prisms11:0':
  if i==2:a,b=nums;v=2-a+b
  else:a,=nums;v=[2*a,2*(a-1),None,3*(a-2)][i]
 elif key=='prisms11:1':
  if i==0:a,b=nums;v=a*b
  elif i==1:a,b,c=nums;v=2*(a*b+a*c+b*c)
  elif i==2:a,b=nums;v=F(a,b)
  else:a,b,c=nums;v=a*c+2*b
 elif key=='pyramids11:0':
  a,b=nums;v=[lambda:F(a*b,3),lambda:2*a*b,lambda:root(b*b-F(a,2)**2),lambda:F(2*a*b,3)][i]() if i!=2 else root(b*b-(a//2)**2)
 elif key=='pyramids11:1':
  a,b,c=nums;v=[lambda:F(c*(a*a+a*b+b*b),3),lambda:2*(a+b)*c,lambda:root(c*c-((b-a)//2)**2),lambda:2*(a+b)*c+a*a+b*b][i]()
 elif key in ('plsolid4:0','techreviewgeometry:2'):
  if i==0:a,b=nums;v=a*b
  elif i==1:v=root(sum(x*x for x in nums));assert len(nums)==3
  elif i==2:vol,a,b=nums;h=F(vol,a*b);v=2*(a*b+a*h+b*h)
  else:a,s=nums;h=F(s-2*a*a,4*a);v=a*a*h
 elif key=='plsolid4:1':
  a,b=nums
  if i==0:v=F(a*b,3)
  elif i==1:v=F(3*a,b)
  elif i==2:v=2*a*root(b*b+(a//2)**2)
  else:v=F(a*a*root(b*b-(a//2)**2),3)
 elif key=='plsolid4:2':
  a,b=nums;v=[lambda:F(b,a),lambda:F(root(b*b-a*a),a),lambda:b*a*a,lambda:cube(F(b,a))][i]()
 elif key.endswith('-dihedral:0'):
  a,b=nums
  if i==3:v=root(a*a-(b//2)**2)
  else:v=[lambda:root(b*b+(a//2)**2),lambda:F(2*b,a),lambda:F(b,root(b*b+(a//2)**2))][i]()
 elif key.endswith('-sections:0'):
  if i==0:a,b,h=nums;v=root(a*a+b*b)*h
  elif i==1:a,h=nums;v=a*h
  elif i==2:a,h,b=nums;v=a*F(b,h)**2
  else:a,b,h=nums;v=a*F(b,h)**3
 else:raise ValueError(key)
 assert v==F(t['a']),(key,l,q,v,t['a'])
 assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
 return key,l
if __name__=='__main__':
 counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
