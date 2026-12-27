"""Independent exact calculations from displayed questions and worked solutions."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util,json,re,sys,collections
from math import isqrt
spec=importlib.util.spec_from_file_location('prev',Path(__file__).with_name('verify-explanations-v656.py'));p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
seg=p.seg

def calc(s,x=0):
 s=s.replace(r'\left','').replace(r'\right','');s=re.sub(r'\\frac\{([^{}]*)\}(\d)(?!\d)',r'\\frac{\1}{\2}',s)
 return p.calc(s,x)
def coeff(s):
 c=calc(s);a=(calc(s,1)+calc(s,-1))/2-c;b=(calc(s,1)-calc(s,-1))/2;assert calc(s,2)==4*a+2*b+c;return a,b,c
def vertex(e):
 a,b,c=coeff(e);assert a;h=-b/(2*a);return a,h,calc(e,h)
def nums(s):return list(map(int,re.findall(r'-?\d+',s)))
def chain(s,x=0,subs=None):
 for a,b in (subs or {}).items():s=s.replace(a,b)
 v=[calc(t,x) for t in s.split('=')];assert len(v)>1 and all(t==v[0] for t in v),(s,v);return len(v)-1

def check(r):
 k,l=r['template'],r['level'];q,s=seg(r['q']),seg(r['solution']);n=0;e=q[0].split('=',1)[1] if '=' in q[0] else None
 if k=='functions10:0':
  if l in 'AB':x=nums(q[1])[0];v=calc(e,x);n+=chain(s[0]);assert calc(s[0].split('=')[-1])==v
  elif l=='C':
   t=int(re.search(r'дорівнює (-?\d+)',r['q'])[1]);v=(t-calc(e))/(calc(e,1)-calc(e));assert calc(e,v)==t
   for step in s[0].split(r';\quad '):n+=chain(step,v)
  else:
   x,y=nums(q[1]);v=calc(e,x)-calc(e,y);n+=chain(s[0]);assert calc(s[0].split('=')[-1])==v
 elif k in ('functions10:1','roots10:4','rationalpower10:4'):
  # The root expression is parsed from the displayed condition, not generator data.
  rad=re.search(r'\\sqrt\{([^{}]+)\}',e) or re.search(r'\\left\((.*?)\\right\)\^\{\\frac\{1\}\{2\}\}',e);assert rad
  a,b,c=coeff(rad[1]);steps=s[0].split(r';\quad ')
  if l=='C':
   D=b*b-4*a*c;d=F(isqrt(D.numerator),isqrt(D.denominator));assert d*d==D and a<0;lo,hi=sorted([(-b+d)/(2*a),(-b-d)/(2*a)]);assert lo.denominator==hi.denominator==1
   v=sum(calc(rad[1],x)>=0 for x in range(int(lo)-1,int(hi)+2));assert nums(steps[1])==[lo,hi] and '[' in steps[1] and ']' in steps[1];n+=chain(steps[2],subs={'N':str(v)})+2
  else:
   assert a==0 and b;z=-c/b;assert nums(steps[1])==[z]
   if l=='D':
    lo,hi=nums(q[1]);v=sum(calc(rad[1],x)>0 for x in range(lo,hi+1));assert b>0 and '>' in steps[1] and nums(steps[2])==[lo,hi] and '(' in steps[2];n+=chain(steps[3],subs={'N':str(v)})+2
   else:
    v=z;assert (b>0)==(l=='A');assert (r'\ge' if b>0 else r'\le') in steps[1];assert nums(steps[2])==[z];n+=2
  assert steps[0].split('\\ge' if l!='D' else '>')[0]==rad[1];n+=1
 elif k=='functions10:2':
  a,h,j=vertex(e);steps=s[0].split(r';\quad ')
  if l=='C':
   lo,hi=nums(q[1]);assert a>0 and h<lo;v=min(calc(e,x) for x in [lo,hi,max(lo,min(h,hi))]);n+=chain(steps[1],subs={f'y({lo})':str(v)});assert nums(steps[0])==[lo,h];n+=1
  else:
   v=j;assert (a>0)==(l=='A');assert nums(steps[1])==[h,j] and nums(steps[2])==[j];assert nums(steps[3])==[j] and ('[' in steps[3])==(a>0);n+=3
 elif k=='functions10:3':
  if l=='D':
   e,domain=e.split(r',\quad ');z=nums(domain)[0];assert z>0;v=0;assert nums(s[0])==[z];n+=1
  else:
   same=all(calc(e,x)==calc(e,-x) for x in range(-3,4));opp=all(calc(e,x)==-calc(e,-x) for x in range(-3,4));v=1 if same else -1 if opp else 0
   expr=s[0].split('=')[1].split(';')[0];expr=expr.split(r'\quad')[0]
   for x in [-2,-1,0,1,2]:assert calc(expr,x)==calc(e,-x);n+=1
 elif k=='functions10:4':
  a,h,j=vertex(e);v=h;assert nums(s[0])==[h] and nums(s[1])==[h];right=(a>0)==(l in 'AB');assert (r'+\infty' in s[1])==right;n+=2
 elif k in ('functions10:5','power10:4'):
  a,h,j=vertex(e);v=h if l=='A' else j if l=='B' else h-int(re.search(r'на (\d+) одиниць',r['q'])[1]) if l=='C' else -j
  if l in 'AB':assert nums(s[0])==[h,j];n+=2
  elif l=='C':n+=chain(s[0],subs={'x_W':str(v)})
  else:
   f=s[0].split(r';\quad ')[0].split('=',1)[1];assert coeff(f)==tuple(-x for x in coeff(e));assert nums(s[0].split(r';\quad ')[1])==[v];n+=2
 elif k=='plfunctions1:0':
  if l=='A':
   e=q[1].split('=')[1];x=nums(q[0])[0];v=calc(e,x);n+=chain(s[0],subs={f'f({x})':str(v)})
  elif l=='B':
   v=-calc(e)/(calc(e,1)-calc(e));assert calc(e,v)==0
   for t in s[0].split(r';\quad '):n+=chain(t,v,{'f(x)':'0'})
  elif l=='C':
   lo,hi=nums(q[0]);expr=re.search(r'\\sqrt\{([^{}]+)\}',q[1])[1];v=sum(calc(expr,x)>=0 for x in range(lo,hi+1));z=-calc(expr)/(calc(expr,1)-calc(expr));steps=s[0].split(r';\quad ');assert nums(steps[1])==[z] and nums(steps[2])==[max(lo,z),hi];n+=chain(steps[3])+2
  else:
   t=int(re.search(r'wartość (\d+)',r['q'])[1]);a,b,c=coeff(e);assert b==0;z=(t-c)/a;v=F(isqrt(z.numerator),isqrt(z.denominator));assert v*v==z and v>0 and calc(e,v)==calc(e,-v)==t
   steps=s[0].split(r';\quad ');n+=chain(steps[0],v)+chain(steps[1],v);assert nums(steps[2])==[-v,v] and nums(s[1])==[v];n+=2
 else:
  if l=='D':
   x,y=nums(q[1]);e0=e.replace('m','0');e1=e.replace('m','1');v=(y-calc(e0,x))/(calc(e1,x)-calc(e0,x));assert calc(e.replace('m',str(v)),x)==y;n+=chain(s[0],subs={'m':str(v)})
  else:
   a,h,j=vertex(e);v=h
   if l=='A':assert nums(s[0])==[h,j];n+=2
   else:n+=chain(s[0],subs={'p':str(v),'x':str(v)})
 assert F(r['a'])==v,(r['a'],v);return n
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));n=0;c=collections.Counter()
 for r in rows:
  try:n+=check(r)
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],r['solution'],str(e))) from e
  c[r['template'],r['level']]+=1
 print(f'PASS {len(rows)} exact answers, {n} checked relations, {len(c)} template/level combinations')
 for k,v in sorted(c.items()):print(*k,v)
