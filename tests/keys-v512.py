import json, pathlib, sympy as s
from fractions import Fraction
p=pathlib.Path(__file__).resolve().parents[1]
d=json.loads((p/'assets/grade10-v512-data.js').read_text().split('const data=',1)[1].split(';if(typeof module',1)[0]);x=s.symbols('x',real=True);pi=s.pi;R=s.Rational
I=s.Interval.Ropen(0,2*pi)
def n(f,interval=I):return len(s.solveset(f,x,domain=interval))
expect=[ [60,R(135,180),-150,1110%360,315,R(210,180)], [s.sin(pi/6),s.cos(2*pi/3),-s.sqrt(1-R(3,5)**2),s.sqrt(1-R(5,13)**2)/R(5,13),s.tan(5*pi/4),s.sqrt(1-R(8,17)**2)], [abs(-4),R(2,4),2-3,n(s.sin(2*x),s.Interval(0,2*pi)),-3+2,R(1,3)], [30,n(s.cos(x)+R(1,2)),n(s.sin(x)-1,s.Interval(0,4*pi)),sum(s.solveset(s.cos(x),x,domain=I))*180/pi, n(s.sin(x)-2,s.S.Reals),n(s.cos(x)-1,s.Interval(0,4*pi))], [n(s.sin(x)**2),n(s.cos(x)**2-1),n(2*s.sin(x)**2-s.sin(x)),n(2*s.cos(x)**2-3*s.cos(x)+1),n(s.sin(x)**2-R(1,4)),n(s.cos(x)**2-3*s.cos(x)+2)], [s.diff(f,x).subs(x,a) for f,a in [(x**2,3),(4*x**3-2*x,1),(1/x,2),(x*x*(x-3),4),(5*x**4+7,-1),(s.sqrt(x),9)]], [s.diff(x*x,x).subs(x,-2),s.diff(3*x*x+2*x,x).subs(x,4),s.solve(s.diff(x*x-6*x+11,x),x)[0],max((-x*x+4*x+1).subs(x,a) for a in [0,2,5]),(x*x).subs(x,3)-3*s.diff(x*x,x).subs(x,3),0] ]
for u,row in zip([u for units in d.values() for u in units],expect,strict=True):
 for q,k in zip(u['tasks'],row,strict=True):assert s.Rational(q['answer'])==k,(q,k)
print('42/42 mathematical keys verified by exact symbolic computations')
