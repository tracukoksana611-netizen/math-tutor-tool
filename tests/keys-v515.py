import json,pathlib,sympy as s
p=pathlib.Path(__file__).resolve().parents[1]
d=json.loads((p/'assets/geometry11-v515-data.js').read_text().split('const data=',1)[1].split(';if(typeof module',1)[0]); R=s.Rational; z=s.symbols('z'); norm=lambda a,b:s.sqrt(a*a+b*b)
# Volumes computed from cross-sectional area integration; areas from nets.
prism=lambda a,h:s.integrate(a,(z,0,h))
pyr=lambda a,h:s.integrate(a*(z/h)**2,(z,0,h))
frustum=lambda a,b,h:s.integrate((a+(b-a)*z/h)**2,(z,0,h))
ball=lambda r:s.integrate(r*r-z*z,(z,-r,r))
box=lambda a,b,c:2*(a*b+b*c+a*c)
expect=[ [6+2,3*7,2-12+18,2*(24//3),2*9,8+12-2], [prism(18,7),box(2,3,8),(6+8+norm(6,8))*5,s.sqrt(R(216,6))**3,R(180,15),box(5,5,9)], [pyr(30,9),4*10*R(13,2),norm(8,15),100+20*norm(5,12),3*R(84,21),64+16*norm(4,3)], [frustum(2,4,3),(12+28)*R(5,2),norm(3,4),100+16+28*norm(3,4),frustum(3,5,6),frustum(8,2,6)], [prism(4**2,5),2*3*7,2*(5**2+5*4),s.sqrt(R(144,9)),2*(6**2+6*2),R(56,8)], [norm(5,12),pyr(6**2,9),8**2+8*17,norm(5,3*R(100,25)),s.sqrt(25**2-7**2),9*norm(9,12)], [norm(3,4),frustum(4,2,3),8**2+2**2+(8+2)*10,s.sqrt(13**2-5**2),frustum(5,1,6),(9+3)*norm(6,8)], [4*5**2,ball(6),s.sqrt(R(196,4)),ball(3)/ball(1),6**2,s.real_root(R(972)*3/4,3)], [2*4*9,7**2,2*s.sqrt(13**2-5**2)*5,norm(6,8)*9,7**2,2*s.sqrt(10**2-6**2)*3], [R(1,2)*2*5*12,s.sqrt(10**2-6**2),(R(9)*4/12)**2,s.sqrt(13**2-25),R(8)*6/16,15**2-9**2] ]
count=0
for u,row in zip([u for units in d.values() for u in units],expect,strict=True):
 for q,k in zip(u['tasks'],row,strict=True):
  assert s.simplify(s.Rational(q['answer'])-k)==0,(q,k);count+=1
assert count==60
print(f'{count}/60 keys verified: exact cross-sectional integration, surface nets, Pythagoras and Euler counts')
