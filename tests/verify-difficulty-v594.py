"""Independent exact calculations from condition text; enumeration for Bernoulli and counting."""
import json,re,sys,collections,itertools,math
from fractions import Fraction as F

def nums(s):return list(map(int,re.findall(r'\d+',s)))
def solve(r):
 q=r['q'];k=r['template'];l=r['level'];g=nums(q)
 if k in ['plstats3:0','techreviewdata:0']:
  if l=='A':return F(sum(g),len(g))
  if l=='B':a,b,c,d=sorted(g);return F(b+c,2)
  if l=='C':m,a,b,c=g;return 4*m-a-b-c
  a,b,c,d=g;ls=[a]*b+[c]*d;return F(sum(ls),len(ls))
 if k in ['plcount4:0','techcount4:0','techreviewdata:1']:
  if l=='A':a,b=g;return a+b
  if l=='B':a,b,c=g;return math.prod(g)
  if l=='C':a,b,c=g;return (a+b)*c
  a,b,c,d=g;return a*b+b*c+d
 if k in ['plcount4:1','techcount4:1']:
  b,*ds=g;digits=range(ds[0],ds[1]+1) if "od " in q else ds
  # Independently enumerate feasible first digits, and count remaining slots.
  return sum((len(digits)**(b-1) if l in 'AC' else math.perm(len(digits)-1,b-1)) for t in digits if t!=0)
 if k in ['plprob4:0','techreviewdata:2']:
  a,b,*c=g
  if l=='A':return F(a,a+b)
  if l=='B':return F(a+b,a+b+c[0])
  balls=[0]*a+[1]*b;outcomes=list(itertools.permutations(range(len(balls)),2));return F(sum((balls[i]==balls[j]==0 if l=='C' else balls[i]!=balls[j]) for i,j in outcomes),len(outcomes))
 if k=='plprob4:1':
  if l=='A':a,b=g;return 1-F(a,b)
  if l=='B':N,a,b=g;return F(a+b,N)
  N,a,b,c=g;v=F(a+b-c,N);return v if l=='C' else 1-v
 if k in ['plprobpr4:0','techprobpr4:0']:
  if l=='A':
   if len(g)==1:return math.factorial(g[0])
   b,a=g;return math.perm(a,b)
  if l=='B':b,a=g;return sum(1 for _ in itertools.combinations(range(a),b))
  a,b=g;sets=itertools.combinations(range(a),b)
  return sum(1 for t in sets if (0 in t if l=='C' else not (0 in t and 1 in t)))
 if k in ['plprobpr4:1','techprobpr4:1','techreviewdata:3']:
  if l=='A':a,b=g;return F(a,a+b)
  if l in 'BC':a,b,c,d=g;return F(a+c,a+b+c+d) if l=='B' else F(a,a+c)
  p,u,w=g;return F(p*u,p*u+(100-p)*w)
 if k=='techpractice4:1':
  if l=='A':a,b=g;return F(b,a+b)
  if l=='B':a,b,c,d=g;return F(b+d,a+b+c+d)
  a,b=g;balls=[0]*a+[1]*b;outcomes=list(itertools.permutations(range(len(balls)),2));return F(sum((balls[i]==balls[j]==1 if l=='C' else not balls[i]==balls[j]==1) for i,j in outcomes),len(outcomes))
 if k in ['plprobpr4:2','techprobpr4:2']:
  a,c,d,*b=g;p=F(c,d);target={'A':lambda x:x==0,'B':lambda x:x==b[0],'C':lambda x:x>=1,'D':lambda x:x<=1}[l];return sum((math.prod(p if x else 1-p for x in t) for t in itertools.product((0,1),repeat=a) if target(sum(t))),F(0))
 raise ValueError(k)
rows=json.load(open(sys.argv[1]));counts=collections.Counter()
for r in rows:
 v=solve(r);assert F(r['a'])==v,(r,v);counts[r['template']]+=1
print(dict(counts));print(f'{len(rows)}/{len(rows)} exact independent condition-based checks PASS')
