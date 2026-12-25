import json, pathlib, sympy as s, itertools, math
P=pathlib.Path(__file__).resolve().parents[1]; raw=(P/'assets/advanced11-v514-data.js').read_text();data=json.loads(raw.split('const data=',1)[1].split(';if(typeof module',1)[0]);x,t=s.symbols('x t',real=True);R=s.Rational; oo=s.oo; I=s.Interval; U=s.Union;F=s.FiniteSet
# Independently solve the mathematical forms (monotone substitutions for transcendental inequalities).
assert s.calculus.util.function_range(3-2**x,x,s.S.Reals)==I.open(-oo,3)
assert s.solve_univariate_inequality((x-1)*(x-4)>0,x,relational=False)==U(I.open(-oo,1),I.open(4,oo))
assert s.solve_univariate_inequality(5-2*x>0,x,relational=False)==I.open(-oo,R(5,2))
exp1=s.solve(t*t-5*t+4,t);exp2=s.solve(t*t+2*t-3,t);exp3=s.solve(t*t-9*t+8,t)
assert [s.log(a,2) for a in exp1 if a>0]==[0,2];assert [s.log(a,3) for a in exp2 if a>0]==[0];assert [s.log(a,2) for a in exp3 if a>0]==[0,3]
assert s.solve_univariate_inequality(2*x-1<=5,x,relational=False)==I(-oo,3)
assert s.solve_univariate_inequality(t*t-5*t+4<0,t,relational=False)==I.open(1,4)
assert s.solve_univariate_inequality(t*t-4*t+3>=0,t,relational=False).intersect(I.open(0,oo))==U(I.Lopen(0,1),I(3,oo))
assert [a for a in s.solve((x-1)*(x-3)-8,x) if a>3]==[5]
assert [a for a in s.solve(x-2-(2*x-7),x) if a>R(7,2)]==[5]
assert [a for a in s.solve(x*x-5*x+4,x) if a*a-5*a+6>0]==[1,4]
assert s.solve_univariate_inequality(x-1<=4,x,relational=False).intersect(I.open(1,oo))==I.Lopen(1,5)
assert s.solve_univariate_inequality(x*x-4<=3,x,relational=False).intersect(s.solve_univariate_inequality(x*x-4>0,x,relational=False))==U(I.Ropen(-s.sqrt(7),-2),I.Lopen(2,s.sqrt(7)))
assert s.solve_univariate_inequality(2*x+1>x+4,x,relational=False).intersect(I.open(-R(1,2),oo))==I.open(3,oo)
assert s.diff(3*s.log(x)-x**4,x)==3/x-4*x**3
f=s.integrate(6*x*x-4*x+1,x);g=s.integrate(4*x**3+2*x,x)
expected={'exponential11':[['(−∞;3)',800*R(3,4)**3,5*2**0-3]],'logarithm11':[['(−∞;1) ∪ (4;+∞)',s.simplify(s.log(R(12*6,9),2)),'(−∞;5/2)']],'expeq11':[['{0;2}','{0}','{0;3}'],['(−∞;3]','(0;2)','(−∞;0] ∪ [1;+∞)']],'logeq11':[['{5}','{5}','{1;4}'],['(1;5]','[−√7;−2) ∪ (2;√7]','(3;+∞)']],'antiderivative11':[[f.subs(x,2)+5-f.subs(x,1),'3 ln x−x⁴+C',g.subs(x,2)-3-g.subs(x,0)]],'integral11':[[s.integrate(2*x-4,(x,1,3)),s.integrate(3*x*x-2*x+1,(x,0,2)),s.integrate(x*x+1,(x,2,0))],[s.integrate(2*x-x*x,(x,0,2)),s.integrate(1-x,(x,0,1))+s.integrate(x-1,(x,1,3)),s.integrate(4-x*x,(x,-2,2))]],'probability11':[[sum(a!=0 and c%2==0 for a,b,c in itertools.permutations(range(5),3)),math.comb(9,3)-math.comb(4,3),sum(abs(p.index(0)-p.index(1))==1 for p in itertools.permutations(range(5)))],[R(math.comb(4,2),math.comb(7,2)),R(sum(6 in p for p in itertools.product(range(1,7),repeat=2)),36),R(5*3,math.comb(8,2))],[R(2*3+5*4+8*3,10),sum((n-R(16,4))**2 for n in [1,3,5,7])/4,R(8*6+15,9)]]}
n=0
for mod,us in data.items():
 for i,u in enumerate(us):
  for j,q in enumerate(u['tasks']):
   v=expected[mod][i][j]
   assert (q['answer']==v if isinstance(v,str) else R(q['answer'])==v),(mod,i,j,q['answer'],v)
   n+=1
assert n==36
print('36/36 keys: exact symbolic computations, interval conditions, combinatorial enumeration and integration')
