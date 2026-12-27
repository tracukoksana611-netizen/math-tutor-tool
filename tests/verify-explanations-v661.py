"""Independent answer calculation from rendered task text, using integers and fractions."""
import json,sys,re,collections
from fractions import Fraction as F
from math import isqrt

def logint(a,n):
 assert a>1 and n>0
 k=0
 while n>1:
  assert n%a==0,(a,n)
  n//=a;k+=1
 return k

def interval(q):return tuple(map(int,re.search(r'\[(-?\d+);(-?\d+)\]',q).groups()))
def quadratic(b,c):
 d=b*b-4*c;s=isqrt(d);assert s*s==d
 return {F(-b+s,2),F(-b-s,2)}
def check(t):
 k,l,q=t['template'],t['level'],t['q'];n=list(map(int,re.findall(r'\d+',q)));v=None
 if k=='exponential11:0':
  if l=='A':a,b,p=n;v=a**p+b
  elif l=='B':_,a,h,x=n;v=F(1,a**(x-h))
  elif l=='C':a,h,b,y=n;v=h+logint(a,y-b)
  else:_,_,a,h,b,*_=n;lo,hi=interval(q);v=max(F(1,a)**(x-h)+b for x in range(lo,hi+1))
 elif k=='logarithm11:0':
  if l=='A':a,arg,b=n;v=logint(a,arg)+b
  elif l=='B':_,a,arg,b=n;v=-logint(a,arg)-b
  elif l=='C':a,h,b,y=n;v=h+a**(y-b)
  else:lo,hi=interval(q);h=n[-1];v=sum(x>h for x in range(lo,hi+1))
 elif k=='expeq11:0':
  if l=='A':a,h,y=n;v=h+logint(a,y)
  elif l=='B':_,a,h,_,y=n;v=logint(a,y)-h
  elif l=='C':a,h,aa,hh,one,y=n;assert (a,h,one)==(aa,hh,1);v=h+logint(a,y//(a+1));assert y%(a+1)==0
  else:a,_,_,h,_,p,aa,hh,_,_=n;assert (a,h)==(aa,hh);v=p*p;assert quadratic(-2*p,v)=={F(p)} and p>0
 elif k=='expeq11:1':
  if l=='A':a,h,y=n;v=h+logint(a,y)
  elif l=='B':_,a,h,_,y=n;v=h+logint(a,y)
  elif l=='C':lo,hi=interval(q);a,h,aa,hh,one,y=n[2:];assert (a,h,one)==(aa,hh,1);v=sum(F(a)**(x-h)+F(a)**(x-h+1)>=y for x in range(lo,hi+1))
  else:lo,hi=interval(q);_,a,h,_,y=n[2:];v=sum(F(1,a)**(x-h)>F(1,y) for x in range(lo,hi+1))
 elif k=='logeq11:0':
  if l=='A':a,h,p=n;v=h+a**p
  elif l=='B':_,a,h,p=n;v=a**p-h
  elif l=='C':x,a,b,y=n;v=a**(y-b)-x;assert x+v>0
  else:a,h,aa,r,p=n;assert a==aa;roots=quadratic(-(h+r),h*r-a**p);ok=[x for x in roots if x>max(h,r)];assert len(ok)==1;v=ok[0]
 elif k=='logeq11:1':
  if l=='A':a,h,p=n;v=h+a**p
  elif l=='B':_,a,h,p=n;v=a**p-h
  elif l=='C':lo,hi=interval(q);a,h,p=n[2:];v=sum(0<x-h<=a**p for x in range(lo,hi+1))
  else:lo,hi=interval(q);_,a,h,p=n[2:];v=sum(x-h>a**p for x in range(lo,hi+1))
 elif k=='plexp3:1':
  if l=='A':arg,a,b=n;v=logint(a,arg)+b
  elif l=='B':a,b,p=n;v=b+a**p
  elif l=='C':lo,hi=interval(q);b=n[-1];v=sum(x>b for x in range(lo,hi+1))
  else:_,a,p=n;v=a**p-1
 elif k.endswith('-expreq:0'):
  if l=='A':a,b,c,aa,y=n;assert a==aa;v=F(y-c,b)
  elif l=='B':lo,hi=interval(q);_,a,h,_,aa,y=n[2:];assert a==aa;v=sum(F(1,a)**(x+h)>F(1,a)**y for x in range(lo,hi+1))
  elif l=='C':a,_,b,aa,c,_=n;assert a==aa;roots=quadratic(-b,c);assert len(roots)==2 and all(x>0 and x.denominator==1 for x in roots);v=sum(logint(a,int(x)) for x in roots)
  else:a,_,b,aa,c,_=n;assert a==aa and b%2==0;v=b*b//4-c-1;assert v+c>0 and b*b-4*(v+c)>0 and b*b-4*(v+1+c)==0
 elif k.endswith('-logeq:0'):
  if l=='A':a,b,p=n;v=b+a**p
  elif l=='B':a,b,aa,r,aaa,c=n;assert a==aa==aaa;roots=quadratic(-(b+r),b*r-c);ok=[x for x in roots if x>max(b,r)];assert len(ok)==1;v=ok[0]
  elif l=='C':b,c,p=n;ok=[x for x in range(2,21) if x**p==c];assert len(ok)==1;v=b+ok[0]
  else:x,a,b,aa,aaa,c=n;assert a==aa==aaa and x>b;v=x+F(c,x-b);assert v>x
 elif k.endswith('-logineq:0'):
  if l=='A':a,b,p=n;v=a**p-1
  elif l=='B':_,a,b,p=n;v=a**p
  elif l=='C':a,b,r,aa,c=n;assert a==aa;v=sum(0<(x-b)*(x-r)<=c for x in range(b-c,r+c+1))
  else:a,b,aa,r,aaa,c=n;assert a==aa==aaa;v=sum((x-b)*(r-x)>=c for x in range(b+1,r))
 else:raise ValueError(k)
 assert v==F(t['a']),(k,l,q,v,t['a'])
 assert not any(ord(c)<32 for c in t['solution'])
 return k,l
if __name__=='__main__':
 counts=collections.Counter(check(t) for t in json.load(open(sys.argv[1])))
 print(f'PASS {sum(counts.values())} independent answers; {len(counts)} template/level pairs; {len({k for k,l in counts})} template keys')
