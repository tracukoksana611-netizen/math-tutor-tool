"""Independent exact calculations from generated question text (not solution/check)."""
import collections,json,re,sys,statistics
from fractions import Fraction as F

def solve(r):
 key=r['template'];j='ABCD'.index(r['level']);q=r['q'];ns=[F(v) for v in re.findall(r'\d+(?:/\d+)?',q)]
 if key=='statistics9:0':
  if j==0:return sum(ns)
  if j==1:return ns[0]*ns[1]
  if j==2:return sum(ns[:2])*ns[2]
  a,b=ns;return a*(a-1)*b
 if key in ['statistics9:2','pl-curriculum:probability']:
  a,b=ns[:2];assert a>0 and b>0
  if j==0:return a/(a+b)
  if j==1:return 1-ns[2]/sum(ns)
  if j==2:return (a/(a+b))**2
  return 2*a*b/((a+b)*(a+b-1))
 if key=='statistics9:3':
  if j==0:return statistics.mean(ns)
  if j==1:return 3*ns[0]-sum(ns[1:])
  if j==2:a,c,b,d=ns;return (a*c+b*d)/(a+b)
  n,m,h=ns;return (n+1)*h-n*m
 if key=='statistics9:4':
  if j<2:return statistics.median(ns)
  if j==2:
   assert len(statistics.multimode(ns))==1;return statistics.mode(ns)
  a,b,w,m=ns;z=2*m-b;assert a<=b<=z<=w;return z
 if key=='pl-curriculum:data':
  if j==0:return max(ns)-min(ns)
  if j==1:return statistics.mean(ns)
  if j==2:return statistics.median(ns)
  return 4*ns[0]-sum(ns[1:])
 if key=='statistics9:5':
  if j==0:return ns[1]/sum(ns)
  if j==1:return ns[0]-sum(ns[1:])
  if j==2:return 100*abs(ns[0]-ns[1])/sum(ns)
  total,f,d=ns;assert 0<f<1 and total*f>=d;return total*f-d
 if key=='ua-curriculum:bars':
  if j==0:return ns[0]*ns[1]
  if j==1:return ns[0]*abs(ns[1]-ns[2])
  if j==2:return ns[0]*sum(ns[1:])
  return ns[3]/sum(ns[:3])*max(ns[:3])
 raise ValueError(key)
if __name__=='__main__':
 counts=collections.Counter();rows=json.load(open(sys.argv[1]))
 for r in rows:
  try:
   v=solve(r);assert v==F(r['a']),(v,r['a']);counts[r['template'],r['level']]+=1
  except Exception as e:print('FAIL',r['q'],r['a'],repr(e),flush=True);raise
 for k,v in sorted(counts.items()):print(*k,v,'PASS')
 print('TOTAL',sum(counts.values()),'PASS')
