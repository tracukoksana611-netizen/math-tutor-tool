import json, pathlib, math, statistics, itertools
from fractions import Fraction as F
import sympy as s
p=pathlib.Path(__file__).resolve().parents[1]/'assets/grade11-v511-data.js'
d=json.loads(p.read_text().split('const data=',1)[1].split(';if(typeof module',1)[0]);x=s.symbols('x',real=True)
# Independent exact calculations matching the authored question sequence.
I=lambda expr,a,b:F(str(s.integrate(expr,(x,a,b))))
E=lambda expr:s.solve(expr,x)
expect={
'exponential11':[[3**0,F(2)**-3,F(1,3)**-2,2000*F(11,10)**2,F(5)**-2,2**3]],
'logarithm11':[[s.log(27,3),s.log(s.Rational(1,16),2),s.log(25,5)+s.log(125,5),s.simplify(s.log(72,2)-2*s.log(3,2)),s.log(2,4),s.log(8,s.Rational(1,2))]],
'expeq11':[[s.solve(2**x-32,x)[0],s.solve(9**x-27,x)[0],s.solve(3**(2*x-1)-81,x)[0],sum(s.solve(2**(2*x)-5*2**x+4,x)),s.solve(5**(x+2)-125,x)[0],s.solve(4**x+3*2**x-4,x)[0]],[min(i for i in range(-20,21) if F(2)**i>=8),max(i for i in range(-20,21) if F(1,3)**i>F(1,27)),sum(F(4)**i<=16 for i in range(-3,6)),sum(1<F(2)**i<32 for i in range(-20,21)),min(i for i in range(-20,21) if F(3)**(i-1)>9),max(i for i in range(-20,21) if F(1,2)**(2*i)>=F(1,64))]],
'logeq11':[[2**4,3**2+2,[i for i in E(x*(x-2)-8) if i>2][0],len(E(x*x-8)),E(2*x+1-5)[0],E(x+1-3*x)[0]],[2**3,sum(0<i<8 for i in range(-20,21)),1+2**2,sum(0<i+2<=3**2 for i in range(-5,11)),min(i for i in range(-20,21) if i-3>1),sum(0<i<9 for i in range(-20,21))]],
'antiderivative11':[[F(8,2),3+I(6*x*x,0,2),I(4*x-3,1,3),I(3*x*x+2/x**2,1,2),I(10*x**4,0,1),3+I(2*x+4,-1,0)]],
'integral11':[[I(2,0,3),I(2*x,1,3),I(3*x*x,-1,2),I(3*x*x-4*x+1,0,2),I(x*x,0,1),I(x**3,-2,2)],[I(3,0,4),I(x*x,0,3),I(4-x*x,-2,2),I(x-x*x,0,1),I(2,-1,3),I(-x,-2,0)+I(x,0,2)]],
'probability11':[[4*3,math.comb(6,2),math.factorial(5),sum(a!=0 for a,b,c in itertools.permutations(range(5),3)),math.comb(7,3),math.perm(8,2)],[F(1,6),F(3,8),F(1,2)**2,F(math.comb(4,2),math.comb(7,2)),F(4,6),1-F(1,2)**2],[statistics.mean([4,6,8]),statistics.median([9,2,5,1,7]),max([12,5,7,18])-min([12,5,7,18]),5*12-sum([7,9,13,16]),statistics.median([2,4,8,10]),F(3*2+5*3,5)]]}
n=0
for mod,units in d.items():
 assert len(units)==len(expect[mod]);
 for i,u in enumerate(units):
  for j,q in enumerate(u['tasks']):
   a=F(q['answer']); e=s.simplify(s.expand_log(s.sympify(expect[mod][i][j]),force=True)); assert s.simplify(s.Rational(a.numerator,a.denominator)-e)==0,(mod,i,j,a,e);n+=1
print(f'{n}/{n} numerical keys matched independent calculations')
