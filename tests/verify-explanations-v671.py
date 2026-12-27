import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def root(n):
 n=F(n);assert n.denominator==1 and n>=0
 r=isqrt(n.numerator);assert r*r==n;return r

def verify(t):
 key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l)
 nums=[int(n) for n in re.findall(r'(?<![\w√])-?\d+',q)]
 if key=='cylinder11:0':
  a,b=nums;v=[lambda:a*a*b,lambda:a*b,lambda:F(a,b*b),lambda:2*a*(a+b)][i]()
 elif key=='cones11:0':
  a,b=nums;v=[lambda:F(a*a*b,3),lambda:root(a*a+b*b),lambda:root(b*b-F(a,2)**2),lambda:a*(a+root(a*a+b*b))][i]()
 elif key=='cones11:1':
  a,b,c=nums;v=[lambda:F(c*(a*a+a*b+b*b),3),lambda:root(c*c+(b-a)**2),lambda:root(c*c-(b-a)**2),lambda:(a+b)*c+a*a+b*b][i]()
 elif key=='balls11:0':
  a,=nums;v=[lambda:F(4*a**3,3),lambda:a*a,lambda:root(F(a,4)),lambda:3*a*a][i]()
 elif key=='sections11:0':
  if i in (0,3):a,b=nums;v=a*b*(2 if i==0 else 1)
  elif i==1:a,b,h=nums;v=root(a*a+b*b)*h
  else:r,h,d=nums;v=2*root(r*r-d*d)*h
 elif key=='sections11:1':
  if i==2:r,h,d=nums;v=F(r*d,h)
  else:a,b=nums;v=[lambda:root(a*a-b*b),lambda:a*b,None,lambda:a*a-b*b][i]()
 elif key.endswith('-cones:0'):
  if i==3:r,h,d=nums;v=F(r*d,h)
  else:a,b=nums;v=[lambda:root(a*a+b*b),lambda:a*b,lambda:F(a*a*b,3)][i]()
  assert ['przyprostokątnymi','równoramiennym','Objętość','podobny'][i] in t['solution']
 elif key.endswith('-spheres:0'):
  if i==2:a,=nums;v=F(4*a**3,3)
  else:a,b=nums;v=a*a-b*b if i==1 else root(a*a-b*b)
  assert ['przeciwprostokątną','współczynnik','Objętość','trójkąt prostokątny'][i] in t['solution']
 else:raise ValueError(key)
 assert v==F(t['a']),(key,l,q,v,t['a'])
 assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
 return key,l
if __name__=='__main__':
 counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
