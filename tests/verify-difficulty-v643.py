"""Independent exact check of V643 generated statements. Uses no solution/check fields."""
import json,sys,re,math,operator
from fractions import Fraction as Q
from collections import Counter
rows=json.load(open(sys.argv[1])); stats=Counter()
ops={'<':operator.lt,'>':operator.gt,'<=':operator.le,'>=':operator.ge,'!=':operator.ne}
def plain(s):
 return re.sub(r'\\frac\{(-?\d+)\}\{(-?\d+)\}',r'Q(\1,\2)',s).replace(r'\le','<=').replace(r'\ge','>=').replace(r'\ne','!=').replace('^','**').replace('−','-').replace(' ','')
def term(s):
 s=plain(s)
 s=re.sub(r'(?<=\d)(?=x|\()', '*', s)
 s=s.replace(')(',')*(')
 # Q denotes exact rational constant; expression grammar is restricted to generated arithmetic.
 assert re.fullmatch(r'[0-9xQ(),+*/.\-]+',s),s
 co=compile(s,'<condition>','eval')
 return lambda x:Q(eval(co,{'__builtins__':{},'Q':Q},{'x':x}))
def relations(s):
 out=[]
 for chunk in s.split(r',\quad '):
  p=re.split(r'(<=|>=|!=|<|>)',plain(chunk))
  for i in range(0,len(p)-2,2):
   f,g=term(p[i]),term(p[i+2]);out.append((f,g,p[i+1]))
 assert out
 return out
def good(rs,x):return all(ops[o](f(x),g(x)) for f,g,o in rs)
def bound(rs):
 B=1
 for f,g,o in rs:
  c=f(0)-g(0);a=(f(1)-g(1)+f(-1)-g(-1))/2-c;b=(f(1)-g(1)-f(-1)+g(-1))/2
  if a:B=max(B,math.ceil(1+max(abs(b/a),abs(c/a))))
  elif b:B=max(B,math.ceil(1+abs(c/b)))
 return B+1
def integers(rs,text):
 lim=re.search(r'відрізку \[(-?\d+); (-?\d+)\]',text)
 if lim:l,h=map(int,lim.groups())
 else:
  B=bound(rs);l,h=-B,B
  assert not good(rs,l) and not good(rs,h),'unbounded integer set'
 return [x for x in range(l,h+1) if good(rs,x)]
def interval_set(expr):
 allints=set()
 for part in expr.removeprefix(r'x\in').split(r'\cup'):
  l,r=part[0],part[-1];a,b=map(lambda s:term(s)(0),part[1:-1].split(';'))
  allints.update(x for x in range(math.floor(a),math.ceil(b)+1) if (x>=a if l=='[' else x>a) and (x<=b if r==']' else x<b))
 return sorted(allints)
def verify(v):
 key=v['template'];level=v['level'];q=v['q'];expr,text=q[2:].split(r'\). ',1);text=text.replace('−','-')
 if key in ['inequalities9:1','inequalities9:2','inequalities9:3']:
  rs=relations(expr); sides=[(f(0),g(0)) for f,g,_ in rs]
  assert all(ops[o](f(0),g(0)) for f,g,o in rs)
  if len(sides)==2:
   a,b=sides[0];c,d=sides[1];m=re.search(r'Помнож другу нерівність на (-?\d+)',text);m=Q(m[1]) if m else Q(1)
   return a+c*m if 'ліву частину' in text else b+d*m
  a,b=sides[0]
  actions=re.findall(r'(Додай|додай|Відніми|Помнож|помнож|Поділи|поділи)[^,.\d-]*(-?\d+)',text)
  assert actions,text
  for action,val in actions:
   z=Q(val); b={'додай':operator.add,'відніми':operator.sub,'помнож':operator.mul,'поділи':operator.truediv}[action.lower()](b,z)
  return b
 if key=='inequalities9:0' and level=='A':
  f,g,_=relations(expr)[0];return g(0)-f(0)
 if key=='inequalities9:4' or key=='linearineq9:5':
  xs=interval_set(expr);return xs[0]+xs[-1] if 'суму найменшого' in text else len(xs)
 rs=relations(expr)
 if 'єдиний дійсний розв’язок' in text:
  f,g,o=rs[0];c=f(0)-g(0);a=(f(1)-g(1)+f(-1)-g(-1))/2-c;b=(f(1)-g(1)-f(-1)+g(-1))/2
  assert a and b*b==4*a*c and (a>0 and o=='<=' or a<0 and o=='>=')
  return -b/(2*a)
 if key=='quadraticineq9:3':
  f,g,o=rs[0];c=f(0)-g(0);a=(f(1)-g(1)+f(-1)-g(-1))/2-c;b=(f(1)-g(1)-f(-1)+g(-1))/2
  assert a and b*b-4*a*c<0
 xs=integers(rs,text)
 return xs[0]+xs[-1] if 'суму найбільшого' in text else len(xs)
for v in rows:
 try: z=verify(v);assert z==Q(v['a']),(z,v['a']);stats[v['template']]+=1
 except Exception as e:raise AssertionError((v['template'],v['level'],v['q'],str(e))) from e
for k,v in sorted(stats.items()):print(k,v,'PASS')
print('TOTAL',sum(stats.values()),'PASS')
