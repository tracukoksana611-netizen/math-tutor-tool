"""Independent exact calculations from visible TeX conditions."""
import json,re,sys,collections
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,m,t=sp.symbols('x m t',real=True)
trans=standard_transformations+(implicit_multiplication_application,convert_xor)
def group(s,i):
 assert s[i]=='{',(s,i)
 j=i+1;d=1
 while d:
  d+=(s[j]=='{')-(s[j]=='}');j+=1
 return s[i+1:j-1],j

def convert(s):
 s=s.replace(r'\left','').replace(r'\right','').replace(r'\cdot','*');o='';i=0
 while i<len(s):
  if s.startswith(r'\frac',i):
   a,j=group(s,i+5);b,i=group(s,j);o+='(('+convert(a)+')/('+convert(b)+'))'
  elif s[i]=='{':
   a,i=group(s,i);o+='('+convert(a)+')'
  else:o+=s[i];i+=1
 return o

def ex(s):return parse_expr(convert(s),local_dict={'x':x,'m':m,'t':t},transformations=trans)
def logs(s):
 z=[];i=0
 while (i:=s.find(r'\log_',i))>=0:
  a,j=group(s,i+5);assert s.startswith(r'\left(',j);j+=6;k=s.index(r'\right)',j);z.append((ex(a),ex(s[j:k]),i,k+7));i=k+7
 return z

def val(s):
 for base,arg,i,j in reversed(logs(s)):
  assert base>0 and base!=1 and arg>0
  e=next((k for k in range(-40,41) if base**k==arg),None);assert e is not None
  s=s[:i]+f'({e})'+s[j:]
 return ex(s)

def interval(s):return tuple(map(int,s.strip('[]').split(';')))
def solve_eq(s,var=x):
 l,r=s.split('=');sol=sp.solve(ex(l)-ex(r),var);assert len(sol)==1,(s,sol);return sol[0]
def logeq(s,var=x,sub=None):
 l,r=s.split('=');z=logs(l);base=z[0][0];assert base>0 and base!=1 and all(a==base for a,_,_,_ in z)
 rest=l
 for a,b,i,j in reversed(z):rest=rest[:i]+'0'+rest[j:]
 args=[arg.subs(sub or {}) for _,arg,_,_ in z];rhs=ex(r)-ex(rest)
 sols=sp.solve(sp.prod(args)-base**rhs,var);valid=[u for u in sols if u.is_real and all(arg.subs(var,u)>0 for arg in args)];assert len(valid)==1,(s,sols,valid)
 return valid[0]
def check(row):
 key=row['template'];lv=row['level'];q=row['q'];s=re.findall(r'\\\((.*?)\\\)',q);assert s,q
 if key=='exponential11:0':
  fn=ex(s[0].split('=',1)[1]);
  if lv in 'AB':return fn.subs(x,int(re.search(r'f\((-?\d+)\)',s[1])[1]))
  if lv=='C':
   target=int(re.search(r'дорівнює (\d+)\?',q)[1]);return sp.solve(fn-target,x)[0]
  lo,hi=interval(s[1]);return max(fn.subs(x,i) for i in [lo,hi])
 if key=='logarithm11:0':
  if lv in 'AB':return val(s[0])
  if lv=='C':return logeq(s[0].split('=',1)[1]+'='+s[1].split('=',1)[1])
  lo,hi=interval(s[0]);base,arg,*_=logs(s[1])[0];return sum(int(bool(arg.subs(x,i)>0)) for i in range(lo,hi+1))
 if key=='expeq11:0':
  if lv!='D':return solve_eq(s[0])
  expr=ex(s[0].split('=')[0]);powers=[p for p in expr.atoms(sp.Pow) if p.exp.has(x)];bases={p.base for p in powers};assert len(bases)==1
  base=bases.pop();assert base>1
  poly=sp.expand(expr.xreplace({p:base**p.exp.subs(x,0)*t**sp.diff(p.exp,x) for p in powers}));a,b,c=sp.Poly(poly,t).all_coeffs();assert a>0 and b<0 and c==m and s[1]=='m>0';[v]=sp.solve(sp.discriminant(poly,t),m);assert v>0 and -b/(2*a)>0;return v
 if key=='logeq11:0':
  if lv=='C':return logeq(s[1],m,{x:ex(s[0].split('=')[1])})
  return logeq(s[0])
 if key in ['expeq11:1','logeq11:1']:
  l,op,r=re.split(r'(\\le(?![A-Za-z])|\\ge(?![A-Za-z])|<|>)',s[-1]);target=ex(r)
  if key=='logeq11:1':
   base,arg,*_=logs(l)[0];threshold=base**target;[bound]=sp.solve(arg-threshold,x);assert arg.subs(x,bound)>0
   if lv in 'AB':return bound
   lo,hi=interval(s[0]);count=0
   for i in range(lo,hi+1):
    v=arg.subs(x,i)
    if v<=0:continue
    sign=(v>threshold) if base>1 else (v<threshold)
    count+=int(bool({'<':not sign and v!=threshold,'>':sign,'\\le':not sign,'\\ge':sign or v==threshold}[op]))
   return count
  expr=ex(l)
  if lv in 'AB':return sp.solve(expr-target,x)[0]
  lo,hi=interval(s[0]);cmp={'<':lambda a,b:a<b,'>':lambda a,b:a>b,r'\le':lambda a,b:a<=b,r'\ge':lambda a,b:a>=b}[op]
  return sum(int(bool(cmp(expr.subs(x,i),target))) for i in range(lo,hi+1))
 raise ValueError(key)
rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
for row in rows:
 try:
  ans=check(row);assert sp.simplify(ans-sp.Rational(row['a']))==0,(ans,row['a']);counts[row['template']]+=1
 except Exception as e:errors.append((row['template'],row['level'],row['q'],str(e)))
print('checked',sum(counts.values()),'of',len(rows),'templates',len(counts),'errors',len(errors));print(*sorted(counts.items()),sep='\n');print(*errors[:15],sep='\n');assert not errors
