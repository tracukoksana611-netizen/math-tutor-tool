import json,re,sys,collections
from fractions import Fraction as F
from math import isqrt

def nums(s):return list(map(int,re.findall(r'-?\d+',s)))
def logint(base,x):
 if x<1:return -logint(base,1/x)
 n=0
 while x>1:x=F(x,base);n+=1
 assert x==1
 return n

def solve(r):
 q=r['q'];k=r['template'];l=r['level'];f=re.findall(r'\\\((.*?)\\\)',q);g=nums(f[0]) if f else []
 if k in ['plnumbers1:1','techreviewalgebra:0']:
  if l=='A':a,b,c,d,e,h=g;return F(a**b*c**d,e**h)
  if l=='B':a,b=g;return F(isqrt(a),b)
  if l=='C':a,ten,b,c,ten2,d=g;assert ten==ten2==10;return len(str(a*10**b*c*10**d))-1
  a,b,c,d,root,e=g;return F(a)**b/F(c)**d+next(i for i in range(1,100) if i**root==e)
 if k in ['plnumbers1:2','techreviewalgebra:1']:
  if l=='A':return logint(*g)
  if l=='B':a,num,den,b,c=g;return logint(a,F(num,den))+logint(b,c)
  if l=='C':a,b,c,d,e=g;return logint(a,b)+c*logint(d,e)
  a,b,c=g;return a**c-b
 if k in ['plexp3:0','techreviewfunctions:2']:
  if l=='A':a,b=nums(f[1]);return a**g[0]+b
  if l=='B':a,b=nums(f[1]);return F(a,b)**g[0]
  if l=='C':a,b,c=g;val=int(re.search(r'wartość (\d+)',q)[1]);return logint(a,val-c)-b
  h=nums(f[1]);a,b,c,d=h;return sum(F(a,b)**i>F(c,d) for i in range(g[0],g[1]+1))
 if k=='plexp3:1':
  if l=='A':a,b=nums(f[1]);return logint(a,g[0])+b
  if l=='B':a,b,c=g;return a**(-c)-b
  if l=='C':a,b=nums(f[1]);return sum(i+b>0 for i in range(g[0],g[1]+1))
  num,den,p=g;assert num==1;return F(1,den)**p-1
 if k in ['plexp3:2','techpractice3:1']:
  a,b,*c=nums(q);v=F(a)
  if l=='A':return v+v*b/100
  if l=='B':
   for _ in range(c[0]):v-=v*b/100
   return v
  if l=='C':
   for _ in range(c[0]):v+=v*b/100
   return F((v*100+F(1,2)).__floor__(),100)
  return (v+v*b/100)*(1-F(c[0],100))
 if k=='plseq3:2':
  if l=='A':p=nums(q.split('ciągu')[0])[0];_,a,d=g;return sum(a+i*d for i in range(p))
  if l=='B':_,a,p,z=g;return sum(a+i*F(z-a,p-1) for i in range(p))
  if l=='C':_,a,p,z=g;return F(z-p*a,sum(range(p)))
  b,p=nums(q.split('włącznie')[0]);_,a,d=g;return sum(a+(i-1)*d for i in range(b,p+1))
 if k in ['plseq3:3','techreviewfunctions:4']:
  if l=='D':b,a,c,d=g;assert c==b+1;return F(a)/F(d,a)**(b-1)
  p=nums(q.split('ciągu')[0])[0];_,a,d=g;arr=[a];
  for i in range(1,p):arr.append(arr[-1]*d)
  return arr[-1] if l=='A' else sum(arr)
 if k=='plseq3:0':
  if l in 'AB':p=nums(q.split('wyraz')[0])[0];a,d=g[-2:];return a*p+d if l=='A' else (-1)**p*(a*p+d)
  p=int(re.search(r'Oblicz (\d+)\. wyraz',q)[1]);_,a,*tail=g;d=tail[-1];mult=1 if l=='C' else 2
  for _ in range(p-1):a=mult*a+d
  return a
 raise ValueError(k)
rows=json.load(open(sys.argv[1]));c=collections.Counter()
for r in rows:
 try:v=solve(r);assert v==F(r['a']),(v,r['a'])
 except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],str(e))) from e
 c[r['template']]+=1
for k,v in sorted(c.items()):print(k,v,'PASS')
print('TOTAL',len(rows),'PASS')
