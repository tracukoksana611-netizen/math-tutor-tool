"""Independent arithmetic from problem text, with geometric feasibility checks."""
import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def root(n):
    v=isqrt(n);assert v*v==n;return v

def verify(t):
    key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l);n=list(map(int,re.findall(r'\d+',q)))
    if key=='ua5-triangletypes:0':
        if i==0:
            a,b,c=sorted(n);assert a+b>c;v=a+b+c
        elif i==1:v=3*n[0]
        elif i==2:a,b=n;assert 2*a>b;v=2*a+b
        else:p,b=n;v=F(p-b,2);assert 2*v>b
    elif key=='ua5-anglebisector:0':
        a=n[0];assert 0<a<180
        v=[lambda:F(a,2),lambda:2*a,lambda:a-n[1],lambda:F(a,2)-n[1]][i]();assert 0<v<180
    elif key=='ua7-righttriangle:0':
        a=n[0];v=[F(a,2),2*n[-1],90-a,F(a,2)][i];assert v>0
    elif key=='pl8-geoproof:0':
        a=n[0];v=[lambda:180-2*a,lambda:a-n[1],lambda:180-a,lambda:F(180-a,2)][i]();assert 0<v<180
    elif key in ('pll2-centers:0','plt2-centers:0'):
        a=n[0];v=[lambda:F(2*a,3),lambda:3*a,lambda:2*a,lambda:F(a*n[1],2)][i]()
    elif key.startswith('pythagoras8:'):
        j=int(key[-1]);a,b=n[:2]
        if j in (0,1):
            c=root(a*a+b*b);v=[c,c*c,a+b+c,a+b-c][i]
        elif j==2:
            assert a>b>0;c=root(a*a-b*b);v=[c,c*c,F(b*c,2),c][i]
        elif j==3:
            a,b,c=sorted(n[:3]);assert a+b>c;d=c*c-a*a-b*b;assert d>=0;v=[int(d==0),d,int(d>0),d][i]
        elif j==4:
            v=[lambda:root(a*a+b*b),lambda:F(n[-1],5),lambda:F(n[-1]*5,12),lambda:5*n[2]][i]()
        elif j==5:
            v=[lambda:root(a*a+b*b),lambda:root(a*a-b*b),lambda:a+b-root(a*a+b*b),lambda:root(a*a+b*b)][i]()
        else:raise ValueError(key)
    else:raise ValueError(key)
    assert v==F(t['a']),(key,l,q,v,t['a'])
    assert not any(ord(c)<32 and c!='\n' for c in t['solution'])
    return key,l
if __name__=='__main__':
    counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
