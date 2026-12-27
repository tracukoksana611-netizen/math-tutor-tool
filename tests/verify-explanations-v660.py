"""Independent exact calculations from the displayed questions. Angles in rational multiples of pi."""
from fractions import Fraction as F
from math import isqrt, gcd
import json,sys,re,collections

def root(x):
 r=F(isqrt(x.numerator),isqrt(x.denominator)); assert r*r==x;return r

def roots_count(a,N,phases,closed=False):
 # enumerate angles by exact rational phase + full rotations, then divide by frequency
 return len({(F(2*j)+phase)/a for phase in phases for j in range(-1,a*N//2+2) if 0<=(F(2*j)+phase)/a and ((F(2*j)+phase)/a<=N if closed else (F(2*j)+phase)/a<N)})

def check(r):
 k,l,q,s=r['template'],r['level'],r['q'],r['solution']; nums=list(map(int,re.findall(r'-?\d+',q))); v=None
 if k=='trigcircle10:0':
  angles=list(map(int,re.findall(r'(-?\d+)°',q)));a=angles[0]
  if l=='A':v=a%360
  elif l=='B':v=a//360
  elif l=='C':v=sum(angles[:2])%360
  else:
   assert a%90;v=a%360//90+1
 elif k=='trigfunctions10:0':
  if l in 'AD':
   a,b=map(int,re.search(r'\((-?\d+)/(\d+)\)π',q).groups());v=F(a*180,b)
  else:v=F(sum(map(int,re.findall(r'(-?\d+)°',q))),180)
 elif k=='trigfunctions10:1':
  f=F(re.search(r'= (-?\d+/\d+)',q)[1]);other=root(1-f*f)
  v=other**2 if l=='A' else -other if l=='B' else -other/f if l=='C' else -other/f
  if l=='B': assert 'від’ємний' in s
  if l=='C': assert 'додатний' in s
  if l=='D': assert 'від’ємний' in s
 elif k=='trigfunctions10:2':
  a=abs(int(re.search(r'(?:sin|tg|cos|cos²)\((-?\d+)x',q)[1]));
  if l=='C':
   b=int(re.search(r'cos\((\d+)x',q)[1]);v=next(F(2*j,a) for j in range(1,a+1) if (F(j*b,a)).denominator==1);assert v==F(2,gcd(a,b))
  else:v=F(2 if l=='A' else 1,a)
 elif k.startswith('trigeq10:'):
  a=int(re.search(r'(?:sin|cos|tg|sin²|cos²)\((\d+)x',q)[1]);N=int(re.search(r'\[0;\s*(\d+)π',q)[1]);
  if k.endswith(':0'):phases={'A':[F(0),F(1)],'B':[F(1,3),F(5,3)],'C':[F(1,2)],'D':[F(0),F(1)]}[l]
  else:phases={'A':[F(0),F(1)],'B':[F(1,3),F(2,3),F(4,3),F(5,3)],'C':[F(0),F(1),F(1,2)],'D':[F(0),F(1)]}[l]
  v=roots_count(a,N,phases)
 elif '-trigreduce:' in k:
  f=[F(int(a),int(b)) for a,b in re.findall(r'\\frac\{(-?\d+)\}\{(\d+)\}',q)]
  if l=='A':v=-f[0] if r'\cos(\pi+\alpha)' in q else f[0]
  elif l=='B':
   sa,ca,sb,cb=f;assert sa*sa+ca*ca==sb*sb+cb*cb==1;v=sa*cb+(-1 if r'\alpha-\beta' in q else 1)*ca*sb
   assert r'\cdot' in s
  elif l=='C':v=(1-f[0]**2)-f[0]**2
  else:t=int(re.search(r'\\tan\\alpha=(\d+)',q)[1]);v=2*F(t,1+t*t)
 elif '-trigeqpr:' in k:
  a=int(re.search(r'(?:sin|cos|sin\^2)\((\d+)x',q)[1]);N=int(re.search(r'\[0;(\d+)\\pi\]',q)[1]);
  if l=='D':v=sum((a*j)%12 in (1,2,3,4,5) for j in range(6*N+1))
  else:phases={'A':[F(0),F(1)],'B':[F(1,3),F(5,3)],'C':[F(0),F(1),F(1,6),F(5,6)]}[l];v=roots_count(a,N,phases,True)
 elif '-trigparam:' in k:
  if l=='A':a,b=map(int,re.search(r'(\d+)\\sin x\+(\d+)=m',q).groups());v=F(a,2)+b
  else:
   a,b=map(int,re.search(r'(\d+)\\(?:cos|sin\^2) x=m[-+](\d+)',q).groups());
   def count(m):
    z=F(m+b if l=='C' else m-b,a)
    if l=='D':return 4 if 0<z<1 else 2 if z in (0,1) else 0
    return 2 if -1<z<1 else 1 if z in (-1,1) else 0
   v=sum((count(m)>0 if l=='B' else count(m)==(2 if l=='C' else 4)) for m in range(-a-b-1,a+b+2))
 else:raise ValueError(k)
 assert v==F(r['a']),(v,r['a']);return 1
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));c=collections.Counter()
 for r in rows:
  try:check(r)
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],r['a'],r['solution'],str(e))) from e
  c[r['template'],r['level']]+=1
 print(f'PASS {len(rows)} exact answers, {len(c)} template/level combinations; root counts by rational angle enumeration, not by generator check')
 for k,v in sorted(c.items()):print(*k,v)
