"""Independent exact calculations from displayed task conditions; numeric and symbolic formula links."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import importlib.util,re,json,sys,collections
spec=importlib.util.spec_from_file_location('prev',Path(__file__).with_name('verify-explanations-v658.py'));p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
seg=p.seg

def calc(s):
 s=s.replace(r'\left','').replace(r'\right','');s=re.sub(r'\frac\{([^{}]*)\}(\d)(?!\d)',r'\frac{\1}{\2}',s);s=re.sub(r'\\frac(\d)\{([^{}]+)\}',r'\\frac{\1}{\2}',s)
 s=re.sub(r'(?<=\d)\(',r'\\cdot(',s);s=s.replace('}(',r'}\cdot(')
 return p.calc(s)
def root(v):
 assert v>=0;r=F(isqrt(v.numerator),isqrt(v.denominator));assert r*r==v;return r
def rounded(v):return F((v*100+F(1,2))//1,100)
def check(r):
 k,l,q=r['template'],r['level'],r['q'];s=seg(r['solution']);env={};v=None
 if k in ('geometricprogression9:3','geometricprogression9:4'):
  b={int('12'['₁₂'.index(i)]):F(x.replace('−','-')) for i,x in re.findall(r'b([₁₂])=([−-]?\d+(?:/\d+)?)',q)}
  m=re.search(r'q=([−-]?\d+(?:/\d+)?)',q);ratio=F(m[1].replace('−','-')) if m else b[2]/b[1]
  if k.endswith(':3'):
   first=b[1] if 1 in b else b[2]/ratio;N=int(re.search(r'перших (\d+)',q)[1]);v=sum(first*ratio**i for i in range(N));env[f'S_{{{N}}}']=v
  else:
   assert abs(ratio)<1
   if l=='C':total=F(re.search(r'прогресії (\d+(?:/\d+)?)',q)[1]);first=total*(1-ratio);v=first
   else:first=b[1] if 1 in b else b[2]/ratio;total=first/(1-ratio);v=total
   env['S']=total
  env.update({'b_1':first,'q':ratio})
 elif k in ('pllimits3:1','techlimits3:1'):
  nums=list(map(int,re.findall(r'\d+',q)));first=F(nums[0])
  if l=='C':total,first=map(F,nums[:2]);ratio=1-first/total;v=ratio
  else:
   ratio=calc(seg(q)[0]);total=first/(1-ratio);v=total*ratio**2 if l=='D' else total
  assert abs(ratio)<1;env.update({'a_1':first,'S':total,'q':ratio,r'S_{\ge3}':total*ratio**2})
 elif k=='trig8:4':
  raw=F(re.search(r'= (\d+/\d+)',q)[1]);other=root(1-raw*raw)
  if l=='A':v=other*other
  elif l=='B':v=other
  elif l=='C':v=raw/other;env.update({r'\cos\alpha':other,r'\tan\alpha':v})
  else:v=other*other
 else:
  amount=F(re.search(r'(\d+) (?:грн|zł)',q)[1]);percent=[F(x)/100 for x in re.findall(r'(\d+)%',q)];p0=percent[0]
  if k=='geometricprogression9:5':v=amount*(1+p0) if l=='A' else amount*(1+p0)*(1-p0) if l=='C' else amount*(1+p0)**2
  else:v=amount*(1+p0) if l=='A' else amount*(1-p0)**2 if l=='B' else rounded(amount*(1+p0)**3) if l=='C' else amount*(1+p0)*(1-percent[1])
 assert v==F(r['a']),(v,r['a'])
 def evaluate(field):
  field=field.strip()
  if field in env:return env[field]
  for name,val in sorted(env.items(),key=lambda z:-len(z[0])):
   if name not in ('S','q') and name not in field:continue
   field=re.sub(re.escape(name),lambda _: '('+str(val)+')',field)
  # symbolic substitutions adjacent to parentheses represent multiplication
  field=field.replace(')(',r')\cdot(').replace(')^',')^')
  return calc(field)
 count=0;last=None
 for expr in s:
  for step in expr.split(r';\quad'):
   approx=r'\approx' in step;fields=step.replace(r'\approx','=').split('=');assert len(fields)>1
   values=[evaluate(t) for t in fields];assert (rounded(values[0])==values[-1] if approx else all(z==values[0] for z in values)),(step,values);count+=len(values)-1;last=values[-1]
 assert last==v
 return count
if __name__=='__main__':
 rows=json.load(open(sys.argv[1]));n=0;c=collections.Counter()
 for r in rows:
  try:n+=check(r)
  except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],r['solution'],str(e))) from e
  c[r['template'],r['level']]+=1
 print(f'PASS {len(rows)} exact answers, {n} checked formula links, {len(c)} template/level combinations')
 for k,v in sorted(c.items()):print(*k,v)
