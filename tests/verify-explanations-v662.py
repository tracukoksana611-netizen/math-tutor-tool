"""Exact answer check from rendered task text, independent of stored check expressions."""
import json,sys,re,collections
from fractions import Fraction as F
from math import isqrt

def root(n):
 p=isqrt(n);assert p*p==n;return p

def check(t):
 k,l,q=t['template'],t['level'],t['q'];n=list(map(int,re.findall(r'\d+',q)));v=None
 if k=='derivative10:0':
  if l=='A':x,a,p=n;v=a*p*x**(p-1)
  elif l=='B':x,a,p,b,r,c=n;v=a*p*x**(p-1)-b*r*x**(r-1)+c
  elif l=='C':x,a,b,p,c=n;v=b*x**p+c+(x+a)*b*p*x**(p-1)
  else:x,a,p,b,r=n;v=r*(a*x**p+b)**(r-1)*a*p*x**(p-1)
 elif k=='derivative10:1':
  if l in 'AB':a,p,b,c,x=n;d=a*p*x**(p-1)+b;v=d if l=='A' else a*x**p+b*x+c-d*x
  elif l=='C':a,p,b,r,c,x=n;v=a*p*x**(p-1)+b*r*x**(r-1)+c
  else:a,p,b,c,m,_=n;assert p==2;v=F(m-b,2*a)
 elif k=='ua-curriculum:monotonic':
  if l in 'AB':a,p,b,c=n;assert p==2;v=F(b,2*a)
  elif l=='C':p,b,c=n;assert p==3 and b%3==0;v=2*root(b//3)
  else:a,r,b,c=n;assert r==3 and b%(3*a)==0;p=root(b//(3*a));f=lambda x:a*x**3-b*x+c;v=f(-p)-f(p)
 elif k in ('ua-curriculum:optimization','plcalc3:1'):
  if l=='A':
   if k=='plcalc3:1':a,r,b,c=n;assert r==2;v=F(b,2*a)
   else:a,p,r,b=n;assert r==2;v=b
  elif l=='B':a,p,r,b,lo,hi=n;assert r==2 and lo<=hi<p;v=b-a*(hi-p)**2
  elif l=='C':P,=n;v=F(P*P,16)
  else:L,=n;v=F(L*L,8)
 elif k=='plcalc3:0':
  if l=='A':p,a,r,b,pp=n;assert r==2 and p==pp and b==p*p;v=2*a*p
  elif l=='B':x,a,p,b,r,c=n;v=a*p*x**(p-1)-b*r*x**(r-1)+c
  elif l=='C':a,p,b,c,x=n;v=a*x**p+b*x+c-(a*p*x**(p-1)+b)*x
  else:x,a,p,b,r=n;v=r*(a*x**p+b)**(r-1)*a*p*x**(p-1)
 elif k.endswith(('-derivprod:0','-derivquot:0')):
  if l=='A':a,b,c,d,x=n;p=r=1
  elif l=='B':a,p,b,c,d,x=n;r=1
  else:a,p,b,c,r,d,x=n;b=-b if l=='D' else b
  u=a*x**p+b;w=c*x**r+d;du=a*p*x**(p-1);dw=c*r*x**(r-1)
  v=du*w+u*dw if 'prod' in k else F(du*w-u*dw,w*w)
 elif k.endswith('-derivchain:0'):
  if l=='A':a,b,m,x=n;v=m*(a*x+b)**(m-1)*a
  elif l=='B':a,r,b,m,x=n;v=m*(a*x**r+b)**(m-1)*a*r*x**(r-1)
  elif l=='C':a,h,b,x=n;v=F(a,2*root(a*(x-h)+b))
  else:one,a,b,m,x=n;assert one==1;v=F(-m*a,(a*x+b)**(m+1))
 elif k.endswith('-monotonic:0'):
  if l=='A':p,b,c=n;assert p==2;v=F(b,2)
  elif l=='B':a,p,b,x=n;v=a*p*x**(p-1)+b
  elif l=='C':lo,hi,z,p,b=n;assert z==0 and p==2;v=sum(2*x-b>0 for x in range(lo,hi+1))
  else:p,b,r,c=n;assert (p,r)==(3,2);d=root((2*b)**2-12*c);v=F(2*b+d,6)
 elif k.endswith('-optimization:0'):
  if l=='A':P,=n;v=F(P*P,16)
  elif l=='B':p,b,c=n;assert p==2;v=F(b*b,4)+c
  elif l=='C':a,h,p,c=n;assert p==2 and a>0;v=c
  else:p,b,c,lo,hi=n;assert p==2 and lo<=hi<F(b,2);v=-hi*hi+b*hi+c
 elif k=='techpractice5:2':
  if l=='A':a,p,b,c,x=n;v=a*p*x**(p-1)+b
  elif l=='B':a,p,b,c=n;assert p==3 and b%(3*a)==0;v=2*root(b//(3*a))
  elif l=='C':x,a,b,c=n;v=F(a*(x+c)-(a*x+b),(x+c)**2)
  else:L,W=n;assert L==W;v=F(L,6);assert 0<v<F(L,2) and (L-2*v)*(L-6*v)==0
 else:raise ValueError(k)
 assert v==F(t['a']),(k,l,q,v,t['a']);assert not any(ord(c)<32 and c!='\n' for c in t['solution']);return k,l
if __name__=='__main__':
 counts=collections.Counter(check(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
