"""Independent exact calculation from displayed questions, not solution/check fields."""
import re,json,sys,collections
from fractions import Fraction as F
import sympy as sp
x=sp.Symbol('x')
def math(s):
 s=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',s).replace(r'\cdot','*').replace(':','/').replace('^','**')
 s=re.sub(r'\|([^|]+)\|',r'Abs(\1)',s)
 s=re.sub(r'(\d)x',r'\1*x',s)
 s=re.sub(r'(\d)\(',r'\1*(',s)
 return sp.sympify(s,locals={'x':x,'Abs':sp.Abs},rational=True)
def solve(r):
 key,l=r['template'],r['level'];t=re.findall(r'\\\((.*?)\\\)',r['q']);nums=lambda s:list(map(int,re.findall(r'-?\d+',s)));ns=[int(z) for z in t if re.fullmatch(r'-?\d+',z)]
 if key.startswith('rational:'):
  i=int(key.split(':')[1])
  if i==0:
   if l=='A':return sum(ns)
   if l=='B':return ns[0]+ns[1]-ns[2]
   if l=='C':return ns[1]-ns[0]
   a,b,c,d=ns;return d-(-a+b-c)
  if i==1:
   if l=='A':return -ns[0]
   if l=='D':return sp.solve(math(t[0])+ns[0],x)[0]
   return math(t[0])
  if i==3:
   if l=='A':return max(ns)
   if l=='B':return min(ns)
   if l=='C':return len(range(ns[0]+1,ns[1]))
   return sum(range(ns[0],ns[1]+1))
  return math(t[0])
 if key.startswith('coordinates:'):
  i=int(key.split(':')[1]);pts=[tuple(nums(z)) for z in t if ';' in z];a,b=pts[0]
  if i==0:
   if l=='A':return b
   if l=='B':return a-ns[0]
   if l=='C':return pts[1][1]-b
   return a+b-sum(ns)
  if i==1:
   if l=='D':return sum(i+j>0 for i in [a,-a] for j in [b,-b])
   if l=='B':b=-b
   if l=='C':a,b=-a,-b
   return {(True,True):1,(False,True):2,(False,False):3,(True,False):4}[a>0,b>0]
  if i==2:
   if l=='A':return abs(a)
   if l=='B':return abs(b-pts[1][1])
   if l=='C':return F(a+pts[1][0],2)
   return len(range(b,pts[1][1]+1))
  w=abs(pts[1][0]-a)
  if l=='A':return w
  h=abs(pts[2][1]-b)
  if l=='B':return 2*(w+h)
  if l=='C':return F(abs((pts[1][0]-a)*(pts[2][1]-b)-(pts[2][0]-a)*(pts[1][1]-b)),2)
  return sum(1 for _ in range(w-1) for _ in range(h-1))
 if key=='ua-curriculum:circle':
  if l=='A':return 2*ns[0]
  if l=='B':return F(ns[0],2)**2
  if l=='C':return F(nums(t[0])[0],2)**2
  return max(ns)**2-min(ns)**2
 if key=='ua-curriculum:pie':
  if l=='A':return F(360*ns[1],ns[0])
  p=nums(t[0])[0]
  if l=='B':return F(ns[0]*p,360)
  if l=='C':return F(ns[0]*360,p)
  return F(ns[0]*(360-nums(t[1])[0]-nums(t[2])[0]),360)
 if key=='ua-curriculum:expressions':
  if l in 'AB':return sp.expand(math(t[0])).coeff(x)
  a,b=t[0].split('=');return sp.solve(math(a)-math(b),x)[0]
 if key=='pl-curriculum:time':
  if l=='A':return ns[0]*60+ns[1]
  if l=='D':return ns[0]*1440+ns[1]*60+ns[2]
  minutes=lambda z:nums(z)[0]*60+nums(z)[1]
  if l=='B':return minutes(t[0])+ns[0]
  return 1440-minutes(t[0])+minutes(t[1])
 if key=='pl-curriculum:volume':
  if l=='A':return ns[0]*1000
  if l=='B':return ns[0]*1000+ns[1]
  if l=='C':return ns[0]*1000-ns[1]
  return (ns[0]*1000+ns[1])//ns[2]
 if key=='pl-curriculum:charts':
  if l=='A':return ns[0]*ns[1]
  if l=='B':return sum(ns)
  if l=='C':return max(ns)-min(ns)
  return max(ns)-F(sum(ns),len(ns))
 raise ValueError(key)
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));counts=collections.Counter()
 for r in rows:
  try:
   a=solve(r);assert F(str(a))==F(r['a']),(a,r['a'])
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
  counts[r['template'],r['level']]+=1
 for (k,l),n in sorted(counts.items()):print(k,l,n,'PASS')
 print('Total',len(rows),'PASS')
