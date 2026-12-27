"""Independent exact calculations from generated problem statements (not JS check fields)."""
import json,re,sys,math
from fractions import Fraction as Q
from collections import Counter

def verify(row):
    key,L,q=row['template'],row['level'],row['q']
    ns=list(map(int,re.findall(r'[0-9]+',q)))
    if key=='ua-curriculum:inverse':
        if L=='A':return Q(ns[0],ns[1])
        if L=='B':
            x,y=map(int,re.search(r'\((-?\d+); (\d+)\)',q).groups());return x*y
        if L=='C':return Q(-ns[0],ns[1])
        y,n,z=ns;assert z==0 and n%y==0;v=math.isqrt(n//y);assert v*v*y==n;return v
    if key=='pl-curriculum:tangent':
        a,b=ns
        if L=='A':return a+b
        if L=='B':assert a>b;return a-b
        assert a>b>0;v=math.isqrt(a*a-b*b);assert v*v==a*a-b*b
        return v if L=='C' else 2*(v+b)
    if key=='pl-curriculum:sinecosine':
        if L=='A':a,b,ang=ns;assert ang==90;v=math.isqrt(a*a+b*b);assert v*v==a*a+b*b;return v
        if L=='B':a,b,ang=ns;assert ang==30;return Q(a*b,4)
        if L=='C':a,num,den=ns;assert 0<num<den;return Q(a*den,2*num)
        a,b,ang=ns;assert ang==120;return a*a+b*b+a*b
    if key=='plnumbers1:0':
        l,u,m,w=map(int,re.findall(r'-?\d+',q));A=set(range(l,u+1));B=set(range(m,w+1));return len({'A':A&B,'B':A|B,'C':A-B,'D':A^B}[L])
    if key=='techpractice2:0':
        if L=='A':P,a=ns;assert P>2*a;return a*(Q(P,2)-a)
        if L=='B':return Q(ns[0],4)**2
        if L=='C':a,zero,b=ns;assert zero==0 and a==b;return Q(a,2)
        return Q(ns[0]**2,8)
    if key=='techpractice2:1':
        a,b=ns
        if L in 'AB':
            val=a*a+b*b if L=='A' else a*a-b*b;assert val>0;v=math.isqrt(val);assert v*v==val;return v
        if L=='C':return Q(100*a,b)
        return Q(a*b,100)
    if key=='techpractice3:0':
        if L=='A':return ns[0]*ns[1]
        if L=='B':return Q(ns[0]*ns[1],1000)
        if L=='C':return Q(ns[0]*ns[1],100)
        a,b,c,d=ns;return Q((a+b)*c*d,1000)
    if key=='techpractice1:1':
        if L=='A':return ns[0]*ns[1]
        if L=='B':return Q(ns[0]*(100-ns[1]),100)
        if L=='C':a,cost,b=ns;return Q(cost*b,a)
        a,p,r=ns;return Q(a*(100+p)*(100-r),10000)
    if key=='techpractice5:0':
        if L=='A':
            a,b,z=map(int,re.search(r'(\d+)x−(\d+)=(-?\d+)',q).groups());return Q(z+b,a)
        if L=='B':a,b=ns;return Q(b,a)
        if L=='C':b,c,z=ns;assert z==0;D=b*b-4*c;assert D>0;v=math.isqrt(D);assert v*v==D;return Q(b+v,2)
        z,h,m=map(int,re.search(r'\(x\+\((-?\d+)\)\)/\(x−(\d+)\)=(\d+)',q).groups());v=Q(m*h+z,m-1);assert v!=h;assert (v+z)/(v-h)==m;return v
    if key=='techpractice5:1':
        if L=='A':return Q(ns[0]*ns[1],2)
        if L=='B':return Q(sum(ns),len(ns))
        if L=='C':return Q(ns[0]**2*ns[1],3)
        a,b=ns;assert a>b;v=math.isqrt(a*a-b*b);assert v*v==a*a-b*b;return b*v
    raise AssertionError(key)
rows=json.load(open(sys.argv[1]));counts=Counter()
for row in rows:
    actual=verify(row);expected=Q(str(row['a']));assert actual==expected,(row['template'],row['level'],row['q'],actual,expected);counts[row['template']]+=1
for key,count in sorted(counts.items()):print(key,count,'PASS')
print('TOTAL',len(rows),'PASS')
