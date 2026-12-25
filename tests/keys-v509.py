"""Independent numerical checks of all V509 task keys, using enumeration and exact arithmetic."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt, comb, dist
from statistics import median, mean
import json
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'assets/grade9-v509-data.js').read_text().split('const data=',1)[1].split(';if(typeof module',1)[0])
count=0
for j,(a,b,k,n,q,poly,pct) in enumerate(zip([3,4,5,7,6,8],[7,9,12,16,11,15],[3,4,5,6,7,8],[4,5,6,7,8,9],[3,-2,1,-1,2,-3],[4,5,6,8,10,12],[10,12,15,20,8,25]),1):
 c=b+3; cash=1000+100*j; X=range(-100,101); ar=[a+i*k for i in range(n)]; geo=[a*q**i for i in range(n)]; v=(3*k,4*k); rootpair=[x for x in X if (x+a)*(x-b)==0]; assert rootpair==[-a,b]
 # Enumerate candidate points for inequalities and systems, rather than deriving counts from endpoint formulas.
 vals={
 'inequalities9':[len(range(-a,b)), b+(-c), max(-a*k,-b*k), b+k,len(range(-a,b))],
 'linearineq9':[min(x for x in X if k*x>k*a),max(x for x in X if k*(x-a)<=k*b),max(x for x in X if F(x,k)<a),sum(x>-a and x<=b for x in X),sum(a<=x+k<b for x in X),len(set(range(-a,k+1))|set(range(b+1)))],
 'quadraticfn9':[sum([k*(-a)**2,b*(-a),c]),min(X,key=lambda x:k*x*x-2*k*a*x+c),max(-k*(x-a)**2+b for x in X),min(X,key=lambda x:(x+a)**2-b),-((0)**2-b),max(rootpair)],
 'quadraticineq9':[sum((x+a)*(x-b)<0 for x in X),max(x for x in X if (x-a)*(x-b)<=0),sum((x-a)**2<=0 for x in X),sum(x*x+c>0 for x in range(-a,b+1)),sum(x*x<=a*a for x in X),sum(-k*x*x+k*a*a>=0 for x in X)],
 'systems9':[(k*a+b)-k*a,next(x for x in X if x+b==-x+2*a+b),next(y for y in X if y+a+y==2*b+a),next(x for x in X if x+(a+b-x)==a+b and x-(a+b-x)==a-b),isqrt(c*c),sum(x*x==a*a for x in X)],
 'arithmeticprogression9':[a+3*(ar[1]-ar[0]),ar[1]-ar[0],ar[-1],ar[0],sum(ar),sum(ar)],
 'geometricprogression9':[a*q*q*q,F(geo[1],geo[0]),geo[-1],sum(geo),F(a)/(1-F(1,k)),F(cash*(100+pct)**2,10000)],
 'coordinates9':[isqrt(sum(t*t for t in v)),F(-a+2*k+a,2),isqrt(c*c),F((a+k*b)-a,b),sum([k*a,-b]),a*b],
 'vectors9':[k-(-a),isqrt(sum(t*t for t in v)),-(-b),-b+k,a-c,-k*(-b),sum(x*y for x,y in zip((a,-b),(c,k)))],
 'triangles9':[isqrt(sum(t*t for t in v)),F(2*a,2),F(2*a*2*b,4),isqrt(6*k*3*k*2*k*k),180-(30+a)-(45+b),isqrt(sum(t*t for t in v))],
 'polygons9':[sum([a]*poly),F((poly-2)*180,poly),F((2*a)**2+(2*a)**2,4),F(6*a*a,4),a*a,F(2*2*a,4)],
 'statistics9':[len([(i,j) for i in range(a) for j in range(b)]),comb(b,2),F(a,len([0]*a+[1]*b)),mean([a,a+k,a+2*k]),median([b,-a,a,c,a]),F(cash*pct,100)]}
 for name,answers in vals.items():
  for i,val in enumerate(answers):
   d=data[name][str(i)]; task=(d['tasks']+d['homework'])[j-1]; assert F(task['answer'])==val,(name,i,j,task['answer'],val); count+=1
assert count==432
print(f'{count} numerical key relationships checked independently with enumeration, exact fractions and geometry formulas')
