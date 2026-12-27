"""Independent exact calculation from the numerical data in each question, including existence checks."""
import collections,json,re,sys,math
from fractions import Fraction as F

def sqrt(n):
 a=math.isqrt(n);assert a*a==n;return a

def solve(r):
 key=r['template'];j='ABCD'.index(r['level']);q=r['q'];ns=list(map(int,re.findall(r'\d+',q)));assert all(n>0 for n in ns)
 if key=='areas8:0':
  a,b=ns
  if j==0:return a*b
  if j==1:return F(a,b)
  if j==2:h=F(a,2)-b;assert h>0;return h*b
  h=F(b,4)-F(a,2);assert h>0;return h*(h+a)
 if key=='areas8:1':
  if j==0:a,b=ns;return a*b
  if j==1:a,b=ns;return F(a,b)
  if j==2:a,b,h=ns;assert 0<h<=b;return F(a*h,b)
  p,d,h=ns;a=F(p,4)-F(d,2);assert 0<h<=a;return (a+d)*h
 if key in ['areas8:2','areas8:3']:
  a,b=ns
  if j==0:return F(a*b,2)
  if j==1:return F(2*a,b)
  if key=='areas8:2':
   if j==2:return F(a*b,sqrt(a*a+b*b))
   assert a>b;return F(b*sqrt(a*a-b*b),4)
  side=F(a,4) if j==3 else F(a);assert side>b/2
  w=sqrt(int(side*side-F(b*b,4)));assert w*w==side*side-F(b*b,4)
  area=b*w;return area/side if j==3 else area
 if key=='areas8:4':
  if j==0:a,b,h=ns;assert a<b;return F((a+b)*h,2)
  if j==1:s,m=ns;return F(s,m)
  if j==2:s,h,a=ns;b=F(2*s,h)-a;assert b>a;return b
  a,b,l=ns;d=F(b-a,2);assert 0<d<l;h=sqrt(int(l*l-d*d));assert h*h==l*l-d*d;return F(a+b,2)*h
 if key=='similarity8:6':
  a,b,c=ns
  if j==0:return F(b*c,a)
  if j==1:assert b>a;return F(a*c,b)
  if j==2:return F(a*c,b)+c
  assert a!=b;return F((a+b)*c,abs(a-b))
 if key=='ua-curriculum:midline':
  if j==0:return F(ns[0],2)
  if j==1:return 2*ns[0]
  if j==2:assert 2*max(ns)<sum(ns);return F(sum(ns),2)
  return F(3*ns[0]*ns[1],8)
 if key=='ua-curriculum:inscribed':
  a=ns[0]
  if j==0:assert 0<a<360;return F(a,2)
  if j==1:assert 0<a<180;return 2*a
  if j==2:assert 0<a<180;return F(360-a,2)
  assert 0<a<360;return F(360+a,4)
 if key=='ua-curriculum:cyclic':
  if j==0:return 180-ns[0]
  if j==1:assert ns[0]<180;return F(180-ns[0],2)
  if j==2:a,b,c=ns;d=a+c-b;assert d>0 and 2*max(a,b,c,d)<a+b+c+d;return d
  p,a,b=ns;c=F(p,2)-a;d=F(p,2)-b;assert c>0 and d>0 and 2*max(a,b,c,d)<p;return c
 if key=='ua-curriculum:metric':
  a,b=ns
  if j==0:return sqrt(a*b)
  if j==1:return F(a*a,b)
  if j==2:assert a>b;return F(b*b,a)
  c=a+b;return c+sqrt(c*a)+sqrt(c*b)
 raise ValueError(key)
if __name__=='__main__':
 c=collections.Counter();rows=json.load(open(sys.argv[1]))
 for r in rows:
  try:
   v=solve(r);assert v==F(r['a']),(v,r['a']);c[r['template'],r['level']]+=1
  except Exception as e:print('FAIL',r['q'],r['a'],repr(e),flush=True);raise
 for k,v in sorted(c.items()):print(*k,v,'PASS')
 print('TOTAL',sum(c.values()),'PASS')
