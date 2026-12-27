"""Independent exact calculations from generated task text (not answer/check)."""
import collections,json,re,sys
from fractions import Fraction as F
from math import isqrt

def coefficient(text):
    m=re.search(r'\\frac\{(\d+)\}\{(\d+)\}\\pi',text)
    if m:return F(int(m[1]),int(m[2]))
    m=re.search(r'(\d+)\\pi',text)
    if m:return F(int(m[1]))
    if '\\pi' in text:return F(1)
    raise ValueError(text)

def verify(t):
    key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l);ns=list(map(int,re.findall(r'\d+',q)));a=ns[0];b=ns[1] if len(ns)>1 else None;c=ns[2] if len(ns)>2 else None
    if key=='ua-curriculum:circle':v=[lambda:2*a,lambda:F(a,2)**2,lambda:F(a,2)**2,lambda:a*a-b*b][i]()
    elif key=='polygons9:4':v=[lambda:2*a,lambda:F(a,2)**2,lambda:a*a-b*b,lambda:F(a,2)**2][i]()
    elif key=='polygons9:5':
        if i==3:a,b=ns[-2:] # ignore both numbers in the erroneous rule
        assert 0<b<360 and a>0
        v=[lambda:F(a*b,180),lambda:F(b*a*a,360),lambda:F((360-b)*a*a,360),lambda:F(b*a*a,360)][i]()
    elif key=='ua6-sector:0':
        if i==0:v=F(a*a*b,360);assert 0<b<360
        elif i==1:v=F(a*b,180);assert 0<b<360
        elif i==2:v=360*coefficient(q.split('площа сектора',1)[1])/a;assert 0<v<360
        else:v=180*coefficient(q)/ns[-1];assert 0<ns[-1]<360
    elif key in ('pl-curriculum:circle','plgeo2:1'):
        v=[lambda:a*a,lambda:F(a,2),lambda:a*a-b*b,lambda:F(a,2) if key=='plgeo2:1' else 2*isqrt(a)][i]()
        if i==3 and key=='pl-curriculum:circle':assert isqrt(a)**2==a
    elif key.endswith('arcs:0'):
        if i<2:v=F(a*b*(a if i==1 else 2),360);assert 0<b<360
        elif i==2:
            length=coefficient(q);alpha=180*length/a;assert 0<alpha<360;v=length*a/2
        else:v=360*coefficient(q)/(a*a);assert 0<v<360
    elif key=='ua-curriculum:tangent':
        v=[lambda:90-a,lambda:a,lambda:F(a-b,2),lambda:F(180-b-c,a)][i]()
        if i==2:assert 2*v>b>0
        if i==3:assert 0<c<180 and 0<a*v+b<180
    elif key=='ua-curriculum:inscribed':v=[lambda:F(a,2),lambda:2*a,lambda:F(360-a,2),lambda:F(360+a,4)][i]();assert 0<(v/2 if i==1 else v)<180
    elif key=='ua-curriculum:cyclic':
        v=[lambda:180-a,lambda:F(180-a,2),lambda:a+c-b,lambda:F(a,2)-b][i]()
        if i>=2:
            sides=[a,b,c,v] if i==2 else [b,c,v,F(a,2)-c]
            assert min(sides)>0 and 2*max(sides)<sum(sides)
    elif key.endswith('cyclicquad:0'):
        v=[lambda:180-a,lambda:a+c-b,lambda:F(180*a,a+b),lambda:F(a*b,2)][i]()
        if i==1:assert min(a,b,c,v)>0 and 2*max(a,b,c,v)<a+b+c+v
        if i==3:assert b>=8*a
    else:raise ValueError(key)
    assert v>0 and v==F(t['a']),(key,l,q,v,t['a'])
    assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
    return key,l
if __name__=='__main__':
 counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
