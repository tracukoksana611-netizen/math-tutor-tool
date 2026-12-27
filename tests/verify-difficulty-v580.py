"""Independent audit from question strings only; does not use generator check metadata."""
import json,re,sys,collections
from fractions import Fraction
from sympy import symbols,solve,Poly,diff,simplify,sympify
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,y,m=symbols('x y m');trans=standard_transformations+(implicit_multiplication_application,convert_xor)
def expr(s):
 assert re.fullmatch(r'[0-9xym+*/^()\- ]+',s),s
 return parse_expr(s,local_dict={'x':x,'y':y,'m':m},transformations=trans)
def eq(s):
 l,r=s.split('=');return expr(l)-expr(r)
def sequence(fs,name):
 return {int(i):int(v) for f in fs if (mat:=re.fullmatch(name+r'_(?:\{(\d+)\}|(\d+))=(-?\d+)',f)) for i,v in [(mat[1] or mat[2],mat[3])]}
def intparam(fs,name):return next(int(f.split('=')[1]) for f in fs if f.startswith(name+'='))
def index(f,name):return int(re.fullmatch(name+r'_(?:\{(\d+)\}|(\d+))',f)[1] or re.fullmatch(name+r'_(?:\{(\d+)\}|(\d+))',f)[2])
def system_eqs(fs):return [eq(z.strip(',.')) for z in fs[0].removeprefix(r'\begin{cases}').removesuffix(r'\end{cases}').split(r'\\')]
rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
for t in rows:
 key=t['template'];section,u=key.split(':');lv=t['level'];q=t['q'];fs=re.findall(r'\\\((.*?)\\\)',q);v=None
 try:
  if section=='arithmeticprogression9':
   a=sequence(fs,'a');S=sequence(fs,'S');d=None
   if u=='5':
    p,dd,j=map(int,re.findall(r'\d+',q));v=1+(j-p)//dd if lv=='C' else p+(j-1)*dd if lv=='A' else sum(p+i*dd for i in range(j))
   elif u=='0' and lv=='B':v=(int(fs[0])+int(fs[2]))//2
   elif u=='0' and lv=='D':v=a[2]-a[1]
   else:
    if any(f.startswith('d=') for f in fs):d=intparam(fs,'d')
    elif len(a)==2:
     (i,A),(j,B)=sorted(a.items());d=Fraction(B-A,j-i)
    if S:
     j,s=next(iter(S.items()));v=Fraction(s,j)-Fraction(j-1,2)*d
    else:
     i,A=next(iter(a.items()));first=A-(i-1)*d
     if u=='3' or u=='0' and lv=='C':v=first
     elif u=='0':v=first+(index(fs[-1],'a')-1)*d
     elif lv=='C':
      j,k=map(int,re.findall(r'від (\d+)-го до (\d+)-го',q)[0]);v=sum(first+(i-1)*d for i in range(j,k+1))
     else:
      j=int(re.search(r'перших (\d+) членів',q)[1]) if lv=='D' else index(fs[-1],'S');v=sum(first+i*d for i in range(j))
  elif section=='geometricprogression9':
   b=sequence(fs,'b')
   if u=='5':
    P,p=map(int,re.findall(r'\d+',q)[:2]);v=Fraction(P*(100+p),100) if lv=='A' else Fraction(P*(100+p)*(100-p if lv=='C' else 100+p),10000)
    if lv=='D':
     # wording uses "два" (not a digit)
     pass
   elif u=='0' and lv=='B':v=sympify(int(fs[0])*int(fs[2]))**Fraction(1,2)
   elif u=='1':
    (i,A),(j,B)=sorted(b.items());v=Fraction(B,A) if j-i==1 else sympify(Fraction(B,A))**Fraction(1,j-i)
   else:
    r=intparam(fs,'q');i,B=next(iter(b.items()));first=Fraction(B,r**(i-1))
    if u=='0' and lv=='C':v=first
    else:v=first*r**(index(fs[-1],'b')-1)
  elif section=='systems9':
   if u=='0':
    a,b=fs[0].strip('()').split(';');sub={}
    if a!='x':sub[x]=int(a)
    if b!='y':sub[y]=int(b)
    v=solve(eq(fs[1]).subs(sub),m if lv=='C' else x if lv=='B' else y)[0]
   elif u=='4':
    F=eq(fs[0]);cx=solve(diff(F,x),x)[0];cy=solve(diff(F,y),y)[0];R=(-F.subs({x:cx,y:cy}))**Fraction(1,2)
    v=R if lv=='A' else cy if lv=='B' else cx+R if lv=='C' else cx
   elif u=='5':
    f,g=system_eqs(fs)
    if lv=='C':
     polynomial=f.subs(y,solve(g,y)[0]);v=solve(Poly(polynomial,x).discriminant(),m)[0]
    else:
     rs=solve([f,g],[x,y]);vals=[p[0] for p in rs];v=max(vals) if lv!='D' else min(vals)
   else:
    f,g=system_eqs(fs);sol=solve([f,g],[x,y]);X,Y=sol[x],sol[y]
    if u=='1':v=Y if lv=='D' else X+Y if lv=='C' else X
    elif u=='2':v=Y if lv=='D' else X*Y if lv=='C' else X
    else:v=Y if lv=='A' else X+Y if lv=='C' else X
  elif section=='quadraticfn9':
   F=expr(fs[0].split('=')[1]);
   if u=='0':
    z=int(re.search(r'f\((-?\d+)\)',fs[1])[1]);v=solve(F.subs(x,z)-int(fs[1].split('=')[1]),m)[0] if lv=='C' else F.subs(x,z)
   elif u=='1':v=solve(diff(F,x).subs(x,int(fs[1].split('=')[1])),m)[0] if lv=='C' else solve(diff(F,x),x)[0]
   elif u=='2':v=F.subs(x,solve(diff(F,x),x)[0])
   elif u=='3':v=solve(diff(F,x),x)[0]
   elif u=='4':
    nums=list(map(int,re.findall(r'\d+',re.sub(r'\\\(.*?\\\)','',q))));v=nums[0] if lv in 'AD' else -nums[1] if lv=='B' else nums[0]-F.subs(x,0)
   else:v=solve(Poly(F,x).discriminant(),m)[0] if lv=='C' else max(solve(F,x)) if lv=='A' else len([r for r in solve(F,x) if r.is_real])
  else:raise AssertionError(key)
  assert simplify(sympify(v)-sympify(t['a']))==0,(v,t['a']);counts[key]+=1
 except Exception as e:errors.append((key,lv,q,t['a'],str(e)))
print(json.dumps({'checked':sum(counts.values()),'per_template':dict(counts),'errors':errors[:15],'error_count':len(errors)},ensure_ascii=False,indent=2));assert not errors
