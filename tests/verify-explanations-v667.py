"""Independent exact calculations from generated task text (not answer/check)."""
import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def verify(t):
    key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l);ns=list(map(int,re.findall(r'\d+',q)));a,b=ns[:2];c=ns[2] if len(ns)>2 else None
    if key in ('similarity8:0','similarity8:4'):
        v=[lambda:a*b,lambda:F(b,a),lambda:F(b,a),lambda:a*b][i]()
    elif key=='similarity8:1':
        ratio=F(b,a);assert ratio>1
        v=[lambda:ratio*c,lambda:F(c,ratio),lambda:ratio*c,lambda:ratio*c][i]()
        if i==0 or i==3:assert c>a
        if i==1:assert c>b
        if i==2:assert c>2*a
    elif key=='similarity8:2':
        d=ns[3];ratio=F(b,a);assert ratio==F(d,c) and ratio>1
        v=[lambda:ratio,lambda:ratio*ns[4],lambda:ratio**2*ns[4],lambda:ratio*ns[4]][i]()
        if i in (1,3):assert ns[4]**2==a*a+c*c
        if i==2:assert ns[4]==F(a*c,2)
    elif key=='similarity8:3':
        d,e,f=ns[3:6];ratio=F(d,a);assert ratio==F(e,b)==F(f,c) and a+b>c
        assert a*a+b*b==c*c and d*d+e*e==f*f
        v=[lambda:ratio,lambda:d+e+f,lambda:F(d*e,2),lambda:ratio**2][i]()
    elif key=='similarity8:5':
        if i==1:
            ratio=F(b,a);assert isqrt(ratio.numerator)**2==ratio.numerator and isqrt(ratio.denominator)**2==ratio.denominator
            v=F(isqrt(ratio.numerator),isqrt(ratio.denominator))
        else:v=[lambda:a*b*b,lambda:None,lambda:c/F(b,a)**2,lambda:F(a,1+b*b)][i]()
    elif key=='similarity8:6':
        v=[lambda:F(b*c,a),lambda:F(a*c,b),lambda:F(a*c,b)+c,lambda:F((a+b)*c,abs(a-b))][i]()
        assert min(a,b,c)>0
        if i==1:assert a<b
    elif key=='pl-curriculum:scale':
        # "1:n" contributes one literal digit; parse all quantities in order.
        if i==0:one,n,length=ns;assert one==1;v=F(n*length,100)
        elif i==1:length,one,n=ns;assert one==1;v=F(length*100,n)
        elif i==2:length,actual,one=ns;assert one==1;v=F(actual*100,length)
        else:one,n,length,width=ns;assert one==1;v=F(length*width*n*n,10000)
    elif key.endswith('thales:0'):
        v=[lambda:F(a*c,b),lambda:F(b*c,a),lambda:F(b*c,a),lambda:F(b*c,a+b)][i]()
        assert min(a,b,c)>0
        if i in (0,2):assert a<b
    elif key.endswith('thalesconverse:0'):
        v=[lambda:F(a*c,b),lambda:F(b*c,a),lambda:F(b*c,a),lambda:F((b-a)*c,b)][i]()
        assert min(a,b,c)>0
        if i in (0,2,3):assert a<b
    else:raise ValueError(key)
    assert v>0 and v==F(t['a']),(key,l,q,v,t['a'])
    assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
    if 'thales' in key:assert t['solution'].endswith('='+str(v)+'\\)')
    return key,l
if __name__=='__main__':
 counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
