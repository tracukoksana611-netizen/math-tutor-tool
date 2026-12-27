import re, json, sys, collections
from fractions import Fraction
import sympy as S
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor
x,t=S.symbols('x t'); transformations=standard_transformations+(implicit_multiplication_application,convert_xor)
def expr(s):return parse_expr(s,local_dict={'x':x,'t':t},transformations=transformations)
def calc(row):
 k,lv,q=row['template'],row['level'],row['q'];m=re.findall(r'\\\((.*?)\\\)',q)
 if k=='derivative10:0':
  p=int(re.search(r"f'\((\d+)\)",m[0])[1]);return S.diff(expr(m[1].split('=',1)[1]),x).subs(x,p)
 if k=='derivative10:1':
  if lv=='C':
   p=int(re.search(r't=(\d+) с',q)[1]);return S.diff(expr(m[0].split('=',1)[1]),t).subs(t,p)
  f=expr(m[0].split('=',1)[1]);df=S.diff(f,x)
  if lv in 'AB':
   p=int(re.search(r'абсцисою (\d+)',q)[1]);return df.subs(x,p) if lv=='A' else f.subs(x,p)-p*df.subs(x,p)
  slope=S.diff(expr(m[1].split('=',1)[1]),x);return S.solve(df-slope,x)[0]
 if k=='ua-curriculum:monotonic':
  f=expr(m[0].split('=',1)[1]);crit=sorted(S.solve(S.diff(f,x),x));return crit[0] if lv in 'AB' else crit[-1]-crit[0] if lv=='C' else f.subs(x,crit[0])-f.subs(x,crit[-1])
 if lv in 'AB':
  f=expr(m[0].split('=',1)[1]);crit=S.solve(S.diff(f,x),x)
  if lv=='A':return crit[0] if k=='plcalc3:1' else f.subs(x,crit[0])
  b=int(re.search(r'\[0;(\d+)\]',q)[1]);return max(f.subs(x,p) for p in [0,b]+[p for p in crit if 0<=p<=b])
 if lv=='C':
  P=int(re.search(r'(\d+) (?:см|cm)',q)[1]);f=x*(S.Rational(P,2)-x)
 else:
  L=int(re.search(r'(\d+) м |(\d+) m ',q).group(1) or re.search(r'(\d+) м |(\d+) m ',q).group(2));f=x*(L-2*x)
 return f.subs(x,S.solve(S.diff(f,x),x)[0])
rows=json.load(open(sys.argv[1]));counts=collections.Counter()
for row in rows:
 v=calc(row);assert v==S.Rational(row['a']),(row['q'],v,row['a']);counts[row['template']]+=1
for k,v in sorted(counts.items()):print(k,v,'PASS')
print('TOTAL',len(rows),'PASS')
