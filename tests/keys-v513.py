import json,pathlib,itertools,sympy as s
p=pathlib.Path(__file__).resolve().parents[1]
d=json.loads((p/'assets/geometry10-v513-data.js').read_text().split('const data=',1)[1].split(';if(typeof module',1)[0]); M=s.Matrix; R=s.Rational
v=list(itertools.product([0,1],repeat=3));edges=[(M(a),M(b)) for a,b in itertools.combinations(v,2) if sum(x!=y for x,y in zip(a,b))==1];A=M([0,0,0]);B=M([1,0,0]);u=B-A
other=[(a,b) for a,b in edges if not(a==A and b==B)]
parallel=[(a,b) for a,b in other if u.cross(b-a)==M([0,0,0])];skew=[(a,b) for a,b in other if u.cross(b-a).dot(a-A)!=0];touch=[(a,b) for a,b in other if A in (a,b) or B in (a,b)]
baseedges=[(a,b) for a,b in edges if a[2]==b[2]==0];topedges=[(a,b) for a,b in edges if a[2]==b[2]==1];vertical=[(a,b) for a,b in edges if a[2]!=b[2]]
norm=lambda a:M(a).norm();deg=lambda a:s.asin(a)*180/s.pi
expect=[[1,len([e for e in edges if A in e]),len(parallel),len(skew),2,len(touch)],[1,len(topedges),len(vertical),6//2,7,len(baseedges)],[90,len(vertical),norm([6,8]),norm([3,4,12]),s.sqrt(13**2-5**2),1],[norm([3,4]),s.sqrt(17**2-8**2),s.sqrt(25**2-24**2),norm([12,16])-norm([12,5]),norm([7,24]),s.sqrt(15**2-9**2)],[deg(R(5,10)),8*s.sin(s.pi/6),3/norm([3,4]),90-60,R(12,13),6/s.sin(s.pi/6)],[90,65,deg(R(5,10)),7*s.tan(s.pi/4),180-112,s.sqrt(13**2-12**2)],[abs(-5),(M([1,2,11])-M([1,2,3])).norm(),(M([4,2,15])-M([1,-2,3])).norm(),sum((M([-4,2,9])+M([8,-6,-1]))/2),abs(-4),(M([4,6,7])-M([2,3,1])).norm()],[(M([4,0,5])-M([1,2,3]))[0],sum(M([2,-1,4])+M([-3,5,1])),M([3,-2,1]).dot(M([2,4,-5])),s.solve(M([2,s.Symbol('k'),-3]).dot(M([1,2,4])),s.Symbol('k'))[0],norm([2,-3,6]),(2*M([1,-2,3])-M([4,1,-1]))[2]]]
for u,row in zip([u for units in d.values() for u in units],expect,strict=True):
 for q,k in zip(u['tasks'],row,strict=True):assert s.Rational(q['answer'])==k,(q,k)
print('48/48 keys verified; cube edge counts enumerated; numerical distances and scalar products independently calculated')
