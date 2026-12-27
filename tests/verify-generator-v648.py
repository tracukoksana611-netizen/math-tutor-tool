"""Independent exact calculations from problem statements for V648 range changes."""
from fractions import Fraction as F
from math import comb, prod
from collections import Counter
import sys,json,re

def calc(r):
    k,l,q=r['template'],r['level'],r['q']; ns=list(map(int,re.findall(r'\d+',q)))
    if k=='statistics9:1':
        if l=='A': return prod(ns)
        n,=ns;return n*(n-1) if l=='B' else comb(n,2 if l=='C' else 3)
    if k=='divisibility:3':
        n,=ns;fs=[];d=2
        while d*d<=n:
            while n%d==0:fs.append(d);n//=d
            d+=1
        if n>1:fs.append(n)
        return {'A':min(fs),'B':max(fs),'C':len(fs),'D':prod(p for p,m in Counter(fs).items() if m%2)}[l]
    if k=='geometry7:6':
        a=ns[0]
        if l=='A':return F(a,2)
        if l=='B':return 2*a
        if l=='C':assert 0<sum(ns)<180;return F(180-sum(ns),2)
        return 90+F(a,2)
    if k=='geometry7:4':
        a,=ns;return 180-2*a if l=='C' else F(180-a,2)
    if k=='geometry7:5':
        a,=ns;return F(a,2) if l=='A' else 2*a
    if k=='ua10-stereoaxioms:0':
        a,=ns;return a if l=='C' else comb(a,3 if l=='B' else 2)
    if 'radians' in k:
        if l=='A':a,b=ns;return F(a*180,b)
        if l=='B':a,=ns;return F(a,180)
        if l=='C':a,=ns;return F(1,a)
        # b>0, period 2*pi/d: 2*pi/b = 2*pi/d
        zero,two,d=ns;assert zero==0 and two==2;return d
    if k=='ua5-triangletypes:0':return 3*ns[0]
    if k=='ua5-anglebisector:0':return F(ns[0],2) if l=='A' else 2*ns[0]
    if k in ('probability11:0','ua-curriculum:counting'):
        a,=ns;return a*(a-1)*(a-2)
    if k=='prisms11:0':
        if l=='A':return 2*ns[0]
        if l=='B':return 2*(ns[0]-1)
        if l=='C':a,b=ns;return 2-a+b
        return 3*(ns[0]-2)
    if k=='balls11:0':
        # Dimensions in cm^2/cm^3 are also numbers in the visible text.
        a=ns[0]
        if l=='A':return F(4*a**3,3)
        if l=='B':return a*a
        if l=='C':
            from math import isqrt
            assert a%4==0 and isqrt(a//4)**2==a//4;return isqrt(a//4)
        return 3*a*a
    if k in ('rational:1','rational:2'):return ns[0]
    if k=='ua-curriculum:circle':
        a=ns[0]
        if l=='A':return 2*a
        if l in 'BC':return F(a,2)**2
        a,b=ns;return a*a-b*b
    raise ValueError(k)

if __name__=='__main__':
    rows=json.load(open(sys.argv[1]));c=Counter();errors=[]
    for r in rows:
        try:
            v=calc(r);assert F(str(v))==F(r['a']),(v,r['a']);c[r['template']]+=1
        except Exception as e:errors.append((r['template'],r['level'],r['q'],str(e)))
    print('Independent question-based checks:',sum(c.values()),'/',len(rows));print('Templates:',len(c));print('Errors:',len(errors));print(*sorted(c.items()),sep='\n');print(*errors[:20],sep='\n');sys.exit(bool(errors))
