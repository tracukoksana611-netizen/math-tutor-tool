import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def root(x):
 r=isqrt(x);assert r*r==x;return r

def verify(t):
 key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l)
 pts=[tuple(int(x) if x not in ('x','y') else x for x in p) for p in re.findall(r'\(\s*(-?\d+|x|y)\s*;\s*(-?\d+|x|y)\s*\)',q)]
 def diff(p,q):return tuple(y-x for x,y in zip(p,q))
 def norm2(p):return sum(x*x for x in p)
 def slope(p,q):dx,dy=diff(p,q);return F(dy,dx)
 if key=='coordinates9:0':
  v=norm2(diff(*pts));v=v if i==2 else root(v)
 elif key=='coordinates9:1':
  a,b=pts;v=[F(a[0]+b[0],2),F(a[1]+b[1],2),2*a[0]-b[0],F(a[1]+b[1],2)][i]
 elif key=='coordinates9:2':
  if i==2:v=root(norm2(diff(*pts)))
  else:
   m=re.search(r'\(x-\((-?\d+)\)\)\^2\+\(y-\((-?\d+)\)\)\^2=(\d+)',q);assert m,q;x,y,r2=map(int,m.groups());v=x if i==1 else root(r2)
 elif key=='coordinates9:3':
  a,b=pts;m=slope(a,b);v=[m,a[1]-m*a[0],m,-1/m][i]
 elif key=='coordinates9:4':
  if i<2:
   m=re.search(r'y=([+-]?\d*)x([+-]\d+)?',q);assert m,q;k,b=m.groups();k=int(k) if k not in ('','-','+') else (-1 if k=='-' else 1);b=int(b or 0);x,y=pts[0];v=k*x+b if i==0 else F(y-b,k)
  elif i==2:v=norm2(diff(*pts))
  else:
   (a,b),(x,y)=pts;r2=int(re.search(r'квадрат радіуса (\d+)',q)[1]);v=b+root(r2-(x-a)**2);assert v>b
 elif key=='coordinates9:5':
  a,b=pts[:2]
  if i==0:v=F(a[0]+b[0],2)
  elif i==1:v=2*a[1]-b[1]
  else:
   c=pts[2];u,w=diff(a,b),diff(a,c)
   v=F(abs(u[0]*w[1]-u[1]*w[0]),2) if i==2 else sum(F(x+y,2)**2 for x,y in zip(u,w))
 elif key in ('plgeo2:2','planalytic3:0'):
  a,b=pts;v=[lambda:root(norm2(diff(a,b))),lambda:F(a[1]+b[1],2),lambda:slope(a,b),lambda:a[1]-slope(a,b)*a[0]][i]()
 elif key in ('techreviewgeometry:1','planalytic3:1'):
  if i==2:v=norm2(diff(*pts))
  else:
   m=re.search(r'\(x([+-]\d+)\)\^2\+\(y([+-]\d+)\)\^2=(\d+)',q);assert m,q;a,b,r2=map(int,m.groups());v=[lambda:root(r2),lambda:-b,lambda:None,lambda:-a+root(r2-(int(re.search(r'y=(-?\d+)',q)[1])+b)**2)][i]()
 elif key=='vectors9:0':
  a,b=pts;v=[b[0]-a[0],b[1]-a[1],sum(a)+sum(b),sum(diff(a,b))][i]
 elif key=='vectors9:1':
  a=pts[0];v=[lambda:root(norm2(a)),lambda:norm2(a),lambda:root(norm2(diff(*pts))),lambda:sum(map(abs,a))-root(norm2(a))][i]()
 elif key=='vectors9:2':
  a=pts[0];v=[lambda:-a[0],lambda:a[0],lambda:sum(pts[2])+sum(diff(*pts[:2])),lambda:-sum(a)][i]()
 elif key in ('vectors9:3','vectors9:4'):
  a,b=pts;s=1 if key.endswith('3') else -1;z=tuple(x+s*y for x,y in zip(a,b));v=[z[0],z[1],norm2(z),sum(z)][i]
 elif key=='vectors9:5':
  a=pts[0];m=re.search(r'(?:\((-?\d+)\)|\b(\d+))u\.',q);assert m,q;k=int(m[1] or m[2]);z=tuple(k*x for x in a);v=[z[0],z[1],norm2(z),sum(z)][i]
 elif key=='vectors9:6':
  a,b=pts;v=[lambda:sum(x*y for x,y in zip(a,b)),lambda:F(-a[1]*b[1],a[0]),lambda:sum((x+y)*x for x,y in zip(a,b)),lambda:sum(x*y for x,y in zip(a,b))][i]()
 else:raise ValueError(key)
 assert v==F(t['a']),(key,l,q,v,t['a'])
 assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
 return key,l
if __name__=='__main__':
 counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
