"""Independent numerical audit from the rendered question, not the generator's check field."""
import json,re,sys,collections
from sympy import symbols, sympify, Poly, solve, together, fraction, simplify
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,p,m=symbols('x p m'); trans=standard_transformations+(implicit_multiplication_application,convert_xor)
def expr(s):
 s=s.strip().replace('−','-').replace('\\cdot','*')
 # Generated subset: fractions with no nested braces and simple polynomials.
 s=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',s)
 assert re.fullmatch(r'[0-9xpm+*/^()\- ]+',s),s
 return parse_expr(s,local_dict={'x':x,'p':p,'m':m},transformations=trans)
def equation(s):
 l,r=s.split('=');return expr(l)-expr(r)
def rel(s):
 l,o,r=re.split(r'(\\le\s*|\\ge\s*|<|>)',s,maxsplit=1);return expr(l)-expr(r),o.strip()
def holds(v,o):return {'<':v<0,'>':v>0,'\\le':v<=0,'\\ge':v>=0}[o]
def roots(f):return sorted(solve(f,x))
def interval(s):return tuple(map(int,re.fullmatch(r'\[(-?\d+);(-?\d+)\]',s).groups()))
rows=json.load(open(sys.argv[1]));tot=collections.Counter();errors=[]
for t in rows:
 key=t['template'];lv=t['level'];q=t['q'];fs=re.findall(r'\\\((.*?)\\\)',q);a=sympify(t['a']);v=None
 try:
  if key=='rational8:0':
   den=re.findall(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',next(f for f in fs if f.startswith('\\frac')))[0][1];rs=roots(expr(den))
   if lv=='A':assert len(rs)==1;v=rs[0]
   elif lv=='B':assert len(rs)==2;v=max(rs)
   elif lv=='C':lo,hi=interval(fs[-1]);v=hi-lo+1-sum(bool(lo<=r<=hi) for r in rs)
   else:v=next(r for r in rs if r!=int(fs[0]))
  elif key=='rational8:1':
   point=int(fs[1].split('=')[1]);den=re.findall(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',fs[0])[0][1];assert expr(den).subs(x,point)!=0;v=expr(fs[0]).subs(x,point)
  elif key=='rational8:5':
   f=equation(fs[0]);rs=roots(f);denoms=[expr(d) for _,d in re.findall(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',fs[0])];rs=[r for r in rs if all(d.subs(x,r)!=0 for d in denoms)];assert len(rs)==1;v=rs[0]
  elif key=='quadratic8:1':
   rs=roots(equation(fs[0]));v=next(r for r in rs if (r>0 if lv=='A' else r==0 if lv=='D' else r!=0))
  elif key=='quadratic8:2':
   f=equation(fs[0]);coeff=Poly(f,x).all_coeffs();A,B,C=coeff;D=B**2-4*A*C;v=solve(D,m)[0] if lv=='C' else D
  elif key=='quadratic8:5':
   ns=list(map(int,re.findall(r'\d+',q.replace('²',''))));
   if lv=='B':rs=roots(x*(x+1)-ns[0]);v=max(rs)+1
   elif lv=='C':rs=roots(x*(ns[0]/2-x)-ns[1]);v=max(rs)
   else:rs=roots(x*(x+ns[0])-ns[1]);v=max(rs)
  elif key=='vieta8:0':
   rs=roots(equation(fs[0]));assert len(rs)==2;v=rs[0]*rs[1] if lv=='B' else sum(r*r for r in rs) if lv=='C' else sum(rs)
  elif key=='vieta8:4':
   f=equation(fs[0]);v=solve(f.subs(x,int(fs[1])),p)[0];assert len(roots(f.subs(p,v)))==2
  elif key.startswith('linearineq'):
   f,o=rel(fs[-1]);poly=Poly(f,x);assert poly.degree()==1;z=roots(f)[0];assert z.is_integer;direction=holds(f.subs(x,z+1),o);assert direction!=holds(f.subs(x,z-1),o)
   if lv=='D':lo,hi=interval(fs[0]);v=sum(bool(holds(f.subs(x,i),o)) for i in range(lo,hi+1));assert direction
   else:v=z
   expected=('x>'+str(z) if direction else ('x\\le '+str(z) if o=='\\le' else 'x<'+str(z)))
   assert expected in t['solution'],(expected,t['solution'])
  elif key.startswith('quadraticineq'):
   f,o=rel(fs[-1]);rs=roots(f);assert len(rs)==2 and all(r.is_integer for r in rs);lo,hi=interval(fs[0]) if lv=='D' else (int(rs[0])-1,int(rs[-1])+1)
   if lv!='D':assert not holds(f.subs(x,lo),o) and not holds(f.subs(x,hi),o)
   v=sum(bool(holds(f.subs(x,i),o)) for i in range(lo,hi+1))
  else:raise AssertionError(key)
  assert simplify(v-a)==0,(v,a)
  tot[key]+=1
 except Exception as e:errors.append((key,lv,q,t['a'],str(e)))
print(json.dumps({'checked':sum(tot.values()),'per_template':dict(tot),'errors':errors[:15],'error_count':len(errors)},ensure_ascii=False,indent=2));assert not errors
