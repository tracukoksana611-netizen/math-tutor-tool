"""Independent exact calculation from displayed question, never solution or check fields."""
from fractions import Fraction as F
import collections, json, re, sys, ast, operator

def calc(s):
 s=s.replace('{,}', '.').replace('\\cdot','*').replace(':','/')
 def ev(n):
  if isinstance(n,ast.Constant): return F(ast.get_source_segment(s,n))
  if isinstance(n,ast.BinOp):return {ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}[type(n.op)](ev(n.left),ev(n.right))
  raise ValueError(ast.dump(n))
 return ev(ast.parse(s,mode='eval').body)
def round_to(x,step):return ((x+step/2)//step)*step

def solve(r):
 k=r['template'];l=r['level'];t=re.findall(r'\\\((.*?)\\\)',r['q']);N=lambda s:int(s); nums=lambda s:list(map(int,re.findall(r'\d+',s))); fs=lambda s:[F(int(a),int(b)) for a,b in re.findall(r'\\frac\{(\d+)\}\{(\d+)\}',s)]; D=lambda s:F(s.replace('{,}','.'))
 if k=='natural:0':
  a,z=map(N,t[:2]);digits=list(str(a));p=len(str(z))-1;i=len(digits)-1-p
  if l=='A':return int(digits[i])
  if l=='B':return int(digits[i])*z
  if l=='C':digits[i]=t[2]
  else:digits[i],digits[-1]=digits[-1],digits[i]
  return int(''.join(digits))
 if k=='natural:1':
  a=N(t[0]);
  if l=='A':return round_to(F(a),F(10))
  if l=='B':return round_to(F(a),F(N(t[1])))
  if l=='C':return sum(round_to(F(N(x)),F(N(t[2]))) for x in t[:2])
  z,c=map(N,t);return max(x for x in range(c,c+z) if round_to(F(x),F(z))==c)
 if k in ['natural:2','natural:3','decimals:2','decimals:3','decimals:4']:return calc(t[0])
 if k=='natural:5':
  a,b=t[0].split('=');at=lambda x:calc(a.replace('x',str(x)))-calc(b.replace('x',str(x)));f0,f1=at(0),at(1);return -f0/(f1-f0)
 if k=='fractions:1':
  a,b=nums(t[0])[:2];f=F(a,b)
  if l=='A':return a*N(t[1])
  if l=='B':return f.denominator
  if l=='C':a,b,d=nums(t[0]);return F(a,b)*d
  return (f.numerator+f.denominator)*N(t[1])
 if k=='fractions:2':
  if l=='D':b=N(t[0]);lo,hi=fs(t[1])[0],fs(t[2])[0];return sum(lo<F(x,b)<hi for x in range(1,b+1))
  a,b=fs(t[0])[0],fs(t[1])[0];return min(a,b) if l=='B' else max(a,b)
 if k=='fractions:3':
  if l=='A':a,b=nums(t[0]);return a//b
  if l=='B':a,b=nums(t[0]);return a%b
  b,a=map(N,t)
  if l=='C':return next(x for x in range(1,a*b+2) if F(x,b)>a)
  return sum(F(x,b)>=1 and F(x,b)<a for x in range(1,a*b+1))
 if k=='fractions:4':
  if l=='A':a,b,c=nums(t[0]);return (a+F(b,c))*N(t[1])
  if l=='B':a,b=nums(t[0]);return a//b
  a,b,c,d,e,f=nums(t[0]);return a+F(b,c)+(d+F(e,f))*(1 if l=='C' else -1)
 if k=='decimals:0':
  a=D(t[0]);
  if l=='A':return max(a,D(t[1]))
  if l=='B':return int(t[0].split('{,}')[1][1])
  if l=='C':return int((D(t[1])-a)*1000)-1
  digits=t[0].split('{,}');x=list(digits[1]);x[1]=t[1];return F(digits[0]+'.'+''.join(x))
 if k=='decimals:1':
  a=D(t[0]);
  if l=='A':return round_to(a,F(1,10))
  if l=='B':return round_to(a,F(1,100))
  if l=='C':return round_to(a,F(1,100))+round_to(D(t[1]),F(1,100))
  return max(a+F(i,1000) for i in range(100) if round_to(a+F(i,1000),F(1,10))==a)
 raise ValueError(k)
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));counts=collections.Counter();
 for r in rows:
  try: a=solve(r);assert a==F(r['a']),(a,r['a'])
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
  counts[r['template'],r['level']]+=1
 for (k,l),n in sorted(counts.items()):print(k,l,n,'PASS')
 print('Total',len(rows),'PASS')
