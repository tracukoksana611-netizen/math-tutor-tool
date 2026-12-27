"""Independent exact calculation from the rendered question; no stored check expression used."""
import collections,json,re,sys
from fractions import Fraction as F

def polyint(a,p,b,x):
 return F(a,p+1)*x**(p+1)+b*x

def verify(t):
 k,l,q=t['template'],t['level'],t['q'];n=list(map(int,re.findall(r'-?\d+',q)))
 assert not re.search(r'\\int_\d{2,}\^',q),q
 if k=='antiderivative11:0':
  if l=='A':p,a,r=n;assert p==r+1;v=F(a,p)
  elif l=='B':x,a,p,b,h,y=n;v=polyint(a,p,b,x)-polyint(a,p,b,h)+y
  else:x,a,b,h,y=n;v=polyint(a,1,b,x)-polyint(a,1,b,h)+y
 elif k=='integral11:0':
  if l in 'AD':lo,hi,a,b=n;v=polyint(a,1,b,hi)-polyint(a,1,b,lo)
  elif l=='B':lo,hi,a,p,b=n;v=polyint(a,p,b,hi)-polyint(a,p,b,lo)
  else:lo,hi,a,y=n;assert hi>lo;v=F(y-(polyint(a,1,0,hi)-polyint(a,1,0,lo)),hi-lo)
 elif k=='integral11:1':
  if l=='A':a,b,lo,hi=n;assert a*lo+b>=0 and a*hi+b>=0;v=polyint(a,1,b,hi)-polyint(a,1,b,lo)
  elif l=='B':a,b,c,d,lo,hi=n;assert a==c;v=abs(b-d)*(hi-lo)
  elif l=='C':a,b,p=n;assert p==2 and a>0 and b>0;h=F(a,b);v=F(a,2)*h*h-F(b,3)*h**3
  else:a,b,lo,hi=n;h=F(-b,a);assert lo<h<hi;v=abs(polyint(a,1,b,h)-polyint(a,1,b,lo))+abs(polyint(a,1,b,hi)-polyint(a,1,b,h))
 elif k=='ua11-integralprops:0':
  if l=='A':lo,hi,a=n;v=a*(hi-lo)
  elif l=='B':lo,hi,a=n;v=F(a,2)*(hi**2-lo**2)
  elif l=='C':lo,mid,a,mid2,hi,b,lo2,hi2=n;assert (lo,mid,mid2,hi,lo2,hi2)==(0,1,1,2,0,2);v=a+b
  else:b,lo,hi=n;h=-b;assert lo<h<hi;v=F((h-lo)**2+(hi-h)**2,2)
 else:raise ValueError(k)
 assert v==F(t['a']),(k,l,q,v,t['a'])
 assert not any(ord(c)<32 and c!='\n' for c in t['solution'])
 return k,l
if __name__=='__main__':
 c=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(c.values()),'answers;',len(c),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(c.items())))
