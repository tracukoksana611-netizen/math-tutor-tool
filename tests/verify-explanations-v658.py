"""Independent exact calculation from displayed progression conditions, and checking worked equalities."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import importlib.util,re,json,sys,collections
spec=importlib.util.spec_from_file_location('prev',Path(__file__).with_name('verify-explanations-v657.py'));p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
seg=p.seg

def calc(s):
 s=re.sub(r'\\frac\{([^{}]*)\}(\d)(?!\d)',r'\\frac{\1}{\2}',s)
 return p.calc(s.replace('}(',r'}\cdot('))

def check(r):
 k,l,q=r['template'],r['level'],r['q'];m=seg(q);s=seg(r['solution']);a={};v=None;d=None;ratio=None;N=None
 for match in re.finditer(r'([abS])_(?:\{(\d+)\}|(\d+))=(-?\d+)', ' '.join(m)):
  name,i,j,x=match.groups();a[name+str(int(i or j))]=F(x)
 for sym,val in re.findall(r'\b([dq])=(-?\d+)', ' '.join(m)):
  if sym=='d':d=F(val)
  else:ratio=F(val)
 def index(key):return int(key[1:])
 def pairs(prefix):return sorted((index(key),val) for key,val in a.items() if key.startswith(prefix))
 def ar(i):return first+(i-1)*d
 def geo(i):return first*ratio**(i-1)
 if k.startswith('arithmeticprogression9') or k=='plseq3:2':
  topic=k.split(':')[1];ap=pairs('a');sp=pairs('S');first=a.get('a1')
  if k=='arithmeticprogression9:5':
   vals=list(map(int,re.findall(r'\d+',q)));first,d=map(F,vals[:2]);N=vals[2]
   if l=='C':v=1+(N-first)/d
   elif l=='A':v=ar(N)
   else:v=sum(ar(i) for i in range(1,N+1))
  elif k=='arithmeticprogression9:0' and l=='B':
   left,right=F(m[0]),F(m[2]);v=(left+right)/2
  else:
   if len(ap)==2 and d is None:
    (i,A),(j,B)=ap;d=(B-A)/(j-i)
   if sp:
    N,total=sp[0]
    if first is None:first=total/N-(N-1)*d/2
    elif d is None:d=(total/N-first)*2/(N-1)
   if first is None and ap:first=ap[0][1]-(ap[0][0]-1)*d
   if k=='plseq3:2':
    if l=='C':v=d
    elif l=='D':lo,hi=map(int,re.search(r'od (\d+)\. do (\d+)\.',q).groups());v=sum(ar(i) for i in range(lo,hi+1))
    else:N=int(re.search(r'sumę (\d+)',q)[1]);v=sum(ar(i) for i in range(1,N+1))
   elif topic=='0':
    if l=='A':N=int(re.search(r'a_\{(\d+)\}',m[-1])[1]);v=ar(N)
    elif l=='C':v=first
    else:v=d
   elif topic=='3':v=first
   elif topic=='4':
    if l=='C':lo,hi=map(int,re.search(r'від (\d+)-го до (\d+)-го',q).groups());v=sum(ar(i) for i in range(lo,hi+1))
    else:
     N=int(re.search(r'S_\{(\d+)\}',m[-1])[1]) if l!='D' else int(re.search(r'перших (\d+)',q)[1]);v=sum(ar(i) for i in range(1,N+1))
 else:
  topic=k.split(':')[1];prefix='b' if k.startswith('geometricprogression9') else 'a';bp=pairs(prefix);first=a.get(prefix+'1')
  if k=='geometricprogression9:0' and l=='B':v=F(isqrt(int(F(m[0])*F(m[2]))));assert v*v==F(m[0])*F(m[2])
  else:
   if ratio is None:
    (i,A),(j,B)=bp;R=B/A
    ratio=R if j-i==1 else F(isqrt(R.numerator),isqrt(R.denominator));assert ratio**(j-i)==R
   if first is None:first=bp[0][1]/ratio**(bp[0][0]-1)
   if prefix=='a':
    if l=='D':v=first
    elif l=='A':N=int(re.search(r'Oblicz (\d+)\.',q)[1]);v=geo(N)
    else:N=int(re.search(r'sumę (\d+)',q)[1]);v=sum(geo(i) for i in range(1,N+1))
   elif topic=='0':v=first if l=='C' else geo(2 if l=='A' else 3)
   elif topic=='1':v=ratio
   else:N=int(re.search(r'b_\{(\d+)\}',m[-1])[1]);v=geo(N)
 assert v==F(r['a']),(v,r['a'])
 # Compare each evaluated numeric link. For symbolic LHS, evaluate known terms and differences independently when possible.
 count=0
 for expr in s:
  for step in expr.split(r';\quad'):
   fields=step.strip().split('=');assert len(fields)>1
   values=[]
   for field in fields:
    field=field.strip()
    if field=='x' or field=='n' or field=='S':val=v
    elif field=='d':val=d if d is not None else v
    elif field=='q':val=ratio
    elif field=='2a_1':val=2*first
    elif re.fullmatch(r'[abS]_(?:\{\d+\}|\d+)',field):
     name=field[0];idx=int(re.search(r'\d+',field)[0]);val=sum(ar(i) for i in range(1,idx+1)) if name=='S' and d is not None else sum(geo(i) for i in range(1,idx+1)) if name=='S' else ar(idx) if d is not None else geo(idx)
    else:
     if 'a_2-a_1' in field:field=field.replace('a_2-a_1',str(ar(2)-ar(1)))
     if 'd' in field:field=re.sub(r'(?<![a-zA-Z])d(?![a-zA-Z])',lambda _: '('+str(d)+')',field)
     val=calc(field)
    assert val is not None;values.append(val)
   assert all(x==values[0] for x in values),(step,values);count+=len(values)-1
 assert values[-1]==v
 return count
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));n=0;c=collections.Counter()
 for r in rows:
  try:n+=check(r)
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],r['solution'],str(e))) from e
  c[r['template'],r['level']]+=1
 print(f'PASS {len(rows)} exact answers, {n} checked equality links, {len(c)} template/level combinations')
 for k,v in sorted(c.items()):print(*k,v)
