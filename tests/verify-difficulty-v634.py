"""Independent exact calculation from displayed questions (no solution or check fields)."""
from fractions import Fraction as F
from math import gcd,lcm,isqrt,ceil,prod
from itertools import count
import collections, json, re, sys

def prime(n):
 return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def factors(n):
 result=[]
 for d in count(2):
  if d*d>n:break
  while n%d==0:result.append(d);n//=d
 if n>1:result.append(n)
 return result

def solve(r):
 k,l=r['template'],r['level'];t=re.findall(r'\\\((.*?)\\\)',r['q']);nums=lambda s:list(map(int,re.findall(r'\d+',s))); ns=[int(x) for x in t if x.isdigit()];f=lambda x:F(*nums(x));
 if k=='divisibility:0':
  if l=='A':return prod(ns)
  if l=='B':a,z=ns;return next(i for i in count(z) if i%a==0)
  if l=='C':a=ns[0];lo,hi=nums(t[1]);return sum(x%a==0 for x in range(lo,hi+1))
  z=ns[0];return sum(2 if i*i!=z else 1 for i in range(1,isqrt(z)+1) if z%i==0)
 if k=='divisibility:1':
  if l=='A':return ns[0]%ns[1]
  if l=='B':z,d=ns;return next(i for i in range(d) if (z+i)%d==0)
  if l=='C':p=nums(t[0])[0];d=ns[0];return sum(int(str(p)+str(i))%d==0 for i in range(10))
  z,a,b=ns;return next(i for i in count(z) if i%a==i%b==0)
 if k=='divisibility:2':
  if l=='A':return next(i for i in count(ns[0]) if prime(i))
  lo,hi=nums(t[0]);p=[x for x in range(lo,hi+1) if prime(x)]
  return len(p) if l=='B' else hi-lo+1-len(p) if l=='C' else sum(p)
 if k=='divisibility:3':
  fs=factors(ns[0]);return min(fs) if l=='A' else max(fs) if l=='B' else len(fs) if l=='C' else prod(p for p,c in collections.Counter(fs).items() if c%2)
 if k=='divisibility:4':return gcd(*ns) if l in 'AC' else lcm(*ns)
 if k=='fractions6:0':
  if l=='A':return nums(t[0])[1]*ns[0]
  if l=='D':return lcm(f(t[0]).denominator,ns[0])
  return equation(t[0])
 if k=='fractions6:1':
  a,b=nums(t[0]);v=F(a,b);return v if l=='A' else v.numerator if l=='B' else gcd(a,b) if l=='C' else v.numerator+v.denominator
 if k=='fractions6:7':
  a=f(t[0]);return F(ns[0],1)/a if l in 'AB' else F(ns[0],1)/(1-a) if l=='C' else F(ns[0],1)/((1-a)*(1-f(t[1])))
 if k=='fractions6:8':
  if l=='A':return F(*nums(t[0]))
  if l=='B':a,b=nums(t[1]);return F(ns[0]*min(a,b),a+b)
  a,b,*ds=nums(t[0]);return F(ns[0]*max(a,b),abs(b-a)) if l=='C' else F(ns[0]*b,a+b+sum(ds))
 if k=='proportions:0':return equation(t[0])
 if k=='proportions:2':
  a,b,c,*d=ns
  if l=='A':return F(b*c,a)
  if l=='B':return F(c*b,a)
  if l=='C':return F(b*(c+d[0]),a)
  return (F(c*a,b))//1
 if k=='proportions:3':
  a,b,c=ns;v=F(a*b,c);return v if l in 'AB' else b-v if l=='C' else ceil(v)
 if k=='proportions:5':
  p=F(nums(t[0])[0],100)
  if l=='A':return F(ns[0])/p
  if l=='B':return F(ns[0])/(1-p)
  if l=='C':return F(ns[0])-F(ns[0])/(1+p)
  r=F(nums(t[1])[0],100);return F(ns[0])/((1-p)*(1-r))
 if k=='proportions:6':
  if l=='A':a,b=ns;return F(100*b,a)
  if l=='B':a,b=ns;return F(100*(a-b),a)
  if l=='C':a,b=ns;return F(100*(b-a),a)
  p,r=(F(nums(x)[0],100) for x in t[1:]);return 100*(1-p)*(1+r)
 raise ValueError(k)

def equation(s):
 # Cross multiply the two displayed fractions and solve exact linear equation.
 parts=re.findall(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',s);assert len(parts)==2,s
 def val(z,x):
  if z=='x':return x
  if z.startswith('x+'):return x+int(z[2:])
  return int(z)
 def diff(x):
  (a,b),(c,d)=parts;return val(a,x)*val(d,x)-val(c,x)*val(b,x)
 v=F(-diff(0),diff(1)-diff(0));assert all(val(b,v)!=0 for a,b in parts);return v
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));counts=collections.Counter()
 for r in rows:
  try:
   a=solve(r);assert a==F(r['a']),(a,r['a'])
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
  counts[r['template'],r['level']]+=1
 for (k,l),n in sorted(counts.items()):print(k,l,n,'PASS')
 print('Total',len(rows),'PASS')
