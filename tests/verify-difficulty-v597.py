"""Recalculate scalar answers from printed conditions, not generator answer fields."""
import collections,json,re,sys,math
from fractions import Fraction as F

def solve(r):
 k=r['template'].split('-')[-1].split(':')[0];l=r['level'];q=r['q'];t=re.findall(r'\\\((.*?)\\\)',q);g=lambda s:list(map(int,re.findall(r'\d+',s)))
 if k=='expreq':
  if l=='A':a,b,c,a2,d=g(t[0]);assert a==a2;return F(d-c,b)
  if l=='B':hi=g(t[0])[1];_,a,d,_,a2,h=g(t[1]);assert a==a2;return sum(F(1,a)**(x+d)>F(1,a)**h for x in range(hi+1))
  a,_,b,a2,c,_=g(t[0]);assert a==a2
  if l=='C':
   roots=[x for x in range(-10,11) if (F(a)**x)**2-b*F(a)**x+c==0];assert len(roots)==2;return sum(roots)
  # At the discriminant boundary, independently check the last integer with two positive roots.
  def ok(m):return b*b-4*(m+c)>0 and m+c>0 and b>0
  candidate=(b*b-1)//4-c;assert ok(candidate) and not ok(candidate+1);return candidate
 if k=='logeq':
  if l=='A':a,b,d=g(t[0]);return b+a**d
  if l=='B':a,b,a2,c,a3,p=g(t[0]);assert a==a2==a3;D=(b-c)**2+4*p;root=math.isqrt(D);assert root*root==D;rs=[F(b+c+i*root,2) for i in [-1,1]];valid=[x for x in rs if x>b and x>c];assert len(valid)==1;return valid[0]
  if l=='C':b,p,d=g(t[0]);valid=[x for x in range(b+2,b+21) if (x-b)**d==p];assert len(valid)==1;return valid[0]
  x=g(t[0])[0];a,b,a2,a3,p=g(t[1]);assert a==a2==a3 and x>b;return x+F(p,x-b)
 if k=='logineq':
  if l=='A':a,b,d=g(t[0]);return sum(0<x-b<a**d for x in range(b,b+a**d+1))
  if l=='B':_,a,b,d=g(t[0]) if len(g(t[0]))==4 else [1,*g(t[0])];return sum(0<x-b<=a**d for x in range(b,b+a**d+1))
  if l=='C':a,b,c,a2,p=g(t[0]);assert a==a2;return sum(0<(x-b)*(x-c)<=p for x in range(b-p,c+p+1))
  a,b,a2,c,a3,p=g(t[0]);assert a==a2==a3;return sum((x-b)*(c-x)>=p for x in range(b+1,c))
 if k=='trigeqpr':
  if l=='D':N=g(t[1])[1];a=g(t[2])[0];return sum((a*j)%12 in (1,2,3,4,5) for j in range(6*N+1))
  N=g(t[1])[1];a=g(t[0])[0 if l=='A' else 1]
  if l=='C':a=g(t[0])[2]
  # Enumerate angles of the argument on the 30-degree grid: exact residue classes.
  residues={'A':{0,6},'B':{2,10},'C':{0,1,5,6}}[l];return sum(j%12 in residues for j in range(6*a*N+1))
 if k=='trigparam':
  if l=='A':a,b=g(t[1]);return F(a,2)+b
  a,b=(g(t[0])[::2] if l=="D" else g(t[0]));lo=-a-b-2;hi=a+b+2
  if l=='B':return sum(-1<=F(m-b,a)<=1 for m in range(lo,hi+1))
  if l=='C':return sum(-1<F(m+b,a)<1 for m in range(lo,hi+1))
  return sum(0<F(m-b,a)<1 for m in range(lo,hi+1))
 raise ValueError(k)
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));counts=collections.Counter()
 for r in rows:
  v=solve(r);assert v==F(r['a']),(r['q'],v,r['a']);counts[r['template']]+=1
 print(dict(counts));print(f'{len(rows)}/{len(rows)} exact independent condition-based checks PASS')
