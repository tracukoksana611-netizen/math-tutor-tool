"""Independent checks of the generated numerical key relationships, using exact fractions."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json
root=Path(__file__).resolve().parents[1]
s=(root/'assets/grade8-v508-data.js').read_text();data=json.loads(s.split('const data=',1)[1].split(';if(typeof module',1)[0])
count=0
for j,(a,b,c,k,tri) in enumerate(zip([2,3,5,7,9,4,6],[3,5,7,11,13,9,8],[4,6,9,12,15,7,10],[2,3,4,5,6,3,4],[(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29),(9,40,41),(12,35,37)])):
 if not j: continue
 u,v,w=[k*t for t in tri]; assert u*u+v*v==w*w
 x=(-a if j%2 else a);y=b;A=k if j>=2 else 1;B=-A*(x+y);C=A*x*y
 # Recover roots from the coefficients, instead of trusting the selected roots.
 D=B*B-4*A*C;assert isqrt(D)**2==D
 R=sorted([F(-B-isqrt(D),2*A),F(-B+isqrt(D),2*A)]);assert all(A*t*t+B*t+C==0 for t in R)
 value=a*a if j%2==0 else 2*a*a
 E={
 'rational8':[F(a*b,a),F(a*b*(c+1),a*(c+1)),F(a*b*c,b),F((a*2+b),1),F(a*b,1)/a,F(a*b,a)+c],
 'roots8':[isqrt(c*c)-isqrt(a*a),int(isqrt(value)**2==value),isqrt(a*a*b*b)+abs(-c),isqrt(a*a*3//3),a*a*b,a],
 'quadratic8':[B,isqrt(c*c),D,R[1],[2,1,0][j%3],(isqrt(b*b+4*a*(a+b))-b)//2],
 'vieta8':[sum(R),R[0]*R[1],R[0],sum(R),R[0]*R[1],sum(t*t for t in R)],
 'quadrilaterals8':[360-sum([60+a,80+b,90+c]),(2*(a+b)-2*a)//2,F(a*b,b),F(2*a*b,2*a),(4*b//4)**2,F((a+b)*c,F(a+b,2)),2*(b+a)-a,F(2*a+2*b,2)],
 'similarity8':[F(a*k,a),180-(40+a)-(50+b),F(a*k*b,a),F(4*a*k*5*a,4*a),F(12*a*k,k),F(a*k*k,k*k),F(a*b*k,a*k)],
 'pythagoras8':[u*u+v*v,isqrt(u*u+v*v),isqrt(w*w-u*u),int((w+j%2)**2==u*u+v*v),isqrt(w*w-u*u),isqrt(w*w-u*u)],
 'trig8':[F(u,w),F(v,w),F(u,v) if not j%2 else F(v,u),2*a*F(1,2)+b,1-F(u,w)**2,w*F(u,w),a*k*F(b,k)],
 'areas8':[F(a*b,a),b*c,F(2*a*b,2*a),F(2*a*b,2),F((a+b)*2*c,2),(b+c)**2-a*a,a*b*c]}
 for n,vals in E.items():
  for i,val in enumerate(vals):
   d=data[n][str(i)];q=(d['tasks']+d['homework'])[j-1];assert F(q['answer'])==val,(n,i,j,q['answer'],val);count+=1
assert count==354
print(f'{count} numerical key relationships verified using exact arithmetic')
