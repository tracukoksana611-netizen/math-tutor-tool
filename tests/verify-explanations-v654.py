"""Independent exact calculation from task text and validation of every equality in sampled explanations."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import importlib.util, re, json, sys, collections
spec=importlib.util.spec_from_file_location('numeric',Path(__file__).with_name('verify-explanations-v653.py')); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
def calc(s,x=None):
    s=s.strip().replace(':','/');s=re.sub(r'\\gcd\((\d+),(\d+)\)',lambda m:str(gcd(*map(int,m.groups()))),s)
    if x is not None:
        s=re.sub(r'(?<=[0-9}])(?=x|\()',r'\\cdot',s)
        s=s.replace('x',rf'\frac{{{x.numerator}}}{{{x.denominator}}}')
    return mod.value(s)
def verify(r):
    key,q,l=r['template'],r['q'],r['level'];d=list(map(int,re.findall(r'\d+',q)));x=None
    if key=='fractions6:1':
        a,b=d;g=gcd(a,b);v={'A':F(a,b),'B':F(a//g),'C':F(g),'D':F((a+b)//g)}[l]
    elif key=='fractions6:7':
        if l in 'AB':a,b,c=d;v=F(c*b,a)
        elif l=='C':a,b,c=d;v=F(c*b,b-a)
        else:a,b,c,e,h=d;v=F(h*b*e,(b-a)*(e-c))
        x=v
    elif key=='proportions:0':
        a,b,c=d if l in 'AB' else (0,0,0)
        if l=='A':v=F(a*c,b)
        elif l=='B':v=F(b*c,a)
        elif l=='C':h,b,a,c=d;v=F(a*b,c)-h
        else:h,a,j,b=d;v=F(a*j-b*h,b-a)
        x=v
        lhs,rhs=mod.math_segments(q)[0].split('=');assert calc(lhs,x)==calc(rhs,x)
    elif key=='proportions:5':
        if l=='A':p,y=d;x=v=F(y*100,p)
        elif l=='B':p,y=d;x=v=F(y*100,100-p)
        elif l=='C':p,y=d;x=F(y*100,100+p);v=y-x
        else:p,rp,y=d;x=v=F(y*10000,(100-p)*(100-rp))
    elif key=='proportions:6':
        if l=='A':a,b=d;v=F(b*100,a)
        elif l=='B':a,b=d;v=F((a-b)*100,a)
        elif l=='C':a,b=d;v=F((b-a)*100,a)
        else:a,p,rp=d;v=F((100-p)*(100+rp),100)
    else:raise ValueError(key)
    assert F(r['a'])==v,(r['a'],v)
    count=0
    for part in mod.math_segments(r['solution']):
        for step in part.split(r';\quad'):
            vals=[calc(t,x) for t in step.split('=')];assert all(t==vals[0] for t in vals),(step,vals);count+=len(vals)
    return count
if __name__=='__main__':
    rows=json.load(open(sys.argv[1]));counts=collections.Counter();n=0
    for row in rows:
        try:n+=verify(row)
        except Exception as e:raise AssertionError((row['template'],row['level'],row['q'],row['solution'],str(e))) from e
        counts[row['template']+':'+row['level']]+=1
    print(f'PASS {len(rows)} exact answers, {n} evaluated expressions, {len(counts)} template/level combinations')
    for k,v in sorted(counts.items()):print(k,v)
