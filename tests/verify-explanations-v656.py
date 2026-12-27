"""Exact independent sample audit of V656. Parse questions, not generation parameters."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import importlib.util,re,json,sys,collections
spec=importlib.util.spec_from_file_location('prev',Path(__file__).with_name('verify-explanations-v655.py'));p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
seg=p.mod.math_segments

def calc(s,x=0): return p.calc(s,x)
def coeff(s):
 c=calc(s);a=(calc(s,1)+calc(s,-1))/2-c;b=(calc(s,1)-calc(s,-1))/2;assert calc(s,2)==4*a+2*b+c;return a,b,c
def zeros(s):
 a,b,c=coeff(s)
 if not a:return [] if not b else [-c/b]
 d=b*b-4*a*c
 if d<0:return []
 t=F(isqrt(d.numerator),isqrt(d.denominator));assert t*t==d
 return sorted(set([(-b-t)/(2*a),(-b+t)/(2*a)]))
def splitfrac(s):
 m=re.fullmatch(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',s);return m.groups() if m else (s,'1')
def fval(s,x):
 a,b=splitfrac(s);return calc(a,x)/calc(b,x)
def exclusions(s):return sorted(F(i) for i in re.findall(r'x\\ne\s*(-?\d+)',s))
def interval(s):return tuple(map(int,re.findall(r'-?\d+',s)))
def chain(s,x=0):
 v=[fval(y,x) for y in s.split('=')];assert len(v)>1 and all(y==v[0] for y in v),(s,v);return len(v)-1

def check(r):
 key,level=r['template'],r['level'];q,ss=seg(r['q']),seg(r['solution']);n=0
 if key=='rational8:0':
  e=q[1] if level=='D' else q[0];_,den=splitfrac(e);z=zeros(den)
  if level=='C':
   lo,hi=interval(q[1]);v=sum(calc(den,x)!=0 for x in range(lo,hi+1));assert sorted(map(F,interval(ss[0])))==z;n+=chain(ss[1]);assert calc(ss[1].split('=')[-1])==v
  else:
   v=max(z) if level=='B' else next(x for x in z if level!='D' or x!=F(q[0]));assert exclusions(ss[0])==z;n+=len(z)
 elif key=='rational8:1':
  e=q[0];_,den=splitfrac(e);z=zeros(den);x=F(q[1].split('=')[1]);v=fval(e,x)
  assert exclusions(' '.join(ss))==z;n+=len(z)
  identity=next(t for t in ss if t.startswith(r'\frac'));assert identity.split('=')[0]==e
  for j in [x]+[F(i) for i in range(-4,5) if i not in z]:n+=chain(identity,j)
  n+=chain(ss[-1]);assert calc(ss[-1].split('=')[-1])==v
 elif key=='rational8:5':
  l,rr=q[0].split('=');a,b=splitfrac(l);c,d=splitfrac(rr);z=sorted(set(zeros(b)+zeros(d)));assert exclusions(ss[0])==z
  def residual(x):return calc(a,x)*calc(d,x)-calc(c,x)*calc(b,x)
  C=residual(0);A=(residual(1)+residual(-1))/2-C;B=(residual(1)-residual(-1))/2
  if A:
   D=B*B-4*A*C;t=F(isqrt(D.numerator),isqrt(D.denominator));assert t*t==D;roots=[(-B-t)/(2*A),(-B+t)/(2*A)]
  else:roots=[-C/B]
  v,=set(roots)-set(z);assert fval(l,v)==fval(rr,v);n+=1
  for step in ss[1].split(r';\quad '):
   if r'\Rightarrow' in step:step=step.split(r'\Rightarrow')[0]
   n+=chain(step,v)
  dcheck=ss[2].split(r'\ne')[0];n+=chain(dcheck);assert calc(dcheck.split('=')[-1])==calc(b,v)!=0
 elif key=='quadratic8:2':
  e=q[0].split('=')[0];a,b,c=coeff(e.replace('m','0'));v=b*b/(4*a) if level=='C' else b*b-4*a*c
  for t in ss[0].split(r';\quad '):
   t=t.replace('D',str(0 if level=='C' else v)).replace('m',f'({v})');n+=chain(t)
 elif key=='vieta8:0':
  a,b,c=coeff(q[0].split('=')[0]);S=-b/a;P=c/a;v=P if level=='B' else S*S-2*P if level=='C' else S
  s=ss[0].replace('(x_1+x_2)',f'({S})').replace('x_1x_2',f'({P})').replace('x_1^2+x_2^2',f'({S*S-2*P})').replace('x_1+x_2',f'({S})');n+=chain(s)
 elif key=='vieta8:4':
  x=F(q[1]);e=q[0].split('=')[0];v=-calc(e.replace('p','0'),x)/(calc(e.replace('p','1'),x)-calc(e.replace('p','0'),x));a,b,c=coeff(e.replace('p',f'({v})'));y=-b/a-x;assert calc(e.replace('p',f'({v})'),y)==0
  for t in ss[0].split(r';\quad '):n+=chain(t.replace('x_2',f'({y})').replace('p',f'({v})'))
 else:
  e=q[-1];l,op,rr=re.split(r'(\\le|\\ge|<|>)',e);assert rr=='0';a,b=zeros(l);A,B,C=coeff(l);strict=op in ['<','>']
  if level=='D':lo,hi=interval(q[0]);assert A>0
  else:lo,hi=int(a)-1,int(b)+1;assert (A>0)==(op in ('<',r'\le'))
  def ok(x):
   y=calc(l,x);return {'<':y<0,'>':y>0,r'\le':y<=0,r'\ge':y>=0}[op]
  v=sum(ok(x) for x in range(lo,hi+1));assert calc(ss[-1].split('=')[-1])==v;n+=chain(ss[-1])
  if level=='D':assert interval(ss[0])==(a,b);assert ('\\le' in ss[0])==(not strict)
  else:
   assert interval(ss[0])==(1,a,2,b);s=next(t for t in ss if t.startswith(r'x\in'));assert interval(s)==(a,b);assert ('(' in s)==strict
   if level=='B':ll,oo,rr=re.split(r'(\\le|<)',ss[1]);assert rr=='0' and (oo=='<')==strict;assert zeros(ll)==[a,b] and coeff(ll)[0]>0;n+=1
   if level=='C':assert coeff(ss[1])==coeff(l);n+=1
  n+=1
 assert F(r['a'])==v,(r['a'],v);return n
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));c=collections.Counter();n=0
 for r in rows:
  try:n+=check(r)
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],r['solution'],str(e))) from e
  c[r['template'],r['level']]+=1
 print(f'PASS {len(rows)} exact answers, {n} checked relations/domain exclusions, {len(c)} template/level combinations')
 for k,v in sorted(c.items()):print(*k,v)
