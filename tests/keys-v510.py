"""Independent relationships for V510. Rational arithmetic, enumeration and substitution."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,dist,sin,cos,tan,radians
import json
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'assets/grade10-v510-data.js').read_text().split('const data=',1)[1].split(';if(typeof module',1)[0])
count=0
for j,(a,b,k,n,e,p) in enumerate(zip([3,4,5,6,7,8],[7,9,12,15,19,23],[2,3,4,5,6,7],[2,3,4,3,4,5],[2,4,2,4,4,2],[3,5,2,3,5,7])):
 X=range(-100,101); c=b+1; f=lambda x:k*x*x-b*x+c
 evenroots=[x for x in X if x**e==a**e]
 vals={'functions10':[f(-a),sum(x+a>=0 and x!=k for x in range(-a,b+1)),min(k*(x-a)**2-b for x in X),-b,min(X,key=lambda x:k*(x+a)**2+b),max(-k*(x-a)**2+b for x in range(a+3))],
 'power10':[__import__('functools').reduce(lambda v,_:v*(-a),range(n),1),len(evenroots),next(x for x in X if x**3==-a**3),F(1,(-a)*(-a)),sum([-k,b]),sum(evenroots)],
 'roots10':[next(x for x in X if x**3==-a**3),isqrt((-a)**2),next(x for x in X if x**3==a**3)*next(x for x in X if x**3==b**3),next(x for x in X if x>0 and x*x*p==a*a*p),sum(x+a>0 for x in range(-a,b+1)),next(x for x in range(-100,200) if x+b>=0 and x+b==a*a)],
 'rationalpower10':[isqrt((a*a)**3),F(1,isqrt(a*a)),isqrt(a*a)*isqrt((a*a)**3),next(x for x in X if x**3==a**3),sum(x-k>0 for x in range(-a,b+1)),next(x for x in range(100) if x**3==(a**3)**2)]}
 for name,vs in vals.items():
  for i,v in enumerate(vs):
   d=data[name][str(i)];q=(d['tasks']+d['homework'])[j];assert F(q['answer'])==v,(name,i,j,q['answer'],v);count+=1
labvals={'trigcircle10':[round(cos(radians(180))),F(round(sin(radians(210))*2),2),round(tan(radians(315))),sum(abs(sin(radians(x))-.5)<1e-10 for x in range(720)),F(round(cos(radians(300))*2),2),sum(abs(cos(radians(x)))<1e-10 for x in range(360))],
 'stereometry10':[3*4,5**2+5**2+5**2,isqrt(3**2+4**2+12**2),9*24,6*4**2,2*3*7],
 'distances':[abs(-7),int(dist((0,0,0),(2,3,6))),sum((x-y)**2 for x,y in zip((-1,2,4),(3,-2,5))),next(z for z in range(4,30) if dist((1,2,3),(4,6,z))==13),abs(-3),int(dist((2,-1,0),(2,2,4)))],
 'sphere':[isqrt(49),-4,int(dist((1,2,3),(4,6,3))),isqrt(25-3**2),2*isqrt(36),-7],
 'plane':[5,next(z for z in X if 3*2+1+z==12),F(15,isqrt(3**2+4**2)),abs(9+4),next(x for x in X if 2*x==8),abs(-2-5)]}
for name,vs in labvals.items():
 for q,v in zip(data[name]['0']['tasks']+data[name]['0']['homework'],vs):
  assert F(q['answer'])==v,(name,q,v);count+=1
assert count==174
print(f'{count} numerical key relationships checked by enumeration, substitution, exact arithmetic and geometry/trigonometry.')
