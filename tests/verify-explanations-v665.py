"""Independently recompute from text, not from generator keys or solution arithmetic."""
import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def root(n):
    v=isqrt(n); assert v*v==n; return v

def verify(t):
    key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l);n=list(map(int,re.findall(r'\d+',q)))
    assert all(v>0 for v in n),q
    a=n[0];b=n[1] if len(n)>1 else None;c=n[2] if len(n)>2 else None
    if key.startswith('quadrilaterals8:'):
        j=int(key[-1])
        if j in (1,2):
            v=[lambda:2*(a+b),lambda:F(a,2)-b,lambda:180-a if j==1 else (F(a,2)-b)*b,lambda:2*(a+b)][i]()
            if j==1 and i==2:assert 0<a<90 and 90<v<180
            if j==2 and i==2:assert F(a,2)>b
        elif j in (3,4):v=[lambda:4*a,lambda:F(a,4),lambda:F(a*b,2) if j==3 else F(a,4)**2,lambda:F(a*b,2) if j==3 else a*a][i]()
        elif j==5:
            v=[lambda:F((a+b)*c,2),lambda:F(2*c,a+b),lambda:F(2*c,b)-a,lambda:F((a+b)*c,2)][i]()
            if i==2:assert v>a
        elif j==7:v=[lambda:2*a,lambda:F(a,2),lambda:2*(a+b),lambda:2*(b-a)][i]()
        else:raise ValueError(key)
    elif key=='areas8:0':v=[lambda:a*b,lambda:F(a,b),lambda:(F(a,2)-b)*b,lambda:(F(b,2)-a)*(F(b,2)+a)/4][i]()
    elif key=='areas8:1':
        v=[lambda:a*b,lambda:F(a,b),lambda:F(a*c,b),lambda:(F(a,2)+b)*c/2][i]()
        if i==2:assert c<=b and v<=a
        if i==3:assert 0<c<=(F(a,2)-b)/2
    elif key=='areas8:3':
        if i==0:v=F(a*b,2)
        elif i==1:v=F(2*a,b)
        else:
            side=a if i==2 else F(a,4);half=F(b,2);diff=side*side-half*half
            assert diff>0 and diff.denominator==1
            other=root(int(diff));area=2*half*other;v=area if i==2 else area/side
            assert area>0 and (i==2 or v<=side)
    elif key=='areas8:4':
        if i==0:v=F((a+b)*c,2)
        elif i==1:v=F(a,b)
        elif i==2:v=F(2*a,b)-c;assert v>c
        else:
            half=F(abs(b-a),2);diff=c*c-half*half;assert diff>0 and diff.denominator==1
            v=F(a+b,2)*root(int(diff))
    elif key=='pl5-quadrilaterals:0':
        v=[lambda:4*a,lambda:F(a,2)-b,lambda:180-a,lambda:360-a-b-c][i]()
        if i>=2:assert 0<v<180
    elif key=='pl-curriculum:planimetry':
        v=[lambda:F(a*b,2),lambda:180-a-b,lambda:c*F(b,a)**2,lambda:F(2*a,b)-c][i]()
        if i==1:assert 0<v<180
        if i==3:assert v>c
    else:raise ValueError(key)
    assert v>0 and v==F(t['a']),(key,l,q,v,t['a'])
    assert not any(ord(c)<32 and c!='\n' for c in t['solution'])
    return key,l
if __name__=='__main__':
    counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
